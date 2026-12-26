"""The vault check must pass on the template, find the seeded defects in the fixtures,
and abort visibly when a rule source is missing."""

import importlib.util
import sys
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS))
spec = importlib.util.spec_from_file_location("check_vault", SCRIPTS / "check_vault.py")
check_vault = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check_vault)


def test_template_is_clean():
    result = check_vault.check()
    assert result["hard"] == []
    assert result["measured"] == []


def test_fixtures_show_the_seeded_defects():
    result = check_vault.check(fixtures=True)
    hard = {(Path(rel).stem, msg) for rel, msg in result["hard"]}
    measured = {(Path(rel).stem, msg) for rel, msg in result["measured"]}
    assert ("Fixture Handoff Note", "tag 'meeting-leftover' not registered in TAG-TAXONOMY") in hard
    assert ("Fixture Overview", "dead anchor [[Fixture Concept Alpha#Causes in Detail]]") in measured
    # The clean reference note must stay clean, otherwise the fixtures prove nothing.
    assert not [m for m in result["hard"] + result["measured"] if Path(m[0]).stem == "Fixture Concept Alpha"]


def test_missing_rule_source_aborts(monkeypatch, tmp_path):
    monkeypatch.setattr(check_vault, "PROFILES", tmp_path / "absent.md")
    try:
        check_vault.check()
    except check_vault.ConfigError:
        return
    raise AssertionError("a missing rule source must not end as a passed check")


def test_unreadable_rule_source_exits_with_configuration_error(monkeypatch, tmp_path):
    broken = tmp_path / "profiles.md"
    broken.write_bytes(b"\xff\xfe not utf-8 \xff")
    monkeypatch.setattr(check_vault, "PROFILES", broken)
    monkeypatch.setattr(sys, "argv", ["check_vault.py"])
    assert check_vault.main() == 2


def test_hard_only_keeps_hard_findings_and_omits_measured_findings() -> None:
    full = check_vault.check(fixtures=True)
    hard_only = check_vault.check(fixtures=True, hard_only=True)
    assert full["measured"]
    assert hard_only["hard"] == full["hard"]
    assert hard_only["measured"] == []


def test_unregistered_skill_and_convention_are_reported(monkeypatch, tmp_path):
    (tmp_path / ".claude" / "skills" / "new-skill").mkdir(parents=True)
    (tmp_path / ".claude" / "skills" / "new-skill" / "SKILL.md").write_text("x", encoding="utf-8")
    (tmp_path / "Vault Operations" / "Conventions").mkdir(parents=True)
    (tmp_path / "Vault Operations" / "Conventions" / "Convention New.md").write_text("x", encoding="utf-8")
    (tmp_path / "VAULT-OPERATIONS.md").write_text("| other-skill | on call |", encoding="utf-8")
    (tmp_path / "CLAUDE.md").write_text("- [[Convention Other]]", encoding="utf-8")
    monkeypatch.setattr(check_vault, "VAULT", tmp_path)
    messages = [msg for _, msg in check_vault.registers()]
    assert messages == [
        "skill 'new-skill' missing in the skill register",
        "'Convention New' missing in the convention index",
    ]


def test_block_list_tags_are_read_like_inline_lists() -> None:
    meta = check_vault.parse_flat_yaml("type: concept\ntags:\n  - alpha\n  - 'beta'\nstatus: draft")
    assert meta["tags"] == ["alpha", "beta"]
    assert meta["status"] == "draft"


def test_scalar_tag_is_checked_against_tags_min(monkeypatch, tmp_path) -> None:
    profiles = tmp_path / "Vault Operations" / "Conventions" / "Convention Frontmatter Field Profiles.md"
    profiles.parent.mkdir(parents=True)
    profiles.write_text(
        "---\ntype: knowledge\ncreated: 2026-01-01\ntags: [knowledge, workflow]\nstatus: draft\n---\n"
        "# Convention Frontmatter Field Profiles\n\n## Required core\n\n"
        "```yaml\nrequired: [type, created, tags, status]\ntype: [knowledge, vault-organisation]\n"
        "status: [draft]\ntags_min: 2\ntags_max: 4\nstatus_optional_for: [vault-organisation]\n```\n",
        encoding="utf-8",
    )
    taxonomy = tmp_path / "TAG-TAXONOMY.md"
    taxonomy.write_text(
        "---\ntype: vault-organisation\ncreated: 2026-01-01\ntags: [knowledge, workflow]\n---\n"
        "# TAG-TAXONOMY\n\n`knowledge, workflow`\n\n## Rules\n",
        encoding="utf-8",
    )
    (tmp_path / "HOME.md").write_text(
        "---\ntype: vault-organisation\ncreated: 2026-01-01\ntags: [knowledge, workflow]\n---\n"
        "# HOME\n[[Single Tag]]\n",
        encoding="utf-8",
    )
    (tmp_path / "Single Tag.md").write_text(
        "---\ntype: knowledge\ncreated: 2026-01-01\ntags: knowledge\nstatus: draft\n---\n# Single Tag\n",
        encoding="utf-8",
    )
    (tmp_path / "VAULT-OPERATIONS.md").write_text("# VAULT-OPERATIONS\n", encoding="utf-8")
    (tmp_path / "CLAUDE.md").write_text("# CLAUDE\n", encoding="utf-8")
    monkeypatch.setattr(check_vault, "VAULT", tmp_path)
    monkeypatch.setattr(check_vault, "PROFILES", profiles)
    monkeypatch.setattr(check_vault, "TAXONOMY", taxonomy)
    import render_agents_md

    monkeypatch.setattr(render_agents_md, "is_current", lambda: True)
    result = check_vault.check()
    assert ("Single Tag.md", "1 tags, expected 2 to 4") in result["measured"]


def test_codeblock_headings_are_not_counted_as_anchors() -> None:
    body = "# Real Title\n\n```markdown\n# Fake Title\n## Fake Heading\n^fake-block\n```\n\n## Real Section\n"
    found = check_vault.anchors(body)
    assert "Real Title" in found and "Real Section" in found
    assert "Fake Title" not in found and "Fake Heading" not in found and "^fake-block" not in found


def test_orphaned_skill_in_register_is_reported(monkeypatch, tmp_path) -> None:
    (tmp_path / ".claude" / "skills" / "kept-skill").mkdir(parents=True)
    (tmp_path / ".claude" / "skills" / "kept-skill" / "SKILL.md").write_text("x", encoding="utf-8")
    (tmp_path / "Vault Operations" / "Conventions").mkdir(parents=True)
    (tmp_path / "VAULT-OPERATIONS.md").write_text(
        "## Skill register\n\n| Skill | Loads |\n|---|---|\n"
        "| kept-skill | on call |\n| ghost-skill | on call |\n",
        encoding="utf-8",
    )
    (tmp_path / "CLAUDE.md").write_text("# CLAUDE\n", encoding="utf-8")
    monkeypatch.setattr(check_vault, "VAULT", tmp_path)
    assert check_vault.registers() == [
        ("VAULT-OPERATIONS.md", "skill 'ghost-skill' in register has no SKILL.md")
    ]


def test_duplicate_stems_are_reported_as_measured_findings(monkeypatch, tmp_path) -> None:
    profiles = tmp_path / "Vault Operations" / "Conventions" / "Convention Frontmatter Field Profiles.md"
    profiles.parent.mkdir(parents=True)
    profiles.write_text(
        "---\ntype: knowledge\ncreated: 2026-01-01\ntags: [knowledge, workflow]\nstatus: draft\n---\n"
        "# Convention Frontmatter Field Profiles\n\n## Required core\n\n"
        "```yaml\nrequired: [type, created, tags, status]\ntype: [knowledge, vault-organisation]\n"
        "status: [draft]\ntags_min: 2\ntags_max: 4\nstatus_optional_for: [vault-organisation]\n```\n",
        encoding="utf-8",
    )
    taxonomy = tmp_path / "TAG-TAXONOMY.md"
    taxonomy.write_text(
        "---\ntype: vault-organisation\ncreated: 2026-01-01\ntags: [knowledge, workflow]\n---\n"
        "# TAG-TAXONOMY\n\n`knowledge, workflow`\n\n## Rules\n",
        encoding="utf-8",
    )
    (tmp_path / "HOME.md").write_text(
        "---\ntype: vault-organisation\ncreated: 2026-01-01\ntags: [knowledge, workflow]\n---\n"
        "# HOME\n[[Note]]\n",
        encoding="utf-8",
    )
    for folder in ("A", "B"):
        (tmp_path / folder).mkdir()
        (tmp_path / folder / "Note.md").write_text(
            "---\ntype: knowledge\ncreated: 2026-01-01\ntags: [knowledge, workflow]\n"
            "status: draft\n---\n# Note\n",
            encoding="utf-8",
        )
    (tmp_path / "VAULT-OPERATIONS.md").write_text("# VAULT-OPERATIONS\n", encoding="utf-8")
    (tmp_path / "CLAUDE.md").write_text("# CLAUDE\n", encoding="utf-8")
    monkeypatch.setattr(check_vault, "VAULT", tmp_path)
    monkeypatch.setattr(check_vault, "PROFILES", profiles)
    monkeypatch.setattr(check_vault, "TAXONOMY", taxonomy)
    result = check_vault.check(integrity_only=True)
    messages = [msg for _, msg in result["measured"]]
    assert any("duplicate filename 'Note'" in msg for msg in messages)
    assert any("ambiguous link [[Note]]" in msg for msg in messages)


def test_malformed_claude_exits_with_configuration_error(monkeypatch, tmp_path) -> None:
    import render_agents_md

    broken_claude = tmp_path / "CLAUDE.md"
    broken_claude.write_text("# Wrong Heading\n", encoding="utf-8")
    monkeypatch.setattr(render_agents_md, "SOURCE", broken_claude)
    monkeypatch.setattr(sys, "argv", ["check_vault.py", "--hard"])
    assert check_vault.main() == 2


def test_task_types_and_skill_reads_resolve_to_existing_files_and_anchors() -> None:
    import re

    vault = check_vault.VAULT
    operations = (vault / "VAULT-OPERATIONS.md").read_text(encoding="utf-8")
    task_section = re.search(r"^##\s+Task types\s*$(.*?)(?=^## |\Z)", operations, re.M | re.S)
    assert task_section is not None
    re_skill = re.compile(r"skill `([\w-]+)`")
    re_mode = re.compile(r"mode (\w+)")
    re_read_path = re.compile(r"`([^`\n]+\.(?:md|py|toml|json))(#[^`\n]*)?`")
    optional_paths = {".local/persona/Research Persona.md"}
    repo_local_reads = {
        "project-knowledge": {
            "knowledge/INDEX.md",
            "knowledge/journal.md",
            "knowledge/governance.md",
        }
    }

    checked_skills: set[str] = set()
    for line in task_section.group(1).splitlines():
        if not line.startswith("|") or set(line) <= set("|- "):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 2 or cells[0] == "Task":
            continue
        skill_match = re_skill.search(cells[1])
        assert skill_match, f"no skill in task row: {line}"
        name = skill_match.group(1)
        skill_path = vault / ".claude" / "skills" / name / "SKILL.md"
        assert skill_path.is_file(), f"missing skill file: {skill_path}"
        checked_skills.add(name)
        for mode in re_mode.findall(cells[1]):
            mode_path = vault / ".claude" / "skills" / name / "references" / f"{mode}.md"
            assert mode_path.is_file(), f"missing mode file: {mode_path}"

    for skill_path in sorted((vault / ".claude" / "skills").glob("*/SKILL.md")):
        skill_name = skill_path.parent.name
        assert skill_name in checked_skills, f"skill missing in Task types: {skill_name}"
        text = skill_path.read_text(encoding="utf-8")
        reads = re.search(r"^##\s+Reads\s*$(.*?)(?=^## |\Z)", text, re.M | re.S)
        assert reads is not None, f"{skill_name} lacks ## Reads"
        for rel_path, anchor in re_read_path.findall(reads.group(1)):
            if rel_path in optional_paths or rel_path in repo_local_reads.get(skill_name, set()):
                continue
            target = vault / rel_path
            assert target.is_file(), f"{skill_name} Reads points to missing file: {rel_path}"
            if anchor:
                _, body = check_vault.split_frontmatter(target.read_text(encoding="utf-8"))
                assert anchor.lstrip("#") in check_vault.anchors(body), (
                    f"{skill_name} Reads points to missing anchor: {rel_path}{anchor}"
                )
