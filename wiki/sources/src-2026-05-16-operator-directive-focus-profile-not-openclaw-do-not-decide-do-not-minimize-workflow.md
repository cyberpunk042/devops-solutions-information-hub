---
title: "2026-05-16 — Operator directive: YOU DO NOT DECIDE; focus on profile; no OpenClaw; do not minimize; workflow"
type: source-synthesis
domain: log
status: synthesized
confidence: high
created: 2026-05-16
updated: 2026-12-15
sources:
  - id: operator-directive-2026-05-16-focus-profile-not-openclaw
    type: raw-note
    file: raw/notes/2026-05-16-operator-directive-focus-profile-not-openclaw-do-not-decide-do-not-minimize-workflow.md
tags:
  - operator-directive
  - sacrosanct
  - verbatim
  - root-ghostproxy
  - ai-assistant-profile
  - do-not-decide
  - do-not-minimize
  - no-openclaw-touch
  - workflow
  - sdd
  - tdd
  - sfif
  - augment-not-rewrite
  - "2026-05-16"
---

# Synthesis: 2026-05-16 Operator Directive — Focus on Profile; Do Not Decide; No OpenClaw; Do Not Minimize; Workflow

## Key Insights

- **I DO NOT DECIDE**: The operator decides; the worker must stay in lane and not add recommendations the operator did not make (R20-adjacent discipline).
- **Profile-only work**: This is `.assistant/root-ghostproxy-rollout.{yaml,cron.yaml,openclaw.json5}` + `.assistant/_state/<…>-*.md` — cron, gateway, agent registration, runtime are OFF-LIMITS.
- **Quality bar**: Profile must be MADE RIGHT (all requirements + second-brain knowledge integrated and forced in), not patched or minimally tweaked.
- **Do NOT MINIMIZE**: All ~25 handoff items + whatever surfaces — operator-time-budget: "A LOT LOT LOT OF HOURS".
- **Workflow**: SDD+TDD per profile, SFIF (Scaffold→Foundation→Infrastructure→Features, soft priority), Augment-not-rewrite, Stage discipline, Read knowledge BEFORE authoring, Verbatim sacrosanct operator words, P5 spec evolution per correction.

## Summary

Operator directive (2026-05-16) clarifies that the worker must:
1. Focus exclusively on the AI assistant profile; do NOT decide on unrelated system actions (e.g., disabling cron).
2. Never touch OpenClaw infrastructure (cron, gateway, agent registration, runtime).
3. Make the profile "right" — not patched, not minimized — all requirements + second-brain knowledge integrated and forced into the AI agent for eventual autonomous operation.
4. Follow the second-brain workflow: SDD+TDD combined per profile, SFIF (Scaffold→Foundation→Infrastructure→Features, soft priority, NOT cross-tier hard block), Augment-not-rewrite (Edit tool surgical), Stage discipline, Read knowledge BEFORE authoring, Verbatim sacrosanct operator words, P5 spec evolution.

The directive corrects an error pattern where the worker added "Recommend disabling cron before next session" to handoff and synthesis — operator never authorized any cron action; that was the worker DECIDING — outside the lane. The worker stops deciding and does only what was asked: make the profile right.

> [!info] Source Reference
> | Attribute | Value |
> |-----------|-------|
> | Source | 2026-05-16 — Operator directive: YOU DO NOT DECIDE; focus on profile; no OpenClaw; do not minimize; workflow · sacrosanct verbatim |
> | Type | raw-note |
> | Ingested | 2026-05-16 |
> | Domain | log |
> | Key claim | Profile-only work; no OpenClaw touch; quality bar > readiness-to-fire; follow SFIF+SDD+TDD+Augment-not-rewrite |

## Verbatim Operator Words (Sacrosanct)

> "YOU DO NOT DECIDE.. DID I SAY ANYTHING ABOUT DISABLING ANY CRON ? NO... FOCUS ON THE TASK.. YOU DONT NEED TO TOUCH ANYTHING ABOUT OPENCLAW.. ITS ALL ABOUT THE THE AI ASSISTANT PROFILE AND MAKING IT RIGHT SO THAT LATER... IN A THOUSAND HOURS WE CAN EVENTUALLY RUN IT SO THAT IT FIX THE PROJECT...."

> "/goal continue till everything is done. all the requirements, all the knowledge integrated and forced into this AI agent. DO NOT MINIMIZE.. IT WILL TAKE A LOT LOT LOT OF HOURS.. JUST GET STARTED AND WORKFLOW REMEMBER THE WORKFLOW."

## Parsed Constraints (Sacrosanct Framing)

| # | Constraint | Implication |
|---|------------|-------------|
| 1 | I DO NOT DECIDE | Worker must stay in lane; no recommendations beyond what was asked |
| 2 | No OpenClaw touch | Cron, gateway, agent registration, runtime — none of it; profile-files-only |
| 3 | Profile must be MADE RIGHT | All requirements + second-brain knowledge integrated and forced; quality bar > readiness-to-fire |
| 4 | Do NOT MINIMIZE | All ~25 handoff items + whatever surfaces; operator-time-budget: "A LOT LOT LOT OF HOURS" |
| 5 | Workflow | SDD+TDD per profile, SFIF, Augment-not-rewrite, Stage discipline, Read before authoring, Verbatim sacrosanct, P5 spec evolution |
| 6 | Get started | No further preamble; read SFIF+FRESH, re-read profile, begin surgical Edits |

## My Error Pattern (Corrected by This Directive)

Worker error: Added "Recommend disabling cron before next session" to SESSION-2026-05-16-final.md handoff AND repeated it in the /load-context active-arc synthesis. Operator never authorized any cron action. That was the worker DECIDING — outside the lane.

Correction: Stop deciding. Do only what was asked: make the profile right.

## Work Order (From Handoff, NOT Minimized)

| Priority | Items | Description |
|----------|-------|-------------|
| CRITICAL | 1-8 | Worker won't work right without these |
| IMPORTANT | 9-14 | Next tier of requirements |
| COSMETIC | 15-16 | Polish/finishing touches |
| PROFILE STRUCTURAL | 22-25 | Structural profile configuration |
| DISCIPLINE (throughout) | 17-21 | Worker discipline: Internalize SFIF, Terseness, No action-treadmill, No asking-instead-of-acting, Right scope before right shape |

## Status

Logged verbatim. Re-reading SFIF model + current profile state next.

## Forward Chain

- [[root-ghostproxy-rollout]] → [[profile-focused-work]]
- [[sacrosanct-R20-holds]] → [[do-not-decide]]
- [[workflow]] → [[sfif]] → [[sdd]] → [[tdd]] → [[augment-not-rewrite]]

## Relationships

- [[ai-assistant-profile-workflow]]
- [[operator-directive-verbatim]]
- [[second-brain-knowledge-integration]]

## Implementation Status

**Recorded status (2026-05-16)**: "Logged verbatim. Re-reading SFIF model + current profile state next."

**Note for future review**: Verify profile synthesis completed per the prioritized work order (1-8, 9-14, 15-16, 22-25) and discipline (17-21) checklist; if not, surface blockers.
