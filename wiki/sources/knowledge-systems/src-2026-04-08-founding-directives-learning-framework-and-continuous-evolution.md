---
title: "Synthesis — Founding Directives (2026-04-08): Learning Framework, Continuous Evolution Loop, Ingestion Queue, and Every-Interface Parity"
aliases:
  - "Synthesis — Founding Directives 2026-04-08 (Learning Framework + Continuous Evolution + Ingestion Queue + Every Interface)"
  - "Founding Directives — Learning Framework and Continuous Evolution Loop (2026-04-08)"
type: source-synthesis
layer: 1
maturity: seed
domain: knowledge-systems
status: synthesized
confidence: high
created: 2026-12-19
updated: 2026-12-19
sources:
  - id: user-directive-2026-04-08-learning-framework
    type: directive
    file: raw/notes/2026-04-08-user-directive-learning-framework.md
    title: "User directive — 2026-04-08 — Learning Framework & Knowledge Evolution"
    description: "Verbatim directive that ingestion is not terminal: build a learning framework generating structured lessons/knowledge per domain, interconnected with proper embeddings; a seven-layer knowledge ladder (raw → syntheses → concepts → comparisons → lessons → patterns → decisions); predefined strategic page templates in the vault spine; automation + deterministic + $0 operations; clean wiki everywhere."
    ingested: 2026-04-08
  - id: user-directive-2026-04-08-continuous-evolution-loop
    type: directive
    file: raw/notes/2026-04-08-user-directive-continuous-evolution-loop.md
    title: "User directive — 2026-04-08 — Continuous Evolution Loop & Applied Knowledge"
    description: "Verbatim directive that the wiki must run in a self-sustaining loop (ingest → synthesize → evolve → cross-reference → identify gaps → research gaps → ingest again), be resumable by any new session, expose per-project integration interfaces, keep verbatim logging as core methodology, and reach continuous evolution as the steady state — not a project-complete endpoint."
    ingested: 2026-04-08
  - id: user-directive-2026-04-08-ingestion-queue
    type: directive
    file: raw/notes/2026-04-08-user-directive-ingestion-queue.md
    title: "User directive — 2026-04-08 — Ingestion Queue & Strategy"
    description: "Verbatim directive queueing a 12-source batch (4 YouTube videos + 8 GitHub repos/gists on NotebookLM, the LLM Wiki pattern, and Obsidian/Claude Code skills) as a pipeline test, with multiple ingestion entry points (Claude Code session, NotebookLM, CLI, later MCP), verbatim logging strategy, and scale thinking."
    ingested: 2026-04-08
  - id: user-directive-2026-04-08-every-interface
    type: directive
    file: raw/notes/2026-04-08-user-directive-every-interface.md
    title: "User directive — 2026-04-08 — Every Interface, Every Level"
    description: "Verbatim directive that every operation be accessible from EVERY interface (CLI, skill, slash command, MCP) and documented at every level (CLAUDE.md, skills, CLI help, MCP tool descriptions, SESSION artifacts) — nothing exists at one interface level but not the others."
    ingested: 2026-04-08
tags:
  - operator-directive
  - founding-directives
  - verbatim
  - learning-framework
  - knowledge-evolution
  - continuous-evolution
  - ingestion-queue
  - interface-parity
  - automation
  - zero-cost
  - source-synthesis
---

# Synthesis — Founding Directives (2026-04-08): Learning Framework, Continuous Evolution Loop, Ingestion Queue, and Every-Interface Parity

## Summary

This synthesis covers four user directives captured on 2026-04-08 — the founding day of the wiki's operating doctrine. Together they define what this system IS and IS FOR. The **Learning Framework** directive states that ingestion is not terminal: every source must give birth to further layers — structured lessons per domain, evolution of ideas, aggregations, filterings, orderings, annotations, and enrichments — arranged along an explicit layer ladder (raw → source syntheses → concepts → comparisons → lessons → patterns → decisions), with predefined strategic templates in the vault spine, a strong automation/deterministic/$0 preference, and a "clean wiki everywhere" standard. The **Continuous Evolution Loop** directive defines the steady state: a self-sustaining loop (ingest → synthesize → evolve → cross-reference → identify gaps → research gaps → ingest again) that any new session can resume naturally, that sister projects consume through their preferred interface, and where verbatim logging is core methodology rather than an optional nicety. The **Ingestion Queue & Strategy** directive operationalizes the framework as a concrete test batch — 12 sources (4 YouTube videos on NotebookLM/LLM-wiki topics plus 8 GitHub repos and gists) to be processed from any entry point (session, NotebookLM, CLI, later MCP) without forgetting anything the operator says. The **Every Interface, Every Level** directive adds the parity rule: every operation must be reachable and documented from every interface — CLI, skill, slash command, MCP — nothing may exist at one level but not the others.

## Reference Card

> [!info] The four founding directives at a glance
>
> | Directive | Core claim | Where it lives on today |
> |-----------|------------|--------------------------|
> | Learning Framework | Ingestion is not terminal; sources spawn lessons, patterns, decisions | [[Knowledge Evolution Pipeline]], [[progressive-distillation\|Progressive Distillation]], lesson/pattern/domain folders |
> | Continuous Evolution Loop | The wiki runs in a self-sustaining improvement loop; steady state, not endpoint | `pipeline evolve` chain, cron/loop tooling, [[second-brain-and-projects-co-evolve-never-finished-doctrine\|never-finished doctrine lesson]] |
> | Ingestion Queue | A 12-source batch tests multi-entry-point ingestion | `raw/` + `wiki/sources/` + `raw/transcripts/` — all 12 synthesized |
> | Every Interface, Every Level | Every operation accessible + documented from CLI, skill, slash command, MCP | skills/, `tools/pipeline` CLI verbs, MCP server, CLAUDE.md |

## Key Insights

> [!tip] "Ingested things are not meant to be dumps" — the directive's actual thesis
> The operator's words: *"All these things injest are not meant to be dump but to be smart and give birth to other layers, to evolutions of ideas and aggregations and filterings and orderings and annotatings and enriching...."* Every downstream artifact of this vault — the layer ladder, the maturity lifecycle, the evolve command, the lesson/pattern/decision page types — descends from this single sentence. Ingestion produces Layer 1 only; the system's purpose is Layers 2–6.

> [!tip] The seven-layer ladder is the directive's explicit design
> The note's interpretation section codifies: Layer 0 raw sources (`raw/`), Layer 1 source syntheses (`wiki/sources/`), Layer 2 concept pages (`wiki/domains/`), Layer 3 comparisons/cross-references, Layer 4 lessons learned, Layer 5 patterns + principles, Layer 6 decision frameworks. Each layer builds on the previous. This is the direct ancestor of the `layer:` frontmatter field and the seed→growing→mature→canonical maturity lifecycle used across the vault today.

> [!warning] Automation + deterministic + $0 is a standing constraint, not an aspiration
> The directive says: *"Things we will want to move move and more into automation and deterministic / 0$ when possible."* The operative split: LLM only for reasoning, connections, and questions — everything mechanical (validation, indexing, manifest rebuild, scoring, lint) must be deterministic Python at zero marginal cost. The Knowledge Evolution Pipeline's six deterministic scoring signals and the `post` chain are how this constraint is honored in practice.

> [!info] The loop must be resumable by ANY session — continuity is a feature requirement
> The continuous-evolution directive treats "a naturally option to be able to resume and continue this mission" as a system property, not a courtesy: any new session must pick up the loop without the operator re-explaining state. This is the doctrinal root of the session-orientation pattern (SessionStart hooks + orient commands), the SESSION artifacts, and the verbatim-logging methodology — *"Remember the note notion too you are supposed to apply that and record what I say constantly."*

> [!info] Verbatim logging is methodology, and processing does not stop until requirements are met
> Two clauses with lasting force: (1) recording the operator's words verbatim is core methodology — every directive, insight, and correction goes into `raw/notes/` AND memory; (2) *"we would be able to continue processing my notes till it feels like every requirements is meant"* — directive-processing continues until every requirement is addressed, and only then does the system enter continuous evolution as steady state. The end goal is explicitly NOT "project complete."

> [!question] Interface parity — how fully was it achieved? (Requires: an audit of CLI vs skills vs slash commands vs MCP coverage)
> The every-interface directive demands that nothing exist at one interface level but not the others: each operation should have a CLI verb, a skill, a `/command`, and an MCP tool, each documented at its level (CLAUDE.md, skill text, CLI help, MCP tool descriptions, SESSION artifact). The vault today ships the CLI (`tools/pipeline`), skills (`skills/*/skill.md`), and an MCP server (`tools/mcp_server.py`), but parity across all four surfaces per operation has never been audited. This is a genuine open gap the directive still authorizes work on.

### The ingestion queue batch — historical outcome

The 12 queued sources (4 YouTube videos + 8 repos/gists on NotebookLM, Karpathy's LLM Wiki idea file, Rohit Ghumare's LLM Wiki v2, Claude Code best practices, Obsidian/NotebookLM skills) were all ingested and synthesized: the videos became transcript-derived sources and fed [[Wiki Ingestion Pipeline]] and [[LLM Wiki Pattern]]; the repos became the `obsidian-notebooklm` and `wiki-methodology` source families. The batch also validated multi-entry-point ingestion in practice — the same pipeline served session, NotebookLM-assisted, and CLI entry.

## Deep Analysis

### Why these four directives are a coherent set

Read together, they are one doctrine in four parts: **what ingestion produces** (the learning framework's layer ladder), **what the system's steady state is** (continuous evolution, never complete), **how the first batch proves it** (the ingestion queue as pipeline test), and **how it must be reachable** (every interface, every level). Later doctrine — the co-evolution lesson ("second brain and projects CO-EVOLVE; neither is ever finished"), the super-model spine, and the mode/autopilot architecture — all restate clauses from these four notes rather than introducing new requirements.

### The strategic-templates clause and the spine

The learning-framework directive's final clause — *"a bunch of predefined strategical templates / pages that we define in the spine of our 'vault'"* — predicted the `wiki/spine/` directory: strategic pages (domain overviews, standards, models, the super-model sub-models) that define the knowledge architecture, with templates enforced by tooling and quality gates preventing low-quality pages. The "clean Wiki, clean everywhere" demand is the ancestor of the `post` validation chain: every page carries the nine required frontmatter fields, typed required sections, and resolved relationships, or the chain fails.

### Layer mapping to today's vault

| Directive layer (2026-04-08) | Today's implementation |
|------------------------------|------------------------|
| Layer 0 — raw sources | `raw/articles/`, `raw/papers/`, `raw/transcripts/`, `raw/notes/`, `raw/dumps/` |
| Layer 1 — source syntheses | `wiki/sources/<domain>/src-*.md` (`type: source-synthesis`) |
| Layer 2 — concepts | `wiki/domains/<domain>/*.md` (`type: concept`) |
| Layer 3 — comparisons | `wiki/comparisons/` page type |
| Layer 4 — lessons | `wiki/lessons/00_inbox → 03_validated` |
| Layer 5 — patterns + principles | `wiki/patterns/00_inbox → 03_validated`, `wiki/spine/standards/` |
| Layer 6 — decisions | `wiki/decisions/` page type with reversibility + alternatives sections |

The maturity lifecycle (seed → growing → mature → canonical) is the directive's "properly interconnected, with the proper embeddings... high style, high standard" made operational: pages earn promotion through deterministic scoring, never by declaration.

### What remains open from these directives

1. **Interface-parity audit** — no systematic check exists that every pipeline operation has all four surfaces documented (see Key Insights question callout).
2. **$0 target for routine operations** — partially met (deterministic Python for mechanics); the directive's stronger form (local inference for ALL mechanical LLM-ish work) is bounded by the human-review gates deliberately placed at promotion transitions.
3. **"Process notes until every requirement is met"** — the `raw/notes/` backlog is not empty; per-run synthesis of the oldest unsynthesized notes continues to discharge this clause.

## Relationships

- RELATES TO: [[progressive-distillation|Progressive Distillation]] — the raw→lesson→pattern→decision ladder is the directive's Layers 0–6 operationalized
- RELATES TO: [[second-brain-and-projects-co-evolve-never-finished-doctrine|Lesson — Second brain and projects CO-EVOLVE; neither is ever finished]] — the continuous-evolution steady-state clause, matured into validated doctrine

## Backlinks

[[progressive-distillation|Progressive Distillation]]
[[Lesson — Second brain and projects CO-EVOLVE; neither is ever finished]]
[[src-2026-04-08-ecosystem-connections-integration-vision-directives|Synthesis — Ecosystem Connections & Automation Vision, plus Integration Vision & Service Architecture (2026-04-08 founding directives)]]
