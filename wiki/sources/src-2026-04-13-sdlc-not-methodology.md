---
title: SDLC Is NOT Methodology (Operator Directive)
type: source-synthesis
domain: methodology
status: in-progress
confidence: high
created: 2026-04-13
updated: 2026-12-14
sources:
  - id: 2026-04-13-sdlc-not-methodology
    type: note
    url: "file://raw/notes/2026-04-13-sdlc-not-methodology.md"
    ingested: 2026-04-13
tags:
  - directive
  - sdsc
  - methodology
  - layering
---

# SDLC Is NOT Methodology (Operator Directive)

Date: 2026-04-13

## Verbatim

"Bad start... you are conflating methodology with sdlc... you cannot duplicate what methodology does in sdlc lol... do you even know what sdlc is ??? do did you forget everything ?"

## Summary

SDLC and methodology are DIFFERENT LAYERS that must not be conflated:

- **SDLC** = the SOFTWARE DEVELOPMENT LIFECYCLE — the overall project lifecycle. It defines:
  - What phases exist (POC → MVP → Staging → Production)
  - What scale applies (simplified / default / full chain selection)
  - When to upgrade chains
  - What readiness gates exist at the project level

- **Methodology** = HOW work proceeds WITHIN an SDLC phase. It defines:
  - What stages exist within a task (document → design → scaffold → implement → test)
  - What artifacts each stage produces
  - What models apply

The SDLC config is NOT "parent of methodology.yaml." They are separate concerns:

- SDLC config defines **POLICY** (phase, scale, enforcement, triggers)
- Methodology config defines **EXECUTION** (stages, artifacts, gates)

You don't put methodology artifacts inside SDLC config. They're separate configs for separate layers.

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | **Title** | SDLC Is NOT Methodology |
> | **Date** | 2026-04-13 |
> | **Type** | Operator directive note |
> | **File** | `raw/notes/2026-04-13-sdlc-not-methodology.md` |
> | **Ingested** | 2026-04-13 |

## What This Means

The conflation led to SDLC chain config files (`simplified.yaml`, `default.yaml`, `full.yaml`) duplicating methodology concerns — they defined stages, artifacts, and readiness ranges, which belongs in `methodology.yaml`. This was scaffolding done before the SDLC vs methodology distinction was properly understood.

See also: [[wikilink:SDLC Frameworks Research]] for phase progression and maturity levels, and [[wikilink:SDLC Config Files Are Slop]] for the specific incident of config-file duplication.

## Key Insights

- SDLC and methodology are separate layers: SDLC is ABOVE methodology.
- SDLC defines project-level policy; methodology defines task-level execution.
- Config files should define POLICY, not EXECUTION.
- Hardcoded instances (configs) fail when they embody conflation instead of clean separation.

## Relationships

| Related Page | Relationship |
|--------------|--------------|
| [[wikilink:SDLC Config Files Are Slop]] | Shows the concrete incident of conflation |
| [[wikilink:SDLC Frameworks Research]] | Covers phase progression and maturity levels |
| [[wikilink:OpenArms Methodology YAML Full]] | Methodology.yaml should be the single source of stages/artifacts |
| [[wikilink:Stop Rushing]] | This conflation stemmed from rushing and treating scaffolding as done |

## Related

- [[wikilink:SDLC Config Files Are Slop]]
- [[wikilink:SDLC Frameworks Research]]
- [[wikilink:OpenArms Methodology YAML Full]]
- [[wikilink:Stop Rushing]]
