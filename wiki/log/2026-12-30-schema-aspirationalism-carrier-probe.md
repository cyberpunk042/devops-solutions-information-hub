---
title: "Ground-truth probe 2026-12-30 (hub-evolve) — Lesson: Schema aspirationalism — thesis was RETROACTIVELY RESOLVED on the hub itself 8 days after it was written (validator wiring landed 2026-04-24 in bcc7d08), but the originating evidence base is now frozen-unverifiable: the carrier project OpenArms is deprecated (sacrosanct 2026-12-21 directive, verbatim quoted) and ~/openarms is absent; the prescribed remedy is the live, enforced standard the hub now runs by default"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-30
updated: 2026-12-30
authorship_note: "agent-authored evidence log by unattended evolution agent (lane 1 stale-knowledge refresh); read-only probes only — git archaeology on the hub repo, local filesystem reads, live validator run. No mutation outside this log + the lesson page banner."
sources:
  - id: probe-schema-aspirationalism-carrier-2026-12-30
    type: observation
    file: "python3 -m tools.pipeline evolve --stale (read-only)"
    description: "2026-12-30 run flags 'Schema aspirationalism' (updated 2026-04-22) stale because its DERIVED-FROM source 'Systemic Incompleteness Is Invisible to Validation' was refreshed 2026-12-29 (carrier-probe banner). Same source-drift trigger as the sibling 2026-12-29 probes."
  - id: probe-retroactive-resolution-git-archaeology-2026-12-30
    type: observation
    file: "git log/show on /home/jfortin/devops-solutions-information-hub + tools/validate.py (read-only)"
    description: "The lesson's prescription — 'every required field needs a corresponding pipeline check' — was implemented on the hub within 8 days of the lesson being written. Timeline from git: e7ed531 2026-04-08 added tools/validate.py WITH the required_sections check already present (line 112 of that commit); c2f2563 2026-04-08 added config/schema.yaml including required_sections for 19 types; 911e4fe 2026-04-09 renamed schema.yaml→wiki-schema.yaml; 247aebb 2026-04-12 moved config into wiki/config; bcc7d08 2026-04-23 'Optimize schema loading in validation process' is the commit where the pipeline's run_validate actually loads the schema and passes it to validate_page — i.e. the point at which required_sections checks became live in the post chain. Live verification 2026-12-30: validate_page over all 1480 pages returns required-section errors on 0 pages (the schema now requires Summary/Context/Insight/Evidence/Applicability/Relationships for lesson type, and every lesson passes — this contributed page included). The aspirational-schema failure mode the lesson describes did NOT persist in the hub; it was retired by wiring."
  - id: probe-origin-carrier-frozen-unverifiable-2026-12-30
    type: observation
    file: "~/openarms (absent) + raw/notes/2026-12-21-operator-directive-info-hub-outdated-openarms-deprecated.md + raw/notes/2026-04-16-openarms-first-consumer-integration-feedback.md (read-only)"
    description: "The lesson's entire evidence base is OpenArms (333 violations in ~/openarms/wiki/config/schema.yaml vs scripts/methodology/validate-stage.cjs). OpenArms is deprecated per sacrosanct operator directive 2026-12-21, verbatim: 'the second-brain / devops-information-hub is outdated, it still talk about openarms but that is deprecated, an old idea no longer needed, and also there is a bunch of knowledge such as the latest models / best profile for sovereign-os'. ~/openarms confirmed absent on this host 2026-12-30, so the 333-violation measurement is frozen historical — it cannot be re-run, and per the layered-deprecation convention it is annotated, not deleted. The April-frozen 'Cost of the gap' claim (technical debt disguised as specification) applies to OpenArms only; the hub's own equivalent drift was measured and closed the same month."
tags: [evidence-log, ground-truth, schema, validation, aspirational, false-confidence, carrier-status, openarms-deprecation, read-only, "2026-12-30", evolution-agent]
---

# Ground-truth probe — Schema aspirationalism carrier status (2026-12-30)

## Summary

Read-only probe (evolution-agent, 2026-12-30 ~03:0x UTC) supporting the layered
banner on [[schema-aspirationalism-defining-required-sections-you-neve|Schema aspirationalism]]
(`updated: 2026-04-22`, stale per `pipeline evolve --stale` — its DERIVED-FROM
source [[systemic-incompleteness-is-invisible-to-validation|Systemic Incompleteness Is
Invisible to Validation]] moved 2026-12-29).

**Verdict: the thesis HOLDS as a general law and was RETROACTIVELY RESOLVED on the
hub itself — but the originating evidence base is now frozen-unverifiable because
the carrier project (OpenArms) is deprecated.** The prescription worked: the hub
wired the required_sections validator 8 days after the lesson was written, and 0
of 1480 pages fail it today.

## Findings

1. **Stale flag is real source drift, not knowledge change.** Same trigger as the
   2026-12-29 sibling probes: the DERIVED-FROM carrier received its own
   carrier-probe banner on 2026-12-29; the lesson's April text remains accurate.

2. **The hub is the lesson's success story, not its failure.** Git archaeology
   (commits above) shows `tools/validate.py` shipped on 2026-04-08 already
   containing the `required_sections` check, and commit `bcc7d08` (2026-04-23) is
   where the pipeline's `run_validate` began loading and passing the schema so
   those checks execute in the post chain. Live run 2026-12-30: validating all
   1480 pages against `wiki/config/wiki-schema.yaml` (19 types with
   `required_sections`, lesson requires Summary/Context/Insight/Evidence/
   Applicability/Relationships) returns **0 required-section violations**. The
   April lesson said "either build the missing checks or remove the unvalidated
   rules" — the hub built the checks. Validation coverage now matches
   specification coverage for the section dimension; the lesson's Self-Check
   questions 1-2 pass by automation, not by discipline.

3. **The originating carrier is frozen historical.** Every measured fact in the
   lesson (333 violations, `validate-stage.cjs` skipping section structure, the
   0/100 health score) comes from OpenArms. Deprecation directive 2026-12-21,
   verbatim (sacrosanct): *"the second-brain / devops-information-hub is outdated,
   it still talk about openarms but that is deprecated, an old idea no longer
   needed, and also there is a bunch of knowledge such as the latest models / best
   profile for sovereign-os"*. `~/openarms` is absent on this host; the
   measurement cannot be re-run. Per the layered-deprecation convention it stays
   annotated in place — this log records the freeze, does not scrub the lesson.

4. **The lesson still transfers.** Its generalization (API specs that don't
   generate validators; type definitions that don't generate runtime checks)
   remains the live doctrine for any future schema authoring in this ecosystem,
   and the hub's own post chain is the working reference implementation. The
   2026-12-30 sibling probe of [[artifact-path-verification-at-gate-close|Artifact
   Path Verification at Gate Close]] found the durable ~30-line artifacts-check
   fix still unimplemented in `tools/validate.py` — an honest reminder that even
   a wired validator has coverage seams; aspirationalism is a cadence to watch,
   not a once-fixed bug.

## Consequence for the lane

No maturity promotion, no deletions. The lesson page receives a dated banner
recording (a) the retroactive resolution with commit evidence, (b) the frozen
origin-carrier status with the verbatim deprecation quote, and (c) the standing
prescription. Maturity stays `growing`; human review owns any promotion.

## Relationships

- EVIDENCES: [[schema-aspirationalism-defining-required-sections-you-neve|Schema aspirationalism]]
- DERIVED-FROM CARRIER: [[systemic-incompleteness-is-invisible-to-validation|Systemic Incompleteness Is Invisible to Validation]]
- SIBLING PROBE: [[2026-12-30-artifact-path-verification-carrier-probe|Artifact Path Verification carrier probe 2026-12-30]]

## Backlinks

[[Schema aspirationalism]]
[[systemic-incompleteness-is-invisible-to-validation|Systemic Incompleteness Is Invisible to Validation]]
[[Artifact Path Verification carrier probe 2026-12-30]]
