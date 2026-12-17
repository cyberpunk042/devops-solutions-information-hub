---
title: "Operator Directive — 2026-05-05 — .claudeignore Purpose + Modes Architecture"
type: source-synthesis
domain: cross-domain
status: synthesized
confidence: high
created: 2026-05-05
updated: 2026-12-15
sources:
  - id: 2026-05-05-claudeignore-purpose-and-modes-architecture-directive
    type: note
    file: raw/notes/2026-05-05-claudeignore-purpose-and-modes-architecture-directive.md
tags:
  - operator-directive
  - claudeignore
  - modes
  - pm-scrum-master-mode
  - devops-architect-mode
  - dual-expert-mode
  - loop-sequences
  - 2026-05-05
---

> [!abstract] Summary
> This operator directive from 2026-05-05 corrects a misinterpretation of `.claudeignore` and introduces the three-agent-modes architecture (PM Scrum Master Mode, DevOps Architect Mode, Dual Expert Mode). Modes are personas for ACTION—not just survey—and enable `/loop` sequences per mode. The directive grants permission for parallel work while deferring full modes implementation to future development.

> [!info] Reference Card
> - **Directive Date:** 2026-05-05
> - **Type:** Operator directive — .claudeignore correction + modes architecture
> - **Scope:** File-exclusion mechanism clarification, three-mode persona system, mode-triggered /loop sequences, parallel-work permission
> - **Key Requirement:** .claudeignore has a specific purpose distinct from permissions.deny; modes enable different work loops; do not over-design modes now

## Summary

The directive has two distinct parts:

1. **`.claudeignore` correction** — The operator had been researching broader "how to exclude files from Claude" but `.claudeignore` is a specific file with a specific purpose, distinct from `permissions.deny` / `respectGitignore` / sandbox. The agent must research SPECIFICALLY what `.claudeignore` IS and does.

2. **Modes architecture introduction** — Three modes are named: **PM Scrum Master Mode**, **DevOps Architect Mode**, and **Dual Expert Mode** (PM + DevOps both active). Modes are personas layered above Identity + Methodology + Hard rules. Each mode enables a specific `/loop` sequence (or sequence group). Mode is the GATE; `/loop` is the TRIGGER; sequence/group is the WHAT.

The directive explicitly defers full implementation: "we will... invent modes" and "we will when those mode are enabled" describes future work, not immediate implementation. The agent may infer mode design principles but should capture in backlog rather than over-implement.

## Verbatim Operator Words (Sacrosanct)

> "i was talking about the .claudeignore file... it serves another purpose... we will also invent modes and we will have the PM Scrum Master Mode and the DevOps Software Engineer & Architect expert mode and the Dual Expert mode and we will when those mode are enabled allow be to trigger with a /loop a desired sequence or group of sequence. You can also continue and do your 1 and 2 when appropriate. if you need more explanations about the modes just ask me questions but I think you can infer for what I said and the fact that you can even create agent ro sub-agent profiles and different other pieces and brain pieces."

## What Counts as "Work" Within a Mode

From the same directive's companion (2026-05-05 modes-are-for-doing-work directive), modes enable work between cycles. In this mode context, work includes:

- Defining docs
- Defining specs
- Defining requirements
- Preparing tasks
- Advancing architecture
- Planning
- Information about blockers
- Questions, answers, solutions, options, suggestions

## Inferred Mode Behavior

### About modes

A mode is a higher-level persona/operating-context for the agent, layered above:
- Identity (type, group, scale, etc.)
- Methodology (which model, which stage)
- Hard rules (sacrosanct quoting, no fabrication, etc.)

Mode injects:
- A persona (PM-vs-engineer-vs-both lens)
- A specific work-loop pattern (different /loop sequences per mode)
- Possibly: different subset of brain files prioritized
- Possibly: different sub-agent profiles enabled

### About PM Scrum Master Mode

Likely scope:
- Backlog grooming, task surfacing, decision-tracking
- Methodology-stage coordination
- Status reports, burndown thinking
- Risks, blockers, dependencies
- Communicates per-task readiness

### About DevOps Architect Mode

Likely scope:
- Code authoring, IaC scripting
- Architecture design (decisions, trade-offs)
- Hooks, integrations, vendor manifests
- Implementation work — when stages permit
- Technical correctness, test discipline

### About Dual Expert Mode

Both at once — switches lenses per question / per task. PM lens for backlog/methodology questions; engineer lens for implementation/architecture. Useful for solo operator + AI scenarios where there is no separate human PM and engineer.

### About /loop + modes

Mode is the GATE (operator opts in to mode = "I'm working in PM mode now"); /loop is the TRIGGER (operator activates a recurring or self-paced chain); sequence/group is the WHAT (the chain of commands to run per cron fire). Different modes pre-define different sequences.

Example: PM Scrum Master Mode + /loop → fires `/orient → /surface-decisions → /backlog-status` chain. DevOps Architect Mode + /loop → fires `/orient → /design-review → /implementation-progress` chain.

### About sub-agent profiles + brain pieces

The agent system can spawn sub-agents with specific subagent_type + frontmatter. Different sub-agent profiles (e.g., a `pm-scrum-master` sub-agent with its own CLAUDE.md-style spec, brain pieces, allowed tools) realize the modes operationally. Mode = "which sub-agent profile is active."

## Key Insights

> [!tip] .claudeignore has a specific purpose
> The directive corrects a misinterpretation: `.claudeignore` is a specific file with a specific purpose, distinct from `permissions.deny` / `respectGitignore` / sandbox. The agent must research SPECIFICALLY what `.claudeignore` IS and does.

> [!tip] Modes are personas for action, not survey-only
> The directive establishes that modes are PERSONAS for getting work done (per companion directive 2026-05-05-modes-are-for-doing-work-not-just-cycle-surveys). The /cycle command is the survey heartbeat; actual work happens BETWEEN cycles.

> [!tip] Mode-aware /loop sequences
> Different modes enable different /loop sequences. Mode is the gate; /loop is the trigger; sequence/group is the what. The directive does not require immediate implementation — it defines the future mechanism.

> [!warning] Do not over-design modes now
> The directive uses "we will... invent modes" and "we will when those mode are enabled" — these are future work. Capture in backlog, not implementation. The agent can infer design principles but should defer to operator confirmation.

> [!note] Permission for parallel work
> "You can also continue and do your 1 and 2 when appropriate" — explicit permission for parallel work (testing JSON additionalContext hooks, proposing permissions.deny additions) while this directive is logged.

## Action Plan (Operator's Explicit Next Steps)

1. Log this directive verbatim — **done** (this page).
2. Re-research `.claudeignore` specifically — what does it DO, what purpose does it serve?
3. Ask clarifying questions ONLY if inference would lead astray; otherwise proceed.
4. Test the JSON additionalContext hooks (operator point 1).
5. Propose permissions.deny additions (operator point 2).
6. Add a backlog entry capturing the modes architecture as a future module (likely M013 or higher).
7. Don't over-design modes now — operator said "we will... invent" and "we will when those mode are enabled" — these are future. Capture in backlog, not implementation.

## Relationships

| Related Page | Relationship |
|--------------|--------------|
| [[src-2026-05-05-modes-are-for-doing-work-not-just-cycle-surveys]] | Companion directive: modes enable ACTION, not just survey; cycle vs between-cycle distinction |
| [[src-2026-05-05-modes-implementation-and-second-brain-knowledge-registration-directive]] | Later directive gives modes implementation go-ahead |
| [[src-2026-05-05-loop-cron-lifecycle-policy-blockers-tools-and-bulletproof-mvp-directive]] | Parallel directive: loop/cron autonomous management policy |
| [[src-2026-05-16-operator-directive-focus-profile-not-openclaw-do-not-decide-do-not-minimize-workflow]] | Profile focus over runtime touches |
| [[ingestion-queue]] | Priority-based ordering of ingestion candidates |
| [[ecosystem-connections]] | How external references are linked and cross-referenced |

## See Also

- [[src-2026-05-05-modes-are-for-doing-work-not-just-cycle-surveys]] — Modes enable ACTION, not just survey
- [[src-2026-05-05-modes-implementation-and-second-brain-knowledge-registration-directive]] — Modes implementation go-ahead
- [[src-2026-05-05-loop-cron-lifecycle-policy-blockers-tools-and-bulletproof-mvp-directive]] — Loop/cron autonomous management policy
- [[src-2026-05-05-thorough-review-context-engineering-versatility-and-network-spec-note]] — Parallel thorough review directive

---

*Page synthesized from `raw/notes/2026-05-05-claudeignore-purpose-and-modes-architecture-directive.md` on 2026-12-15.*
