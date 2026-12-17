---
title: User Directive — 2026-04-08 — Learning Framework & Knowledge Evolution
type: source-synthesis
domain: methodology
status: synthesized
confidence: high
maturity: seed
created: 2026-04-08
updated: 2026-12-09
sources:
  - id: 2026-04-08-user-directive-learning-framework
    type: note
    file: raw/notes/2026-04-08-user-directive-learning-framework.md
tags:
  - learning-framework
  - knowledge-pipeline
  - methodology
  - operator-directive
---

> [!abstract] Summary
> This 2026-04-08 operator directive establishes a **Learning Framework** that transforms the wiki from a passive repository into an active, self-improving knowledge engine. It defines a seven-layer knowledge evolution pipeline (raw sources → synthesis → concept → comparison → lesson → pattern → decision) and prescribes strategic templates for consistency. The directive mandates that every ingested source should not only be stored but should *generate* structured insights, connect to related concepts, and enable automation. The framework is designed to evolve toward deterministic, $0-cost operations with LLMs reserved for reasoning and connections.

> [!info] Reference Card
> - **Directive Date:** 2026-04-08
> - **Type:** Knowledge Architecture & Methodology
> - **Scope:** devops-solutions-research-wiki knowledge pipeline
> - **Core Goal:** Transform ingestion into evolution — sources spawn lessons, patterns, decisions
> - **Automation Target:** Move mechanical operations to deterministic LLM-free pipelines

## Summary

The 2026-04-08 directive defines a **seven-layer knowledge evolution pipeline** that transforms raw ingestion into structured, interconnected knowledge:

1. **Layer 0 — Raw sources** (`raw/`) — unprocessed notes, articles, papers, transcripts
2. **Layer 1 — Source syntheses** (`wiki/sources/`) — distilled summaries with frontmatter
3. **Layer 2 — Concept pages** (`wiki/domains/`) — definitions, mechanisms, taxonomies
4. **Layer 3 — Comparisons** (`wiki/comparisons/`) — side-by-side analysis of options
5. **Layer 4 — Lessons learned** (new) — structured insights per domain with evidence
6. **Layer 5 — Patterns + principles** (new) — aggregated wisdom, reusable heuristics
7. **Layer 6 — Decision frameworks** (new) — actionable guidance with alternatives and rationale

The directive explicitly states that *“All these things ingest are not meant to be dump but to be smart and give birth to other layers, to evolutions of ideas and aggregations and filterings and orderings and annotatings and enrichings.”* This is not a linear pipeline but a network where each layer can feed back into others, generating new insights and connections.

The framework also prescribes **strategic templates** — predefined page structures that ensure consistency and depth:
- Lesson template: what, why, evidence, domain, confidence
- Pattern template: pattern name, instances, when to apply, when not to
- Decision template: decision, alternatives, rationale, reversibility
- Domain overview template: state of knowledge, gaps, priorities
- Evolution template: how a concept has changed over time

## Key Insights

> [!tip] Ingestion is not terminal — it is the start of evolution
> Every source should spawn multiple derivative pages: syntheses, concepts, comparisons, lessons, patterns. The pipeline is designed to be self-expanding — the more you ingest, the more connections you find, and the more new sources you identify.

> [!tip] Seven layers map to cognitive depth
> The layers represent increasing abstraction and actionability:
> - Layers 0–2: understanding *what* something is
> - Layer 3: understanding *how* options differ
> - Layers 4–6: understanding *why* and *what to do*
> 
> Moving up the ladder transforms raw data into operational knowledge.

> [!abstract] Knowledge evolution pipeline
>
> | Layer | Output | Purpose |
> |-------|--------|---------|
> | 0 | Raw sources | Capture everything |
> | 1 | Syntheses | Extract essence, add frontmatter |
> | 2 | Concepts | Define terms, mechanisms, dimensions |
> | 3 | Comparisons | Contrast options, trade-offs |
> | 4 | Lessons | Evidence-backed insights, per domain |
> | 5 | Patterns | Reusable heuristics, decision triggers |
> | 6 | Decisions | Actionable guidance with alternatives |

> [!warning] Automation requires deterministic pipelines
> The directive explicitly states: *“We should be able to generate structured learned knowledge and lessons… in order and properly interconnected, with the proper embeddings.”* This requires deterministic (non-LLM) pipelines for mechanical operations — only reasoning, connections, and questions should use LLMs. The target is *“automation and deterministic / 0$ when possible.”*

> [!example] From ingestion to decision — an example flow
> ```
> Raw article (Layer 0) → Synthesis page (Layer 1)
>   ↓
> Extract concept definitions → Concept page (Layer 2)
>   ↓
> Compare alternatives mentioned → Comparison page (Layer 3)
>   ↓
> Distill lessons learned → Lesson page (Layer 4)
>   ↓
> Aggregate into reusable pattern → Pattern page (Layer 5)
>   ↓
> Formulate decision framework → Decision page (Layer 6)
> ```
> Each step may generate new search queries that feed back into Layer 0.

## Deep Analysis

### 1. Knowledge Evolution as a Pipeline

The directive describes a pipeline, not a one-way street. Each layer can generate new research opportunities that loop back to raw source ingestion:

- **Synthesis → gaps**: Reading a synthesis may reveal missing context or conflicting claims
- **Concept → comparisons**: A concept definition may highlight an important axis for comparison
- **Lessons → patterns**: Multiple lessons in the same domain may reveal a reusable heuristic
- **Patterns → decisions**: A pattern that keeps recurring may be elevated to a decision framework

The directive's phrase *“giving birth to other layers”* implies that the pipeline is self-sustaining — once you establish the templates and tooling, the wiki begins to grow organically as each new source spawns derivative pages.

### 2. Strategic Templates for Consistency

The directive prescribes *“a bunch of predefined strategical templates / pages that we define in the spine of our vault”*. These templates are not optional style guides — they are enforceable schemas:

| Template | Required Fields | Purpose |
|----------|----------------|---------|
| Lesson | what, why, evidence, domain, confidence | Structured insight with audit trail |
| Pattern | name, instances, when to apply, when not to | Reusable heuristic with boundaries |
| Decision | decision, alternatives, rationale, reversibility | Actionable guidance with escape hatches |
| Domain overview | state of knowledge, gaps, priorities | Knowledge map with growth directions |
| Evolution | original concept, changes, drivers, impact | Historical record with causal analysis |

The templates ensure that every page in the wiki follows the same structure, making navigation and search predictable. The directive mentions *“high style, high standard”* — the templates are how this standard is enforced.

### 3. Automation Target: Deterministic + $0

The directive explicitly separates LLM usage from mechanical operations:

- **LLM usage**: Reasoning, connections, questions — anything requiring judgment or creativity
- **Deterministic operations**: Synthesis, distillation, cross-referencing, gap analysis — anything mechanical

The target is *“automation and deterministic / 0$ when possible”*, which means:
- Local LLM inference for mechanical operations (no API costs)
- Deterministic pipelines for repeatable tasks (no randomness)
- LLMs only for high-value reasoning, not routine synthesis

This target is enforced by the pipeline tooling — `python3 -m tools.pipeline post`, `evolve`, and other commands should handle the mechanical work, leaving human judgment only for the final synthesis or when the pipeline flags ambiguity.

### 4. Clean Wiki / Clean App as a Quality Gate

The directive states *“make sure to build a clean Wiki, clean everywhere in this app”* — this is not just aesthetic preference but a quality gate. A clean wiki means:

- **Consistent structure**: Every page follows the same template and frontmatter
- **No orphaned pages**: Every page is reachable via navigation or backlinks
- **Active relationships**: Every `RELATES TO` / `BUILDS ON` / `ENABLES` edge points to an existing page
- **Fresh content**: Pages are updated when new evidence emerges

The *“spine of the vault”* metaphor describes the strategic pages that anchor the knowledge architecture — methodology, principles, decisions, and domain overviews that define the system's identity.

### 5. Embeddings for Navigation

The directive mentions *“proper embeddings”* — this refers to vector embeddings used for semantic search and retrieval. The framework assumes that every page will be embedded (likely with a local model like `nomic-embed-text`) so that:

- Similar pages are automatically discovered
- Gap analysis can identify missing topics in a domain
- Cross-references are not just manual but also data-driven

The embeddings are not for LLM context windows but for *navigation* — helping operators and agents find the right page in a growing wiki.

## Relationships

- **BUILDS ON:** [[src-2026-04-08-user-directive-ingestion-queue]] — the ingestion queue is the input to the evolution pipeline
- **BUILDS ON:** [[src-2026-04-08-user-directive-continuous-evolution-loop]] — the learning framework provides the scaffolding for the evolution loop
- **BUILDS ON:** [[src-2026-04-08-user-directive-context-mode-source]] — context mode determines how sources are interpreted and evolved
- **RELATES TO:** [[src-2026-04-08-user-directive-integration-vision]] — the wiki is the central intelligence spine for sister projects
- **RELATES TO:** [[src-2026-04-08-user-directive-no-new-sources-unless-relevant]] — the learning framework assumes relevance-driven ingestion
- **ENABLES:** [[src-2026-04-09-user-directive-openarms-methodology-yaml]] — the methodology structure derives from the learning framework templates
- **SUPERSEDES:** none — this directive establishes a foundational knowledge architecture

---

*Page synthesized from `raw/notes/2026-04-08-user-directive-learning-framework.md` on 2026-12-09. Source provenance and original verbatim text preserved.*
