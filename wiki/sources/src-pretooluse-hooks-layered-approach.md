---
title: 'Decision: Layered PreToolUse hooks — universal R01-R04 baseline first, stage-gate enforcement later'
type: source-synthesis
domain: backend-ai-platform-python
layer: 6
status: synthesized
confidence: high
maturity: seed
created: 2026-12-17
updated: 2026-12-17
sources:
- id: src-pretooluse-hooks-layered-approach
  file: raw/articles/from-aicp/decisions/01_drafts/pretooluse-hooks-layered-approach.md
  type: raw
  description: AICP decision synthesis source
tags:
- decision
- hooks
- claude-code
- enforcement
- security
- aicp
- backend-ai-platform-python
- transferable
---

# Decision: Layered PreToolUse hooks — universal R01-R04 baseline first, stage-gate enforcement later

## Summary

AICP adds Claude Code PreToolUse hooks in TWO layers, shipped sequentially: **Layer A (NOW)** is a universal safety baseline (R01-R04 from claude-code-harness conventions: block `sudo`, `.git/` writes, `.env` writes, `--force` git operations) — these rules are STATELESS, requiring no task-state tracking, and apply to every Claude Code session in this repo. **Layer B (LATER)** is stage-gate enforcement (block `Write`/`Edit` to forbidden paths per the active task's `current_stage`) — STATEFUL, requires AICP's wiki/backlog/tasks/ to have live tasks with `current_stage` frontmatter that the hook can read. Layer A delivers the well-documented 60% → 98% compliance jump for safety-critical operations immediately. Layer B requires harness/state-mechanism design first; deferred to a future task.

## Ingested source

[[raw/articles/from-aicp/decisions/01_drafts/pretooluse-hooks-layered-approach.md]]

## Synthesis notes

This page synthesizes the AICP decision document on layered PreToolUse hooks. Key synthesis points:

- **Layer A (R01-R04)** blocks `sudo`, `.git/` writes, `.env` writes, and `--force` git pushes. Stateless, applies universally. Ships immediately.
- **Layer B (stage-gate)** blocks writes to forbidden paths per active task's `current_stage`. Stateful, requires live task-state tracking. Deferred to future task.
- **Compliance gap**: per Quality Standards, instructions alone get ~25% compliance, hooks get ~98%. Hooks close this gap for the universal-safety subset.

## Key Insights

- **Layer A (R01-R04)** blocks `sudo`, `.git/` writes, `.env` writes, and `--force` git pushes; Stateless, applies universally
- **Layer B (stage-gate)** blocks writes to forbidden paths per active task's `current_stage`; Stateful, requires live task-state tracking; deferred
- **Compliance gap**: per Quality Standards, instructions alone get ~25% compliance, hooks get ~98%

## Relationships


## See also

- [[src-localai-over-ollama-vllm-for-multi-model-orchestration.md]]
- [[src-4-tier-router-with-profiles-over-hardcoded-routing.md]]
- [[src-skills-as-primary-extension-pattern.md]]
- [[src-profile-as-coordination-bundle.md]]
- [[src-single-active-backend-with-lru-eviction.md]]
- [[src-three-permission-modes-think-edit-act.md]]
- [[src-aicp-active-state-mechanism-for-hooks.md]]
- [[src-asymmetric-kv-cache-quantization-q4-keys-q2-values.md]]
- [[src-qwen3-8b-as-main-reasoning-model.md]]
- [[src-per-backend-circuit-breaker-with-failover-chain.md]]
- [[src-per-day-jsonl-dlq-with-retry-budget.md]]
