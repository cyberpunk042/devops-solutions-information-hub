---
title: "Synthesis — Operator Directive (2026-05-05): Modes Are for DOING Work, Not Just Cycle Surveys — the Cycle-vs-Between-Cycle Doctrine and the Named Surface-Without-Act Failure Mode"
aliases:
  - "Synthesis — Modes Are for Doing Work Directive"
  - "Operator Directive — Modes Are for DOING Work, Not Just Cycle Surveys"
type: source-synthesis
domain: cross-domain
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-19
updated: 2026-12-19
sources:
  - id: directive-2026-05-05-modes-are-for-doing-work
    type: directive
    file: raw/notes/2026-05-05-modes-are-for-doing-work-not-just-cycle-surveys.md
    title: "Operator directive — 2026-05-05 — modes are for doing work, not just cycle surveys"
    description: "Verbatim operator directive (captured inline by the root-ghostproxy test-session agent in /root/.claude/modes/dual-expert.md, formalized as sacrosanct primary source): modes are personas for ACTION; 'work' explicitly includes non-implementation work (docs, specs, requirements, tasks, architecture, planning, blockers, questions, answers, solutions, options, suggestions); /cycle is the survey heartbeat and the work happens BETWEEN cycles; names the surface-without-act failure mode (F-eval-12) and the NEXT-ACTION-list correction splitting operator-batch vs unilateral action."
    ingested: 2026-05-05
tags:
  - operator-directive
  - sacrosanct
  - verbatim
  - modes
  - doing-work
  - cycle-vs-between-cycle
  - surface-without-act-failure-mode
  - agent-modes
  - autopilot
  - source-synthesis
relationships:
  - verb: RELATES TO
    targets:
      - "[[agent-modes-three-mode-pattern-with-mode-aware-loop-cycles|Pattern — Agent Modes (Three-Mode: PM / Architect / Dual) with Mode-Aware /loop Cycles]]"
      - "[[cron-loop-management-pattern-self-governance-and-forward-anchored-stop-conditions|Pattern — Cron/Loop Management — Self-Governance and Forward-Anchored Stop Conditions]]"
  - verb: CONSTRAINS
    targets:
      - "[[agent-modes-three-mode-pattern-with-mode-aware-loop-cycles|Pattern — Agent Modes (Three-Mode: PM / Architect / Dual) with Mode-Aware /loop Cycles]]"
---

# Synthesis — Operator Directive (2026-05-05): Modes Are for DOING Work, Not Just Cycle Surveys

## Summary

This raw note formalizes a sacrosanct operator directive from 2026-05-05 — captured inline by the root-ghostproxy test-session agent in `/root/.claude/modes/dual-expert.md`'s "Cycle vs between-cycle action" section — correcting an implicit assumption that agent modes are read-only survey machines:

> "obviously if you are in a mode its to do work lol even when that work stop to defining docs or specs or requirements or preparing tasks or advancing architecture or planning or information about blocker and question and answers and solutions and options and suggestions"

The directive has three assertions plus one named failure mode:

1. **Modes exist for ACTION, not just survey.** The "obviously" and "lol" are rhetorical emphasis — the operator is correcting agent behavior, not announcing a discovery. Modes are PERSONAS for getting work done.
2. **"Work" is broad, not just code.** The operator enumerates what counts: defining docs, defining specs, defining requirements, preparing tasks, advancing architecture, planning, information about blockers, questions, answers, solutions, options, suggestions. All of these are work; the document/design/scaffold stages all produce them.
3. **Cycle vs between-cycle.** `/cycle` is the survey heartbeat (orient + scan + report). The actual work happens BETWEEN cycles. An agent that runs cycles but never works between them stalls progress.
4. **The named failure mode: surface-without-act** (surfaced as F-eval-12 self-critique by the test-session agent): *"agent in dual mode runs cycles, surfaces findings, but doesn't act on the unilateral subset → progress stalls → operator asks why nothing is happening."* The correction: each cycle ends with a NEXT-ACTION list split into **operator-batch** (surface for review) vs **unilateral** (agent works immediately).

Critically, the note's no-conflate guard preserves the boundary: the directive does **NOT** relax the PO approval boundary — large/destructive changes still need operator approval. It relaxes the opposite misreading: "agent shouldn't act unilaterally" does not mean the agent idles on the unilateral subset.

## Verbatim Operator Words (Sacrosanct)

> "obviously if you are in a mode its to do work lol even when that work stop to defining docs or specs or requirements or preparing tasks or advancing architecture or planning or information about blocker and question and answers and solutions and options and suggestions"

## Key Insights

> [!warning] Surface-without-act is the failure mode every autopilot loop must be audited against
> The directive names a precise anti-pattern for `/loop`-driven agent operation: cycles fire, findings accumulate, nothing is worked. For any mode-aware loop (the three-mode pattern's `/loop 30m /cycle` autopilot), the health check is not "did cycles run" but "did the between-cycle NEXT-ACTION unilateral list get worked." A green cycle log with an empty action history is the failure signature.

> [!tip] The NEXT-ACTION split is the operating contract
> Each cycle ends with a NEXT-ACTION list split two ways: operator-batch (surfaced for review) and unilateral (worked immediately). This converts the vague "be proactive" instruction into a mechanical end-of-cycle artifact, and it keeps the PO approval boundary intact — the unilateral subset is exactly what pre-approval permits.

> [!info] "Work" includes everything upstream of code
> The operator's enumeration (docs, specs, requirements, tasks, architecture, planning, blockers, questions, answers, solutions, options, suggestions) maps one-to-one onto the methodology's document/design/scaffold stage outputs. A mode that only acts during implement-stage work is misreading the directive; stage-appropriate action IS action.

### Relationship to the Agent Modes pattern

The directive is the behavioral law behind the [[agent-modes-three-mode-pattern-with-mode-aware-loop-cycles|three-mode pattern]] (same day, same test session): the pattern defines the mechanism (state file, mode brain pieces, `/cycle` dispatch, `/loop` autopilot), and this directive defines what the mechanism must produce — between-cycle work, not just cycle reports. The pattern page's four canonical goals ("drive development properly, easy + strong loop, adaptive, progress tracking") all presuppose action; surface-without-act fails goal 1 directly.

### Relationship to loop/cron governance

The directive complements the cron/loop-management pattern's stop-condition doctrine: forward-anchored stop conditions decide WHEN a loop ends; the modes-doing-work doctrine decides WHAT the loop must yield while running. Read together they prevent two distinct stalls — a loop that won't stop, and a loop that stops having done nothing.

## Open Questions

> [!question] Is surface-without-act detectable mechanically?
> The correction (NEXT-ACTION list with unilateral/operator-batch split) is a documentation discipline today. A lint could check that mode-aware loop sessions produce at least one unilateral action per N cycles, turning the failure mode from self-critique (F-eval-12) into an enforced gate. (Requires: a session-log schema that records cycle outputs and actions distinctly.)

## Relationships

- RELATES TO: [[agent-modes-three-mode-pattern-with-mode-aware-loop-cycles|Pattern — Agent Modes (Three-Mode) with Mode-Aware /loop Cycles]] — the mechanism this directive governs
- CONSTRAINS: [[agent-modes-three-mode-pattern-with-mode-aware-loop-cycles|Pattern — Agent Modes (Three-Mode) with Mode-Aware /loop Cycles]] — cycles must yield between-cycle work
- RELATES TO: [[cron-loop-management-pattern-self-governance-and-forward-anchored-stop-conditions|Pattern — Cron/Loop Management]] — stop conditions vs productivity are complementary loop doctrines

## Backlinks

[[Pattern — Agent Modes (Three-Mode) with Mode-Aware /loop Cycles]]
[[Pattern — Cron/Loop Management]]
