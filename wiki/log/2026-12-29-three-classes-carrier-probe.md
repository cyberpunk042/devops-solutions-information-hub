---
title: "Evidence Log — Three Classes of Methodology Output Carrier Probe (2026-12-29)"
aliases:
  - "Three Classes of Methodology Output Carrier Probe"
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
    title: "pipeline evolve --stale (lesson flagged: sources Methodology Artifact Taxonomy updated 2026-12-26 + Construction and Testing Artifacts updated 2026-12-22)"
  - id: taxonomy-page
    type: wiki
    file: wiki/domains/cross-domain/methodology-artifacts/categories/methodology-artifact-taxonomy.md
    title: "DERIVED-FROM source page (updated 2026-12-26, carries the same three-class table)"
  - id: construction-page
    type: wiki
    file: wiki/domains/cross-domain/methodology-artifacts/categories/construction-and-testing-artifacts.md
    title: "DERIVED-FROM source page (updated 2026-12-22)"
  - id: artifact-types-yaml
    type: file
    file: wiki/config/artifact-types.yaml
    title: "E003 artifact type system config (5 categories / 19 types) — live carrier of the class distinction"
  - id: requirements-template
    type: file
    file: wiki/config/templates/methodology/requirements-spec.md
    title: "Document-class template carrier (FR/NFR/AC binding-constraint scaffolding)"
  - id: decisions-probe-2026-12-27
    type: wiki
    file: wiki/log/2026-12-27-artifact-system-decisions-staleness-probe.md
    title: "Sibling probe (2026-12-27) — artifact-system decisions staleness"
  - id: sovereign-os-sdd
    type: file
    file: ~/sovereign-os/docs/sdd/033-perpetual-intake-doctrine.md
    title: "External carrier: acceptance-criteria gates in sovereign-os SDD corpus (HEAD d9872b29, read-only)"
tags: [evidence, probe, methodology, artifacts, three-classes, taxonomy, carrier-status, read-only, 2026-12-29, evolution-agent]
---

# Evidence Log — Three Classes of Methodology Output Carrier Probe (2026-12-29)

## Summary

Read-only probe backing the 2026-12-29 layered carrier-status banner on
`wiki/lessons/03_validated/methodology-process/three-classes-of-methodology-output.md`.
Flagged by `python3 -m tools.pipeline evolve --stale` (DERIVED-FROM sources
moved: Methodology Artifact Taxonomy 2026-12-26, Construction and Testing
Artifacts 2026-12-22; lesson still `updated: 2026-04-12`).

## Probes and findings (all read-only, 2026-12-29)

1. **Thesis status: HOLDS — no numeric drift, no reversal.** The three-class
   distinction (artifact / document / documentation) is now carried inside the
   DERIVED-FROM source itself: the taxonomy page
   (`methodology-artifact-taxonomy.md`, updated 2026-12-26) opens with an
   "Artifacts vs Documents vs Documentation" table that mirrors this lesson's
   Insight table almost line-for-line (class definitions, examples, lifecycles,
   and the Test Plan / Test Result / Testing Guide worked example). The lesson
   was ingested and generalized upstream — the same carrier-rotation shape the
   2026-12-29 SFIF probe recorded for the sibling pattern.

2. **Count re-measure:** the taxonomy page's 2026-12-26 count correction stands
   (77 type rows across 11 categories, historically cited as 78). This lesson's
   "78+" figure is retained verbatim as the April citation — per the sibling
   audit-numbers-age-fast convention it is not silently rewritten.

3. **Class-machinery carriers verified live (this hub):**
   - `wiki/config/wiki-schema.yaml` `type` enum = 19 types (parsed 2026-12-29);
     `artifact-types.yaml` = 5 categories / 19 types with per-category
     `requires_derived_from` layering — the artifact-vs-document-vs-documentation
     classes map onto the schema's evolved-pages vs navigation-pages vs
     knowledge-pages categories.
   - Document-class templates exist and enforce binding-constraint structure:
     `wiki/config/templates/methodology/requirements-spec.md` (FR-N/NFR-N/AC
     sections with "The system SHALL..." + per-FR verification examples) and
     `tech-spec.md` ("LOOKUP material" per the 2026-12-27 sibling probe).
   - Artifact-class gate evidence: construction-and-testing page line ~211
     defines Test Results as "Gate command output showing pass count + 0
     failures, exit code 0" — machine-validated, exactly the lesson's
     artifact-quality rule.
   - Decision carrier: `artifact-system-design-decisions.md` (updated
     2026-12-27, all 6 decisions HOLD) is the downstream decision the
     three-class lesson fed into.

4. **External carrier (sovereign-os, read-only):** HEAD d9872b29 —
   `docs/sdd/033-perpetual-intake-doctrine.md` "Acceptance criteria for a round
   to count" is a checklist-shaped AC gate (document-class constraint enforced
   at push time via section-preservation rules), confirming the lesson's
   prescription that documents carry binding, verifiable criteria that other
   agents must satisfy.

5. **Retired-project citations (frozen history, adding ≠ discarding):**
   the lesson's Evidence section cites OpenArms
   `methodology-document-chain.md` (846 lines). OpenArms is deprecated per the
   sacrosanct operator directive 2026-12-21 (verbatim,
   `raw/notes/2026-12-21-operator-directive-info-hub-outdated-openarms-deprecated.md`):
   *"it still talk about openarms but that is deprecated, an old idea no longer
   needed"*; sibling probes confirm GitHub 404 and no local checkout. The April
   text is retained verbatim as historical record; the banner annotates it.

## Verdict

Thesis holds and is stronger: its strongest carrier is now this hub's own
artifact-type system (schema + templates + gate-validated construction
artifacts) plus the sovereign-os SDD acceptance-criteria corpus. Layered dated
banner applied to the lesson page; no maturity promotion (human-review lane);
all April text retained verbatim.

## Backlinks

[[three-classes-of-methodology-output|Three Classes of Methodology Output]]
