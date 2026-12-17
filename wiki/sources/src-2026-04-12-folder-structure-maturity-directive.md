---
title: "Folder Structure Maturity Directive — 2026-04-12"
aliases:
  - "Folder Structure Maturity"
  - "2026-04-12-folder-structure-maturity-directive"
type: source-synthesis
domain: knowledge-systems
subdomain: information-architecture
status: synthesized
confidence: high
maturity: seed
priority: P3
created: 2026-04-12
updated: 2026-12-12
last_reviewed: 2026-12-12
sources:
  - id: 2026-04-12-folder-structure-maturity-directive
    type: note
    url: ""
    file: raw/notes/2026-04-12-folder-structure-maturity-directive.md
    description: "Operator directive on folder structure maturity levels for lessons, applying the principle to all wiki branches."
tags:
  - directive
  - folder-structure
  - maturity-model
  - information-architecture
  - scalability
---

# Folder Structure Maturity Directive — 2026-04-12

## Summary

The operator directive (2026-04-12) establishes a **maturity-based folder structure** for the lessons hierarchy and mandates that the same principle extend to all other wiki branches. The structure provides five distinct maturity levels, each with sub-categories for grouping and filtering content by relevance and validation status. A scalability rule triggers sub-structure emergence when a folder exceeds 10 items.

> [!info] Source Reference
> | Attribute | Value |
> |-----------|-------|
> | Source | User Directive — Folder Structure Maturity |
> | Type | note |
> | Date | 2026-04-12 |
> | Scope | lessons hierarchy (primary) → all wiki branches (secondary) |

## Folder Structure

### Lessons Maturity Hierarchy

```
lessons/
│
├── 00_inbox/                # Raw incoming content, unprocessed
│
├── 01_drafts/               # Work in progress, not yet validated
│   ├── unrelated/           # Drafts not yet connected to existing knowledge
│   └── related/             # Drafts connected to existing concepts
│
├── 02_synthesized/          # Synthesized content from raw sources
│   ├── unrelated/           # Syntheses not yet linked to the knowledge graph
│   └── related/             # Syntheses with established relationships
│
├── 03_lessons/              # Validated lessons (distilled insights)
│   ├── validated/
│   │   └── clusters/        # Grouped related lessons
│   └── hypothesis/          # Lessons under evaluation (not yet validated)
│
└── 04_principles/           # Abstracted principles derived from validated lessons
    ├── validated/           # Principles with empirical support
    └── hypothesis/          # Proposed principles awaiting validation
```

### Maturity Levels

| Level | Folder | Purpose | Content Type |
|-------|--------|---------|--------------|
| **0** | `00_inbox/` | Raw incoming content | Unprocessed notes, drafts, external links |
| **1** | `01_drafts/` | Work in progress | Drafts being developed, not yet validated |
| **2** | `02_synthesized/` | Synthesized content | Derived from raw sources, structured summaries |
| **3** | `03_lessons/` | Validated insights | Distilled lessons with evidence or consensus |
| **4** | `04_principles/` | Abstracted principles | Generalizable rules derived from multiple lessons |

### Sub-Categories

- **unrelated/** — Content not yet connected to the existing knowledge graph
- **related/** — Content with established relationships to other concepts

## Scalability Rule

> "When there is more than 10 folder and files in a folder" — a sub-structure emerges.

When any folder exceeds 10 items, the content should be reorganized into sub-folders (typically `unrelated/` and `related/` within drafts/synthesized/lessons/principles). This rule prevents any single folder from becoming unwieldy and maintains navigability.

## Application to Other Wiki Branches

The directive explicitly states: *"other branch in the repo and wiki spine / architecture might have to embrace such a principle to remain clean and structured and able to scale as such as when there is more than 10 folder and files in a folder."*

This means the maturity-based folder structure principle applies to:

- **patterns/** — raw → draft → synthesized → validated patterns → principles
- **decisions/** — raw proposals → draft decisions → finalized decisions → governance principles
- **sources/** — raw sources → draft syntheses → synthesized → distilled insights → methodology principles
- **notes/** — raw notes → draft syntheses → synthesized → distilled insights → principles
- **methods/** — raw methods → draft patterns → validated methods → principles

Each branch adapts the five maturity levels to its domain while maintaining the same structural discipline.

## Key Insights

1. **Layered validation** — Content must progress through five distinct maturity levels (inbox → drafts → synthesized → lessons → principles) before being considered complete
2. **Relationship tracking** — The `unrelated/` → `related/` split within each level tracks whether content has been integrated into the existing knowledge graph
3. **Scalability by design** — The 10-item threshold triggers automatic sub-structure emergence, preventing cognitive overload as content grows
4. **Principles as abstraction layer** — The top layer (principles/04/) contains distilled generalizations derived from multiple validated lessons across lower levels
5. **Consistency across domains** — The same five-level structure applies uniformly to all wiki branches (lessons, patterns, decisions, sources, notes, methods), enabling predictable navigation
6. **Progressive refinement** — Content moves from raw/unstructured (inbox/drafts) toward validated/abstracted (lessons/principles), with relationship status tracked throughout
7. **Self-organizing architecture** — The folder structure naturally evolves from flat lists to hierarchical trees as content volume increases, without manual reorganization

## Deep Analysis

### Maturity Progression

The five levels represent a knowledge refinement pipeline:

1. **Inbox (00)** — Entry point for all incoming content; zero validation applied
2. **Drafts (01)** — Content being actively worked on; relationships begin forming
3. **Synthesized (02)** — Content transformed from raw sources into summaries
4. **Lessons (03)** — Content validated through consensus, testing, or evidence
5. **Principles (04)** — Abstracted generalizations derived from multiple validated lessons

Each level's `unrelated/` and `related/` sub-folders track integration status independently, allowing content to mature while waiting for relationship connections.

### Relationship to Navigation Hygiene Directive

The folder structure maturity directive provides the ground-truth structural organization; the related navigation hygiene directive dictates how users traverse this structure. The folder structure defines "where things live"; navigation hygiene defines "how users find them."

## Relationships

- RELATES TO: [[2026-04-10-directive-wiki-navigation-hygiene|2026-04-10-directive-wiki-navigation-hygiene]]

## Backlinks

[[2026-04-10-directive-wiki-navigation-hygiene|2026-04-10-directive-wiki-navigation-hygiene]]
