---
title: 'Decision: Qwen3-8B as AICP''s main reasoning model (over Hermes-7B, CodeLlama-7B, Gemma-3 4B)'
type: source-synthesis
domain: backend-ai-platform-python
layer: 6
status: synthesized
confidence: high
maturity: seed
created: 2026-12-17
updated: 2026-12-17
sources:
- id: src-qwen3-8b-as-main-reasoning-model
  file: raw/articles/from-aicp/decisions/01_drafts/qwen3-8b-as-main-reasoning-model.md
  type: raw
  description: AICP decision synthesis source
tags:
- decision
- qwen3
- model
- reasoning
- aicp
- backend-ai-platform-python
- transferable
- pattern
---

# Decision: Qwen3-8B as AICP's main reasoning model (over Hermes-7B, CodeLlama-7B, Gemma-3 4B)

## Summary

AICP routes general-purpose reasoning, code analysis, and tool-calling workloads to **Qwen3-8B** by default — set as the primary backend in `config/profiles/default.yaml`, configured in `config/models/qwen3-8b.yaml` (4.9GB GGUF, 6GB+ VRAM, native tool calling, "thinking mode" for chain-of-reasoning, 119-language coverage). Smaller and weaker models considered (Hermes-2-Pro-Mistral 7B, CodeLlama 7B, Gemma 4 E4B at 5GB, Phi-2 2.7B for CPU fallback) trade off on different axes; Qwen3-8B wins for AICP because it's the only 7-8B-class model that simultaneously: (a) fits the 8GB single-GPU baseline, (b) supports thinking mode for harder reasoning tasks via a single config flag, (c) ships native tool-calling (no prompt-template hacks), (d) has 119-language coverage useful for multilingual fleet operations.

## Ingested source

[[raw/articles/from-aicp/decisions/01_drafts/qwen3-8b-as-main-reasoning-model.md]]

## Synthesis notes

This page synthesizes the AICP decision document on Qwen3-8B as the main reasoning model. Key synthesis points:

- **Thinking mode + tool-calling** are config flags, not prompt hacks — no template engineering needed.
- **8B fits 8GB → 19GB hardware** comfortably with the single-active-backend pattern.
- **119-language coverage** is operationally useful for multilingual fleet operations.
- The **fast variant** (`qwen3-8b-fast`) covers latency-sensitive workloads without changing the default.

## Key Insights

- **Thinking mode + tool-calling** are config flags, not prompt hacks — no template engineering needed
- **8B fits 8GB → 19GB hardware** comfortably with the single-active-backend pattern
- **119-language coverage** is operationally useful for multilingual fleet operations
- The **fast variant** (`qwen3-8b-fast`) covers latency-sensitive workloads without changing the default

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
- [[src-pretooluse-hooks-layered-approach.md]]
- [[src-qwen3-8b-as-main-reasoning-model.md]]
- [[src-per-backend-circuit-breaker-with-failover-chain.md]]
- [[src-per-day-jsonl-dlq-with-retry-budget.md]]
