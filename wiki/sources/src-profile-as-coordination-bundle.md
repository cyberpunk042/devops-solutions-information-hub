---
title: Profile as Coordination Bundle
type: source-synthesis
domain: backend-ai-platform-python
layer: 5
status: synthesized
confidence: high
maturity: seed
created: 2026-12-17
updated: 2026-12-17
sources:
- id: src-profile-as-coordination-bundle
  file: raw/articles/from-aicp/patterns/01_drafts/profile-as-coordination-bundle.md
  type: raw
  description: AICP pattern synthesis source
tags:
- pattern
- profile
- coordination
- configuration
- aicp
- backend-ai-platform-python
---

# Profile as Coordination Bundle

## Summary

A **profile** is a single named handle that simultaneously coordinates settings across multiple subsystems whose tuning must move together. Switching profile (`make profile-use PROFILE=fast`) changes backends, router thresholds, RAG depth, budget, cache, timeouts, circuit breaker config, warmup config, DLQ config, metrics config, reports config, AND Docker environment vars in one atomic operation. The pattern works because the bundled settings have **shared meaning** — calling something "the fast profile" is more honest than asking the operator to tune 12 parameters consistently.

## Ingested source

[[raw/articles/from-aicp/patterns/01_drafts/profile-as-coordination-bundle.md]]

## Synthesis notes

This page synthesizes the AICP pattern document on profile as coordination bundle. Key synthesis points:

- **Atomic switch** — one command (`make profile-use`) changes all bundled settings at once. No intermediate state where some subsystems use the new setting and others don't.
- **Validation across subsystems** — `make profile-validate` checks coherence between bundled settings.
- **Inheritance with deep merge** — profiles `extends:` other profiles. `reliable extends default` means "everything from default, plus the reliability-specific overrides."

## Key Insights

- **Atomic switch** — one command (`make profile-use`) changes all bundled settings at once
- **Validation across subsystems** — `make profile-validate` checks coherence between bundled settings
- **Inheritance with deep merge** — profiles `extends:` other profiles

## Relationships


## See also

- [[src-localai-over-ollama-vllm-for-multi-model-orchestration.md]]
- [[src-4-tier-router-with-profiles-over-hardcoded-routing.md]]
- [[src-skills-as-primary-extension-pattern.md]]
- [[src-single-active-backend-with-lru-eviction.md]]
- [[src-three-permission-modes-think-edit-act.md]]
- [[src-aicp-active-state-mechanism-for-hooks.md]]
- [[src-asymmetric-kv-cache-quantization-q4-keys-q2-values.md]]
- [[src-pretooluse-hooks-layered-approach.md]]
- [[src-qwen3-8b-as-main-reasoning-model.md]]
- [[src-per-backend-circuit-breaker-with-failover-chain.md]]
- [[src-per-day-jsonl-dlq-with-retry-budget.md]]

## Backlinks

[[boilerplate-skill-anti-pattern-at-scale-47pct-aicps-78-ski|Boilerplate skill anti-pattern at scale: 47% of AICP's 78 skills are identical instruction dumps]]
[[4-tier-router-with-profiles-over-hardcoded-routing|Decision — 4-Tier Router with Configurable Profiles over Hardcoded Routing]]
[[aicp-active-state-mechanism-for-hooks|Decision — AICP Active-State Mechanism: `.aicp/state.yaml` Per-Repo with Git-Branch Fallback]]
[[localai-over-ollama-vllm-for-multi-model-orchestration|Decision — LocalAI v4.1.3 over Ollama / vLLM for multi-model orchestration under a VRAM constraint]]
[[src-from-aicp-decisions-localai-over-ollama-vllm-for-multi-model-orchestration|Decision: LocalAI v4.1.3 over Ollama / vLLM for multi-model orchestration under a VRAM constraint]]
[[src-per-backend-circuit-breaker-with-failover-chain|Per-Backend Three-State Circuit Breaker with Failover-Chain Integration]]
[[src-per-day-jsonl-dlq-with-retry-budget|Per-Day JSONL Dead-Letter Queue with Retry Budget and Status Tracking]]
[[src-single-active-backend-with-lru-eviction|Single-Active Backend with LRU Eviction]]
