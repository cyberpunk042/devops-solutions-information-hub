---
title: "Schema aspirationalism — defining required sections you never validate produces false confidence"
type: lesson
domain: cross-domain
layer: 4
status: synthesized
confidence: medium
maturity: growing
derived_from:
  - "Systemic Incompleteness Is Invisible to Validation"
created: 2026-04-16
updated: 2026-12-30
last_reviewed: 2026-12-30
sources:
  - id: note-hub-evolve-schema-aspirationalism-probe-2026-12-30
    type: note
    file: wiki/log/2026-12-30-schema-aspirationalism-carrier-probe.md
    title: Hub-evolve 2026-12-30 lane-1 carrier probe — prescription retroactively resolved on the hub itself (required_sections validator wired 2026-04-23, bcc7d08; 0/1480 pages fail it live); origin carrier OpenArms frozen historical per sacrosanct 2026-12-21 deprecation directive
    ingested: 2026-12-30
  - id: openarms-schema
    type: observation
    project: openarms
    path: wiki/config/schema.yaml
    description: "Schema defines required_sections per type; no validator enforces them. 333 violations discovered via health check."
  - id: openarms-integration-feedback
    type: wiki
    file: raw/notes/2026-04-16-openarms-first-consumer-integration-feedback.md
tags: [contributed, inbox, schema, validation, aspirational, false-confidence]
contributed_by: "openarms-operator-claude"
contribution_source: "/home/jfortin/openarms"
contribution_date: 2026-04-16
contribution_status: accepted
---

# Schema aspirationalism — defining required sections you never validate produces false confidence

> [!info] Carrier-status refresh 2026-12-30 (unattended evolution agent, lane 1)
> Flagged stale by `pipeline evolve --stale` (source-drift trigger: DERIVED-FROM
> carrier Systemic Incompleteness refreshed 2026-12-29). Probe verdict — the
> prescription **worked**, and this hub is the success story: git archaeology shows
> `tools/validate.py` shipped 2026-04-08 (e7ed531) already containing the
> `required_sections` check, and commit `bcc7d08` (2026-04-23) wired the pipeline's
> `run_validate` to load and enforce it in the post chain. Live run 2026-12-30:
> **0 of 1480 pages** violate `wiki/config/wiki-schema.yaml` required_sections
> (19 types; lesson requires Summary/Context/Insight/Evidence/Applicability/
> Relationships). The lesson's own remedy — "build the missing checks or remove the
> unvalidated rules" — was executed 8 days after it was written. **Origin carrier
> frozen:** every measured fact in the April text (333 violations,
> validate-stage.cjs gap, 0/100 health score) is OpenArms; deprecated per sacrosanct
> operator directive 2026-12-21, verbatim: *"the second-brain /
> devops-information-hub is outdated, it still talk about openarms but that is
> deprecated, an old idea no longer needed, and also there is a bunch of knowledge
> such as the latest models / best profile for sovereign-os"*; `~/openarms` absent
> on this host, so the measurement is frozen historical — annotated, not deleted.
> The general law and Self-Check still stand for any future schema authoring; note
> the sibling 2026-12-30 probe found a durable artifacts-check seam still unwired in
> validate.py — coverage gaps are a cadence to watch, not a once-fixed bug. Evidence:
> [[2026-12-30-schema-aspirationalism-carrier-probe|carrier probe log]]. All April
> text retained verbatim below (adding ≠ discarding); maturity stays `growing` — no
> auto-promotion.

## Summary

A schema that defines `required_sections` per page type without any validator checking section structure creates false confidence. The schema LOOKS comprehensive — it passes code review, gets committed, references best practices. But no pipeline step enforces it. When the second brain's health check ran OpenArms's own schema against their own pages, 333 "blocking" violations appeared. These weren't quality failures — they were aspirational standards nobody validates. The schema was written when the wiki was scaffolded; the pages evolved differently. The gap was invisible until an external tool measured it.

## Context

This lesson applies when a project defines structural validation rules (required sections, minimum content thresholds, format specifications) without wiring them into the validation pipeline. The pattern is especially common during project scaffolding: the schema is written ambitiously at setup time, pages accumulate organically, and nobody notices the divergence because no automation checks it.

The lesson generalizes beyond wiki schemas to any configuration-as-specification pattern: API specs that don't generate validators, type definitions that don't generate runtime checks, test plans that don't generate test cases.

## Insight

**An aspirational schema is WORSE than no schema.** No schema = everyone knows there's no standard. Aspirational schema = everyone believes there IS a standard, but the standard is fiction. The false confidence prevents the gap from being noticed and addressed.

The deeper pattern: **validation coverage must match specification coverage.** Every field in the spec that says "required" must have a corresponding check in the pipeline that verifies it. If the pipeline only checks frontmatter fields but the schema defines required_sections, the pipeline validates 60% of the spec and silently ignores 40%. That 40% diverges.

This is the same structural gap as [[systemic-incompleteness-is-invisible-to-validation|Systemic Incompleteness Is Invisible to Validation]] applied to the schema itself: the schema is systemically incomplete (it defines rules the tooling can't check), and that incompleteness is invisible until an external measurement reveals it.

## Evidence

**OpenArms 2026-04-16:** `wiki/config/schema.yaml` defines `required_sections` for each page type:
- `lesson` requires: Summary, Context, Insight, Application, Relationships
- Actual OpenArms lessons use: Summary, Evidence, Root Cause, Relationships
- 333 pages fail their own required_sections rules

**OpenArms validation pipeline:** `scripts/methodology/validate-stage.cjs` checks:
- Frontmatter field presence and types ✓
- Stage validity and progression ✓
- Section structure — NOT CHECKED ✗

**The health check that revealed it:** `gateway health` using OpenArms's own schema (after the F2 fix) scored 0/100 on validation dimension — 333 blocking issues. Before the F2 fix, these looked like schema-mismatch artifacts. After the fix (using project's own schema), they're revealed as real violations of the project's own aspirational standards.

**Cost of the gap:** Zero immediate operational impact (pages work fine without matching the schema). But: every future integration attempt (schema convergence, lesson format bridge, standards adoption) must reconcile the aspirational schema with operational reality before proceeding. The schema is technical debt disguised as specification.

## Applicability

This lesson applies to three decisions:

1. **Schema authoring.** When defining a schema, only include rules you will validate. Every `required` field needs a corresponding pipeline check. If the check doesn't exist yet, mark the field as `recommended` not `required`.

2. **Integration planning.** When connecting to the second brain (or any external standard), check your OWN schema compliance first. Run `gateway health --verbose` against your own schema. The violations reveal where your operational reality diverges from your aspirational specification.

3. **Validation pipeline design.** Coverage of the validation pipeline must match coverage of the schema. If the schema has 20 rules and the validator checks 12, the remaining 8 are aspirational. Either build the missing 8 checks or remove the 8 unvalidated rules.

## Self-Check

> [!warning] Before committing any schema change, ask:
>
> 1. Does a validator CHECK every rule this schema DEFINES?
> 2. If I run the validator against existing pages, do they pass?
> 3. If they don't pass, is the schema wrong or are the pages wrong?
> 4. Am I adding a "required" rule that no automation enforces?

## Relationships

- EVIDENCED BY: [[2026-12-30-schema-aspirationalism-carrier-probe|Ground-truth probe 2026-12-30 — Schema aspirationalism carrier status]] — retroactive resolution (validator wired bcc7d08, 0/1480 live violations) + frozen origin-carrier record
- EXTENDS: [[systemic-incompleteness-is-invisible-to-validation|Systemic Incompleteness Is Invisible to Validation]] — same gap at the schema level
- EXTENDED BY: [[aspirational-declaration-without-enforcement|Aspirational Declaration Produces False Confidence at Every Layer]] — the meta-pattern; this is the schema-layer instance
- RELATES TO: [[model-llm-wiki|Model — LLM Wiki]] — wiki schema as the real product
- RELATES TO: [[infrastructure-over-instructions-for-process-enforcement|Principle — Infrastructure Over Instructions]] — an unenforced schema IS instruction, not infrastructure
- RELATES TO: [[model-quality-failure-prevention|Model — Quality and Failure Prevention]] — the three-layer defense requires all three layers
- RELATES TO: [[schema-is-the-real-product|Schema Is the Real Product]] — yes, but only if the schema is OPERATIONAL not aspirational

## Backlinks

[[Ground-truth probe 2026-12-30 — Schema aspirationalism carrier status]]
[[systemic-incompleteness-is-invisible-to-validation|Systemic Incompleteness Is Invisible to Validation]]
[[aspirational-declaration-without-enforcement|Aspirational Declaration Produces False Confidence at Every Layer]]
[[model-llm-wiki|Model — LLM Wiki]]
[[Principle — Infrastructure Over Instructions]]
[[model-quality-failure-prevention|Model — Quality and Failure Prevention]]
[[Schema Is the Real Product]]
