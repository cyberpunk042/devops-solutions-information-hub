---
title: "User Directive — 2026-04-09 — Flexible Methodology Framework"
type: source-synthesis
domain: methodology
status: synthesized
confidence: high
maturity: seed
created: 2026-12-11
updated: 2026-12-11
sources:
  - id: 2026-04-09-user-directive-flexible-methodology-framework
    type: note
    url: "file://raw/notes/2026-04-09-user-directive-flexible-methodology-framework.md"
    ingested: 2026-04-09
tags:
  - methodology
  - framework
  - flexible
  - multi-model
  - conditional-selection
related:
  - wiki/decisions/02_validated/methodology/methodology-framework-design-decisions.md
  - wiki/sources/src-2026-04-10-directive-first-supermodel.md
  - wiki/decisions/02_validated/methodology/methodology-model-right-sizing.md
---

# Synthesis: User Directive — 2026-04-09 — Flexible Methodology Framework

## Summary

The methodology framework is not a single fixed pipeline but a CONTAINER of multiple methodology models that can be selected, combined, and adapted based on conditions. This is the highest-level design decision — the "top of art" meta-methodology that enables different processes for different scenarios.

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | **Title** | Flexible Methodology Framework |
> | **Date** | 2026-04-09 |
> | **Type** | User directive note |
> | **File** | `raw/notes/2026-04-09-user-directive-flexible-methodology-framework.md` |
> | **Ingested** | 2026-12-11 |

## Key Principles

### 1. Not a Single Pipeline
The methodology framework is NOT a single fixed sequence of stages. It is designed to be **flexible** — the ability to contain multiple models for different conditions.

### 2. Condition-Based Selection
Models can be selected based on:
- **Stage/Phase**: Different approaches for research vs implementation
- **Domain**: Different methods for documentation vs coding
- **Scale**: Different flows for spikes vs full projects
- **Any structured condition needed**

### 3. Model Composition
Models can be:
- **Sequential**: Follow sequence A for stages 1-3, then switch to sequence B for stages 4-5
- **Nested**: A methodology group can contain sub-groups with their own sequences
- **Adapted**: Order, ranges, readiness thresholds, required artifacts — all configurable per model instance

## Example Methodology Models

| Model | Stages | Use Case |
|-------|--------|----------|
| Research | document → cross-reference → synthesize → evolve | Information gathering and synthesis |
| Feature Development | document → design → scaffold → implement → test | Feature implementation |
| Spike | document → design (stop) | Quick exploration, no implementation |
| Hotfix | implement → test (only) | Emergency fixes, minimal process |
| Full Project | Contains research + feature dev + deployment sub-models | Complete project lifecycle |

## Framework Scope

The framework defines:

1. **What a methodology model IS**: A named sequence of stages with artifacts and gates
2. **How models are SELECTED**: Conditions (task_type, project phase, domain, scale)
3. **How models COMPOSE**: Sequential, nested, conditional branching
4. **How models are ADAPTED**: Override stages, artifacts, ranges per instance instance

## Design Philosophy

- **Top-of-art work**: This is not a "lazy task" but the highest-level system design
- **No shortcuts**: The framework must be comprehensive and well-thought-out
- **Metamodel**: This is methodology about methodology — defining how methodology itself works

## Key Insights

### 1. Methodology is Meta-Design
The flexible methodology framework is not a process but a **process-definition framework** — a metamodel that can describe multiple processes. This is the highest level of system design.

### 2. Condition-Based Flexibility is Essential
Different scenarios demand different methodologies:
- Research needs exploration (document → synthesize)
- Implementation needs rigor (document → design → implement → test)
- Hotfixes need speed (implement → test only)

The framework must support selecting the right model for the situation.

### 3. Composition Enables Complexity
Models can be:
- **Sequential**: Chain multiple models for complex workflows
- **Nested**: Embed methodology groups within each other
- **Adapted**: Customize per instance without duplicating the model definition

This compositionality is what allows the framework to scale from simple spikes to full projects.

### 4. Configuration Over Hardcoding
The framework should define WHAT models exist and HOW they can be combined, not WHAT specific models should be used for what. The selection logic (conditions) is separate from the model definitions.

### 5. Top-of-Art Requires Rigor
This is not a "lazy task" — it requires comprehensive design thought. The framework must be:
- Complete enough to cover all known scenarios
- Flexible enough to handle unknown future scenarios
- Well-documented enough for operators to understand and extend

## Relationships

| Related Page | Relationship |
|--------------|--------------|
| [[methodology-framework-design-decisions]] | Detailed design decisions for the methodology framework |
| [[first-supermodel]] | The super-model operationalizes the flexible methodology framework |
| [[methodology-model-right-sizing]] | Selecting the appropriate model for the task type |

## See Also

- [[methodology-framework-design-decisions]] — Detailed design decisions for the methodology framework
- [[first-supermodel]] — The super-model operationalizes the flexible methodology framework
- [[methodology-model-right-sizing]] — Selecting the appropriate model for the task type

---

<!-- project: path:/home/jfortin/devops-solutions-information-hub -->
