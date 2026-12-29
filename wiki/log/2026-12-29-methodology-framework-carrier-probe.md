---
title: "Evidence Log — Methodology Is a Framework, Not a Fixed Pipeline — Carrier Probe (2026-12-29)"
aliases:
  - "Methodology Framework Not Fixed Pipeline Carrier Probe"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-29
updated: 2026-12-29
sources:
  - id: pipeline-evolve-stale
    type: tool
    file: tools/pipeline.py
    title: "pipeline evolve --stale (lesson flagged: sources Methodology Framework updated 2026-12-22 + Stage-Gate Methodology updated 2026-12-22; lesson still updated 2026-04-13)"
  - id: methodology-framework-page
    type: wiki
    file: wiki/domains/cross-domain/methodology-framework/methodology-framework.md
    title: "DERIVED-FROM source page (updated 2026-12-22, carries OpenArms-deprecation provenance banner)"
  - id: stage-gate-page
    type: wiki
    file: wiki/domains/devops/stage-gate-methodology.md
    title: "RELATES-TO source page (updated 2026-12-22, same provenance banner)"
  - id: sfif-charter
    type: file
    file: ~/sovereign-os/docs/sdd/000-charter.md
    title: "External carrier: SFIF discipline verbatim in sovereign-os charter (HEAD d9872b29, read-only)"
  - id: sfif-probe-2026-12-29
    type: wiki
    file: wiki/log/2026-12-29-sfif-carrier-probe.md
    title: "Sibling probe (2026-12-29) — Scaffold→Foundation→Infrastructure→Features pattern carrier"
tags: [evidence, probe, methodology, framework, composition, selection, carrier-status, read-only, 2026-12-29, evolution-agent]
---

# Evidence Log — Methodology Is a Framework, Not a Fixed Pipeline — Carrier Probe (2026-12-29)

## Summary

Read-only probe backing the 2026-12-29 layered carrier-status banner on
`wiki/lessons/03_validated/methodology-process/methodology-is-a-framework-not-a-fixed-pipeline.md`.
Flagged by `python3 -m tools.pipeline evolve --stale` (DERIVED-FROM sources
moved: Methodology Framework 2026-12-22, Stage-Gate Methodology 2026-12-22;
lesson frozen at `updated: 2026-04-13`).

## Probes and findings (all read-only, 2026-12-29)

1. **Thesis status: HOLDS — no numeric drift, no reversal.** The lesson's
   corrective (document the framework, not one instance) is embodied in the
   DERIVED-FROM source itself: `methodology-framework.md` (465 lines, updated
   2026-12-22) is structured exactly as the lesson prescribes — model
   definition, 5-dimension Selection, 4-pattern Composition (sequential,
   nested, conditional, parallel with a 3-level nested example), Adaptation
   (stage/artifact/gate overrides), Recursion, and Multi-Track coexistence —
   with the 5-stage sequence documented as ONE model inside the framework,
   never as the whole system.
2. **The fix the lesson narrated is now live structure.** The lesson's Insight
   callout says "The Methodology Framework page now covers: model definition,
   selection, composition, adaptation, recursion, and multi-track coexistence"
   — verified line-by-line against the live page: Model Selection (line 151,
   incl. multi-dimensional + inheritance), Model Composition (line 171, 4
   patterns + 3-level nesting example + intra-model branching), Model
   Adaptation (line 195), plus a CONTAINS edge to
   [[model-composition-rules|Model Composition Rules]]. What the lesson
   predicted as the remedy exists as navigable, linked knowledge.
3. **Strongest live carrier: sovereign-os charter SFIF discipline.** At HEAD
   d9872b29, `docs/sdd/000-charter.md` carries the operator's verbatim SFIF
   directive ("we remember the SFIF, Skaffold, Fundation, Infrastructure,
   Features") and a BUILDS ON line tracing to this hub's April
   `raw/notes/2026-04-09-user-directive-raw-idea-flow-patterns-standards.md`
   — the same 2026-04-09 directive well as this lesson's source
   (`wiki/log/2026-04-09-directive-methodology-is-flexible-not-fixed.md`).
   One project-level model (SFIF) composing with the task-level 5-stage is a
   real-world instance of exactly the composition-over-fixed-pipeline claim.
   (Cross-reference: sibling probe
   [[2026-12-29-sfif-carrier-probe|SFIF Carrier Probe 2026-12-29]].)
4. **Historical caveat carried forward.** Both DERIVED-FROM sources now carry
   OpenArms-deprecation provenance banners (2026-12-22) per sacrosanct
   operator directive 2026-12-21 (verbatim: *"it still talk about openarms
   but that is deprecated, an old idea no longer needed"*). This lesson's
   Evidence section quotes the April operator response about the methodology
   being "flexible" — retained verbatim as historical citation; the doctrine
   itself is undeprecated and maps onto live projects (sovereign-os + selfdef).
5. **No maturity promotion** (write-lane rule); promotion stays with human
   review.

## Verdict

Thesis holds; lesson ingested into its source; live carriers verified in this
hub and in sovereign-os. Banner layered on the lesson page with updated/
last_reviewed stamped 2026-12-29. Adding ≠ discarding; no content deleted.