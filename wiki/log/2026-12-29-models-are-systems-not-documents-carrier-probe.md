---
title: "Ground-truth probe 2026-12-29 (hub-evolve) — Lesson: Models Are Systems, Not Documents — thesis HOLDS: the document-vs-system test survives eight months as the hub's own enforced model standard; live census 17/17 model pages are systems (219–923 lines, Key Pages/Lessons Learned/State of Knowledge/How to Adopt sections, wikilink graph); April figures rotated (14 failed → 16 rebuilt → 17 live); 100%-section outlier (16/17) surfaced for operator, NOT lane-fixed"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-29
updated: 2026-12-29
authorship_note: "agent-authored evidence log by unattended evolution agent (lane 1 stale-knowledge refresh); read-only probes only — local repo reads, manifest stats, cross-references to same-window sibling probes. No mutation outside this log + the lesson page banner."
sources:
  - id: probe-systems-not-documents-carrier-2026-12-29
    type: observation
    file: "wiki/spine/models/ + skills/model-builder/skill.md + wiki/spine/references/model-registry.md (read-only)"
    description: "The lesson's own subject — the document-vs-system test — verified live at hub scale. Filesystem census 2026-12-29: 17 model pages under wiki/spine/models/, all far above the April 80–110-line reading-list failure band (range 219–923 lines, 7,245 total). Rows 1–16 carry the four standard sections the lesson prescribes (Key Pages / Lessons Learned / State of Knowledge / How to Adopt) — the model-builder skill's Quality Bar (≥150 lines, Summary/Key Insights/Deep Analysis/Open Questions/Relationships, wikilinks throughout, 'Define a SYSTEM, not list pages') codifies exactly this lesson as standing gate. Model Registry (refreshed 2026-12-24) lists all 17 rows with per-row maturity; the registry refresh itself was layered annotation, an instance of the sibling layers lesson."
  - id: probe-outlier-row17-2026-12-29
    type: observation
    file: "wiki/spine/models/agent-config/model-per-project-assistant-profile.md (read-only)"
    description: "Shape outlier surfaced for operator, not fixed in-lane: the 17th model page (authored 2026-05-09, registered 2026-12-24 at maturity seed) is the ONLY model page lacking the four standard sections — it follows the newer Summary/Key Insights/Deep Analysis shape (219 lines, well past the ≥150 floor, has Relationships/Backlinks) but no Key Pages table, no Lessons Learned table, no State of Knowledge section, no How to Adopt section. Model Registry row 17 itself already banners this ('has its companion standards page but is at maturity: seed'). Rebuilding it into the four-section shape is a model-content edit, not annotation — outside this lane's write scope; recorded here as the live instance of the lesson's own test applied to the model added AFTER the lesson."
  - id: probe-stale-flag-2026-12-29
    type: observation
    file: "python3 -m tools.pipeline evolve --stale (read-only)"
    description: "2026-12-29 run flags this lesson stale: both DERIVED-FROM sources moved (Model Registry 2026-12-24; Models Are Built in Layers 2026-12-29) while the lesson stayed at updated 2026-04-13. Among stale [lesson] entries it is among the oldest updated dates (tie with Never Present Speculation as Fact, Systemic Incompleteness, Always Plan Before Executing, Skills Architecture); sibling lanes refreshed other 2026-04-1x lessons earlier the same window — this probe covers the systems-not-documents lesson."
tags: [evidence-log, ground-truth, models, document-vs-system, model-builder, quality-bar, carrier-rotation, read-only, "2026-12-29", evolution-agent]
---

# Ground-truth probe — Models Are Systems, Not Documents carrier status (2026-12-29)

## Summary

Read-only probe (evolution-agent, 2026-12-29 ~01:1x UTC) supporting the layered
banner on [[models-are-systems-not-documents|Models Are Systems, Not Documents]]
(`updated: 2026-04-13`, stale per `pipeline evolve --stale` — both DERIVED-FROM
sources moved 2026-12-24/29).

**Verdict: the thesis HOLDS. The lesson's test is now the hub's standing
enforced model standard — 17/17 live model pages are systems, not documents —
with one shape-drift outlier surfaced for operator rather than lane-fixed.**

## Findings

1. **Hub-scale carrier.** Census 2026-12-29: 17 model pages under
   `wiki/spine/models/` (agent-config 4, depth 5, ecosystem 3, foundation 3,
   quality 2 — same split as the 2026-12-24 registry banner and the sibling
   [[2026-12-29-super-model-census-refresh-probe|super-model census probe]]).
   Line-count range 219–923 (7,245 total) — every page is far above the
   April failure band (80–110-line reading lists) and above the model-builder
   skill's ≥150-line floor. All rows 1–16 carry the four standard sections the
   lesson prescribes: Key Pages table, Lessons Learned table, State of
   Knowledge, How to Adopt. Every page uses `[[wikilinks]]` for graph
   connectivity — the exact failure row (file paths, zero graph connectivity)
   the lesson documents is gone from the live system.

2. **The lesson became the standard.** The model-builder skill
   (`skills/model-builder/skill.md`, 174 lines, last touched 2026-04-09
   styling-commit c867496) codifies this lesson as a standing Quality Bar:
   "Define a SYSTEM, not list pages", "Explain how to ADOPT", "Be ≥ 150 lines
   of real content", "Pass `pipeline post` validation". The lesson's fix
   (rebuild every model through the model-builder workflow) is now the
   permanent gate for any new model — the mechanism the lesson demanded
   exists as executable procedure, not prose.

3. **Figure rotation, recorded not scrubbed.** April evidence cites "14 model
   entry points" (the failure), "all 16 models rebuilt", and "7 companion
   standards pages". Live state: 17 registered models (17th — Per-Project
   Assistant Profile — authored 2026-05-09, registered on the Model Registry
   2026-12-24 at maturity seed). Super-model body still says "16 models" —
   known drift already banner-noted on the registry page and the sibling
   census probe; retained, not fixed (adding ≠ discarding).

4. **Shape outlier — surfaced for operator, NOT lane-fixed.** Row 17
   (`model-per-project-assistant-profile.md`, 219 lines) is the only model
   page without the four standard sections. It passes the lesson's core test
   (deep systems content, Key Insights/Deep Analysis with operator-doctrinal
   verbatim quotes, relationships, no reading-list reducibility) and the
   ≥150-line floor, but uses the newer shape instead of the Key Pages /
   Lessons Learned / State of Knowledge / How to Adopt quartet. Converting it
   is a model-content authoring act — outside the evolution-agent write lane
   — so it is recorded here as the live instance of the lesson's own test
   applied to the one model built after the lesson. The registry row-17 banner
   already flags its seed maturity; no maturity mutation made.

5. **Stale-flag cause is source movement, not thesis decay.** Both
   DERIVED-FROM sources moved on schedule (Model Registry 2026-12-24 layered
   census banner; sibling layers lesson 2026-12-29 carrier refresh) while this
   lesson held its April text. The thesis is unfalsified: the strongest
   counter-hypothesis (the model family regressed to reading lists) is
   refuted by the census above.

## Verdict

- Thesis: **HOLDS** — carrier rotation, not decay.
- Mechanism: **codified** — model-builder Quality Bar enforces the lesson as standing gate.
- Drift surfaced: **row 17 section-shape** — operator territory (model content authoring + maturity), no lane mutation.
- No maturity promotion. No deletions. All April text on the lesson page retained verbatim.

## Relationships

- EVIDENCES: [[models-are-systems-not-documents|Models Are Systems, Not Documents]]
- EVIDENCES: [[model-registry|Model Registry]]
- RELATES TO: [[2026-12-29-models-built-in-layers-carrier-probe|Models Are Built in Layers carrier probe (same window)]]
- RELATES TO: [[2026-12-29-super-model-census-refresh-probe|Super-Model census refresh probe (same window)]]
- DERIVED FROM: [[2026-04-09-directive-models-are-not-documents|Models Are Not Documents — They Must Be Usable Systems]]

## Backlinks

[[models-are-systems-not-documents|Models Are Systems, Not Documents]]
[[model-registry|Model Registry]]
[[Models Are Built in Layers carrier probe (same window)]]
[[Super-Model census refresh probe (same window)]]
[[2026-04-09-directive-models-are-not-documents|Models Are Not Documents — They Must Be Usable Systems]]
