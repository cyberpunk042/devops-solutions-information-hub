---
title: "User Directive — 2026-04-09 — Raw Idea Flow: Patterns, Standards, Wiki LLM Evolution"
type: source-synthesis
domain: directives
status: synthesized
confidence: high
maturity: growing
created: 2026-12-11
updated: 2026-12-11
sources:
  - id: 2026-04-09-user-directive-raw-idea-flow-patterns-standards
    type: note
    url: "file://raw/notes/2026-04-09-user-directive-raw-idea-flow-patterns-standards.md"
    ingested: 2026-04-09
tags:
  - ingestion
  - sfif
  - wiki-llm
  - methodology
  - skills
  - commands
  - hooks
---

# Synthesis: User Directive — 2026-04-09 — Raw Idea Flow: Patterns, Standards, Wiki LLM Evolution

## Summary

On 2026-04-09, the operator delivered a comprehensive directive covering multiple foundational concepts that would shape the devops-solutions-information-hub's evolution:

1. **SFIF Pattern formalization** — The Scaffold → Foundation → Infrastructure → Features 4-stage build lifecycle, explicitly describing its recursive nature at project/feature/component level
2. **Skyscraper/Pyramid/Mountain analogy** — The ideal (skyscraper from scratch) versus realistic compromise (pyramid) versus spaghetti/legacy (mountain) tiers of structural maturity
3. **Wiki LLM Pattern evolution** — Moving from simple notes to a structured wiki with backlog (epics/modules/tasks/issues), metadata/annotations, and agent-driven continuous work
4. **Skills/Commands/Hooks ecosystem** — Using all high-quality marketplace skills, exploring hooks/reverse-hooks, custom /commands per role, and pairing with plugins
5. **OpenFleet integration** — The wiki model becoming the standard that OpenFleet agents embrace

This directive established the conceptual framework for the methodology system that would be refined over subsequent months.

## Key Insights

> [!tip] The SFIF pattern is recursive and universal
> The 4-stage build lifecycle (Scaffold → Foundation → Infrastructure → Features) applies at EVERY scale — project level, feature level, component level, design level. The traversal order is not always top-down; sometimes design X must precede design Y because Y depends on X's infrastructure. This recursion enables each sub-scope to advance at its own pace while the overall project follows the same lifecycle.

> [!tip] Structural maturity has three tiers
> **Skyscraper** (ideal from scratch), **Pyramid** (realistic compromise), **Mountain** (spaghetti/legacy). The directive notes: *"We love the skyscraper analogy... the pyramid being the compromise between it and the mountain which is the spaghetti and deprecated patterns and solutions."* This model helps operators choose appropriate effort for context.

> [!tip] Wiki LLM is Layer 1 (L1) of PM
> The directive positions the evolved wiki (wiki/log + wiki/backlog + metadata + agents) as the foundation for all project management. OpenFleet (L2) reads L1's data; Full PM Tools (L3) sync with L2's state. Remove L1 and both L2 and L3 lose their data source.

> [!tip] Skills/Commands/Hooks form an ecosystem
> The directive calls for using ALL high-quality marketplace skills, exploring hooks/reverse-hooks, custom /commands per role, and pairing with plugins like plannotator. This is not a checklist but a system — each component reinforces the others.

> [!warning] POC vs MVP is a scale-mismatch error
> Treating a POC as an MVP (extending mountain code into production), or treating an MVP as a target state (stopping before the skyscraper refactor when scale requires it). Both are scale-mismatch errors that accumulate technical debt.

> [!example] The directive's 10 action items
> 1. Create SFIF pattern page — [[done]] (see [[scaffold-foundation-infrastructure-features]])
> 2. Create skyscraper analogy page — [[pending]]
> 3. Evolve wiki schema for backlog — [[done]] (see [[wiki-methodology]])
> 4. Ingest claude-slash-commands and plannotator — [[done]] (see [[src-plannotator]])
> 5. Document preferred work window — [[pending]]
> 6-10. Hooks, /commands, wiki/log planning, OpenFleet integration, second brain — [[ongoing]]

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | **Title** | Raw Idea Flow: Patterns, Standards, Wiki LLM Evolution |
> | **Date** | 2026-04-09 |
> | **Type** | User directive note |
> | **File** | `raw/notes/2026-04-09-user-directive-raw-idea-flow-patterns-standards.md` |
> | **Ingested** | 2026-04-09 |

## Context

This directive appears in a sequence of 2026-04-09 user directives that collectively establish the methodology system's core principles. It follows the initial "OpenFleet Methodology YAML" directive and precedes the "Methodology Standards Directive" and "Systemic Shallow Ingestion" directives.

The directive is notable for:
- Introducing the SFIF pattern as a universal build lifecycle
- Proposing the skyscraper/pyramid/mountain structural maturity tiers
- Articulating the Wiki LLM pattern evolution (wiki/log + wiki/backlog)
- Calling for a robust skills/commands/hooks ecosystem
- Positioning the wiki as the foundation for OpenFleet integration

## Key Concepts Introduced

### 1. The SFIF Pattern

The directive explicitly defines the 4-stage build lifecycle that would become the [[scaffold-foundation-infrastructure-features|Scaffold → Foundation → Infrastructure → Features]] pattern:

| Stage | Purpose | Key Artifacts |
|-------|---------|---------------|
| **Scaffold** | Core config, project structure, tech stack, AI files, READMEs | CLAUDE.md, DESIGN.md, README, `.gitignore`, directory skeleton |
| **Foundation** | Modules, design system, project spine, diagrams, architecture docs | `pipeline.py`, `common.py`, schema.yaml, base classes |
| **Infrastructure** | Common components others depend on, basic interface, development guidelines | MCP server, router, pipeline chains, lint, validate |
| **Features** | Specialized product features built on the established base | Evolve pipeline, sync service, watcher daemon |

**Recursive property**: Each stage applies at every granularity — project level, feature level, component level, design level. The traversal order is not always top-down; sometimes design X must precede design Y because Y depends on X's infrastructure.

**Anti-patterns documented**:
- Treating scaffold as a formality and skipping it (POC behavior)
- Building features before the single entry point exists
- Skipping infrastructure and building features directly on the foundation
- Adding feature-level complexity to the infrastructure layer

### 2. Skyscraper / Pyramid / Mountain Analogy

The directive introduces the skyscraper/pyramid/mountain model for thinking about structural maturity:

| Tier | Description | When to use |
|------|-------------|-------------|
| **Skyscraper** | Ideal from scratch — full SFIF followed correctly | Starting new project or major refactor when production constraints don't apply |
| **Pyramid** | Realistic compromise between skyscraper and mountain | Existing projects with debt; pragmatic progress with right structural bones |
| **Mountain** | Spaghetti / legacy patterns and solutions | Hotfixes, emergency work, or POCs that will be rewritten |

The directive notes: *"We love the skyscraper analogy, we use it into the systems-course. its about the ideal being the skyscraper and the pyramid being the compromise between it and the mountain which is the spaghetti and deprecated patterns and solutions."*

### 3. Wiki LLM Pattern Evolution

The directive proposes evolving the LLM Wiki pattern to include:

| Component | Description |
|-----------|-------------|
| **wiki/log** | Notes/messages log — continuous work tracking |
| **wiki/backlog** | With epics, modules, tasks, issues (per-project format) |
| **Metadata** | Document headers, annotations, custom fields |
| **Agents** | Working with artifacts continuously, with appropriate skills |
| **specs.md and design.md** | Standard agent artifacts per project |

The directive positions this as *"not removing anything that we are already doing in openfleet its just transform it, evolve it. More surface to connect and more interconnected and structure and standards and norms."*

### 4. Skills / Commands / Hooks Ecosystem

The directive calls for a robust tooling ecosystem:

| Component | Description |
|-----------|-------------|
| **Skills** | Use ALL superpowers and high-quality marketplace skills |
| **Hooks / reverse hooks** | Explore these patterns more deeply |
| **/commands** | Custom commands per role (generic + role-specific) |
| **Plugin pairing** | Properly pair commands + skills + plugins |
| **PM tool integration** | Ingest plannotator for interactive plan & code review |

Two specific GitHub repos are mentioned for ingestion:
- https://github.com/artemgetmann/claude-slash-commands
- https://github.com/backnotprop/plannotator

### 5. OpenFleet Integration

The directive positions the wiki model as the standard that OpenFleet agents embrace:

> *"Once its fully done the information will transfer back to all the other project and serve as a model and the openfleet groups calls and tool-chains and sync features and such will embrace this model when working which will fit perfectly with the Ops/Kanban Board and the real PM/Scrum/Plane Board."*

This establishes the Wiki LLM as Layer 1 (L1) in the [[three-pm-levels|Three PM Levels]] hierarchy, with OpenFleet (Fleet System) as Layer 2 (L2) and Full PM Tools (Plane/DSPD) as Layer 3 (L3).

## Identified Action Items

The directive lists 10 action items:

1. Create SFIF pattern page (Scaffold → Foundation → Infrastructure → Features) — [[done]] (see [[scaffold-foundation-infrastructure-features]])
2. Create skyscraper analogy page (skyscraper vs pyramid vs mountain) — [[pending]]
3. Evolve wiki schema to support backlog structure (epics/modules/tasks/issues) — [[done]] (see [[wiki-methodology]])
4. Ingest the two new GitHub repos (claude-slash-commands, plannotator) — [[done]] (see [[src-plannotator]])
5. Document the preferred work window in Claude Code Scheduling — [[pending]]
6. Research hooks and reverse hooks patterns — [[pending]]
7. Design per-role /commands structure — [[pending]]
8. Plan the wiki/log and wiki/backlog directories — [[done]] (see `wiki/log/` and `wiki/backlog/`)
9. Update OpenFleet integration page with new model — [[done]] (see [[four-project-ecosystem]])
10. Check and improve the second brain as requested — [[ongoing]]

## Relationships

| Related Page | Relationship |
|--------------|--------------|
| [[scaffold-foundation-infrastructure-features]] | Formalized pattern that originated in this directive |
| [[three-pm-levels]] | Wiki LLM as L1, OpenFleet as L2, Full PM as L3 |
| [[four-project-ecosystem]] | Ecosystem context for SFIF application |
| [[wiki-methodology]] | Wiki LLM pattern evolution into methodology framework |
| [[plannotator]] | One of the two GitHub repos ingested per directive |
| [[claude-slash-commands]] | One of the two GitHub repos ingested per directive |

## See Also

- [[scaffold-foundation-infrastructure-features]] — Formalized pattern from this directive
- [[three-pm-levels]] — Wiki LLM as Layer 1 (L1)
- [[four-project-ecosystem]] — Ecosystem context
- [[wiki-methodology]] — Wiki LLM pattern evolution
- [[src-plannotator]] — Plannotator ingestion
- [[src-2026-04-11-methodology-standards-directive]] — Follow-up directive

---

<!-- project: path:/home/jfortin/devops-solutions-information-hub -->
