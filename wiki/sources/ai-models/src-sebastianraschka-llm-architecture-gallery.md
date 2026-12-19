---
title: "Synthesis — LLM Architecture Gallery (Sebastian Raschka, updated 2026-04-10): curated fact sheets + diagrams for 60+ LLM architectures 2019–2026, with side-by-side diff tool, KV-cache-per-token bands (7.9–840 KiB), MLA/MoE/linear-attention trend tracking, and AA Intelligence Index scores"
type: source-synthesis
domain: ai-models
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-18
updated: 2026-12-18
sources:
  - id: raschka-llm-architecture-gallery
    type: article
    url: https://sebastianraschka.com/llm-architecture-gallery/
    file: raw/articles/sebastianraschka-llm-architecture-gallery.md
    description: "Sebastian Raschka's curated collection of LLM architectures (last updated 2026-04-10): fact sheets and visual diagrams for 60+ models released 2019–2026, an architecture diff tool for side-by-side comparison (parameters, context length, attention mechanisms, KV cache requirements), sorting/filtering views, KV-cache-per-token metrics in bf16, attention-innovation tracking (RoPE/NoPE, QK-Norm, MLA, sliding-window, gated attention, DeepSeek Sparse Attention), AA Intelligence Index scores (General/Scientific/Coding/Agents), and links to his four primary source articles."
tags: [llm-architecture, attention-mechanisms, MLA, GQA, MoE, linear-attention, kv-cache, context-length, sebastian-raschka, model-registry, open-weight, deepseek-v3, qwen3, gemma, source-synthesis]
---

# LLM Architecture Gallery — Sebastian Raschka

> [!info] Source Reference
>
> | Attribute | Value |
> |-----------|-------|
> | **Source** | https://sebastianraschka.com/llm-architecture-gallery/ |
> | **Author** | Sebastian Raschka |
> | **Last updated (source)** | 2026-04-10 |
> | **Captured** | 2026-04-14 (`raw/articles/sebastianraschka-llm-architecture-gallery.md`) |
> | **Coverage** | 60+ model architectures, 2019–2026 |

## Summary

The **LLM Architecture Gallery** is Sebastian Raschka's curated, continuously maintained collection of large-language-model architectures — detailed fact sheets and visual diagrams for 60+ models released between 2019 and 2026. Its core interactive feature is an **architecture diff tool**: pick two models and compare specifications side-by-side across parameters, context length, attention mechanisms, and KV-cache requirements, with sorting by release date/alphabetical/size and detailed or compact views. The gallery spans the full architectural spectrum the field has converged on: classic dense MHA transformers (GPT-2 XL as the 2019 baseline), GQA-based dense models (Llama 3), transparent research models (OLMo 2), sliding-window hybrids (Gemma 3), sparse MoE designs anchored by DeepSeek V3's MLA blueprint (DeepSeek V3 671B at 37B active/5.5%, Qwen3-235B-A22B, Mistral Large 3 673B, GLM-5 744B), linear/hybrid-attention MoE models with dramatically smaller KV caches (Qwen3-Next, Kimi Linear, Ling 2.5, Nemotron 3 Nano), multimodal and instruction-tuned releases (Gemma 4 incl. E2B/E4B edge variants, Kimi K2.5 1T, Mistral Small 4), and specialized regional/compact models (Tiny Aya, Nanbeige 4.1, Sarvam). The page also tracks **KV cache per token in bf16** as a first-class metric (bands from 7.9 KiB to 840 KiB) and carries **AA Intelligence Index scores** in four categories (General, Scientific, Coding, Agents) for each model. Four of Raschka's own articles underpin the gallery: the Big LLM Architecture Comparison, the GPT-2-to-gpt-oss advance analysis, the DeepSeek V3→V3.2 sparse-attention/RL analysis, and "A Dream of Spring for Open-Weight LLMs" (2026 releases).

## Key Insights

### 1. KV cache per token has emerged as the decisive serving-cost metric

The gallery quantifies a shift the rest of this vault tracks independently ([[src-rlm-recursive-language-models-mit-oasys|Recursive Language Models]] and [[src-quantization-280gb-model-on-laptop-outliers-as-central-villain-and-five-algorithms|the quantization thread]]): what matters for serving is not parameter count but **bytes of KV cache each token costs**. Raschka's bands (bf16):

| Band | KV/token | Representative models |
|---|---|---|
| Very low | 7.9–24 KiB | Kimi Linear (7.9 KiB), Qwen3-Next (24 KiB) — linear/gated-attention hybrids |
| Low | 32–68.6 KiB | MLA-based MoE (DeepSeek V3 family) |
| Moderate | 128–192 KiB | Standard GQA models and MoE |
| High | 248–368 KiB | Full-attention models |
| Very high | 496–840 KiB | Classic MHA or wide-GQA with many KV heads |

A linear-attention MoE can cut KV footprint by **10–60× versus a 2019-era MHA design** at similar quality class — the reason "active parameters" and "KV/token" are now the numbers operators quote, not total parameters.

### 2. Architecture convergence: one MLA+MoE blueprint dominates frontier open-weight design

Mistral Large 3 (673B, 41B active, MLA) is described as a near-clone of DeepSeek V3's blueprint despite independent development — evidence the field has converged on a **DeepSeek-V3-style template**: fine-grained MoE + Multi-head Latent Attention + shared/dense prefix experts. Variations are local edits on that template:

- **Qwen3-235B-A22B** — removes the shared expert, optimizes serving efficiency.
- **Mistral Small 4 (119B, 6.63B active)** — same MLA family, unified instruct/reasoning/vision.
- **GLM-5 (744B, 40B active)** — adds **DeepSeek Sparse Attention** (position-based sparsity) for long-context cost reduction.
- **Kimi K2.5 (1T, 32B active, 3.2%)** — MLA + native multimodal, 256K native context.

This connects directly to [[src-deepseek-v4-token-wise-compression-dsa-sparse-attention-1m-context-default-2026-04|DeepSeek V4's token-wise compression + DSA]]: sparse attention is the next cost lever being folded into the same blueprint.

### 3. Linear and hybrid attention are the aggressive KV-cost frontier

The most extreme designs trade full-attention layers for linear/state-space components:

- **Qwen3-Next (80B-A3B)** — 3:1 Gated DeltaNet / Gated Attention hybrid, 24 KiB KV/token.
- **Kimi Linear (48B-A3B)** — linear attention in most layers, 7.9 KiB KV/token.
- **Ling 2.5 (1T, 63B active)** — Lightning Attention + MLA at a 7:1 linear/MLA ratio.
- **Nemotron 3 Nano (30B-A3B)** — Mamba-2/GQA/MoE state-space hybrid, the gallery's most extreme transformer–SSS blend.

### 4. Dense models are not dead — context and normalization are their levers

Counterpoint samples: **Llama 3.2 (1B)** carries 128K context at tiny scale; **Gemma 3 (27B)** uses a 5:1 sliding-window/global ratio with a 262K multilingual vocabulary; **Phi-4 (14B)** drops sliding-window for full-context GQA; **Gemma 4 (31B)** is dense with 256K context and parallel attention/MLP blocks; **Nanbeige 4.1 (3B)** supports 262K context at 3B parameters. Normalization has moved from LayerNorm toward **QK-Norm and post-norm designs** (OLMo 2's inside-residual post-norm + QK-Norm) for training stability, with RoPE (plus optional NoPE layers) as the positional default.

### 5. Intelligence scores are attached, but architecture is the lens

AA Intelligence Index coverage spans General/Scientific/Coding/Agents — e.g. GLM-5.1 (744B) total 51.4 vs GPT-2 XL (1.5B) total 32.3 vs Llama 3.2 (1B) total 6.3 (with coding 0.6 and agents 0.0, showing how sharply small-model capability cliffs cut by category). The gallery's framing is deliberate: benchmarks tell you *what* a model can do; the fact sheets tell you *why the architecture permits it* — context range now spans 1,024 tokens (GPT-2) to 1,000,000+ (Kimi K2, Nemotron 3 Super).

### 6. Edge multimodal compression is real

Gemma 4 **E2B/E4B** pack audio support and multimodal capability into 2.3B / 4.5B effective compute footprints with per-layer embeddings — the small end of the "democratization" story, complementing [[src-turboquant-122b-macbook|TurboQuant-MLX]] (big models onto laptops) and [[src-gemma4-searxng-openclaw|Gemma 4 + SearXNG on consumer hardware]].

## Relationships

- [[ai-models-domain-overview|AI Models — Domain Overview]] — gallery is a reference layer over the domain.
- [[model-registry|Model Registry]] — fact-sheet data (params, context, attention, KV/token) feeds the operator's local routing catalog; see also [[reference-local-model-routing-catalog|Local LLM Routing Catalog]].
- [[src-deepseek-v4-token-wise-compression-dsa-sparse-attention-1m-context-default-2026-04|DeepSeek V4 synthesis]] — the sparse-attention evolution the gallery documents from GLM-5 onward.
- [[src-lfm2-liquid-ai-frontier-small-models-edge-deployment-maxime-labonne|LFM 2 / Liquid AI synthesis]] — short-convolution edge models as the other side of the linear-attention trend.
- [[src-qwen-scope-sparse-autoencoders-llm-interpretability-suite|Qwen-Scope synthesis]] — interpretability tooling for the same Qwen3 architecture family.
- [[src-rlm-recursive-language-models-mit-oasys|RLM (MIT OASYS)]] — KV/context economics motivate externalizing context regardless of architectural KV cost.