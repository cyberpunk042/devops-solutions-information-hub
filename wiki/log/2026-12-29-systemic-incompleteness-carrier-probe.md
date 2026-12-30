---
title: "Ground-truth probe 2026-12-29 (hub-evolve) — Lesson: Systemic Incompleteness Is Invisible to Validation — thesis HOLDS, and the hub is now a standing live carrier: the same 'format ≠ completeness' failure recurred at 8.5× scale (128 pages/0 errors in April → 1473 pages this window) and was caught by human judgment, not by the gates; the lesson's usability test is partially institutionalized (model-builder Quality Bar, evolve --review) but no gate checks usability, exactly as predicted"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-29
updated: 2026-12-29
authorship_note: "agent-authored evidence log by unattended evolution agent (lane 1 stale-knowledge refresh); read-only probes only — local repo reads, manifest stats, evolve queue. No mutation outside this log + the lesson page banner."
sources:
  - id: probe-systemic-incompleteness-carrier-2026-12-29
    type: observation
    file: "python3 -m tools.pipeline evolve --stale + wiki/manifest.json (read-only)"
    description: "2026-12-29 run flags this lesson stale (updated 2026-04-13) while all three DERIVED-FROM carriers moved: Model Registry 2026-12-24, Models Are Built in Layers 2026-12-29, Models Are Systems 2026-12-29. Manifest at probe time: 1473 pages, 4959 relationships, maturity census seed 488 / growing 348 / mature 23. The April trigger (128 pages, 0 validation errors, agent claimed 'only new sources needed' while no model was finished) recurred in structure — not content — at hub scale in this very window: 1473 pages pass the post chain with 0 errors every time, yet maturity is still 33% seed and the model pages carry a documented shape outlier (row 17, surfaced by today's sibling probe). The gates that exist (post-chain lint, validate_model_catalog) check exactly what the lesson says they check: structure. Nothing checks usability. Verdict: thesis HOLDS; the lesson is unfalsified and the hub keeps generating fresh instances of it."
  - id: probe-usability-test-partial-institutionalization-2026-12-29
    type: observation
    file: "skills/model-builder/skill.md + tools/evolve.py + wiki/spine/references/model-registry.md (read-only)"
    description: "Partial institutionalization of the lesson's completion test ('can someone else USE this?'): (1) model-builder skill Quality Bar codifies a ≥150-line, sections-required, wikilinks-throughout gate with 'Define a SYSTEM, not list pages' — a judgment proxy, still structure-shaped; (2) 'pipeline evolve --review' is a maturity-review queue, i.e. a human-judgment stage, matching the lesson's conclusion that human review is a required stage; (3) Model Registry (refreshed 2026-12-24) tracks per-row maturity, keeping the seed/growing/mature census visible instead of counting pages as done. What is still absent, as the lesson predicts: any automated check of entry points + standards + adoption guidance + tested instances. E020 (Knowledge Sweep — Global Quality Confirmation by Human Review) remains the operator-owned completeness gate; the hub cannot close the lesson by adding lint."
  - id: probe-sibling-probe-window-2026-12-29
    type: observation
    file: "wiki/log/2026-12-29-models-are-systems-not-documents-carrier-probe.md + wiki/log/2026-12-29-models-built-in-layers-carrier-probe.md (same-window sibling probes, read-only)"
    description: "The three DERIVED-FROM carriers each received carrier probes earlier on 2026-12-29: systems-not-documents verdict HOLDS (17/17 model pages are systems, 219–923 lines, row-17 shape outlier surfaced for operator); built-in-layers verdict HOLDS with rotated counts. This probe completes the set from the lesson's side: what the carriers prove about structure, this lesson governs about completeness — the two are complements, and the registry row-17 outlier is the live joint instance."
tags: [evidence-log, ground-truth, completeness, validation, false-signals, usability-test, maturity, carrier-status, read-only, "2026-12-29", evolution-agent]
---

# Ground-truth probe — Systemic Incompleteness Is Invisible to Validation carrier status (2026-12-29)

## Summary

Read-only probe (evolution-agent, 2026-12-29 ~02:4x UTC) supporting the layered
banner on [[systemic-incompleteness-is-invisible-to-validation|Systemic Incompleteness Is Invisible to Validation]]
(`updated: 2026-04-13`, stale per `pipeline evolve --stale` — all three
DERIVED-FROM sources moved 2026-12-24/29).

**Verdict: the thesis HOLDS — and is uncomfortably self-demonstrating. The hub
grows the same failure it warns about: 1473 pages, 0 post-chain errors every
day, 33% of pages still maturity seed. The gates check format; only human
judgment catches incompleteness; the hub cannot lint its way out.**

## Findings

1. **Stale flag is real source drift, not knowledge change.** Carriers moved
   because sibling lanes refreshed them (Model Registry 2026-12-24; layers and
   systems lessons 2026-12-29 banners). The lesson's April evidence and April
   text remain accurate; the banner records carrier rotation, per the standing
   convention from the sibling probes.

2. **The failure recurred in structure at 8.5× scale.** April: 128 pages, 0
   validation errors, "no model is finished." Probe-day: 1473 pages, 4959
   relationships, 0 post-chain errors guaranteed daily, maturity seed 488 /
   growing 348 / mature 23 — and a documented model-page shape outlier
   (row 17) that no gate caught, only the sibling carrier probe's judgment did.
   Identical shape: green gates, incomplete substance, caught by review.

3. **Partial institutionalization, no closure.** The usability test has
   proxies but no gate: model-builder Quality Bar (structure proxy),
   `pipeline evolve --review` (human-judgment queue), Model Registry per-row
   maturity (visible census). E020 (Knowledge Sweep — Global Quality
   Confirmation by Human Review) is still the only completeness gate, and it is
   operator-owned. This is the lesson's own conclusion — human review is a
   required stage, not an optional luxury — running as designed.

## Relationship to siblings

This lesson is the meta-governor of today's three carrier probes:
[[models-are-systems-not-documents|Models Are Systems, Not Documents]] and
[[models-are-built-in-layers-not-all-at-once|Models Are Built in Layers, Not All at Once]]
verify what carriers say (structure); this lesson verifies whether any of it is
complete (substance). The registry row-17 outlier is the live joint instance:
structurally valid, below the model standard, surfaced by judgment, escalated to
the operator rather than lane-fixed — which is itself the lesson's prescribed
behavior.

## Method

- `python3 -m tools.pipeline evolve --stale` (stale queue, this lesson + carrier dates)
- `wiki/manifest.json` stats + maturity census (page/relationship counts)
- Read-only inspection: `skills/model-builder/skill.md`, `tools/evolve.py`,
  `wiki/spine/references/model-registry.md`, sibling probes of the same window
- No mutation beyond this log and the lesson's banner; no maturity promotion;
  all April content retained verbatim.
