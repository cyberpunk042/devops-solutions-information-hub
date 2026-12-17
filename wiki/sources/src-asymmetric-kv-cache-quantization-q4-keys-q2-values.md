---
title: 'Decision: Asymmetric KV cache quantization (q4_0 keys + q2_K values) for Qwen3 models'
type: source-synthesis
domain: backend-ai-platform-python
layer: 6
status: synthesized
confidence: high
maturity: seed
created: 2026-12-17
updated: 2026-12-17
sources:
- id: src-asymmetric-kv-cache-quantization-q4-keys-q2-values
  file: raw/articles/from-aicp/decisions/01_drafts/asymmetric-kv-cache-quantization-q4-keys-q2-values.md
  type: raw
  description: AICP decision synthesis source
tags:
- decision
- kv-cache
- quantization
- qwen3
- gpu
- vram
- dual-gpu
- aicp
- backend-ai-platform-python
- transferable
- pattern
---

# Decision: Asymmetric KV cache quantization (q4_0 keys + q2_K values) for Qwen3 models

## Summary

AICP's Qwen3 model configs use an **asymmetric KV cache quantization** scheme — `cache_type_k: q4_0` paired with `cache_type_v: q2_K` — instead of the symmetric defaults (uniform f16, q8_0, or q4_0). This choice exploits attention math asymmetry: keys in the softmax path benefit from higher precision (q4_0), while values in the linear projection path can tolerate more aggressive quantization (q2_K). Empirical validation: Qwen3-8B runs at 16K context on 8GB GPU (was 8K with symmetric q4_0); Qwen3-30B-A3B MoE fits on 19GB dual-GPU at 8K context (would not fit without this). The pattern is implemented via `cache_type_k: q4_0` and `cache_type_v: q2_K` in each Qwen3 model YAML.

## Ingested source

[[raw/articles/from-aicp/decisions/01_drafts/asymmetric-kv-cache-quantization-q4-keys-q2-values.md]]

## Synthesis notes

This page synthesizes the AICP decision document on KV cache quantization. Key synthesis points:

- **Attention math asymmetry** justifies different bit-widths for K and V: K propagates through softmax (multiplicative-then-exponential, small errors amplify); V propagates through a linear weighted sum (additive, errors dilute).
- **Operationally validated** on AICP's hardware: 16K context enabled on 8GB GPU for qwen3-8b; dual-GPU MoE profile (qwen3-30b-a3b) only runnable because KV compression saves ~4GB.
- **Reversal cost** is small (two YAML keys per model) but operationally visible: reverting drops qwen3-8b to 8K context; dual-GPU MoE becomes unloadable.

## Key Insights

- **Attention math asymmetry** justifies different bit-widths for K and V
- **Operationally validated** on AICP's hardware: 16K context enabled on 8GB GPU; dual-GPU MoE profile only runnable because KV compression saves ~4GB
- **Reversal cost** is small (two YAML keys per model) but operationally visible: reverting drops qwen3-8b to 8K context; dual-GPU MoE becomes unloadable

## Relationships


## See also

- [[src-localai-over-ollama-vllm-for-multi-model-orchestration.md]]
- [[src-4-tier-router-with-profiles-over-hardcoded-routing.md]]
- [[src-skills-as-primary-extension-pattern.md]]
- [[src-profile-as-coordination-bundle.md]]
- [[src-single-active-backend-with-lru-eviction.md]]
- [[src-three-permission-modes-think-edit-act.md]]
- [[src-aicp-active-state-mechanism-for-hooks.md]]
- [[src-pretooluse-hooks-layered-approach.md]]
- [[src-qwen3-8b-as-main-reasoning-model.md]]
- [[src-per-backend-circuit-breaker-with-failover-chain.md]]
- [[src-per-day-jsonl-dlq-with-retry-budget.md]]
