---
title: "Synthesis — OpenArms Methodology YAML + Agent Directive"
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-14
updated: 2026-12-14
sources:
  - id: openarms-methodology-yaml
    type: documentation
    url: User-shared content from conversation, 2026-04-09
    file: raw/articles/openarms-methodology-yaml-full.md
    description: "OpenArms Methodology YAML specification with 5 stages, 7 task types, 8 execution modes, and quality gates. Defines the Work Loop for autonomous AI agents."
    ingested: 2026-04-09
tags:
  - openarms
  - methodology
  - workflow
  - stages
  - task-types
  - execution-modes
  - quality-gates
  - agent-workflow
---

# Synthesis — OpenArms Methodology YAML + Agent Directive

## Summary

The OpenArms Methodology YAML (`methodology.yaml`) defines a 5-stage, stage-gated workflow for AI agent task execution with explicit stage transitions, readiness flow, and quality gates. Tasks progress through **document → design → scaffold → implement → test** stages, with readiness flowing upward from tasks to modules to epics. The methodology supports 7 task types with different stage requirements, 8 execution modes for various autonomy levels, and enforces strict rules against stage skipping and manual epic readiness updates. It is designed as an agent directive — sacrosanct operator instructions that the AI must follow without paraphrasing or overriding.

## Key Insights

### 1. Five Stages with Explicit Protocols

Each stage has a specific readiness range and strict protocol:

| Stage | Readiness | Required Artifacts | Protocol Constraint |
|-------|-----------|-------------------|---------------------|
| **document** | 0-25% | Wiki documentation, infrastructure mapping, gap analysis | No implementation code, no new source files |
| **design** | 25-50% | Decision document, config shape, type sketches | No implementation code, may write type sketches |
| **scaffold** | 50-80% | Type definitions, .env.example, empty test files | No business logic, scaffolding only |
| **implement** | 80-95% | Implementation code, type checks, lint pass | Build on scaffold, additive changes |
| **test** | 95-100% | Test implementations, passing suite, no regressions | Fill scaffolded tests, fix failures |

### 2. Seven Task Types with Different Stage Requirements

| Task Type | Required Stages |
|-----------|----------------|
| **epic** | All stages (container, not atomic) |
| **module** | All stages (scoped deliverable within epic) |
| **task** | All stages (atomic work unit) |
| **bug** | document → implement → test |
| **spike** | document → design (research only) |
| **docs** | document only |
| **refactor** | All stages |

### 3. Readiness and Status Flow Rules

- **Readiness flows upward**: Epic readiness = average of children's readiness (never manual)
- **Status flows upward**: Any child in-progress → parent in-progress; ALL done → parent review (not done)
- **Work on tasks, not epics**: Advance epic by completing child tasks
- **One task at a time**: Highest priority undone task determines next action

### 4. Eight Execution Modes

| Mode | Description | Human Review | End Condition |
|------|-------------|--------------|---------------|
| **autonomous** | Default, works through all stages | false | backlog-empty |
| **full-autonomous** | Skips document stage on tasks | false | backlog-empty |
| **semi-autonomous** | Stops after each task for review | true | backlog-empty |
| **document-only** | Runs document stage only | false | backlog-empty |
| **design-only** | Runs through design | false | backlog-empty |
| **scaffold-only** | Runs through scaffold | false | backlog-empty |
| **plan** | Alias for design-only | false | backlog-empty |
| **custom** | Ephemeral per-run config | false | null |

### 5. End Conditions

- `backlog-empty`: All tasks done or archived
- `stage-reached`: Current task reached specified stage
- `time-limit`: N hours elapsed
- `cost-limit`: $N API cost reached
- `task-count`: N tasks completed

### 6. The 14-Step Work Loop

1. Read backlog `_index.md` → find highest priority undone task
2. Read task file → check task_type, current_stage, stages_completed, readiness
3. Determine NEXT required stage from methodology.yaml
4. Read stage protocol
5. Execute ONLY that stage, produce ONLY artifacts for that stage
6. Update task frontmatter (current_stage, stages_completed, readiness, artifacts, status)
7. Git: stage and commit ALL changed files
8. VERIFY: re-read task file, confirm frontmatter correct
9. If more stages remain, go to step 3
10. When all stages complete: status=done, readiness=100
11. Update _index.md (move to Completed table)
12. Report: write completion note to wiki/log/
13. Check end condition — if not met, go to step 1
14. Final: commit remaining changes, print summary

### 7. Quality Gates Per Stage

- **document**: Wiki page exists with Summary + gap analysis
- **design**: Decision doc exists, config shape defined, types sketched IN DOCS
- **scaffold**: Types compile, .env entries added, empty test files exist
- **implement**: Code compiles, lint passes
- **test**: Scoped tests pass, no regressions

### 8. Sacrosanct Directives

- NEVER paraphrase operator directives
- NEVER break upstream compatibility
- NEVER skip stages
- NEVER mark task done when stages incomplete
- NEVER mark epic/module done (max "review")
- NEVER set epic readiness manually
- NEVER commit code that doesn't compile
- NEVER leave files uncommitted
- NEVER run destructive git commands without checking status
- NEVER create files without reading existing code first

## Deep Analysis

### Stage Protocol Enforcement

The methodology enforces strict separation of concerns by stage. A task in **implement** stage MUST NOT write new documentation; a task in **document** stage MUST NOT produce implementation code. This separation is mechanically enforced by the agent's interpretation of the protocol, not by instruction alone.

The key insight is that **protocol violation creates cascading quality failures**: implementing before scaffolding produces fragile code; documenting after implementation produces stale documentation. The 14-step loop enforces the protocol by requiring the agent to read the stage protocol before executing.

### Readiness Aggregation

Readiness flows upward as an average of children's readiness values. This has two important consequences:

1. **Epic readiness is emergent**: An epic cannot be "manually" marked as 75% ready; it must be the mathematical average of its children.
2. **Progress is granular**: An epic may stay in-progress for weeks if its children are incomplete, but each child's completion moves the epic forward.

This design prevents premature epic closure while still tracking macro-progress.

### Task Completion Criteria

A task is complete when:

- All required stages are in `stages_completed`
- All "Done When" criteria for the final stage are met
- Readiness = 100
- Status = done

The task then moves to the **review** state in the _index.md, where a human must explicitly confirm completion before marking it **done**. This human-in-the-loop gate prevents the agent from自我-promoting.

### Git Management Rules

The methodology enforces discipline through git operations:

- **One commit per stage** (not per task) — ensures atomic commits per phase
- **Commit immediately after creating files** — prevents uncommitted state
- **Conventional commit messages**: `feat(wiki): T0XX stage-name — description`

This creates an auditable trail of how each task progressed through stages.

### Execution Mode Selection

The 8 execution modes provide different levels of autonomy and oversight:

- **autonomous**: Full speed, no review — best for well-understood tasks
- **semi-autonomous**: Human review after each task — best for new domains
- **document-only / design-only / scaffold-only**: Targeted stage execution — best for controlled workflows
- **full-autonomous**: Skips document stage — best for implementation-heavy workflows

The mode choice is part of the agent's execution strategy, not the task definition.

## Relationships

- RELATES TO: [[src-openarms-methodology-scan|Synthesis — OpenArms Methodology Scan]] — This YAML is the full specification; scan is the executive summary
- RELATES TO: [[agent-workflow|Agent Workflow]] — This methodology is a specific workflow specification
- RELATES TO: [[stage-gated-workflow|Stage-Gated Workflow]] — This methodology implements stage-gated execution with 5 stages

## Backlinks

[[Synthesis — OpenArms Methodology Scan]]
[[Agent Workflow]]
[[Stage-Gated Workflow]]
