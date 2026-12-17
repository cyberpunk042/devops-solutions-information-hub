---
title: "User Directive — 2026-04-08 — No New Sources Unless Relevant"
type: source-synthesis
domain: directives
status: synthesized
confidence: medium
maturity: seed
created: 2026-12-05
updated: 2026-12-05
sources:
  - id: 2026-04-08-user-directive-no-new-sources-unless-relevant
    type: note
    url: "file://raw/notes/2026-04-08-user-directive-no-new-sources-unless-relevant.md"
    ingested: 2026-04-08
tags:
  - ingestion-policy
  - workflow
  - priority
---

# Synthesis: User Directive — 2026-04-08 — No New Sources Unless Relevant

## Summary

On 2026-04-08, the operator issued a directive to constrain the knowledge-pipeline ingestion scope: sources should only be added when demonstrably relevant to an open gap, related to an existing wiki topic, or explicitly requested. This prioritizes quality, cohesion, and intentional growth over opportunistic collection.

The directive establishes three clear criteria for new ingestion:
1. **Direct relevance** to a documented gap or open question
2. **Relationship** to topics already present in the wiki (deepening, extending)
3. **Explicit authorization** by the user

Otherwise, the pipeline should work with existing content — evolve, cross-reference, and fill gaps — and continue processing in its ordered queue.

## Context

This directive was issued on 2026-04-08 to prioritize quality and relevance over quantity in source ingestion. Rather than broadly scanning and ingesting external materials, the pipeline should focus on:

- **Filling known gaps**: Only bring in new material when there's a concrete, documented need
- **Deepening existing coverage**: Extend or elaborate on topics already in the wiki
- **Explicit authorization**: The user retains control over ad hoc ingestion

This approach aligns with the [[continuous-evolution-loop]] principle — steady, incremental progress driven by identified need rather than opportunistic collection.

## Key Insights

- **Relevance over volume**: Ingestion should be driven by identified needs, not opportunistic collection
- **Three gatekeeping criteria**: Only ingest when a source is (1) relevant to an open gap, (2) related to an existing topic, or (3) explicitly requested
- **Work with existing knowledge**: When not ingesting new sources, focus on evolving, deepening, and cross-referencing current content

## Relationships

| Related Page | Relationship |
|--------------|--------------|
| [[ingestion-queue]] | Priority-based ordering of ingestion candidates |
| [[ecosystem-connections]] | How external references are linked and cross-referenced |
| [[integration-vision]] | The overarching strategy for sourcing and integration |
| [[continuous-evolution-loop]] | The principle of steady, incremental progress driven by identified need |

## See Also

- [[ingestion-queue]] — Priority-based ordering of ingestion candidates
- [[ecosystem-connections]] — How external references are linked and cross-referenced
- [[integration-vision]] — The overarching strategy for sourcing and integration

---

<!-- project: path:/home/jfortin/devops-solutions-information-hub -->

## Backlinks

[[src-2026-04-08-user-directive-ingestion-queue|User Directive — 2026-04-08 — Ingestion Queue & Strategy]]
