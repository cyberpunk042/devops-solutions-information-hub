---
title: 'Decision: Asymmetric KV cache quantization (q4_0 keys + q2_K values) for Qwen3 models'
type: source-synthesis
domain: backend-ai-platform-python
status: draft
confidence: high
created: '2026-12-15'
updated: '2026-12-15'
sources:
- id: aicp-decisions-kv-cache
  type: raw
  file: raw/articles/from-aicp/decisions/01_drafts/asymmetric-kv-cache-quantization-q4-keys-q2-values.md
  description: Original decision draft — full context of asymmetric KV quantization for Qwen3 models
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

AICP's Qwen3 model configs use an **asymmetric KV cache quantization** scheme — `cache_type_k: q4_0` paired with `cache_type_v: q2_K` — instead of the symmetric defaults. This choice exploits a known asymmetry in attention math: keys participate in dot-product similarity (softmax over scaled dot-products) where small perturbations cascade through the softmax exponent, while values participate only in a final weighted sum (linear projection) where larger perturbations dilute additively. Concrete outcomes: Qwen3-8B runs at 16K context on 8GB GPU (was 8K with symmetric q4_0); Qwen3-30B-A3B MoE fits on 19GB dual-GPU baseline (would not fit at all without aggressive KV compression).

## Key Insights

- **Attention math asymmetry** — errors in keys propagate through softmax (exponential amplification); errors in values propagate additively; quantize aggressiveness accordingly.
- **VRAM-critical for dual-GPU MoE profile** — asymmetric KV is what makes the qwen3-30b-a3b profile runnable on 19GB total VRAM; without it, f16 KV alone exceeds available memory.
- **flash_attention compatibility** — llama.cpp accepts q4_0/q2_K as a known-good asymmetric pair; other combinations fall back to slower paths or raise errors.
- **Auto-tuner assumptions** — `aicp/core/gpu.py` `calculate_optimal_config()` assumes q4_0 K = 0.5MB/1K; changing this invalidates its VRAM math.
- **Operational quality tradeoff** — q4_0 on values degrades tool-calling fidelity; q2_K on values preserves fidelity while saving VRAM; q2_K on keys destroys attention quality.

## Decision

> [!success] Use `cache_type_k: q4_0` + `cache_type_v: q2_K` + `flash_attention: true` for all Qwen3 models.

| Model | cache_type_k | cache_type_v | context_size unlocked | VRAM saved vs symmetric f16 |
|-------|--------------|--------------|----------------------|------------------------------|
| qwen3-8b | q4_0 | q2_K | 16K (was 8K) | ~6x reduction in KV cache footprint |
| qwen3-8b-fast | q4_0 | q2_K | 16K | same — same model weights, different inference flags |
| qwen3-4b | q4_0 | q2_K | 16K (fits 4GB easily) | ~6x reduction |
| qwen3-30b-a3b | q4_0 | q2_K | 8K (only fit at all with this) | required for dual-GPU profile to be runnable |
| gemma4-* models | (Gemma-specific defaults — under evaluation) | — | — | tracked separately, may adopt same scheme |

The pattern is documented inline in each model YAML. New Qwen-family model YAMLs should copy this comment block.

## Alternatives (rejected)

- **Symmetric f16 KV** — VRAM cost prohibitive for AICP's hardware envelope; would exceed 19GB on dual-GPU profile.
- **Symmetric q8_0 KV** — still too expensive for 16K-context target on 8GB.
- **Symmetric q4_0 KV** — quality regressions visible in tool-calling output; q2_K on values preserves fidelity.
- **Symmetric q2_K KV** — keys at q2_K destroy attention quality; chain-of-reasoning collapses.
- **Disable KV quant + reduce context_size** — context length is more operationally valuable than KV precision-above-q4_0.

## Rationale

1. **Attention computation is `softmax(QK^T / sqrt(d)) · V`.** Key errors propagate exponentially; value errors dilute additively.
2. **Operationally validated** — `config/models/qwen3-8b.yaml` line 35 documents 16K context enabled by asymmetric KV.
3. **Dual-GPU MoE profile** — asymmetric KV reduces per-model VRAM footprint enough that qwen3-30b-a3b fits on 19GB.
4. **flash_attention compatibility** — llama.cpp accepts q4_0/q2_K as a known-good asymmetric pair.
5. **Auto-tuner assumptions** — `aicp/core/gpu.py` assumes q4_0 K = 0.5MB/1K; changing invalidates VRAM math.
6. **Reversal cost concentrated** — two YAML keys per model (`cache_type_k`, `cache_type_v`) plus optional `context_size` rollback.

## Reversibility

**Easy** — per-model edit to `config/models/<name>.yaml`, two keys plus optional `context_size` rollback. Reload via `docker compose restart localai`.

- **8GB single-GPU**: reverting drops qwen3-8b from 16K → 8K context. Visible in long-RAG and long-transcript workloads.
- **19GB dual-GPU**: reverting makes qwen3-30b-a3b unloadable; dual-gpu profile loses its primary model.
- **24GB+ hardware**: reversal becomes nearly free; symmetric f16 fits with margin.

## Dependencies

If reversed: `config/models/qwen3-*.yaml` — remove `cache_type_v: q2_K`, set `cache_type_k: f16` or `q8_0`; reduce `context_size`; dual-gpu profile must fall back to qwen3-8b.

If extended to non-Qwen models: `config/models/gemma4-*.yaml` — validate with benchmark before adopting; older models require A/B testing.

## Relationships

- BUILDS ON: [[model-local-ai]] (Local AI $0 Target model)

## Notes

- Source: `raw/articles/from-aicp/decisions/01_drafts/asymmetric-kv-cache-quantization-q4-keys-q2-values.md`
- Synthesized by: [[user:jfortin]]
- Date: 2026-12-15

## Backlinks

[[model-local-ai|model-local-ai]]
