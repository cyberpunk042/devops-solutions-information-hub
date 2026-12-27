---
title: Decision — When to Use Milestone vs Epic vs Module vs Task
aliases:
  - "Decision — When to Use Milestone vs Epic vs Module vs Task"
  - "Decision: When to Use Milestone vs Epic vs Module vs Task"
type: decision
domain: cross-domain
layer: 6
status: synthesized
confidence: high
maturity: growing
derived_from:
  - "Backlog Hierarchy Rules"
  - "Readiness vs Progress — Two-Dimensional Work Tracking"
  - "SDLC Customization Framework — Phases, Scale, and Profile Selection"
reversibility: easy
created: 2026-04-12
updated: 2026-12-27
last_reviewed: 2026-12-27
sources:
  - id: probe-milestone-epic-hierarchy-2026-12-27
    type: note
    file: wiki/log/2026-12-27-milestone-epic-hierarchy-carrier-probe.md
    title: "Ground-truth probe 2026-12-27 — hierarchy levels fully live on the hub board (3 milestones/30 epics/28 modules/37 tasks); Rule 4 mean-propagation uncoded with measured epic-vs-children drift + duplicate E011 ids; 3 modules sit at status done past the review ceiling"
    ingested: 2026-12-27
sources:
  - id: operator-directive
    type: directive
    file: raw/notes/2026-04-12-milestones-impediments-directive.md
    description: "Operator: 'its important to know when to chose what and when to chose what and in what order and for what reasons'"
  - id: openfleet-hierarchy
    type: observation
    file: raw/articles/openfleet-methodology-scan.md
    description: "OpenFleet Plane integration: cycles as milestones, modules as modules, issues as tasks"
  - id: openarms-backlog
    type: observation
    file: raw/articles/openarms-methodology-scan.md
    description: "OpenArms wiki backlog: epics/E00X.md, tasks/T00X.md, file-based hierarchy"
tags: [decision, hierarchy, milestone, epic, module, task, work-management, decomposition]
---

# Decision — When to Use Milestone vs Epic vs Module vs Task

> [!warning] Staleness review banner — 2026-12-27 (evolution-agent, layered not destructive)
> Flagged by `pipeline evolve --stale` (derived_from sources moved
> 2026-12-22). Read-only probe evidence:
> [[2026-12-27-milestone-epic-hierarchy-carrier-probe|carrier probe]].
> All interpretive decisions **HOLD**; the staleness was dates/provenance,
> not content:
> 1. **Hierarchy LIVE.** The 4 levels map 1:1 onto the live hub board —
>    `wiki/backlog/` carries 3 milestones (each with an `epics:` list), 30
>    epics, 28 `eXXX-mYYY` modules, 37 tasks. The rejected 7-level PMO
>    alternative remains absent everywhere.
> 2. **Alternative 3 now purely historical.** The single-`readiness` model it
>    rejects belonged to OpenArms (deprecated 2026-12-21, operator directive
>    verbatim sacrosanct); the live board uses the championed two-field
>    `readiness` + `progress` model on every task/module.
> 3. **Rules 4/5 propagation: advisory only, drift measured.** No code in this
>    hub recomputes epic readiness as the mean of children — milestone-v2/E011
>    epic reads 80/80 while its 16 children average 92/0; a duplicate "E011"
>    epic id (milestone-v2 vs pre-milestone) makes task parentage ambiguous.
>    Backlog-state corrections are operator-owned — surfaced, not fixed.
> 4. **Review ceiling unexercised.** 3 modules carry `status: done` (Rule 2
>    caps modules at `review`); same declarations-aspirational pattern as the
>    2026-12-27 sibling probes. Operator-review item.
> All April text below retained verbatim (adding ≠ discarding); no decision
> text rewritten (lane does not reverse).

## Summary

Use milestones for delivery coordination across epics, epics for strategic capabilities, modules for coherent subsystems, and tasks for atomic execution. The decision is based on three questions: how long will this take (duration), can it be independently reviewed (reviewability), and does it need its own design (design complexity). Wrong decomposition level causes either over-process (task treated as epic) or under-process (epic treated as task).

## Decision

> [!success] Hierarchy Level Selection
>
> | You have... | Duration | Design needed? | Review scope | → Use |
> |-------------|----------|---------------|-------------|-------|
> | Multiple epics that must ship together | Weeks-months | N/A (epics have their own) | Cross-epic coordination | **Milestone** |
> | A strategic capability requiring design + implementation | Weeks | Yes — full requirements + design | End-to-end acceptance criteria | **Epic** |
> | A coherent subsystem within an epic | Days | Yes — module-level design decisions | Independent subsystem review | **Module** |
> | A single-session piece of work | Hours | No — design decided at module/epic level | Self-contained verification | **Task** |
> | A known bug with a clear fix | Hours | No | Fix + test | **Task** (bug-fix model) |
> | An investigation with no implementation | Hours-days | No | Findings document | **Task** (research model) |
> | An emergency with a known solution | Minutes-hours | No | Fix + test only | **Task** (hotfix model) |

> [!warning] The Critical Decomposition Test
>
> **If a "task" needs both a design document AND implementation code, it's a MODULE.** Tasks inherit their design from the module level. A task that requires its own design stage means the decomposition was too coarse.
>
> **If an "epic" has no modules, it's either:** (a) a small epic where tasks report directly (OK for 3-5 tasks), or (b) the decomposition was too coarse and modules are implicit (refactor into explicit modules when task count exceeds 5).

## Alternatives

### Alternative 1: Flat task list (no hierarchy)

All work items at the same level — just a list of tasks.

> [!warning] Rejected: loses coordination and context
> Without epics, there's no acceptance criteria to verify end-to-end. Without modules, there's no design scope. Without milestones, there's no delivery coordination. Flat lists work for personal todo apps but not for multi-stage, multi-agent work.

### Alternative 2: Deep hierarchy (milestone → program → epic → feature → module → task → subtask)

7+ levels like enterprise PMOs use.

> [!warning] Rejected: over-process for current scale
> The current ecosystem (1 operator, 2-10 agents, 5 projects) doesn't need program/feature/subtask levels. 4 levels (milestone → epic → module → task) cover the full range from delivery targets to atomic work. Adding levels can happen when organizational complexity demands it.

### Alternative 3: Single-dimension tracking (readiness only, no separate progress)

OpenArms current model — single `readiness` field tracking both definition and execution.

> [!warning] Rejected: hides the failure mode
> A single field can't distinguish "not defined" from "defined but not built." Both show as "50%" but require completely different responses. OpenFleet's two-field model (`task_readiness` + `task_progress`) enables correct diagnosis. See [[readiness-vs-progress|Readiness vs Progress — Two-Dimensional Work Tracking]].

## Rationale

The 4-level hierarchy maps to natural work decomposition boundaries:

1. **Milestone = delivery event.** Multiple epics ship together. The milestone exists because epics A and B are independently valuable but must coordinate for a release. Without the milestone, coordination is implicit and fragile.

2. **Epic = strategic container.** It has its own acceptance criteria that ONLY make sense when ALL children complete. An epic that's 80% done is not 80% useful — it's 0% useful until the remaining 20% delivers the capability.

3. **Module = design boundary.** A module has its own design decisions. Tasks within the module inherit those decisions. This is the key distinction: modules have their OWN design stage, tasks do NOT.

4. **Task = execution boundary.** A task goes through stages (based on its methodology model), produces artifacts, and has a deterministic done state. Tasks are what agents actually execute.

**The impediment type system** adds a cross-cutting dimension: any level can be blocked, and the block has a TYPE (technical, dependency, decision, environment, clarification, scope, external, quality) that determines the correct response.

## Reversibility

Easy to reverse. Promoting a task to a module or demoting an epic to a task is a frontmatter change + decomposition/consolidation. The hierarchy is organizational, not structural — changing levels doesn't require code changes, only backlog reorganization.

## Dependencies

- [[backlog-hierarchy-rules|Backlog Hierarchy Rules]] — defines the 4-level hierarchy and 8 rules governing propagation
- [[readiness-vs-progress|Readiness vs Progress — Two-Dimensional Work Tracking]] — both fields tracked at every level
- [[three-pm-levels|Three PM Levels — Wiki to Fleet to Full Tool]] — PM level determines how hierarchy is enforced
- [[sdlc-customization-framework|SDLC Customization Framework — Phases, Scale, and Profile Selection]] — SDLC profile affects how many artifacts per level

### How This Connects — Navigate From Here

> [!abstract] From This Page → Related Knowledge
>
> | Direction | Go To |
> |-----------|-------|
> | **What defines the hierarchy rules?** | [[backlog-hierarchy-rules|Backlog Hierarchy Rules]] |
> | **What tracking model applies?** | [[readiness-vs-progress|Readiness vs Progress — Two-Dimensional Work Tracking]] |
> | **What SDLC profile affects artifact count per level?** | [[sdlc-customization-framework|SDLC Customization Framework — Phases, Scale, and Profile Selection]] |
> | **What PM level determines enforcement?** | [[three-pm-levels|Three PM Levels — Wiki to Fleet to Full Tool]] |
> | **Where does this fit?** | [[methodology-system-map|Methodology System Map]] |

## Relationships

- DERIVED FROM: [[backlog-hierarchy-rules|Backlog Hierarchy Rules]]
- DERIVED FROM: [[readiness-vs-progress|Readiness vs Progress — Two-Dimensional Work Tracking]]
- DERIVED FROM: [[sdlc-customization-framework|SDLC Customization Framework — Phases, Scale, and Profile Selection]]
- EVIDENCED BY: [[2026-12-27-milestone-epic-hierarchy-carrier-probe|Ground-truth probe 2026-12-27 — hierarchy live on board; Rule 4/5 drift measured]]
- RELATES TO: [[three-pm-levels|Three PM Levels — Wiki to Fleet to Full Tool]]
- RELATES TO: [[methodology-adoption-guide|Methodology Adoption Guide]]
- FEEDS INTO: [[model-methodology|Model — Methodology]]

## Backlinks

[[backlog-hierarchy-rules|Backlog Hierarchy Rules]]
[[readiness-vs-progress|Readiness vs Progress — Two-Dimensional Work Tracking]]
[[sdlc-customization-framework|SDLC Customization Framework — Phases, Scale, and Profile Selection]]
[[Ground-truth probe 2026-12-27 — hierarchy live on board; Rule 4/5 drift measured]]
[[three-pm-levels|Three PM Levels — Wiki to Fleet to Full Tool]]
[[methodology-adoption-guide|Methodology Adoption Guide]]
[[model-methodology|Model — Methodology]]
[[src-2026-04-11-13-methodology-standards-documentation-standards-decision-queue-directives|Synthesis — Operator Directive Cluster (2026-04-11 → 2026-04-13): The Four-Epic Methodology Standards Mandate, the Handoff-Perspective Documentation Standard, and the Decision-Queue Working Rule]]
[[src-2026-04-12-restart-full-chain-methodology-framework-directives|Synthesis — Operator Directive Cluster (2026-04-12): Restart From Scratch, Full Chain Proof, Readiness vs Progress, Three PM Levels, Goldilocks, Iterate-Everything, Dual Perspective, and Milestone Planning]]
