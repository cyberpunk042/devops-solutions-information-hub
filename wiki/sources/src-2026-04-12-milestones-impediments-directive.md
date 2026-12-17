---
title: "Milestones and Impediments Directive — 2026-04-12"
aliases:
  - "Milestones and Impediments"
  - "2026-04-12-milestones-impediments-directive"
type: source-synthesis
domain: methodology
subdomain: project-management
status: synthesized
confidence: high
maturity: seed
priority: P3
created: 2026-04-12
updated: 2026-12-12
last_reviewed: 2026-12-12
sources:
  - id: 2026-04-12-milestones-impediments-directive
    type: note
    url: ""
    file: raw/notes/2026-04-12-milestones-impediments-directive.md
    description: "Operator directive on milestone hierarchy levels and impediment types for structured work planning."
tags:
  - directive
  - milestones
  - impediments
  - project-management
  - hierarchy
  - planning
---

# Milestones and Impediments Directive — 2026-04-12

## Summary

The operator directive (2026-04-12) establishes requirements for **milestone hierarchy** and **impediment types** in project planning. Milestones are positioned above epics as delivery targets, with clear guidance on when to use each level (milestone vs epic vs module vs task vs issue). The directive also calls for structured categories for impediments — what blocks work, not just a generic "blocked" status.

> [!info] Source Reference
> | Attribute | Value |
> |-----------|-------|
> | Source | User Directive — Milestones and Impediments |
> | Type | note |
> | Date | 2026-04-12 |

## Milestone Hierarchy

### Hierarchy Levels

The directive specifies a hierarchy with milestones as the top level:

```
Milestones (delivery targets, groups epics)
├── Epics (broad capability areas)
│   ├── Modules (logical groupings within epic)
│   │   ├── Tasks / Issues (specific work items)
```

### When to Choose What

| Level | Purpose | When to Use |
|-------|---------|-------------|
| **Milestone** | Delivery target that groups multiple epics | For major release targets or strategic initiatives spanning multiple capability areas |
| **Epic** | Broad capability area | For significant features or capabilities that span multiple modules |
| **Module** | Logical grouping within an epic | For organizing related tasks within a capability area |
| **Task / Issue** | Specific work item | For concrete, actionable work items |

### Order and Rationale

The hierarchy follows a **bottom-up organization** with **top-down planning**:

1. **Tasks/Issues** are the fundamental unit of work
2. **Modules** group related tasks logically
3. **Epics** span modules to deliver broad capabilities
4. **Milestones** group epics to achieve delivery targets

The rationale is that milestones are **above epics** because they represent strategic delivery targets that encompass multiple capability areas.

### Custom Parameters and Metadata

The directive requires "full custom parameters / fields / md header block(s) and metadata" for each level. This suggests structured frontmatter for each level:

- **Common fields**: title, id, status, priority, assignee, due_date
- **Milestone-specific**: delivery_date, epic_ids, success_criteria, blocked_by
- **Epic-specific**: epic_id, module_ids, capability_summary
- **Module-specific**: module_id, task_ids, logical_boundary
- **Task/Issue-specific**: issue_id, assignee, estimated_hours, actual_hours, dependencies

### Cases and Examples

The directive calls for "cases and examples of each level in use" but does not provide specific examples in this source. This suggests the directive is establishing requirements for future documentation to include concrete examples.

## Impediment Types

### Requirements

The directive calls for "possibilities for impediments types" — structured categories for what blocks work, not just a generic "blocked" status.

### Impediment Categories (inferred)

Based on the directive's emphasis on structured categories, impediment types likely include:

| Category | Description | Example |
|----------|-------------|---------|
| **Dependency** | Blocked on external work | Waiting on another team's deliverable |
| **Resource** | Missing required resources | No access to needed tools or environment |
| **Knowledge** | Missing information or expertise | Need architecture decision before proceeding |
| **Technical** | Technical blockers | Bug in dependency, infrastructure issue |
| **Requirement** | Ambiguous or changing requirements | Need clarification on acceptance criteria |
| **Policy** | Policy or compliance blockers | Awaiting legal review, security approval |

Each impediment type would have:
- **Category** — the type of blocker
- **Source** — what or who is causing the block
- **Resolution path** — what needs to happen to unblock
- **Impact** — how it affects the work item (delayed, blocked, etc.)

## Key Insights

1. **Milestones above epics** — Milestones are strategic delivery targets that encompass multiple epics, not just another level of task breakdown
2. **Structured hierarchy** — The five-level hierarchy (milestone → epic → module → task/issue) provides clear boundaries for work planning and tracking
3. **Metadata-first approach** — Each level requires full custom parameters and metadata blocks for proper tracking and querying
4. **Impediment taxonomy** — Structured impediment types (dependency, resource, knowledge, technical, requirement, policy) enable better blocking analysis and resolution tracking
5. **Rationale over mechanics** — The directive emphasizes understanding "when to choose what and why" rather than just the mechanics of the hierarchy

## Deep Analysis

### Milestone vs Epic Distinction

The directive's "milestones over epics" distinction suggests:

- **Milestones** are **time-bound delivery targets** (e.g., "Q2 Release", "v1.0 Launch")
- **Epics** are **capability-focused** (e.g., "User Authentication", "Payment Processing")

This separation allows teams to:
- Plan capacity against delivery dates (milestones)
- Organize work by capability (epics)
- Track progress across capability boundaries (milestones)

### Metadata Requirements

The "full custom parameters" requirement suggests a schema for each level:

```yaml
# Milestone schema (inferred)
milestone:
  id: str
  title: str
  description: str
  delivery_date: date
  epics: list[str]  # epic_ids
  success_criteria: list[str]
  status: draft | active | completed | deferred
  blocked_by: list[str]  # impediment_ids
```

This would enable automated tracking, reporting, and dependency analysis.

### Impediment Resolution Tracking

The emphasis on "structured categories" for impediments suggests:
1. Impediments must be cataloged with their type
2. Resolution paths are documented alongside each impediment
3. The impact on work items is quantified (delayed hours, blocked status)

This enables:
- **Blocking analysis**: Which impediment types are most common?
- **Resolution pattern identification**: Which types take longest to resolve?
- **Proactive mitigation**: Can we prevent certain impediment types?

## Relationships

- RELATES TO: [[Folder Structure Maturity Directive]]
- RELATES TO: [[Milestone Plan Directive]]

## Backlinks

[[Folder Structure Maturity Directive]]
[[Milestone Plan Directive]]
