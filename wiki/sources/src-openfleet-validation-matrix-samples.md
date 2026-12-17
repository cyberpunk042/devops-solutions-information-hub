---
title: "OpenFleet Validation Matrix — Stage Protocols & Contribution Flow"
aliases:
  - "OpenFleet Task Staging Workflow"
  - "OpenFleet Task Stages — Conversation, Reasoning, Work, Rework"
type: source-synthesis
domain: ai-agents
status: draft
confidence: high
maturity: seed
priority: P2
created: 2026-12-11
updated: 2026-12-11
last_reviewed: 2026-12-11
sources:
  - id: raw-article-openfleet-validation-matrix-samples
    type: article
    file: raw/articles/openfleet-validation-matrix-samples.md
    description: "Raw Hugging Face article dump — OpenFleet task staging workflow examples and contribution flow."
tags: [openfleet, task-staging, stage-protocol, contribution-flow, stage-conversation, stage-reasoning, stage-work, stage-rework, fleet-read-context, fleet-task-accept, fleet-commit, fleet-task-complete]
---

# OpenFleet Validation Matrix — Stage Protocols & Contribution Flow

**Source:** Raw Hugging Face article dump  
**Type:** Source-synthesis (transcript-derived)  
**Domain:** ai-agents  
**Status:** draft  
**Date:** 2026-12-11

---

## Summary

The `openfleet-validation-matrix-samples.md` file contains real-world task context dumps from the OpenFleet agent orchestration system. It demonstrates a **four-stage task protocol** (conversation → reasoning → work → rework) with strict stage gates, contribution tracking, and tool-based progression. The system enforces separation of concerns: each stage has a precise purpose, allowed tools, and prohibited actions, enforced via MCP servers, plugins, and explicit protocol directives.

---

## Stage Protocol Overview

| Stage | Purpose | MUST DO | MUST NOT DO | Key Tools |
|---|---|---|---|---|
| **conversation** | Clarify requirements, ask questions, extract meaning | DISCUSS with PO, ask SPECIFIC questions, propose understanding, identify unknowns | Write code, commit, produce deliverables | `fleet_chat()` |
| **reasoning** | Produce implementation plan, NOT code | Decide on approach, produce plan with files/acceptance criteria, reference verbatim requirement | Start implementing, call `fleet_task_complete` | `/fleet-implementation-planning`, `/brainstorming` |
| **work** | Execute confirmed plan, follow conventions | Execute plan, stay in scope, consume contributions, `fleet_commit()` per change, `fleet_task_complete()` when done | Deviate from plan, add scope, skip tests | `fleet_read_context`, `fleet_commit`, `fleet_task_complete` |
| **rework** | Fix rejected work after feedback | Fix ROOT CAUSE, use `eng_fix_task_response()`, address specific issues, re-read feedback/contributions | Paper over issues, skip root-cause fix | `eng_fix_task_response`, `fleet_commit`, `fleet_task_complete` |

---

## Contribution Flow

Each task expects specific contributions before advancing:

| Role | Contribution | Required? | What it provides |
|---|---|---|---|
| **architect** | `design_input` | ✓ | Approach, target files, patterns, constraints |
| **qa-engineer** | `qa_test_definition` | ✓ | Test cases, coverage, required vs recommended |
| **devsecops-expert** | `security_requirement` | — | Security constraints, audit requirements |
| **ux** | `ux_spec` | — | Component patterns, accessibility requirements |

**Gating rule:** If required contributions are missing, the agent must call `fleet_request_input()` to ask the PM for them. The task cannot proceed to the next stage until all required contributions are received.

---

## Stage Readiness Tracking

Tasks have a **readiness** percentage (0–100%) that tracks progress toward stage completion:

| Stage | Minimum readiness to start | How to advance |
|---|---|---|
| **conversation** | 10% | PO confirms understanding, populates verbatim requirement |
| **reasoning** | 85% | Plan exists, PO confirms plan, readiness → 99–100% |
| **work** | 99% | PO confirms plan, all contributions received |
| **rework** | 99% | Rejection feedback received, root cause identified |

---

## Task State Transition

```mermaid
flowchart LR
    A[conversation<br/>readiness 10%] -->|PO clarifies| B[reasoning<br/>readiness 85%]
    B -->|Plan confirmed| C[work<br/>readiness 99%]
    C -->|Rejection| D[rework<br/>iteration N]
    D -->|Root cause fixed| C
    C -->|Complete| E[fleet_task_complete]
```

---

## Key Insights

1. **Stage separation is enforced by protocol, not convention** — Each stage has explicit `MUST DO`/`MUST NOT DO` rules enforced by MCP servers and plugins. The agent *cannot* proceed without the correct tools.

2. **Contributions are mandatory gates** — Missing required contributions (`design_input`, `qa_test_definition`) blocks advancement; the agent must call `fleet_request_input()` before proceeding.

3. **Readiness is a quantifiable state metric** — The 10%→85%→99% progression is tracked and validated by the system, not just an informal indicator.

4. **Reflow through rework is first-class** — Rework isn't an ad-hoc repair; it's a formal stage with `eng_fix_task_response()` to structure root-cause fixes, preventing symptom patching.

5. **Heartbeat context is pre-embedded** — Agents read from pre-embedded context at heartbeat time, eliminating tool calls for basic awareness and reducing latency.

6. **Tool sequences are stage-specific and ordered** — The required sequence (`fleet_read_context` → `fleet_task_accept` → `fleet_commit` → `fleet_task_complete`) ensures work is traceable and reviewable.

7. **MCP servers and plugins encode stage constraints** — Conversation forbids `fleet_commit`, Work enforces commit hygiene, Rework requires `eng_fix_task_response` — all enforced via tool availability.

8. **Artifacts evolve across cycles** — Resuming from previous state is built into the protocol, supporting incremental progress without loss of context.

---

## Tool Sequences per Stage

### Conversation Stage

| Tool | Why |
|---|---|
| `fleet_chat()` | Ask questions, clarify requirements |
| `/brainstorming` (superpowers) | Explore problem space |

**Forbidden:** No code, no commits, no PRs, no `fleet_commit()` or `fleet_task_complete()`.

---

### Reasoning Stage

| Tool | Why |
|---|---|
| `/fleet-implementation-planning` | Map plan to files and changes |
| `/writing-plans` (superpowers) | Detailed implementation roadmap |
| `/brainstorming` (superpowers) | Explore approaches |
| `fleet_read_context()` | Load task data if stale |

**Forbidden:** No code, no `fleet_task_complete()`. Plan only.

---

### Work Stage

| Tool | Why |
|---|---|
| `fleet_read_context()` | Load task data (FIRST) |
| `fleet_task_accept()` | Confirm plan (required before commits) |
| `fleet_commit()` | Commit each logical change |
| `fleet_task_complete()` | Complete: push → PR → MC → approval → IRC |

**Required sequence:** `fleet_read_context` → `fleet_task_accept` → `fleet_commit (1+)` → `fleet_task_complete`.

---

### Rework Stage

| Tool | Why |
|---|---|
| `eng_fix_task_response()` | Structure fix, identify root cause |
| `fleet_read_context()` | Re-load contributions + feedback |
| `fleet_commit()` | Fix implementation |
| `fleet_task_complete()` | Re-submit |

**Critical rule:** Fix the ROOT CAUSE from rejection feedback — do not paper over symptoms.

---

## Heartbeat Protocol

During each heartbeat cycle, the agent:

1. Reads pre-embedded **HEARTBEAT CONTEXT** (no tool calls needed for awareness)
2. Checks **PO DIRECTIVES** (highest priority)
3. Reads **MESSAGES** (respond to @mentions)
4. Works on **ASSIGNED TASKS** (follow stage protocol)
5. Reports idle with `HEARTBEAT_OK` if nothing needs attention

**Key rule:** If continuing from a previous cycle, use the artifact state to resume where left off.

---

## Related Systems

| System | Connection |
|---|---|
| **S01 methodology** | Uses `fleet_task_accept` |
| **S01 methodology** | Gates `fleet_commit` (stages 2–5) |
| **S13 labor** | Stamps `fleet_task_complete` (full stamp) |
| **S15 challenge** | Invoked by `fleet_task_complete` (after work) |

---

## Relationships

- RELATES TO: [[src-openfleet-readme|OpenFleet Readme]]
- RELATES TO: [[src-openfleet-docs-architecture|OpenFleet Docs Architecture]]
- RELATES TO: [[src-openfleet-agents|OpenFleet Agents]]
- RELATES TO: [[src-openfleet-immune-system|OpenFleet Immune System]]
- RELATES TO: [[src-openfleet-methodology-scan|OpenFleet Methodology Scan]]

---

## Backlinks

[[OpenFleet Readme]]
[[OpenFleet Docs Architecture]]
[[OpenFleet Agents]]
[[OpenFleet Immune System]]
[[OpenFleet Methodology Scan]]
