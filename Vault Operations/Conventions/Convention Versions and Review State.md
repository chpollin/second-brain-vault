---
type: knowledge
created: 2026-12-23
tags: [knowledge, workflow]
status: draft
query-topics: [convention-versions-and-review-state, version, semantic-versioning, review-state, release, changelog]
---

# Convention Versions and Review State

## Trigger

Consult before setting a version number, when closing an iteration and when preparing a release in a project repository. The vault itself carries no version number, and a text counts its drafts in its own document.

## Two statements side by side

The version number says what users can rely on. The review state says who has checked that state. One number cannot say both, because a state can be stable and unchecked, or checked and still about to change. They stand together, for instance `0.4.0, reviewed`.

## Version number

The number follows semantic versioning.

- Below 1.0 everything may change. A finished iteration raises the second digit, a correction without a new function the third.
- From 1.0 on, the parts that the changelog declares stable stay stable. Breaking one of them raises the first digit.
- A number names exactly one state. A changed state gets a new number or stands under `Unreleased` in the changelog.

## Review state

built
: Agents or people built the state, and the executable checks of the project pass.

reviewed
: In addition, an independent agent with fresh context examined the state and reports no substantial finding.

validated
: In addition, a person with the necessary expertise accepted the state for a named purpose.

The review state belongs to the version it stands with. A new version starts at `built` again. It is separate from the frontmatter value `reviewed`, which describes the maturity of a single vault document.

## Where they stand

`CHANGELOG.md` in the root of the repository has one section per version with number, date and review state. The section names what changed, who or what checked it and what remained unchecked. README and `CITATION.cff` name the same number once the repository is public. The operator sets tags and releases.

## Related

- [[Convention Knowledge Documents]] — the knowledge base of the same repository
- [[Convention Frontmatter Field Profiles]] — the maturity values of vault documents
