---
title: SDLC Config Files Are Slop (Operator Directive)
type: source-synthesis
domain: methodology
status: in-progress
confidence: high
created: 2026-04-13
updated: 2026-12-13
sources:
  - id: 2026-04-13-sdlc-config-slop
    type: note
    url: "file://raw/notes/2026-04-13-sdlc-config-slop.md"
    ingested: 2026-04-13
tags:
  - directive
  - configuration
  - sdsc
  - methodology
---

# SDLC Config Files Are Slop (Operator Directive)

Date: 2026-04-13

## Verbatim

"Absolutely.... that's a start... how come that the research didn't make all this surface and that this slop is in place ? was there bad ingestion and reasoning and we have crap artifacts ?"

## Summary

The SDLC chain config files (`simplified.yaml`, `default.yaml`, `full.yaml`) duplicated methodology concerns — they defined stages, artifacts, and readiness ranges, which belongs in `methodology.yaml`. This conflation occurred because:

1. The configs were **SCAFFOLDED** during a rush phase (the "37 files in one sprint = Mountain tier" incident).
2. The scaffolding was done **BEFORE** the SDLC vs methodology distinction was properly understood.
3. The research (CMMI, Lean Startup, EPAM ADLC, PwC Agentic SDLC) WAS ingested but the **SYNTHESIS** didn't properly separate the two layers.
4. The source synthesis page (`[[wikilink:SDLC Frameworks Research]]`) covers phase progression and maturity levels — but the CONFIG FILES were created by copying `methodology.yaml`'s structure and calling it "SDLC".
5. No one reviewed the configs against the research — the scaffold was treated as done.

This exemplifies the pattern the operator warned about: "**volume is not quality**" and "**hardcoded instances fail**." The configs are hardcoded instances of a conflated understanding.

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | **Title** | SDLC Config Files Are Slop |
> | **Date** | 2026-04-13 |
> | **Type** | Operator directive note |
> | **File** | `raw/notes/2026-04-13-sdlc-config-slop.md` |
> | **Ingested** | 2026-04-13 |

## What Needs to Happen

1. Rewrite SDLC chain configs to define **POLICY** (phase, scale, enforcement, triggers) not **EXECUTION** (stages, artifacts, gates).
2. Review the [[wikilink:SDLC Frameworks Research]] page to ensure it correctly distinguishes the two layers.
3. Check if the conflation leaked into other pages (models, standards, domain chains).
4. The `methodology.yaml` should be the **ONLY** place that defines stages and artifacts.

## Key Insights

- SDLC chain config files (`simplified.yaml`, `default.yaml`, `full.yaml`) duplicated methodology concerns instead of defining policy.
- The conflation stemmed from rushed scaffolding done before the SDLC vs methodology distinction was understood.
- The research was ingested but synthesis failed to separate config files from methodology definitions.
- Hardcoded instances (configs) failed because they embodied a conflated understanding rather than policy.
- Configs should define POLICY (phase, scale, enforcement, triggers), not EXECUTION (stages, artifacts, gates).

## Relationships

| Related Page | Relationship |
|--------------|--------------|
| [[wikilink:SDLC Frameworks Research]] | Source synthesis page needs review to distinguish layers. |
| [[wikilink:OpenArms Methodology YAML Full]] | Methodology.yaml should be the single source of stages/artifacts. |
| [[wikilink:Methodology Standards Directive]] | This incident shows why standards must separate policy from execution. |
| [[wikilink:Stop Rushing]] | This incident was caused by rushing and treating scaffolding as done. |
| [[wikilink:Volume Is Not Quality]] | The configs represent volume without quality synthesis. |

## Related

- [[wikilink:SDLC Frameworks Research]]
- [[wikilink:OpenArms Methodology YAML Full]]
- [[wikilink:Methodology Standards Directive]]
- [[wikilink:Stop Rushing]]
- [[wikilink:Volume Is Not Quality]]
