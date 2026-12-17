---
title: "User Directive — 2026-04-09 — Domain as Methodology Selector"
type: source-synthesis
domain: directives
status: synthesized
confidence: high
created: 2026-04-09
updated: 2026-12-11
sources:
  - id: 2026-04-09-user-directive-domain-as-methodology-selector
    type: note
    url: "file://raw/notes/2026-04-09-user-directive-domain-as-methodology-selector.md"
    ingested: 2026-04-09
tags:
  - methodology
  - domain-selection
  - flexible-architecture
---

# Synthesis: User Directive — 2026-04-09 — Domain as Methodology Selector

## Summary

On 2026-04-09, the operator established that the `domain` field serves as a critical dimension for methodology selection, enabling different methodology chains, stage sequences, and artifact requirements per domain. This transforms `domain` from a simple categorization tag into a condition-based selector that drives architectural flexibility across the methodology framework.

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | **Title** | Domain as Methodology Selector |
> | **Date** | 2026-04-09 |
> | **Type** | User directive note |
> | **File** | `raw/notes/2026-04-09-user-directive-domain-as-methodology-selector.md` |
> | **Ingested** | 2026-12-11 |

## Context

This directive connects to the Methodology Framework's "model selection per condition" concept. The `domain` field becomes one of several selection dimensions—alongside `task_type`, `scale`, and `project_phase`—that determine which methodology chain, stage sequence, and artifact requirements apply to a given piece of work.

The principle supports the "flexible architecture" pattern already present in the wiki: rather than a rigid one-size-fits-all methodology, different domains (e.g., `infrastructure`, `frontend`, `security`, `research`) can have tailored methodology chains that reflect their unique workflows, artifacts, and success criteria.

## Key Insights

- **`domain` as condition**: The `domain` field isn't just metadata—it's a condition that triggers methodology selection, stage sequencing, and artifact requirements
- **Multi-dimensional selection**: Four dimensions drive methodology flexibility: `domain`, `task_type`, `scale`, and `project_phase`
- **Transferable standard**: The methodology framework should be designed to be shared across projects (like Skills and Design), not isolated to a single repo
- **Connection to existing concepts**: This builds on the "methodology-standards-research" directive that calls for research-first methodology design

## Relationships

| Related Page | Relationship |
|--------------|--------------|
| [[methodology-full-directive-log]] | Complete directive log for methodology framework evolution |
| [[methodology-standards-directive]] | Standards definition for methodology artifacts |
| [[methodology-standards-gap-feedback]] | Gap analysis for methodology standards |
| [[openarms-methodology-yaml]] | YAML schema for methodology specification |
| [[systemic-shallow-ingestion]] | Shallow ingestion原则 for rapid iteration |

## See Also

- [[methodology-full-directive-log]] — Complete directive log for methodology framework evolution
- [[methodology-standards-directive]] — Standards definition for methodology artifacts
- [[openarms-methodology-yaml]] — YAML schema for methodology specification

---

<!-- project: path:/home/jfortin/devops-solutions-information-hub -->
