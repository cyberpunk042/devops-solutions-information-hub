---
title: "Operator Directive — 2026-05-05 — Modes Are for DOING Work, Not Just Cycle Surveys"
type: source-synthesis
domain: cross-domain
status: synthesized
confidence: high
created: 2026-05-05
updated: 2026-12-12
sources:
  - id: 2026-05-05-modes-are-for-doing-work-not-just-cycle-surveys
    type: note
    file: raw/notes/2026-05-05-modes-are-for-doing-work-not-just-cycle-surveys.md
tags:
  - operator-directive
  - modes
  - doing-work
  - cycle-vs-between-cycle
  - surface-without-act-failure-mode
  - 2026-05-05
---

> [!abstract] Summary
> This operator directive from 2026-05-05 establishes that modes are PERSONAS for ACTION, not just survey-only cycles. The /cycle command is the survey heartbeat; actual work happens BETWEEN cycles. The directive names the "surface-without-act" failure mode and specifies the unilateral subset an agent may act on without operator approval.

> [!info] Reference Card
> - **Directive Date:** 2026-05-05
> - **Type:** Operator directive — modes as action personas
> - **Scope:** Mode purpose, cycle vs between-cycle workflow, unilateral action boundaries
> - **Key Requirement:** Modes must drive work; cycle-only behavior triggers the surface-without-act failure mode

## Summary

The directive has two main assertions:

1. **Modes exist for ACTION, not just survey** — The "obviously" in the operator's quote emphasizes this was meant as obvious context, not as a new discovery. Modes are PERSONAS for getting work done. The "lol" is rhetorical emphasis correcting an implicit assumption.

2. **Cycle vs between-cycle distinction** — The /cycle command is the survey heartbeat (orient + scan + report). The actual work happens BETWEEN cycles. If an agent runs cycles but never works between them, progress stalls → this is the "surface-without-act" failure mode.

The directive clarifies that each cycle ends with a NEXT-ACTION list (split into operator-batch vs unilateral); the agent works the unilateral list immediately, surfaces operator-batch for review.

## Verbatim Operator Words (Sacrosanct)

> "obviously if you are in a mode its to do work lol even when that work stop to defining docs or specs or requirements or preparing tasks or advancing architecture or planning or information about blocker and question and answers and solutions and options and suggestions"

(Captured inline by the test session agent in `/root/.claude/modes/dual-expert.md`'s "Cycle vs between-cycle action" section. Formalized here as the sacrosanct primary source.)

## What Counts as "Work" Within a Mode

The operator explicitly names what counts as work (verbatim):
- Defining docs
- Defining specs
- Defining requirements
- Preparing tasks
- Advancing architecture
- Planning
- Information about blockers
- Questions
- Answers
- Solutions
- Options
- Suggestions

These are ALL work. Stages document/design/scaffold all produce these. The mode operates within the methodology stage, but modes ≠ idle survey-only.

## The "Surface-Without-Act" Failure Mode

The test session agent surfaced this anti-pattern as F-eval-12 self-critique:

> "Surface-without-act: agent in dual mode runs cycles, surfaces findings, but doesn't act on the unilateral subset → progress stalls → operator asks why nothing is happening."

**Correction:** Each cycle ends with a NEXT-ACTION list (split into operator-batch vs unilateral); the agent works the unilateral list immediately, surfaces operator-batch for review.

## Key Insights

> [!tip] Modes are personas for action, not survey-only
> The directive clarifies that modes are PERSONAS for getting work done. The "obviously" and "lol" emphasize this was meant as obvious context, not as a new discovery.

> [!tip] Cycle is heartbeat, between-cycle is work
> The /cycle command is the survey heartbeat (orient + scan + report). The actual work happens BETWEEN cycles. If an agent runs cycles but never works between them, progress stalls.

> [!warning] The surface-without-act failure mode
> An agent that runs cycles but never works on the unilateral subset triggers the surface-without-act failure mode → progress stalls → operator asks why nothing is happening.

> [!note] Unilateral vs operator-batch action
> Each cycle ends with a NEXT-ACTION list (split into operator-batch vs unilateral); the agent works the unilateral list immediately, surfaces operator-batch for review. The directive does NOT relax the PO approval boundary — large/destructive changes still need operator approval.

## Relationships

- **BUILDS ON:** [[src-2026-04-08-user-directive-context-mode-source]] — context mode determines how notes are interpreted
- **RELATES TO:** [[src-2026-05-05-modes-implementation-and-second-brain-knowledge-registration-directive]] — later directive gives modes implementation go-ahead
- **RELATES TO:** [[src-2026-05-16-operator-directive-focus-profile-not-openclaw-do-not-decide-do-not-minimize-workflow]] — profile focus over runtime touches
- **RELATES TO:** [[src-2026-05-16-operator-directive-why-rgp-not-working-on-200-plus-epics-tasks]] — later directive addresses similar workflow issues
- **RELATES TO:** [[src-2026-05-17-operator-recalibration-output-governance-not-operator-territory-agent-can-handle]] — output governance filter boundaries

## See Also

- [[src-2026-04-08-user-directive-context-mode-source]] — Context mode determines how notes are interpreted
- [[src-2026-05-05-modes-implementation-and-second-brain-knowledge-registration-directive]] — Modes implementation go-ahead directive
- [[src-2026-05-16-operator-directive-focus-profile-not-openclaw-do-not-decide-do-not-minimize-workflow]] — Profile focus over OpenClaw runtime
- [[src-2026-05-16-operator-directive-why-rgp-not-working-on-200-plus-epics-tasks]] — RGP not working on 200+ tasks

---

*Page synthesized from `raw/notes/2026-05-05-modes-are-for-doing-work-not-just-cycle-surveys.md` on 2026-12-12.*
