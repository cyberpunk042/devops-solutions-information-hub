---
title: "User Directive — 2026-04-09 — OpenArms Methodology YAML Reference"
type: source-synthesis
domain: methodology
status: synthesized
confidence: high
maturity: seed
created: 2026-12-11
updated: 2026-12-11
sources:
  - id: 2026-04-09-user-directive-openarms-methodology-yaml
    type: note
    url: "file://raw/notes/2026-04-09-user-directive-openarms-methodology-yaml.md"
    ingested: 2026-04-09
    author: user
tags:
  - openarms
  - methodology
  - agent-workflow
  - stage-gates
  - task-hierarchy
---

# Synthesis: User Directive — 2026-04-09 — OpenArms Methodology YAML Reference

## Summary

This note captures a user directive dated 2026-04-09 that established the OpenArms Methodology YAML as the reference model for the methodology framework. It distinguishes between WORK EXECUTION specs (superpowers) and PROJECT MANAGEMENT OBSERVABILITY (backlog tracking), specifies a 5-stage workflow with hard boundaries, defines task-type-based stage requirements, enforces an EPIC→MODULE→TASK hierarchy with upward-ready status flow, and outlines 8 execution modes with configurable end conditions and quality gates per stage.

## Key Patterns

### 5-Stage Workflow with Hard Boundaries

The OpenArms Methodology defines five sequential stages:
- `document` → `design` → `scaffold` → `implement` → `test`

Each stage enforces explicit **allowed/forbidden** actions, requires specific artifacts, and has a protocol injected into agent context. The methodology enforces **one commit per stage** (not per task). Readiness ranges map to stages:
- 0–25% → document
- 25–50% → design
- 50–80% → scaffold
- 80–95% → implement
- 95–100% → test

### Task-Type Stage Requirements

Different task types have different stage coverage:

| Task Type | Stages Required |
|-----------|-----------------|
| epic      | document, design, scaffold, implement, test |
| module    | document, design, scaffold, implement, test |
| task      | scaffold, implement, test |
| bug       | document, implement, test |
| spike     | document, design |
| docs      | document |
| refactor  | document, scaffold, implement, test |

### Item Hierarchy: EPIC → MODULE → TASK

- Work is performed on **tasks**, not epics.
- Readiness and status flow **upward**:
  - Epic readiness = average of child readiness
  - Any child in-progress → parent marked in-progress
- Epics are **never manually marked "done"** — computed from children; max is "review".

### Execution Modes

The methodology supports eight execution modes:
1. **autonomous** — works until backlog empty
2. **full-autonomous** — skips document stage on tasks
3. **semi-autonomous** — pauses between tasks for human review
4. **document-only**
5. **design-only**
6. **scaffold-only**
7. **custom** — per-invocation configuration

### End Conditions

An execution run terminates when any of:
- backlog empty
- target stage reached
- time limit exceeded
- cost limit exceeded
- task count limit reached

### Quality Gates per Stage

Each stage has explicit quality requirements:
- **document** — wiki page with summary + gap analysis
- **design** — decision doc + config shape + type sketches (in docs)
- **scaffold** — types compile + .env entries + empty test files
- **implement** — code compiles + lint passes
- **test** — scoped tests pass + no regressions

### Work Loop (14 Steps)

The agent executes a 14-step loop:
1. Read backlog → find highest priority undone task
2–8. Execute stage → produce artifacts → update frontmatter → commit
9–14. Loop stages → mark done → update parent → report to log → check end condition

## Key Insights

The OpenArms Methodology YAML establishes a strict separation between work execution (superpowers) and project management observability (backlog tracking). The methodology enforces discipline through hard stage boundaries and one-commit-per-stage rules, with readiness status flowing upward through the EPIC→MODULE→TASK hierarchy to ensure accurate progress reporting without manual epic completion marking.

## Relationships

[[OpenArms Methodology YAML Full]] — Complete reference specification for the OpenArms Methodology YAML format.
[[OpenArms Methodology Evolution 2026-04-09]] — Historical log of methodology changes leading to the reference model.
[[OpenArms Vision]] — Original vision and motivation for the OpenArms project.
[[OpenArms Methodology Scan]] — Scan results and adoption patterns from early OpenArms usage.
[[Structured Prompt-Driven Development SPDD]] — Related methodology framework for prompt-driven development.
