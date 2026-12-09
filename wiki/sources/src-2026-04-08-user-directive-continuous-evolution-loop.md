---
title: User Directive — 2026-04-08 — Continuous Evolution Loop & Applied Knowledge
type: source-synthesis
domain: methodology
status: synthesized
confidence: high
created: 2026-04-08
updated: 2026-12-07
sources:
  - id: 2026-04-08-user-directive-continuous-evolution-loop
    type: note
    file: raw/notes/2026-04-08-user-directive-continuous-evolution-loop.md
tags:
  - continuous-evolution
  - knowledge-pipeline
  - system-design
  - operator-directive
---

> [!abstract] Summary
> This operator directive from 2026-04-08 establishes the **Continuous Evolution Loop** as the core operating model for the devops-solutions-research-wiki and its sister projects. It mandates that the system be self-sustaining: ingest → synthesize → evolve → cross-reference → identify gaps → research gaps → ingest again. Every step that requires manual intervention (outside reasoning/judgment) is considered a missing feature. The directive also mandates verbatim logging of user statements as a core methodology, multi-project integration interfaces, and progressive processing of all notes until requirements are met—only then entering the steady state of continuous evolution.

> [!info] Reference Card
> - **Directive Date:** 2026-04-08
> - **Type:** System Operating Model
> - **Scope:** devops-solutions-research-wiki + sister projects (openfleet, AICP, OpenArms, devops-control-plane)
> - **Core Goal:** Self-sustaining knowledge loop → steady-state continuous evolution
> - **Methodology Requirement:** Verbatim logging of user statements
> - **Integration Requirement:** Per-project configurable interfaces (CLI, MCP, API, file export)

## Summary

The 2026-04-08 directive defines the Continuous Evolution Loop as a five-stage cycle:
1. **Ingest** new raw material (notes, articles, papers, transcripts)
2. **Synthesize** → create wiki pages with frontmatter and relationships
3. **Evolve** → distill concepts into lessons, patterns, decisions
4. **Cross-reference** → build the relationship graph, identify connections
5. **Identify gaps** → detect missing topics, then **research gaps** → **ingest** (loop continues)

The directive explicitly states: *“If any step in this loop requires manual intervention that isn’t reasoning/judgment, it’s a missing feature.”* The end state is not project completion but a **steady state** where the system improves itself autonomously.

Additional requirements:
- **Multi-project integration:** Each sister project must be able to consume wiki knowledge through its preferred interface (CLI, MCP, file export, API).
- **Verbatim logging:** Recording what the user says verbatim is *not optional*—it is part of the core methodology.
- **Process until requirements met:** Don’t stop until every directive is addressed; then enter continuous evolution mode.

## Key Insights

> [!tip] Self-sustaining system requirement
> The wiki must be complete enough that any new session can resume the mission naturally—no manual “where did we leave off?” intervention. This is a quality gate: if human judgment is needed to restart, the system is incomplete.

> [!tip] Integration as a feature, not an afterthought
> The wiki is the central intelligence spine; sister projects are consumers. Each project’s preferred interface (CLI, MCP, file export, API) must be supported via per-project configurable export profiles. Integration is not “nice to have”—it is how the wiki delivers value.

> [!tip] Verbatim logging is non-negotiable
> Every directive, insight, and correction must be logged in `raw/notes/` AND in memory. This enables continuity across sessions and provides auditability of the system’s evolution.

> [!warning] Steady state ≠ project completion
> The directive explicitly distinguishes *project completion* (all notes processed, all directives implemented) from *continuous evolution* (the system improving itself). The latter is the true end goal, achieved only after the former.

> [!example] Process flow (per directive)
> ```
> ingest → synthesize → evolve → cross-reference → identify gaps
>     ↓                                            ↑
>     └────────────── research gaps ────────────────┘
> ```
> If any arrow requires human “I’ll do it” intervention, that step is missing.

## Deep Analysis

### 1. Continuous Loop — The System Must Be Self-Sustaining

The system must operate as a loop where each stage triggers the next without manual intervention:
- **Ingest** → raw files captured → synthesis pipeline runs automatically
- **Synthesize** → new wiki pages added → gap analysis runs automatically
- **Evolve** → distillation chain (`python3 -m tools.pipeline evolve`) triggers
- **Cross-reference** → relationship graph rebuilt automatically
- **Identify gaps** → new research opportunities surfaced → loop restarts

Missing features that would break the loop include:
- Manual page creation (automation should synthesize)
- Manual gap identification (automated lint should flag orphans, dead links, stale pages)
- Manual distillation (the distill skill handles candidate scoring and scaffolding)

### 2. Multi-Project Integration Interfaces

Each sister project must be able to consume wiki knowledge via its preferred channel:
- **CLI:** `openfleet wiki query ...`
- **MCP:** MCP server exposing wiki as a knowledge tool
- **File export:** `wiki-export --target=openfleet --format=markdown`
- **API:** HTTP endpoint `GET /wiki/export?target=aicp&domain=methodology`

The `tools/export.py` workflow reads `wiki/config/export-profiles.yaml` per target and filters/transforms pages. The directive requires this to be easy and per-project configurable.

### 3. Verbatim Logging Is a Core Methodology

Every directive, insight, or correction must be logged in `raw/notes/` and in memory (e.g., `MEMORY.md`, `memory/YYYY-MM-DD.md`). This serves two purposes:
- **Continuity:** Future sessions can resume the conversation exactly where the last left off.
- **Auditability:** Operators can trace the evolution of directives and system behavior.

This is not optional. It is part of the **methodology**. The directive states: *“It should be in the methodology / directives and highly registered.”*

### 4. Process Notes Until Requirements Are Met

The directive mandates *process until requirements are met*, not “good enough.” The goal state is:
1. All notes processed (every `raw/notes/*.md` has a `wiki/sources/src-*.md`)
2. All directives implemented (every operator directive has a corresponding wiki page)
3. All gaps identified (gap analysis produces a prioritized list)
4. All integrations working (every sister project can consume wiki knowledge)
5. **THEN** enter continuous evolution mode.

### 5. Continuous Evolution = Steady State

The directive explicitly states that the end goal is *“continuous evolution it”*—a steady state where the system improves itself, not a finite project with a finish line. Each session adds knowledge, evolves insights, deepens connections, and the wiki gets smarter.

## Relationships

- **BUILDS ON:** [[src-2026-04-08-user-directive-ingestion-queue]] — the ingestion queue is the input to the continuous loop
- **BUILDS ON:** [[src-2026-04-08-user-directive-context-mode-source]] — context mode determines how notes are interpreted
- **ENABLES:** [[src-openarms-methodology-evolution-2026-04-09]] — the methodology evolution paper derives from this directive
- **RELATES TO:** [[src-arxiv-meta-harness-outer-loop-search]] — similar outer-loop optimization concept, applied to knowledge work
- **RELATES TO:** [[src-2026-04-08-user-directive-every-interface]] — each interface must support wiki consumption
- **RELATES TO:** [[src-2026-04-08-user-directive-integration-vision]] — multi-project integration is a core requirement
- **SUPERSEDES:** none — this directive establishes a foundational operating model
- **COMPLEMENTS:** [[src-2026-04-08-user-directive-learning-framework]] — learning framework provides the scaffolding for the loop

---

*Page synthesized from `raw/notes/2026-04-08-user-directive-continuous-evolution-loop.md` on 2026-12-07. Source provenance and original verbatim text preserved.*
