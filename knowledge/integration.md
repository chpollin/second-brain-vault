# Integration

## Documentary ownership

| Information or operation | Responsible place |
|---|---|
| Developed knowledge about a person or domain, source readings and cross-project relations | Maintained Obsidian vault |
| Project requirements, data contracts, decisions and implementation findings | The relevant repository's `knowledge/` folder |
| Association between a repository and its Project Overview | The vault's Repo Directory |
| Reusable operations over knowledge | Executable skills, reading the relevant documents |
| Current question, proposed interpretation and immediate feedback | Conversation in the active agent host |
| Durable accepted findings | The responsible knowledge document, changed by an authorized session |
| A view of selected work records or a question-specific result | The applicable user interface, retaining its source references |

Together, the vault and linked repository knowledge form a distributed documentary structure. Explicit links and reading instructions make its relations inspectable. This does not imply an implemented automatic knowledge graph, a shared database or automatic retrieval across repositories. An agent must have access to each required location and inspect the relevant source.

## Component boundaries

The [research workflow](research-workflow.md) relates these responsibilities to collaborative inquiry, interface requirements and the examination of later knowledge reuse.

This public template supplies reusable structure and synthetic examples. Its [method page](design.md) explains the approach with a diagram of vault and project repositories and a synthetic example domain. An operational work interface over personal knowledge and work records lives in a separate private environment, and its private snapshots and project-specific readings stay outside the public distribution.

A separate read-only context exporter can prepare explicitly selected vault files for a conversation, recording its selection in a manifest without automatically following references into external repositories. Repository knowledge becomes available to a conversation only through an additional explicit read or separately supplied context within the host's access boundaries. Such an exporter implements no model API client, dialogue service or scheduler, and it does not upload its output automatically.

The active conversation is where the person and agent interpret selected material, examine evidence and formulate possible additions. A displayed answer or generated proposal does not update canonical knowledge by itself. Write-back belongs to a session authorized for the responsible vault or repository. Loading a personal profile preserves the distinction between confirmed self-description, source evidence and generated interpretation.

The public [persona template](../Vault%20Operations/Templates/Template%20Research%20Persona.md) and [persona-init](../.claude/skills/persona-init/SKILL.md) support a new owner's own profile. The source owner's personal Research Persona is unpublished and is not an installation dependency.

## Knowledge visualization

The public site pairs the method page with a read-only visual decision view (`docs/explorer.html`) built over the synthetic example notes. Its [design](design.md#knowledge-explorer) focuses on one curated visual argument with original evidence at the selected object, following the distinction between a structural finding, a maintenance candidate and a semantic hypothesis drawn from earlier graph-visualization work. The broader generic note browser was retired on 2026-12-26 after operator review, while the underlying example notes remain readable directly in the repository.

The data boundary is `docs/example/`. Any personal vault, private exports and sibling repositories stay outside the public data pipeline. A literal wikilink carries its source location and direction. Reading that passage establishes its local meaning. A graph component or isolated note establishes a structural property whose usefulness for maintenance requires human interpretation.

Explicit relation vocabularies or application profiles remain optional later extensions when a concrete task warrants them. The literal-link payload introduces no mandatory ontology, embedding model or automatic acceptance of relations.

## Maintenance and distribution

Since 2026-10-31 this repository is its own maintenance source and is edited directly. Earlier snapshots were derived manually from a private research prototype, whose working history stays outside this public template. The [published site](https://chpollin.github.io/second-brain-vault/) represents its deployed state. Local changes, synchronization and publication are separate operations.

Distribution includes the method page and decision view under `docs/` and `.github/workflows/pages.yml`. The workflow builds the ignored `docs/explorer.json` from the checked-out public template and its synthetic example, then deploys the checked `docs/` artifact on a push to `main` or a manual run. Repository Pages settings must select GitHub Actions for this workflow to own deployment. Successful local checks do not establish that the remote workflow ran or that its artifact is live.

A personal vault derived from this template remains the place where its own rules are used and revised. Whether future rule changes flow back into the template manually or systematically remains an operator decision. Template-specific skill corrections do not automatically install into a personal vault.

Any private context exporter or operational interface stays outside this repository. This template can be cloned independently and reads no private sibling repository at runtime.

## Conceptual integration and publication boundaries

The accompanying [manuscript](paper.md) connects flexible knowledge organization with justified transfer, source review and research-artefact examination. It draws on conceptual distinctions among knowledge kinds, organizational patterns and collection purposes, on Grounded Vault for a stricter claim-support profile, and on Promptotyping for artefact development and the return of findings to maintained project knowledge. In practice a Grounded Vault instance is a project repository that the vault links through its Repo Directory, with the chain from sources through frozen Markdown and distillates to assertions. Second Brain uses the first links of that chain for ordinary source intake and leaves assertions and verification to Grounded Vault where a claim needs them. These are conceptual inputs, not installed components or Second Brain evaluation results.

Promptotyping, Grounded Vault and Research Mission Control remain separate methodological specifications in their own public repositories. No publication, withdrawal or project consolidation follows from this template.

Reusable methodological distinctions for note-network context selection and argument ordering are maintained directly in this repository: selection paths and proposed connections in the [research workflow](research-workflow.md), the optional context comparison in [evaluation](evaluation.md), and the argument-ordering proposal in [Convention Strand Notes](../Vault%20Operations/Conventions/Convention%20Strand%20Notes.md). That convention remains an idea and introduces no active rule. No empirical study result is inferred from these proposals.
