---
title: "Operator Directive — 2026-05-04 — New Machine Context Load"
type: source-synthesis
domain: directives
status: synthesized
confidence: high
maturity: seed
created: 2026-12-14
updated: 2026-12-14
sources:
  - id: 2026-05-04-new-machine-context-load
    type: note
    url: "file://raw/notes/2026-05-04-new-machine-context-load.md"
    ingested: 2026-05-04
tags:
  - context-load
  - new-machine
  - project-adaptation
  - root-project
---

# Synthesis: Operator Directive — 2026-05-04 — New Machine Context Load

## Summary

On 2026-05-04, the operator issued a directive to gather strong context for a new machine environment where the root project is located at `/root`. The directive emphasizes **sequencing**: load this project's knowledge BEFORE performing any other work on the new system. The instruction specifies executing at least 30 operations and flags that project adaptation may be necessary due to the different system structure and type.

Key points from the directive:
- New machine with root project at `/root`
- Load THIS project's knowledge first before any other work
- Execute a minimum of 30 operations
- Adaptation of the project may be needed (possibility flag, not decision)

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | **Title** | New Machine Context Load |
> | **Date** | 2026-05-04 |
> | **Type** | Operator directive note |
> | **File** | `raw/notes/2026-05-04-new-machine-context-load.md` |
> | **Ingested** | 2026-05-04 |

## Context

This directive appears early in the session log sequence (2026-05), following the foundational directives of April 2026 and preceding detailed operational directives about rules files, ccstatusline modules, and Suricata/PolarProxy ordering.

The directive reflects a common scenario: when deploying sovereign OS or similar tooling to a new machine, the existing project structure and knowledge must be loaded into context before proceeding with any new work. This prevents the AI from operating with incomplete or incorrect assumptions about the project's state and conventions.

## Key Insights

- **Sequencing is critical**: The directive explicitly states "but first we need to load into context this project knowledge" — establishing a clear workflow priority
- **Minimum operation count**: "30+ Operations go" sets an expectation for thorough execution rather than probing or minimal action
- **Adaptation flag**: "we might need to adapt this project itself too since its a new system structure and type" is presented as a possibility, not a decision — the directive authorizes investigation but not unilateral changes
- **Sacrosanct language**: The directive preserves the operator's exact phrasing, including qualifiers like "might need" which preserve the distinction between possibility and certainty

## Relationships

| Related Page | Relationship |
|--------------|--------------|
| [[src-2026-04-08-user-directive-ingestion-queue|User Directive — 2026-04-08 — Ingestion Queue & Strategy]] | Earlier directive establishing ingestion queue methodology |
| [[src-2026-04-08-user-directive-context-mode-source|User Directive — 2026-04-08 — Context Mode Source]] | Related context-loading directive from the same April 2026 set |
| [[src-2026-04-08-user-directive-continuous-evolution-loop|User Directive — 2026-04-08 — Continuous Evolution Loop]] | The loop that context loading feeds into |
| [[ingestion-queue]] | Priority-based ordering of what to load into context |
| [[session-startup]] | SessionStart procedure that includes `.venv/bin/python -m tools.gateway orient` |

## See Also

- [[ingestion-queue]] — Priority-based ordering of ingestion candidates
- [[continuous-evolution-loop]] — The principle of steady, incremental progress driven by identified need
- [[src-2026-04-08-user-directive-context-mode-source|User Directive — 2026-04-08 — Context Mode Source]] — Related context-loading directive
- [[session-startup]] — SessionStart procedure that includes context orientation

---

<!-- project: path:/home/jfortin/devops-solutions-information-hub -->

## Backlinks

[[src-2026-04-08-user-directive-ingestion-queue|User Directive — 2026-04-08 — Ingestion Queue & Strategy]]
[[src-2026-05-05-rules-files-and-ccstatusline-module-directive|Operator Directive — 2026-05-05 — Rules Files and ccstatusline Module]]
[[src-2026-05-05-blockers-channel-progress-tracker-decisions-logbook-tools-mcp-discipline|Operator Directive — 2026-05-05 — Blockers Channel Progress Tracker]]
