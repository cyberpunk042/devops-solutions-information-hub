---
title: "Synthesis — AICP Decision: Asymmetric KV Cache Quantization (q4_0 Keys + q2_K Values) for Qwen3 Models (2026-04-19)"
aliases:
  - "Synthesis — AICP Asymmetric KV Cache Quantization"
type: source-synthesis
domain: ai-infrastructure
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-21
updated: 2026-12-21
sources:
  - id: aicp-asymmetric-kv-decision-draft
    type: article
    file: raw/articles/from-aicp/decisions/01_drafts/asymmetric-kv-cache-quantization-q4-keys-q2-values.md
    title: "Decision: Asymmetric KV cache quantization (q4_0 keys + q2_K values) for Qwen3 models (AICP contribution draft, 2026-04-19)"
    description: "AICP's contribution decision spec for KV cache quantization: cache_type_k=q4_0 paired with cache_type_v=q2_K plus flash_attention=true, encoded identically in config/models/qwen3-8b.yaml and qwen3-30b-a3b.yaml. The trade-off exploits a known asymmetry in attention math — keys feed the softmax (exponential error amplification, needs precision) while values feed a linear weighted sum (additive dilution, tolerates aggressive quantization). Operational outcomes: Qwen3-8B runs 16K context on the 8GB single-GPU baseline (was 8K with symmetric q4_0); Qwen3-30B-A3B MoE fits the 19GB dual-GPU baseline at 8K (would not fit at all without it). Six rejected alternatives argued in detail (symmetric f16, symmetric q8_0, symmetric q4_0, symmetric q2_K, no-quantization-plus-shorter-context, experimental q5_x K-quant types). Future work tracks llama.cpp TurboQuant turbo3 types (discussion #20969)."
    author: AICP (contributed_by aicp, from ~/devops-expert-local-ai)
    ingested: 2026-04-19
tags:
  - aicp
  - kv-cache
  - quantization
  - qwen3
  - local-inference
  - localai
  - llama-cpp
  - vram
  - decision
  - source-synthesis
relationships:
  - verb: SYNTHESIZES
    targets:
      - "[[asymmetric-kv-cache-quantization-q4-keys-q2-values|AICP Decision: Asymmetric KV Cache Quantization]]"
  - verb: RELATES TO
    targets:
      - "[[src-aicp-qwen3-8b-as-main-reasoning-model-2026-04-18|Synthesis — AICP Qwen3-8B Main Reasoning Model (2026-04-18)]]"
      - "[[src-aicp-contribution-drafts-enforcement-runtime-2026-04-18|Synthesis — AICP Contribution Drafts: Enforcement + Runtime (2026-04-18)]]"
      - "[[src-devops-expert-local-ai-claude|Synthesis — AICP CLAUDE.md]]"
  - verb: ENABLES
    targets:
      - "[[single-active-backend-with-lru-eviction|Single Active Backend with LRU Eviction]]"
---

# Synthesis — AICP Decision: Asymmetric KV Cache Quantization (q4_0 Keys + q2_K Values)

## Summary

This raw contribution draft (staged in `raw/articles/from-aicp/decisions/01_drafts/` on 2026-04-19, contributed by AICP from the `~/devops-expert-local-ai` project) specifies AICP's **KV cache quantization scheme**: `cache_type_k: q4_0` paired with `cache_type_v: q2_K` with `flash_attention: true`, encoded identically in both Qwen3 model YAMLs. The decision exploits a mathematical asymmetry in attention: `softmax(QK^T / sqrt(d)) · V` propagates key errors through an exponential (small perturbations amplify into large probability distortions) but value errors through a linear weighted sum (perturbations dilute additively). Matching quantization aggressiveness to that sensitivity is what makes the hardware envelope work: keys at q4_0 (4-bit) preserve attention sharpness, values at q2_K (~2.5-bit K-quant with per-block scales) lose almost no quality on Qwen3 while saving substantial VRAM. Concrete outcomes: Qwen3-8B runs 16K context on the 8GB single-GPU baseline (was 8K with symmetric q4_0), and Qwen3-30B-A3B MoE (48 layers, ~17GB weights) fits the 19GB dual-GPU baseline at 8K context — it would not fit at all without the compression. The draft documents six rejected alternatives, each with a concrete failure mode, and tracks llama.cpp's TurboQuant "turbo3" types as the migration path.

> [!info] Source Reference
>
> | Attribute | Value |
> |-----------|-------|
> | Draft | AICP contribution decision (layer 6), 2026-04-19 |
> | Chosen scheme | `cache_type_k: q4_0` + `cache_type_v: q2_K` + `flash_attention: true` |
> | Where it lives | `config/models/qwen3-8b.yaml` (canonical comment block, lines 17-22) + `qwen3-30b-a3b.yaml` |
> | Unlocked | 16K context on 8GB (qwen3-8b); 8K context on 19GB dual-GPU (qwen3-30b-a3b) |
> | Reversibility | Easy — two YAML keys per model + optional context_size rollback |
> | Future path | llama.cpp TurboQuant turbo3 types ([discussion #20969](https://github.com/ggml-org/llama.cpp/discussions/20969)) |

## The asymmetry argument

> [!abstract] Why K and V deserve different precision
>
> - **Keys (q4_0, 4-bit):** participate in dot-product similarity; the softmax exponentiates the scaled dot-products, so any K compression below q4_0 amplifies through the exponent and breaks attention sharpness. Test runs at symmetric q2_K showed thinking-mode chains collapsing into repetitive loops, inconsistent tool-calling JSON, and multi-turn coherence degrading after ~3 turns.
> - **Values (q2_K, ~2.5-bit):** participate only in the final weighted sum (linear projection), where larger perturbations dilute additively. q2_K's superblock structure with per-block scales preserves fidelity.

The counterintuitive, reproducible finding: switching values from uniform q4_0 to q2_K actually **preserved tool-calling fidelity better than uniform q4_0** — Qwen3's tool-calling head is sensitive to small magnitude shifts in value vectors, and q2_K's per-block scaling happened to introduce less of the harmful noise pattern. Keys stay at q4_0 because the softmax path cannot tolerate more.

## Operational outcomes and hardware coupling

| Model | Scheme | Context unlocked | VRAM note |
|-------|--------|------------------|-----------|
| qwen3-8b | q4_0 / q2_K | 16K (was 8K) | ~6x reduction in KV footprint |
| qwen3-8b-fast | q4_0 / q2_K | 16K | same weights, different inference flags |
| qwen3-4b | q4_0 / q2_K | 16K | fits 4GB easily |
| qwen3-30b-a3b | q4_0 / q2_K | 8K | only fits at all with this scheme (48 layers; f16 cache at 8K ≈ 4GB on top of ~17GB weights > 19GB) |

`flash_attention: true` works with f16/f16, q8_0/q8_0, q4_0/q4_0, AND the asymmetric q4_0/q2_K pair (an empirically validated upstream combination); other asymmetric combos silently fall back to the slower non-flash path or raise runtime errors. The chosen pair is the only asymmetric option that keeps flash attention on.

## Rejected alternatives (the transferable part)

1. **Symmetric f16 (llama.cpp default)**: rejected — VRAM cost prohibitive for the hardware envelope; correct only on 24GB+ enterprise cards.
2. **Symmetric q8_0**: rejected — saves ~2x, not ~6x; the prior config was capped at 8K context on qwen3-8b and operators noticed truncation in long sessions; also doesn't make the dual-GPU MoE profile runnable at all.
3. **Symmetric q4_0 (uniform 4-bit)**: rejected — visible quality regressions in Qwen3's tool-calling output (dropped arguments, mis-parsed JSON) because values at q4_0 contribute observable noise to the attention-weighted output projection.
4. **Symmetric q2_K (uniform 2.5-bit)**: rejected — keys at q2_K destroy attention quality (thinking loops, inconsistent JSON, coherence collapse after ~3 turns). This is the failure mode that motivates the asymmetry.
5. **No quantization + reduce context_size**: rejected — trades context length for KV precision, but context length is more operationally valuable than KV precision above q4_0. AICP's workload mix (RAG-augmented prompts, multi-file diff review, long agent-to-agent transcripts) all benefit from 16K.
6. **Experimental q5_0/q5_1 K-quant types**: deferred — not as mature as q4_0+q2_K in production builds; tracked via the TurboQuant turbo3 discussion, with a migration cue comment already in `qwen3-8b.yaml` line 21.

> [!tip] The reusable rule
> Quantize each tensor according to how its errors propagate through the math, not uniformly: exponential-path tensors (keys through softmax) need more precision than additive-path tensors (values through a weighted sum). And prefer the asymmetric pair that keeps the fast kernel enabled — a scheme that silently disables flash attention is not actually cheaper.

## Rationale highlights

- **Attention math is asymmetric — quantize accordingly.** The draft's core claim, validated by upstream llama.cpp benchmarks and AICP's own test runs.
- **Operationally validated on shipped config.** `context_size: 16384` with the asymmetric scheme is what LocalAI actually loads on the 8GB GPU — verified by watching the backend start successfully, not theoretical.
- **Required for the dual-GPU MoE profile to be runnable at all.** Without it, the profile the 2026-04-17 hardware upgrade was specifically supposed to unlock would still not run.
- **Downstream tooling assumes q4_0-class K quantization.** `aicp/core/gpu.py` `estimate_kv_cache_mb()` / `calculate_optimal_config()` assume a 4x VRAM reduction; switching K away from q4_0 would invalidate the auto-tuner's VRAM math and over/under-allocate context.
- **Reversal is concentrated but consequential.** Two YAML keys per model; but reversing drops qwen3-8b 16K→8K (operator-visible) and makes qwen3-30b-a3b unloadable on 19GB (dual-gpu profile loses its primary).

## Reversibility and dependencies

Rated **easy**: per-model edit of `cache_type_k` / `cache_type_v` (+ optional `context_size` rollback), reload via `docker compose restart localai`; tests pass against any combination llama.cpp accepts. The cost scales with hardware: on 8GB, reversal is a visible context downgrade; on 19GB, reversal makes the MoE model unloadable and defeats the dual-gpu profile's purpose; on 24GB+ hardware, reversal becomes nearly free. If extended to non-Qwen models (Gemma 4, CodeLlama, Hermes), the draft requires benchmark validation first — different head dims, layer counts, and training make the Qwen3-validated pair non-transferable by assumption. If migrated to TurboQuant turbo3: llama.cpp support must land, YAML values change, tool-calling/thinking quality must be re-validated, and `gpu.py` constants updated.

## Key Insights

- **Match quantization to error propagation, not to tensor symmetry.** K-through-softmax is exponential-sensitive; V-through-weighted-sum is additive-tolerant. One scheme size for both wastes precision on V or destroys quality on K.
- **The kernel-availability constraint is real.** The only asymmetric pair that keeps flash_attention on is the empirically validated q4_0/q2_K; unvalidated pairs silently degrade to the slow path.
- **VRAM math propagates into auto-tuning code.** The KV-quant choice is not just config — `gpu.py`'s fit estimator hardcodes the q4_0 assumption, so the decision has a code-level dependency that must move with it.
- **Counterintuitive results deserve documentation.** q2_K values beating uniform q4_0 on tool-calling fidelity is the kind of reproducible surprise that only survives in a written decision record with test evidence.

## Why this matters for this vault

This is the hardware-fit companion to the [[src-aicp-qwen3-8b-as-main-reasoning-model-2026-04-18|Qwen3-8B main-model decision]]: one chooses the model, the other chooses how it fits on consumer GPUs. It generalizes beyond AICP — any operator running K-quant LLMs on 8-24GB cards faces the same K/V asymmetry trade-off, and the draft's six-rejection structure (each with a concrete observed failure mode) is a template for documenting such decisions. It also connects to the [[single-active-backend-with-lru-eviction|single-active backend pattern]]: smaller per-model VRAM footprints allow more concurrent backends within the MAX_ACTIVE_BACKENDS budget.

## Relationships

- SYNTHESIZES: [[asymmetric-kv-cache-quantization-q4-keys-q2-values|AICP Decision: Asymmetric KV Cache Quantization]] — the raw contribution draft this page synthesizes
- RELATES TO: [[src-aicp-qwen3-8b-as-main-reasoning-model-2026-04-18|Synthesis — AICP Qwen3-8B Main Reasoning Model]] — sibling decision: choice of model vs choice of how to fit it
- RELATES TO: [[src-aicp-contribution-drafts-enforcement-runtime-2026-04-18|Synthesis — AICP Contribution Drafts: Enforcement + Runtime]] — the companion batch including the LocalAI runtime decision that passes these YAML keys through to llama.cpp
- RELATES TO: [[src-devops-expert-local-ai-claude|Synthesis — AICP CLAUDE.md]] — the LocalAI assessment table claiming 16K context depends on this scheme
- ENABLES: [[single-active-backend-with-lru-eviction|Single Active Backend with LRU Eviction]] — reduced per-model VRAM footprint allows more concurrent backends within budget

## Backlinks

[[AICP Decision: Asymmetric KV Cache Quantization]]
[[Synthesis — AICP Qwen3-8B Main Reasoning Model]]
[[Synthesis — AICP Contribution Drafts: Enforcement + Runtime]]
[[Synthesis — AICP CLAUDE.md]]
[[Single Active Backend with LRU Eviction]]
