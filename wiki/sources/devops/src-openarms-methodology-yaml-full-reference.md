---
title: "Synthesis — OpenArms Methodology YAML + Agent Directive (Full Reference)"
aliases:
  - "Synthesis — OpenArms Methodology YAML + Agent Directive (Full Reference)"
  - "OpenArms methodology.yaml and Agent Directive — Full Reference"
type: source-synthesis
domain: devops
status: synthesized
confidence: high
created: 2026-12-19
updated: 2026-12-19
sources:
  - id: openarms-methodology-yaml-full
    type: documentation
    file: raw/articles/openarms-methodology-yaml-full.md
    title: "OpenArms Methodology YAML + Agent Directive — Full Reference"
    description: "Verbatim reference capture (2026-04-09) of the OpenArms methodology.yaml (stages, per-type stage requirements, epic/module/task hierarchy rules, execution modes, end conditions, defaults) plus the Agent Directive (sacrosanct operator directives, 14-step work loop, stage enforcement, task frontmatter fields, git management, per-stage quality gates, never-do list)."
    ingested: 2026-04-09
tags:
  - openarms
  - methodology
  - stage-gate
  - work-loop
  - execution-modes
  - task-hierarchy
  - source-synthesis
relationships:
  - verb: SYNTHESIZES
    targets:
      - Stage-Gate Methodology
      - Task Type Artifact Matrix
      - Backlog Hierarchy Rules
      - Execution Modes and End Conditions
      - Methodology Framework
  - verb: PART-OF
    targets:
      - OpenArms ecosystem project record set
---

# Synthesis — OpenArms Methodology YAML + Agent Directive (Full Reference)

## Summary

This is the primary specification capture of OpenArms' two governing documents: `methodology.yaml` (the data model: 5 stages, per-task-type stage requirements, the EPIC→MODULE→TASK hierarchy rules, 8 execution modes, 5 end conditions, and defaults) and the **Agent Directive** (the operating contract handed to an agent: sacrosanct operator directives, the 14-step work loop, stage enforcement, required task frontmatter, git management rules, per-stage quality gates, and an explicit never-do list). Together they encode the core OpenArms bet: methodology is **data and protocol, not code** — an agent reads the YAML to know what work is allowed at each stage, and follows a deterministic loop that commits once per stage and never advances a gate without verified artifacts.

## Key Insights

- **Five stages with readiness bands and negative protocols.** `document` (0–25%), `design` (25–50%), `scaffold` (50–80%), `implement` (80–95%), `test` (95–100%). Each stage declares what it MUST produce *and* what it MUST NOT do — document forbids implementation code and new source files; scaffold forbids business logic and filled-in test bodies; implement must build additively on the scaffold and follow the design document. The negative protocol is as load-bearing as the artifact list: it keeps each stage's output reviewable in isolation.
- **Task type selects the stage subset.** `epic` and `module` require all five stages; `task` requires scaffold+implement+test; `bug` requires document+implement+test; `spike` is research-only (document+design, no code); `docs` is document-only; `refactor` mirrors the task row. The type is chosen once in frontmatter and mechanically determines the gate sequence — this is the Task Type Artifact Matrix in its canonical form.
- **Readiness and status flow UPWARD only.** An epic's readiness is the average of its children's readiness and is never set by hand. Any child in-progress makes the parent in-progress; when all children are done the parent moves to **review**, not done — a human must confirm. You work on tasks, never epics; an epic with no remaining tasks but sub-100% readiness signals missing tasks to create, not completion.
- **Eight execution modes, five end conditions.** Modes range from `autonomous` (default; works through all stages and picks the next task) through `full-autonomous` (skips document on tasks), `semi-autonomous` (stops after each task for human review), three stage-capped modes (`document-only`, `design-only`/`plan`, `scaffold-only`), to `custom` (ephemeral per-run). End conditions decide when to stop: `backlog-empty` (default), `stage-reached`, `time-limit`, `cost-limit`, `task-count`.
- **The 14-step work loop is the atomic execution unit.** Read the task index → read the task file → compute the NEXT required stage from methodology.yaml → read the stage protocol → execute ONLY that stage → update task frontmatter (current_stage, stages_completed, readiness, artifacts, status) → git stage and commit → VERIFY by re-reading the task file → repeat per remaining stage → on completion set done/100 and move the task in `_index.md` → write a completion note to `wiki/log/` → check the end condition → final commit and summary.
- **One commit per stage, conventional format.** Commits are staged immediately after file creation, never deferred to task end, and messages follow `feat(wiki): T0XX stage-name — description`. Destructive git commands require a prior `git status`. This makes version control the enforcement and audit layer: every stage boundary is a durable, revertible checkpoint.
- **Per-stage quality gates.** Document: wiki page exists with Summary + gap analysis. Design: decision doc exists, config shape defined, types sketched in docs. Scaffold: types compile, `.env` entries added, empty test files exist. Implement: code compiles, lint passes. Test: scoped tests pass with no regressions. A gate cannot pass without its artifacts committed and frontmatter updated.
- **Sacrosanct operator directives sit above everything.** The operator's founding directives live in `wiki/log/` and are never paraphrased, diluted, or overridden. The never-do list operationalizes this: no paraphrasing directives, no skipping stages, no marking a task done with incomplete stages, no marking an epic/module done (max "review"), no manual epic readiness, no committing non-compiling code, no leaving files uncommitted, no destructive git without status, no creating files without reading existing code first.

## Deep Analysis

### Why the design works as an agent contract

The YAML/Directive split mirrors the wiki's own layering: `methodology.yaml` is the **vocabulary** (stages, artifacts, gates, modes — stable data), while the Agent Directive is the **interpreter** (the loop that reads the data and decides the next action). An agent never improvises its position in the process; it recomputes it from task frontmatter against the YAML on every iteration of the loop. That is what makes long-running autonomous execution auditable — any observer can replay why the agent was at `scaffold` and what it was allowed to touch.

### Enforcement posture (as of this capture)

This 2026-04-09 reference documents the **protocol-instruction** era of OpenArms: stage boundaries are enforced by the directive's MUST/MUST NOT language plus the one-commit-per-stage discipline, not by tooling. Later OpenArms material in this wiki (the v10 enforcement synthesis, `src-openarms-v10-enforcement`) shows why that mattered: instructions alone achieved ~25% stage-boundary compliance, which motivated hooks and harness-owned loops. Read this page as the specification baseline those enforcement mechanisms were built to guarantee.

### Relationship to the wiki's own methodology framework

The Methodology Framework page (`wiki/domains/cross-domain/methodology-framework`) generalizes exactly this structure — models are DATA (name + stages + artifacts + gates + readiness + protocols) defined in configuration, selected by task type/phase/domain, and adapted per instance. OpenArms' methodology.yaml is the canonical instance the framework cites: five-stage code development, readiness bands per stage, per-type stage selection, and readiness flowing upward. The four devops concept pages derived from this source are the decomposed views of it.

## Relationships

- **Stage-Gate Methodology** [[SYNTHESIZES INTO]]: the five stages, readiness bands, and per-stage quality gates captured here are the source of that concept page
- **Task Type Artifact Matrix** [[SYNTHESIZES INTO]]: the task_type → required-stages table is the canonical matrix
- **Backlog Hierarchy Rules** [[SYNTHESIZES INTO]]: EPIC→MODULE→TASK rules, upward readiness/status flow, and the human-review ceiling come from the hierarchy section
- **Execution Modes and End Conditions** [[SYNTHESIZES INTO]]: 8 modes, 5 end conditions, defaults, and the 14-step work loop
- **Methodology Framework** [[INSTANCES]]: this capture is the reference instance the generalized framework (models as data) was distilled from
- **OpenArms ecosystem record** [[PART-OF]]: companion syntheses — methodology scan, v10 enforcement, distilled lessons, first-run findings — cover the same project's evolution and operational evidence

## Backlinks

[[src-2026-04-09-user-directive-openarms-methodology-yaml|Synthesis — Operator Directive (2026-04-09): OpenArms Methodology YAML as the Reference Model — Work Execution vs Project Observability, the 5-Stage Hard-Boundary Workflow, and the EPIC→MODULE→TASK Hierarchy]]
