---
title: "Synthesis — Operator Directive (2026-04-09): OpenArms Methodology YAML as the Reference Model — Work Execution vs Project Observability, the 5-Stage Hard-Boundary Workflow, and the EPIC→MODULE→TASK Hierarchy"
aliases:
  - "Synthesis — OpenArms Methodology YAML Reference (2026-04-09 directive)"
  - "Operator Directive — OpenArms Methodology YAML (2026-04-09)"
type: source-synthesis
domain: cross-domain
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-20
updated: 2026-12-20
sources:
  - id: 2026-04-09-user-directive-openarms-methodology-yaml
    type: directive
    file: raw/notes/2026-04-09-user-directive-openarms-methodology-yaml.md
    title: "User directive — 2026-04-09 — OpenArms Methodology YAML + Agent Directive (reference model for the methodology framework brainstorm)"
    description: "The user shared the latest OpenArms methodology.yaml and agent-directive.md as the reference model for the methodology-framework brainstorm. Key distinction established: superpowers specs/plans are for WORK EXECUTION (how to build something) while the methodology backlog is for PROJECT MANAGEMENT and OBSERVABILITY (what work exists, what stage it is at, what is done) — both coexist because they answer different concerns. Records the OpenArms patterns transferred to the wiki: the 5-stage hard-boundary workflow (document→design→scaffold→implement→test, one commit per stage, readiness bands), per-type stage requirements for 7 task types, the EPIC→MODULE→TASK hierarchy with upward readiness/status flow and never-manually-done epics, execution modes, end conditions, the 14-step work loop, and per-stage quality gates."
    ingested: 2026-04-09
tags:
  - operator-directive
  - openarms
  - methodology
  - stage-gate
  - work-loop
  - execution-modes
  - task-hierarchy
  - observability
  - source-synthesis
relationships:
  - verb: RELATES TO
    targets:
      - "[[src-openarms-methodology-yaml-full-reference|Synthesis — OpenArms Methodology YAML + Agent Directive (Full Reference)]]"
      - "[[src-openarms-methodology-scan|Synthesis — OpenArms Methodology — Staged Development, Auto-Loop, and LLM Wiki as Task Queue]]"
      - "[[stage-gate-methodology|Stage-Gate Methodology]]"
      - "[[execution-modes-and-end-conditions|Execution Modes and End Conditions]]"
      - "[[task-type-artifact-matrix|Task Type Artifact Matrix]]"
      - "[[backlog-hierarchy-rules|Backlog Hierarchy Rules]]"
  - verb: FEEDS INTO
    targets:
      - "[[methodology-framework|Methodology Framework]]"
---

# Synthesis — Operator Directive (2026-04-09): OpenArms Methodology YAML as the Reference Model

## Summary

This synthesis covers the 2026-04-09 user directive that installed the OpenArms `methodology.yaml` + `agent-directive.md` as the **reference model** for the wiki's own methodology-framework brainstorm. The directive's central conceptual move is a **two-concern separation**: superpowers specs/plans govern **work execution** (how to build something), while the methodology backlog governs **project management and observability** (what work exists, what stage it is at, what is done). The two coexist because they answer different questions — the directive explicitly refuses to conflate them. OpenArms is adapted for solo-agent mode, but the operator notes the patterns are transferable. The raw note then records the transferred pattern set: the 5-stage hard-boundary workflow, per-type stage requirements, the EPIC→MODULE→TASK hierarchy with upward-only status flow, execution modes, end conditions, the 14-step work loop, and per-stage quality gates.

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |---|---|
> | Source | `raw/notes/2026-04-09-user-directive-openarms-methodology-yaml.md` |
> | Type | User directive (shared reference model + pattern extraction) |
> | Date | 2026-04-09 |
> | Subject | OpenArms methodology.yaml as reference for the wiki methodology framework |
> | Companion | The verbatim full-reference capture lives at `raw/articles/openarms-methodology-yaml-full.md` (synthesized in [[src-openarms-methodology-yaml-full-reference|this vault]]) |

## Key Insights

> [!tip] Work execution vs project observability — the load-bearing distinction
> Superpowers specs/plans answer "how do I build this?" The methodology backlog answers "what work exists, at what stage, and what is done?" Both coexist by design. Every later wiki artifact (stage-gate methodology, backlog hierarchy rules, execution modes, task-type matrix) inherits this separation: the wiki tracks and enforces the OBSERVABILITY concern, while execution-level specs remain per-task artifacts.

- **5-stage workflow with hard boundaries.** `document → design → scaffold → implement → test`, where each stage has `required_artifacts` and a protocol injected into context, and the commit discipline is **one commit per stage, not per task**. Readiness bands map to stages: 0–25% document, 25–50% design, 50–80% scaffold, 80–95% implement, 95–100% test.

- **Task types carry per-type stage requirements.** epic and module run all 5 stages; task runs scaffold/implement/test; bug runs document/implement/test; spike runs document/design only (research, no code); docs runs document only; refactor runs document/scaffold/implement/test. This matrix became the wiki's [[task-type-artifact-matrix|Task Type Artifact Matrix]].

- **EPIC → MODULE → TASK with upward-only flow.** Work happens on TASKS, never on epics. Readiness flows upward (epic readiness = average of children) and status flows upward (any child in-progress → parent in-progress). **Epics are NEVER manually marked done** — their state is computed from children and caps at "review". This is the rule-set now codified in [[backlog-hierarchy-rules|Backlog Hierarchy Rules]].

- **Execution modes and end conditions are first-class.** Modes: autonomous (works until backlog-empty), full-autonomous (skips document on tasks), semi-autonomous (pauses between tasks for review), document-only / design-only / scaffold-only partial runs, and custom per-invocation config. End conditions: backlog-empty, stage-reached, time-limit, cost-limit, task-count. Codified in [[execution-modes-and-end-conditions|Execution Modes and End Conditions]].

- **The 14-step work loop makes the cycle mechanical.** (1) read backlog → find highest-priority undone task; (2–8) execute stage → produce artifacts → update frontmatter → commit; (9–14) loop stages → mark done → update parent → report to log → check end condition. The loop is the observability layer's heartbeat: every state change is a frontmatter write, which is what makes the backlog queryable rather than narrative.

- **Per-stage quality gates are concrete, not aspirational.** Document: wiki page with summary + gap analysis. Design: decision doc + config shape + type sketches, in docs. Scaffold: types compile + .env entries + empty test files. Implement: code compiles + lint passes. Test: scoped tests pass + no regressions. Each gate is checkable by a script — the seed of the later infrastructure-enforcement arc (v9 hooks, 0% stage violations).

## Deep Analysis

### Provenance of this page

This source-synthesis restores a page deleted from the vault in commit `2caee80` (2026-12-18, a bulk sources reorganization that removed ~387 source pages). The raw directive note was never deleted and remains the authoritative capture; this page re-establishes the synthesis layer over it and links it to the pages that now carry its content (the devops-domain stage-gate/hierarchy/modes concept pages and the full-reference synthesis). No content is asserted here that is not present in the raw note.

### Why the distinction survived

The work-execution vs observability separation proved to be the most durable idea in the note: it is what lets the wiki run its own backlog as a queryable task queue (the LLM-Wiki-as-task-queue pattern) without trying to also be the specs. Later corrections in the vault (SDLC-is-not-methodology, 2026-04-13) refined the layer boundaries but never revisited this separation.

## Relationships

- RELATES TO: [[src-openarms-methodology-yaml-full-reference|Synthesis — OpenArms Methodology YAML + Agent Directive (Full Reference)]] — the verbatim full-reference capture of the same source documents
- RELATES TO: [[src-openarms-methodology-scan|Synthesis — OpenArms Methodology Scan]] — the broader methodology scan (CLAUDE.md, AGENTS.md, wiki structure, automation)
- RELATES TO: [[stage-gate-methodology|Stage-Gate Methodology]] — the 5-stage system this directive seeded
- RELATES TO: [[execution-modes-and-end-conditions|Execution Modes and End Conditions]] — the operational envelope codified from this note
- RELATES TO: [[task-type-artifact-matrix|Task Type Artifact Matrix]] — the 7-task-type stage matrix from this note
- RELATES TO: [[backlog-hierarchy-rules|Backlog Hierarchy Rules]] — the EPIC→MODULE→TASK upward-flow rules from this note
- FEEDS INTO: [[methodology-framework|Methodology Framework]] — the framework brainstorm this directive anchored

## Backlinks

[[src-openarms-methodology-yaml-full-reference|Synthesis — OpenArms Methodology YAML + Agent Directive (Full Reference)]]
[[Synthesis — OpenArms Methodology Scan]]
[[stage-gate-methodology|Stage-Gate Methodology]]
[[execution-modes-and-end-conditions|Execution Modes and End Conditions]]
[[task-type-artifact-matrix|Task Type Artifact Matrix]]
[[backlog-hierarchy-rules|Backlog Hierarchy Rules]]
[[methodology-framework|Methodology Framework]]
