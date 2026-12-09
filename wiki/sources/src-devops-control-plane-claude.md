---
title: "Synthesis — devops-control-plane CLAUDE.md"
type: source-synthesis
domain: devops-control-plane
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-06
updated: 2026-12-06
sources:
  - id: devops-control-plane-claude
    type: documentation
    url: /home/jfortin/devops-control-plane/CLAUDE.md
    file: raw/articles/devops-control-plane-claude.md
    description: "Internal project CLAUDE.md that establishes hard constraints for AI agent sessions, including mandatory reading of 22 rule files, workflow routing guidance, and strict file output policies. Serves as the central configuration file for agent behavior in the devops-control-plane project."
    author: null
    published: null
    ingested: 2026-04-08
tags: [devops-control-plane, agent-constraints, workflow-routing, file-output-policy, 2026, source-synthesis]
---

# Synthesis — devops-control-plane CLAUDE.md

## Summary

This document serves as the **central configuration and constraint definition** for AI agent sessions within the devops-control-plane project. It mandates that agents read every listed rule file before performing any work, establishes strict behavioral rules (anti-rogue constraints), defines workflow routing based on task type, and enforces a project-local file output policy (no `/tmp`). The file is not a suggestion but a hard constraint that must be followed exactly.

## Key Insights

### 1. Hard Constraints Over Suggestions

The document opens with an explicit warning: "These are not suggestions. They are hard constraints." This establishes a strict operational regime where deviation is prohibited, not merely discouraged. Every rule listed must be read and applied to *this* prompt, not just acknowledged generically.

### 2. Twenty-Two Mandatory Rule Files

Agents must read 22 specific rule files before acting. These cover:
- Anti-rogue constraints and user-driven operation
- No silent assumptions or scope drift
- Processing user words exactly, not interpretations
- Echoing requests before acting
- Pattern-matching first (GREP) before analysis
- Reading all caller context before code generation
- One-scope scope-finding (find ALL sites before fixing)
- Never generating from memory—always READ then EXECUTE
- Checking existing APIs before building new logic
- Knowledge mapping via README and agent docs
- Ambiguity resolution (REDO means EVOLVE or REVOLVE, ask when unsure)
- State awareness before any work
- Context truncation handling
- Post-checkpoint quarantine (reference, not direction)
- Correction escalation protocol (3 corrections = CORRUPTED)
- Admin web panel port mapping (8000)
- File output restriction (project-local only, no `/tmp`)

### 3. Task-Specific Workflow Routing

The document defines clear routing based on task type:
- Code changes → `.agent/workflows/before-change/common.md` (all) + type-specific (`.agent/workflows/before-change/backend.md` or `.agent/workflows/before-change/frontend.md`)
- Refactoring/splitting → `.agent/rules/refactoring-integrity--NEVER-generate-from-memory-always-READ-then-EXECUTE.md`
- Debugging comparisons → `.agent/workflows/debug-by-tracing.md`
- Context truncation → `.agent/workflows/STOP-CONTEXT-WAS-TRUNCATED.md`

### 4. Project-Local File Output Policy

**Never write to `/tmp`.** All outputs must go inside the project directory, with clear categorization:
- Reports / explorations → `.agent/docs/`
- Plans → `.agent/plans/`
- Specs → `.agent/specs/`
- Workflow / process docs → `.agent/workflows/`

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | **Title** | devops-control-plane — CLAUDE.md |
> | **Source** | /home/jfortin/devops-control-plane/CLAUDE.md |
> | **Type** | Documentation (internal config) |
> | **Ingested** | 2026-04-08 |

## Relationships

- **MANDATES** [[devops-control-plane]] — Central configuration for the devops-control-plane project's agent behavior
- **ENABLES** [[agent-constraints]] — Defines the hard constraints that prevent rogue agent behavior
- **SOURCES** [[workflow-routing]] — Establishes the routing rules for task-specific workflows
- **RELATED** [[file-output-policy]] — Enforces project-local file output with no `/tmp` usage
- **ENABLES** [[agent-workflow]] — Provides the operational framework for agent actions in the project

## Key Takeaways

1. **Hard constraints** — Rules are mandatory, not optional; non-compliance is not permitted
2. **Twenty-two rule files** — Agents must read all listed rules before performing any work
3. **Context-first operation** — Read all caller context, traces, and relevant docs before acting
4. **No memory generation** — Always READ then EXECUTE; never generate from memory
5. **Project-local output** — All outputs go inside `.agent/` subdirectories; `/tmp` is strictly prohibited
6. **Error handling** — 3 corrections = CORRUPTED; escalation required
7. **Ambiguity resolution** — When unsure about scope or meaning, ASK

## Implementation Guidance

For agents operating in this project:
- At session start, read every file listed under "MANDATORY — Read ALL rules at session start"
- Before performing any task, route to the appropriate workflow based on task type
- When writing files, always use `.agent/docs/`, `.agent/plans/`, `.agent/specs/`, or `.agent/workflows/`
- If 3 corrections are required, stop and escalate (CORRUPTED state)
- If context is truncated, follow the `STOP-CONTEXT-WAS-TRUNCATED.md` workflow
- Always echo the user's request first before taking action

## References

- Raw source: `raw/articles/devops-control-plane-claude.md`
- Project: `/home/jfortin/devops-control-plane/`
