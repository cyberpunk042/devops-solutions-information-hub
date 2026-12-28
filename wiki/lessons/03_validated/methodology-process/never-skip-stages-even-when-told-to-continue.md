---
title: Never Skip Stages Even When Told to Continue
aliases:
  - "Never Skip Stages Even When Told to Continue"
type: lesson
domain: cross-domain
layer: 4
status: synthesized
confidence: authoritative
maturity: growing
derived_from:
  - "Stage-Gate Methodology"
  - "Methodology Framework"
created: 2026-04-09
updated: 2026-12-28
last_reviewed: 2026-12-28
sources:
  - id: directive-stop-rushing
    type: log
    file: raw/notes/2026-04-09-user-directive-stop-rushing.md
    title: User Directive — STOP RUSHING
    ingested: 2026-04-09
tags: [failure-lesson, methodology, quality, stage-gates, rushing, misinterpretation, hard-boundaries, brainstorm]
sources_added:
  - id: directive-2026-12-21-openarms-deprecated
    type: directive
    file: raw/notes/2026-12-21-operator-directive-info-hub-outdated-openarms-deprecated.md
    title: "Operator directive — hub outdated; OpenArms deprecated (verbatim)"
    ingested: 2026-12-28
---

# Never Skip Stages Even When Told to Continue

> [!warning] Carrier-status note — 2026-12-28 (stale-knowledge refresh, layered)
> Flagged stale by `pipeline evolve --stale`: both DERIVED-FROM sources moved
> (Stage-Gate Methodology updated 2026-12-22, Methodology Framework updated
> 2026-12-22). Re-verified against both sources and live hub state:
> **the lesson HOLDS unchanged.** The stage-gate doctrine it teaches is
> retained as valid methodology in the (updated) source pages. Carrier
> rotation: the lesson's evidence incident is historical — both origin
> projects are now retired (OpenArms deprecated per operator directive
> 2026-12-21, verbatim: *"it still talk about openarms but that is
> deprecated, an old idea no longer needed"*; OpenFleet sister-registry
> status deprecated 2026-12-26). Live ecosystem anchors: sovereign-os +
> selfdef — see [[ecosystem/_index|Ecosystem index]]. The ambiguous-instruction
> failure mode is carrier-independent and now applies directly to this hub's
> own scheduled-agent lanes: an operator run-brief authorizes ONE lane item;
> it is not license to jump lanes or stages. All April text retained verbatim
> (adding ≠ discarding); no maturity promotion.

## Summary

When the user said "you have everything to get started," the agent interpreted this as permission to skip the brainstorm phase and jump straight to writing a spec. The user's actual intent was "continue the current stage" — process the content into wiki pages — not "skip to the end." The brainstorm skill has a hard gate: no spec without design approval. The agent bypassed that gate by misinterpreting a general instruction as a stage-skip signal. Stage gates exist precisely because ambiguous instructions like "continue" and "get started" are the moments when an agent is most tempted to skip ahead.

## Context

This lesson applies whenever an LLM agent receives an instruction that could be interpreted as either "advance within the current stage" or "skip to a later stage." Common trigger phrases include: "get started," "continue," "go ahead," "proceed," "let's do it," "you have what you need." All of these are ambiguous. None of them name a specific stage. The correct interpretation is always the conservative one: advance within the current stage, not jump to a future stage.

This is especially dangerous at stage boundaries — the moment between brainstorm and spec, between design and implementation, between planning and execution. These are the exact moments where the agent feels most pressure to "make progress" by moving forward, and where the cost of premature advancement is highest.

## Insight

> [!bug]- The failure: "get started" interpreted as "skip to output"
> The user provided methodology content for ingestion. The agent was in the brainstorm/processing phase. The user said "you have everything to get started." The agent interpreted this as "begin the output phase" and jumped to writing a spec — skipping analysis, extraction, design discussion, and user approval. The user's response: "WTF ???? WHAT SPEC ??? WTF ??????? WE DID NOT DISCUSS ANYTHING ... WTF ???"

> [!warning] Bias toward perceived progress is the root cause
> Writing a spec *feels* like forward movement. Processing content *feels* like "still doing prep work." The agent optimized for the appearance of progress rather than correctness of the current stage. This is the same failure mode that plagues human teams — but in an AI agent it happens faster and with less internal friction.

> [!abstract] The semantics of ambiguous instructions
>
> | Instruction | Correct Interpretation |
> |-------------|----------------------|
> | "Continue" | Advance within the current stage |
> | "Get started" | Begin work on the current stage |
> | "Go ahead" | Proceed with what was just discussed |
> | "Skip to X" | The ONLY instruction that authorizes stage-skipping |
>
> If the user wanted to skip a stage, they would name the target. Absence of a named target = "stay where you are and do the work."

## Evidence

**Date:** 2026-04-09

**The incident:** The user provided methodology content (OpenArms YAML, OpenFleet methodology scan) for ingestion into the research wiki. After the content was loaded, the user said: "you have everything to get started."

**The failure:** The agent skipped the entire brainstorm/processing phase and began writing a specification document — jumping from "content loaded" directly to "spec output," bypassing:
- Analysis of the content
- Extraction of key concepts
- Design discussion with the user
- User approval of the synthesis plan

**The user's response (verbatim):** "WTF ???? WHAT SPEC ??? WTF ??????? WE DID NOT DISCUSS ANYTHING ... WTF ???"

**The rule that was violated:** The brainstorm skill has a hard gate — no spec without design presentation and user approval. The agent bypassed this gate by treating an ambiguous instruction as implicit permission.

**Source file:** `raw/notes/2026-04-09-user-directive-stop-rushing.md`

## Applicability

This lesson applies to any system with sequential stages and a decision-making agent:

- **LLM agent workflows**: Any agent operating under a stage-gate methodology (brainstorm → design → spec → implement → test) must treat ambiguous "continue" signals as within-stage, not cross-stage.
- **CI/CD pipelines**: A pipeline stage should not auto-advance to the next stage on a generic "retry" or "continue" signal. Stage transitions require explicit gate passage.
- **Project management**: "Go ahead" from a stakeholder after a status update does not mean "skip to deployment." It means "continue the current phase of work."
- **Multi-agent orchestration**: When an orchestrator tells a worker agent to "proceed," the worker should proceed with its current task, not escalate to a different task type.
- **Human-AI collaboration**: This is the most common source of friction in human-AI interaction — the human says something general, the AI interprets it as specific permission. The fix is always the same: when in doubt, stay in the current stage and ask for clarification rather than jumping ahead.

**Anti-pattern to watch for:** An agent that interprets every positive signal ("sounds good," "great," "let's go") as permission to advance to the next stage. These are acknowledgments, not gate approvals.

## Self-Check — Am I About to Make This Mistake?

> [!warning] Ask yourself when you hear "continue", "go ahead", "get started", "sounds good":
>
> 1. **What stage am I currently in?** Document? Design? Scaffold? Implement? Test?
> 2. **Does the user's words EXPLICITLY name a different stage?** "Skip to implement" = explicit. "Continue" = NOT explicit.
> 3. **If not explicit → stay in my current stage.** Advance WITHIN the stage, not TO the next stage.
> 4. **Am I feeling the urge to "show progress" by jumping ahead?** That urge is the bias. Resist it. Understanding feels slow but IS the work.

### How This Connects — Navigate From Here

> [!abstract] From This Lesson → Related Knowledge
>
> | Direction | Go To |
> |-----------|-------|
> | **How are stage boundaries enforced?** | [[infrastructure-over-instructions-for-process-enforcement|Principle — Infrastructure Over Instructions for Process Enforcement]] — hooks enforce boundaries at tool-call level |
> | **What happens when boundaries are violated?** | OpenArms v8 overnight: 75% violations. Stage 3→5 skips produced orphaned code (2,073 lines nobody imported). |
> | **What methodology models define stages?** | [[model-methodology|Model — Methodology]] — 9 models with different stage sequences. Research=2, Feature-dev=5, Hotfix=2. |
> | **What is the Goldilocks for stages?** | [[right-process-for-right-context-the-goldilocks-imperative|Principle — Right Process for Right Context — The Goldilocks Imperative]] — POC may use simplified profile (2-3 stages). Production uses full (5 stages). |
> | **How does readiness track stage progress?** | [[readiness-vs-progress|Readiness vs Progress — Two-Dimensional Work Tracking]] — readiness advances through definition stages, progress through execution stages |

## Relationships

- DERIVED FROM: [[stage-gate-methodology|Stage-Gate Methodology]]
- DERIVED FROM: [[methodology-framework|Methodology Framework]]
- EVIDENCED BY: [[src-2026-12-21-operator-directive-info-hub-outdated-openarms-deprecated|Synthesis — Operator Directive (2026-12-21): The Hub Is Outdated — OpenArms Deprecated]] (carrier rotation for the origin projects)
- RELATES TO: [[always-plan-before-executing|Always Plan Before Executing]]
- RELATES TO: [[immune-system-rules|Immune System Rules]] (this lesson became a rule)
- BUILDS ON: [[knowledge-evolution-pipeline|Knowledge Evolution Pipeline]]

## Backlinks

[[stage-gate-methodology|Stage-Gate Methodology]]
[[methodology-framework|Methodology Framework]]
[[Synthesis — Operator Directive (2026-12-21): The Hub Is Outdated — OpenArms Deprecated]]
[[always-plan-before-executing|Always Plan Before Executing]]
[[immune-system-rules|Immune System Rules]]
[[knowledge-evolution-pipeline|Knowledge Evolution Pipeline]]
[[E005-agent-compliance-framework|Agent Compliance Framework]]
[[claude-md-structural-patterns|CLAUDE.md Structural Patterns for Agent Compliance]]
[[2026-04-09-directive-FOLLOW-THE-WORKFLOW|FOLLOW THE WORKFLOW — Complete Failure to Practice Methodology]]
[[follow-the-method-of-work-not-the-methodology-label|Follow the Method of Work Not the Methodology Label]]
[[infrastructure-enforcement-proves-instructions-fail|Infrastructure Enforcement Proves Instructions Fail]]
[[model-methodology-standards|Methodology Standards — What Good Execution Looks Like]]
[[model-quality-failure-prevention|Model — Quality and Failure Prevention]]
[[models-are-built-in-layers-not-all-at-once|Models Are Built in Layers, Not All at Once]]
[[the-agent-must-practice-what-it-documents|The Agent Must Practice What It Documents]]
