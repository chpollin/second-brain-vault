"""Evidence and build-time verification checks for the synthetic decision view."""

from pathlib import Path

import pytest
from build_explorer import SPECS, build, read_text

EXAMPLE = Path(__file__).resolve().parent.parent / "docs" / "example"


def test_evidence_manifest_retains_exact_lines_and_quotes() -> None:
    data = build()
    assert data["schemaVersion"] == 2
    assert data["provenance"]["synthetic"] is True
    assert set(data["evidence"]) == set(SPECS)
    for key, (rel_path, _) in SPECS.items():
        entry = data["evidence"][key]
        lines = read_text(EXAMPLE / rel_path).split("\n")
        assert 1 <= entry["line"] <= len(lines)
        assert entry["path"] == "example/" + rel_path
        assert entry["url"].startswith(
            "https://github.com/chpollin/second-brain-vault/blob/main/docs/example/"
        )
        assert entry["quote"]
    assert "full information of the scan" in data["evidence"]["information"]["quote"]


def test_deterministic_manifest() -> None:
    assert build() == build()


def test_missing_evidence_passage_fails_build(tmp_path: Path) -> None:
    (tmp_path / "Data Management").mkdir(parents=True)
    (tmp_path / "Data Management" / "Decision Image Master Format.md").write_text(
        "# Decision Image Master Format\n", encoding="utf-8"
    )
    with pytest.raises(ValueError, match="Evidence manifest errors"):
        build(tmp_path)
