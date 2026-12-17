---
title: '4-tier router with profiles over hardcoded routing'
type: source-synthesis
domain: backend-ai-platform-python
layer: 6
status: synthesized
confidence: high
maturity: seed
created: 2026-12-17
updated: 2026-12-17
sources:
- id: src-4-tier-router-with-profiles-over-hardcoded-routing
  file: raw/articles/from-aicp/decisions/01_drafts/4-tier-router-with-profiles-over-hardcoded-routing.md
  type: raw
  description: AICP decision synthesis source
tags:
- decision
- router
- profiles
- routing
- aicp
- backend-ai-platform-python
- transferable
- ecosystem
---

# 4-tier router with profiles over hardcoded routing

## Summary

AICP's router design favors **4-tier routing with profiles** over hardcoded backend assignments. The 4 tiers are: (1) default local runtime (LocalAI), (2) fallback local runtime (llama.cpp via Ollama), (3) cloud provider (Claude), (4) specialized tool backend (shell). Profiles bundle routing logic, per-tier limits, and runtime-specific env vars into per-profile YAML files, making hardware and usage scenarios configurable without code changes. Hardcoded routing would duplicate backend selection logic across the codebase and couple it to specific models or hardware. Profiles decouple configuration from code, enabling multiple deployment profiles (single GPU, dual GPU, CPU-only) to coexist.

## Ingested source

[[raw/articles/from-aicp/decisions/01_drafts/4-tier-router-with-profiles-over-hardcoded-routing.md]]

## Synthesis notes

This page synthesizes the AICP decision document on routing architecture. Key synthesis points:

- The **4-tier routing** design (default local → fallback local → cloud → tool) provides graceful degradation: if a local model is unavailable, the router falls back to the next tier instead of failing.
- **Profiles** (`config/profiles/*.yaml`) bundle routing logic, per-tier limits, and runtime-specific env vars
- The **single-active-backend pattern** (one GPU model at a time, swap on demand) is enforced per profile via `LOCALAI_MAX_ACTIVE_BACKENDS=3` and LRU eviction

## Key Insights

- **4-tier routing** design (default local → fallback local → cloud → tool) provides graceful degradation
- **Profiles** bundle routing logic, per-tier limits, and runtime-specific env vars into per-profile YAML files
- **Single-active-backend pattern** (one GPU model at a time, swap on demand) is enforced per profile
- **Per-profile configuration** enables multiple deployment profiles (single GPU, dual GPU, CPU-only) without code changes

## Relationships


## See also

- [[src-localai-over-ollama-vllm-for-multi-model-orchestration.md]]
- [[src-skills-as-primary-extension-pattern.md]]
- [[src-profile-as-coordination-bundle.md]]
- [[src-single-active-backend-with-lru-eviction.md]]
- [[src-three-permission-modes-think-edit-act.md]]
- [[src-aicp-active-state-mechanism-for-hooks.md]]
- [[src-asymmetric-kv-cache-quantization-q4-keys-q2-values.md]]
- [[src-pretooluse-hooks-layered-approach.md]]
- [[src-qwen3-8b-as-main-reasoning-model.md]]
- [[src-per-backend-circuit-breaker-with-failover-chain.md]]
- [[src-per-day-jsonl-dlq-with-retry-budget.md]]

## Backlinks

[[src-from-aicp-decisions-localai-over-ollama-vllm-for-multi-model-orchestration|Decision: LocalAI v4.1.3 over Ollama / vLLM for multi-model orchestration under a VRAM constraint]]
