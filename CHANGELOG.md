# Changelog

The template follows semantic versioning for the parts it declares stable below. A change that breaks one of them raises the major version. Each version also names its review state, `built`, `reviewed` or `validated`, as [Convention Versions and Review State](Vault%20Operations/Conventions/Convention%20Versions%20and%20Review%20State.md) defines them.

## 1.0.0 (2026-12-26), built

First declared release. The template has been developed in this repository since 2026-09-19, and the history before this version is in Git and in `knowledge/journal.md`. This consolidated 1.0.0 state incorporates the December refinements prepared before the first tag: a neutral placeholder mark `docs/assets/mark.svg`, empty scaffolds for `Vault Operations/Decision Log.md` and `Vault Operations/Done Log.md`, `Convention Versions and Review State`, the rule-change and usage-test additions in `Convention Curation Round`, removal of the secondary note browser `docs/notes.html` and the retired `scripts/build_site.py`, hardened checker and generator error handling, consistent language and theme controls on the method page and decision view, and generalized public documentation under `knowledge/`.

### Stable

- The rule contract in `CLAUDE.md`, meaning the control documents, the four axes, one place per statement, the rule tiers and the convention index, with `AGENTS.md` generated from it by `scripts/render_agents_md.py`.
- The command line of `scripts/check_vault.py` with the options `--hard`, `--integrity`, `--fixtures` and `--json`, of which `--hard` and `--integrity` exclude each other, and its exit codes, 0 for no hard finding, 1 for a hard finding and 2 for a missing or unreadable rule source or a usage error. `--integrity` runs no hard check and therefore always ends with 0 or 2.
- The frontmatter vocabularies of `type` and `status` and the field profiles, maintained in the YAML block of `Vault Operations/Conventions/Convention Frontmatter Field Profiles.md`, and the tag vocabulary in `TAG-TAXONOMY.md`.
- The ACTIVE-WORK field names in `Vault Operations/Conventions/Convention ACTIVE-WORK Fields.md`.

Skills, conventions, the method page and the decision view may change in minor versions as long as the stable parts keep working.

### Review

- Executable checks: `check_vault.py`, `check_vault.py --fixtures`, `build_explorer.py --check`, the Python test suite, the Node tests of the method page and decision view, `node --check` on every page script, and `ruff check` / `ruff format --check` in the GitHub Actions workflow, all passing.
- On 2026-12-26 an independent read-only fresh-context reviewer examined the declarative knowledge documents and repository artefacts before reading the journal. All verified technical and documentation findings were corrected, the `docs/example/` reference notes were aligned with the template's note structure, and `scripts/build_explorer.py` was narrowed to a build-time-verified evidence manifest for `docs/explorer.html`. Open operator items (brand-assets licence confirmation, vault curation of `knowledge/paper.md` and operator acceptance) remain listed in `knowledge/journal.md` under `## Open`.
- Earlier fresh-context reviews on 2026-11-15 checked Getting started steps 1 to 3, the rule sources against each other and against the check script, and the published method page against the repository.
- Not checked: opening the vault in Obsidian and a real working session with an agent. The owner's acceptance, which would make this version `validated`, is pending together with the tag.

### Supported

- Python 3.11 or newer for the checks, standard library only, with `pytest` for the test suite.
- Node.js only for changing the method page under `docs/` and running its tests.
- Agents that read `CLAUDE.md` or `AGENTS.md` in the working folder. The template is written for and used with Claude Code and Codex.
