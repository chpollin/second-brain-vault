# Decisions

The decisions that shaped the rules of the template, newest first, with their reasons. They stood in `Vault Operations/Decision Log.md` until 2026-12-23. That log now ships empty, so that it holds only the decisions of the vault built from the template. New decisions about the template itself are recorded here.

## 2026-12-23 A template without the author's mark and records

The template invites cloning, but a clone took over the DHCraft logo, which its licence excludes from reuse, and a decision log and a done log with entries of the template's own history. The owner decided on 2026-12-23 that the pages carry a neutral placeholder mark, that both logs ship as empty scaffolds and that the template gains a short general convention for versions and review states, [Convention Versions and Review State](../Vault%20Operations/Conventions/Convention%20Versions%20and%20Review%20State.md). The method page of this repository loses the logo as well and still names Digital Humanities Craft as its publisher in the footer. The history of the log moved to this document, so no reason was lost.

## 2026-12-09 Rule changes, registers and usage tests

An audit of the rule layer of a maintained personal vault on 2026-12-09 yielded principles that transfer to the template, and the operator decided to adopt them. In that vault a changed rule still stood in its earlier wording at four places, two start prompts, a role description and a hook message, and agents followed the earlier wording. [Convention Curation Round, Rule changes](../Vault%20Operations/Conventions/Convention%20Curation%20Round.md#rule-changes) therefore lists the places that restate or enforce a rule, which are checked with every rule change, and a superseded rule page is shortened at once to what still holds. The register in [VAULT-OPERATIONS, Decisions in force](../VAULT-OPERATIONS.md#decisions-in-force) lost its column of summaries, which restated this log, and now carries date and short title as a link. Two prototype checks, one for literal duplicates and one for retold episodes, found almost nothing in that vault, because the redundancy sat in the rule layer and hardly in the knowledge documents. A new check is therefore measured before it is built, as [Convention Curation Round, New checks](../Vault%20Operations/Conventions/Convention%20Curation%20Round.md#new-checks) states, and [Convention Curation Round, Usage test](../Vault%20Operations/Conventions/Convention%20Curation%20Round.md#usage-test) adds a test of the structure with questions from use. [CLAUDE](../CLAUDE.md) now separates documents read mainly by agents from knowledge documents written for human readers as well, and states that an agent's memory holds only what has not yet become a rule.

## 2026-11-15 Rule sources aligned for the 1.0.0 release

The release audit of 2026-11-15, commissioned on the owner's behalf, found rule sources that contradicted each other. New `type` and `status` values are registered only in the block of [Convention Frontmatter Field Profiles](../Vault%20Operations/Conventions/Convention%20Frontmatter%20Field%20Profiles.md), which the check reads, and `.claude/rules/documents.md` points there instead of restating the lists. [ACTIVE-WORK](../ACTIVE-WORK.md) is the place for next steps of the vault, while open work of a project repository stands in its journal. A Project Overview carries no state column, because the state lives in ACTIVE-WORK. `category` and `project-type` take their values from one list in [Convention ACTIVE-WORK Fields, Categories](../Vault%20Operations/Conventions/Convention%20ACTIVE-WORK%20Fields.md#categories), and the operational status lost a value that belonged to the author's business. The exit code 1 of the check means a hard finding only, and every failure to run exits with 2.

## 2026-11-10 Curation as the closing step of a session

Following the owner's terminology for all his methods, the closing step of an agent session is called curation instead of writing back. Writing back names only the mechanical part. Curation records accepted knowledge at the level where it applies, corrects or removes statements that have become outdated or unwarranted, and keeps what holds for one project in that project. [Convention Knowledge Documents, Working from the knowledge base](../Vault%20Operations/Conventions/Convention%20Knowledge%20Documents.md#working-from-the-knowledge-base) step 4 and the gloss of `project-knowledge` in [VAULT-OPERATIONS](../VAULT-OPERATIONS.md) now use the term.

## 2026-09-20 Research context across repositories

The operator approved Second Brain as a personal research environment for working with AI
agents. Its knowledge remains distributed between the personal vault and project repositories.
[Repo Directory](../Vault%20Operations/Repo%20Directory.md) identifies the maintained locations, and
[Convention Knowledge Documents, Bridge to the vault](../Vault%20Operations/Conventions/Convention%20Knowledge%20Documents.md#bridge-to-the-vault) governs how selected project context
is read and related to a new task. Skills execute bounded procedures over that knowledge.

The task determines which sources are relevant. A source from another project retains its
original scope, and an inaccessible location remains an explicit gap. Links neither install
tools nor authorize changes. HOME exposes the repository route, the relevant skills and their
evaluation cases follow the convention, and the repository knowledge describes the distinction
between the reusable template, the separate exporter and the separate work interface.

The network consists of maintained documents and explicit references. Automatic retrieval
across repositories and a combined live agent interface remain possible extensions. This
revision claims neither their implementation nor an observed improvement in research work.

## 2026-09-19 Personal research persona initialisation

The operator commissioned a reusable procedure for constructing a personal research persona.
The template now supplies `persona-init` and [Template Research Persona](../Vault%20Operations/Templates/Template%20Research%20Persona.md), with separate
profile prose, working agreement, provenance and open points. Questions carry enough context
to be answered without opening unseen documents. Explicit personal statements retain their
scope, while simulations and inferences do not become confirmed facts through storage.

The default personal output is `.local/persona/Research Persona.md`. Existing Git and explorer
exclusions cover this location. The session-start rule discovers the profile for relevant
personal collaboration, while interview simulation requires an explicit request. The change
adds no model runtime and publishes no profile. Bounded behavioural checks and their limits
are recorded in `knowledge/skill-evaluation.md`.

## 2026-09-19 Skill evaluation and bounded execution

Synthetic trials exposed an ambiguous external read boundary, conflicting synthesis defaults, repeated confirmation after an explicit update order and an ungrammatical English example. The affected skills now state the intended behaviour directly. At that time authorized content repairs also refreshed the generated vault explorer before their closing checks (superseded once `docs/explorer.json` was scoped exclusively to `docs/example/`). Read-only runs preserve the files.

Every skill now carries reusable evaluation cases. Expected outcomes remain separate from observed results in the template's `knowledge/skill-evaluation.md`. The dissolution cases preserve registered fixtures, require explicit evidence that a logistical question is resolved and leave fictional bibliographic disagreements unsettled without a source. The source fixtures and the checks that expect their defects stay unchanged.

## 2026-09-19 Pointers need a target

When skills were rewritten so that they reference rule values instead of copying them, several rules turned out to stand only in the old skill and not in the document the new pointer named. They would have been lost silently. A pointer therefore replaces a copy only after the rule was found at the target, and the loss audit of a skill change lists every such pointer with its target.

## 2026-09-19 Propagation after change

A review of one knowledge folder showed that duplicated text was the smaller problem. Concept notes had been revised while the documents that restate them kept the earlier state in the present tense, most often old collecting documents. No procedure inspected the neighbours after a change. The rule now stands in `.claude/rules/documents.md` so that it applies to every change, and the maintenance skill carries the step of walking the inbound links.
