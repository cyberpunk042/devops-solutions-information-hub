---
title: Three Permission Modes (Think / Edit / Act) — Operator-Selected AI Authority Tiers
type: source-synthesis
domain: backend-ai-platform-python
layer: 5
status: synthesized
confidence: high
maturity: seed
created: 2026-12-17
updated: 2026-12-17
sources:
- id: src-three-permission-modes-think-edit-act
  file: raw/articles/from-aicp/patterns/01_drafts/three-permission-modes-think-edit-act.md
  type: raw
  description: AICP pattern synthesis source
tags:
- pattern
- modes
- permission
- authority
- aicp
- backend-ai-platform-python
- transferable
- principle
---

# Three Permission Modes (Think / Edit / Act) — Operator-Selected AI Authority Tiers

## Summary

A robust AI orchestration platform exposes **three tiers of authority** that the operator selects per session: **Think** (the AI may read, analyze, and plan — but cannot edit files or execute commands), **Edit** (the AI may modify files in a controlled scope and produce patches/diffs — but cannot execute commands), **Act** (the AI may run commands, workflows, and tools — highest power, most controlled). The pattern is operator-controlled, mechanically enforced (not just instructionally), and tier-shifting between modes is an explicit operation.

## Ingested source

[[raw/articles/from-aicp/patterns/01_drafts/three-permission-modes-think-edit-act.md]]

## Synthesis notes

This page synthesizes the AICP pattern document on three permission modes. Key synthesis points:

- **Mechanical enforcement, not instructional** — Instructions alone achieve ~25% compliance; runtime checks achieve ~98%.
- **Tier transitions are explicit operations** — the operator EXPLICITLY changes mode; the AI does not self-promote.
- **Per-tier backend coupling** is a profile choice (e.g., `force_cloud_modes: [edit, act]` routes Edit + Act to Claude).
- **Modes COMPOSE with stage gates** — modes are session-level authority; stages are task-level scope.

## Key Insights

- **Mechanical enforcement, not instructional** — Instructions alone achieve ~25% compliance; runtime checks achieve ~98%
- **Tier transitions are explicit operations** — the operator EXPLICITLY changes mode; the AI does not self-promote
- **Per-tier backend coupling** is a profile choice (e.g., `force_cloud_modes: [edit, act]` routes Edit + Act to Claude)
- **Modes COMPOSE with stage gates** — modes are session-level authority; stages are task-level scope

## Relationships


## See also

- [[src-localai-over-ollama-vllm-for-multi-model-orchestration.md]]
- [[src-4-tier-router-with-profiles-over-hardcoded-routing.md]]
- [[src-skills-as-primary-extension-pattern.md]]
- [[src-profile-as-coordination-bundle.md]]
- [[src-single-active-backend-with-lru-eviction.md]]
- [[src-aicp-active-state-mechanism-for-hooks.md]]
- [[src-asymmetric-kv-cache-quantization-q4-keys-q2-values.md]]
- [[src-pretooluse-hooks-layered-approach.md]]
- [[src-qwen3-8b-as-main-reasoning-model.md]]
- [[src-per-backend-circuit-breaker-with-failover-chain.md]]
- [[src-per-day-jsonl-dlq-with-retry-budget.md]]
