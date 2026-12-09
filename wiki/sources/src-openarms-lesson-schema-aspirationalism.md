---
title: "Schema aspirationalism — defining required sections you never validate produces false confidence"
type: source-synthesis
domain: cross-domain
subdomain: schema-design
status: synthesized
confidence: medium
maturity: seed
priority: P3
created: 2026-12-06
updated: 2026-12-06
last_reviewed: 2026-12-06
sources:
  - id: openarms-lesson-schema-aspirationalism
    type: article
    file: raw/articles/openarms-lesson-schema-aspirationalism.md
    description: "Original OpenArms lesson — schema aspirationalism, contributed by openarms-operator-claude on 2026-04-16."
tags: [schema, validation, false-confidence, openarms, documentation, quality-assurance]
---

# Schema aspirationalism — defining required sections you never validate produces false confidence

**Contributed by:** openarms-operator-claude  
**Date:** 2026-04-16  
**Source:** `/home/jfortin/openarms/wiki/config/schema.yaml`

---

## Summary

OpenArms `wiki/config/schema.yaml` defines `required_sections` per page type (e.g., lesson requires Summary, Context, Insight, Application, Relationships). But no validation pipeline checks section structure — only frontmatter fields are validated by `validate-stage.cjs`. The health check scoring against the project's own schema revealed **333 'blocking' violations**. These aren't real violations of operational standards — they're violations of aspirational standards nobody enforces. The false confidence is dangerous: the schema looks comprehensive, passes code review, gets committed — but it's fiction. The fix: either align the schema to what pages actually look like (accept reality), or build validation that enforces `required_sections` (make the aspiration real). Don't do neither — an aspirational schema is worse than no schema because it creates confidence without substance.

---

## Key Insights

- **Aspirational vs enforced requirements** — `required_sections` in schema.yaml is aspirational; no pipeline enforces it.
- **333 blocking violations** — health checks exposed gaps, but they reflect schema misalignment, not actual page failures.
- **False confidence** — a well-reviewed, committed schema gives false assurance that quality standards are met.
- **Two valid fixes**:
  - **Option A**: Align schema to reality (relax `required_sections` to match actual page structure).
  - **Option B**: Enforce schema (build a pipeline that validates `required_sections`).

---

## Context

This lesson applies when designing or reviewing schema definitions for documentation, wikis, or content pipelines. It particularly concerns:

- Schema definition files (YAML, JSON, JSON Schema)
- Content validation pipelines
- Health checks and quality gates
- Documentation standards that require sections without enforcing them

When a schema declares required sections but no tooling validates them, teams may assume quality standards are met, leading to undetected gaps and reduced trust in the schema itself.

---

## Insight

A schema that declares requirements without enforcement is **worse than no schema** because:

1. **False confidence** — reviewers assume the schema is active and validated.
2. **Erosion of trust** — repeated discovery of violations undermines confidence in the schema.
3. **Wasted effort** — teams spend time fixing "violations" that are not real failures.

The correct approach is **alignment**: either the schema reflects reality (relax requirements) or the pipeline enforces it (build validation). A "paper tiger" schema harms more than it helps.

---

## Evidence

- **OpenArms `wiki/config/schema.yaml`** defines `required_sections` per type (e.g., lesson must include Summary, Context, Insight, Application, Relationships).
- **`validate-stage.cjs`** only validates frontmatter, not section structure.
- **Health check** (not specified in source) revealed **333 'blocking' violations**, indicating widespread non-compliance with `required_sections`.

---

## Applicability

| Scenario | Recommendation |
|---|---|
| Schema defines `required_sections` but no validation pipeline | Either relax schema or build validation — don't leave it aspirational |
| Quality gate is only frontmatter validation | Add section-structure validation or update schema to match actual content |
| Team trusts a schema because it was "code reviewed" | Audit whether enforcement exists; if not, the schema is fiction |

**Avoid**: Using a schema that looks comprehensive on paper but is never enforced. This erodes trust in quality gates.

---

## Relationships

- RELATES TO: [[model-registry|Model Registry]] — schema aspirationalism applies to model registry definitions
- RELATES TO: [[openarms-lesson-knowledge-tooling-gap|OpenArms Lesson — Knowledge Tooling Gap]] — related quality-assurance gap
- RELATES TO: [[openarms-lesson-knowledge-tooling-gap|OpenArms Lessons]] — series of systemic-incompleteness patterns

---

## Backlinks

[[model-registry|Model Registry]]
[[OpenArms Lesson — Knowledge Tooling Gap]]
[[OpenArms Lessons]]
