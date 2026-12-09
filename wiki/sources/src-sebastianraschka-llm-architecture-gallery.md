---
title: "Synthesis — LLM Architecture Gallery — Sebastian Raschka"
aliases:
  - "Synthesis — Sebastian Raschka LLM Architecture Gallery"
  - "LLM Architecture Gallery — Raschka"
type: source-synthesis
domain: llm-architecture
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-04
updated: 2026-12-04
sources:
  - id: doc-sebastianraschka-llm-architecture-gallery
    type: article
    file: raw/articles/sebastianraschka-llm-architecture-gallery.md
    description: "Sebastian Raschka's curated collection of LLM architectures with fact sheets, diagrams, and diff tool for 60+ models (2019–2026)."
    authors:
      - Sebastian Raschka
    url: "https://sebastianraschka.com/llm-architecture-gallery/"
    ingested: 2026-04-14
tags:
  - llm-architecture
  - comparative-analysis
  - model-gallery
related:
  - "[[dom:llm-architecture]]"
  - "[[dom:llm-comparison]]"
  - "[[dom:llm-trends]]"
---

# LLM Architecture Gallery — Sebastian Raschka

Source-synthesis of Sebastian Raschka's curated collection of large language model architectures (60+ models, 2019–2026).

## Summary

Sebastian Raschka's curated collection of LLM architectures with detailed fact sheets, visual diagrams, and an architecture diff tool enabling side-by-side comparisons of 60+ models released between 2019–2026. The gallery covers foundational references, dense transformers, sparse MoE, hybrid/linear attention, multimodal variants, and specialized models. Key capabilities include sorting/filtering by date/size, architectural diff comparison, and domain categorization.

## Key Insights

* **Architecture convergence** — Mistral Large 3 and DeepSeek V3 share nearly identical MLA+MoE blueprints despite independent development.
* **Attention evolution** — MLA (Multi-head Latent Attention) has become the dominant efficient pattern; linear attention variants (Kimi Linear, Ling 2.5) drastically reduce KV cache (7.9–24 KiB/token).
* **Edge optimization** — Gemma 4 E2B/E4B compress multimodal capabilities into 2.3B–4.5B effective compute footprints.
* **Context scaling** — Native contexts expanded from 1,024 (GPT-2) to 256K–1,000,000+ tokens (Kimi K2, Nemotron 3 Super).
* **Sparse MoE dominance** — DeepSeek V3 (671B), Qwen3 (235B), Mistral Large 3 (673B), GLM-5 (744B) all use MLA with 37B–41B active parameters (5.5%–6.1%).

## Relationships

* **Related domain** [[dom:llm-architecture]] — Broader architecture classification and taxonomy.
* **Related domain** [[dom:llm-comparison]] — Other comparative LLM resources and benchmarks.
* **Related domain** [[dom:llm-trends]] — Archival and analysis of architectural trends over time.

# LLM Architecture Gallery — Sebastian Raschka

Source-synthesis of Sebastian Raschka's curated collection of large language model architectures (60+ models, 2019–2026).

## What it is

A living reference gallery that enables side-by-side architectural comparisons of LLMs with detailed fact sheets, visual diagrams, and an architecture diff tool. Models span foundational references, dense transformers, sparse MoE, hybrid/linear attention, multimodal variants, and specialized releases.

## Key capabilities

* **Architecture Diff Tool** — Compare two models across parameters, context length, attention mechanisms, and KV cache requirements.
* **Sorting & filtering** — Organize by release date, alphabetically, or size; choose detailed or compact view modes.
* **Domain categories** — Foundational/Reference, Dense Transformer, Sparse MoE, Hybrid & Linear Attention, Multimodal & Instruction-Tuned, Specialized/Recent.

## Representative models

### Foundational/Reference
* **GPT-2 XL (1.5B, 2019)** — Multi-head attention (MHA), 1,024 token context.
* **Llama 3 (8B, 2024)** — Grouped-query attention (GQA) with RoPE, 8,192 context.
* **Llama 3.2 (1B)** — Compact variant with 128,000 token context.

### Sparse MoE
* **DeepSeek V3 (671B)** — 37B active (5.5%), multi-head latent attention (MLA).
* **Qwen3 (235B-A22B)** — 22B active (9.4%), optimized serving efficiency.
* **Mistral Large 3 (673B)** — 41B active (6.1%), MLA-based near-clone of DeepSeek V3.
* **GLM-5 (744B)** — 40B active (5.4%), DeepSeek Sparse Attention for long context.

### Hybrid & Linear Attention
* **Qwen3 Next (80B-A3B)** — 3B active (3.8%), Gated DeltaNet/Gated Attention hybrid, 24 KiB KV cache/token.
* **Kimi Linear (48B-A3B)** — 3B active (6.3%), linear attention in most layers, 7.9 KiB KV cache.
* **Ling 2.5 (1T)** — 63B active (6.3%), Lightning Attention plus MLA.

## Technical metrics

**KV cache per token (bf16)**:
* Very low: 7.9–24 KiB (linear attention, sparse hybrids)
* Low: 32–68.6 KiB (MLA-based MoE)
* Moderate: 128–192 KiB (standard GQA/MoE)
* High: 248–368 KiB (full attention)
* Very high: 496–840 KiB (MHA or wide GQA)

**Attention innovations**: RoPE, QK-Norm, MLA, sliding-window + global fallback, gated attention, DeepSeek Sparse Attention.

**Context range**: 1,024 (GPT-2) to 1,000,000+ tokens (Kimi K2, Nemotron 3 Super).

## Intelligence benchmark data

AA Intelligence Index scores for General, Scientific, Coding, and Agents (examples):

* **GLM-5.1 (744B)** — Total 51.4 (General 58.4, Scientific 36.9, Coding 43.4, Agents 67.0)
* **GPT-2 XL (1.5B)** — Total 32.3 (General 31.1, Scientific 24.8, Coding 33.9, Agents 39.4)
* **Llama 3.2 (1B)** — Total 6.3 (General 17.0, Scientific 7.6, Coding 0.6, Agents 0.0)

## Architectural trends

* **Convergence** — Mistral Large 3 and DeepSeek V3 share nearly identical MLA+MoE blueprints despite independent development.
* **Normalization** — Evolution from LayerNorm to QK-Norm and post-norm designs.
* **Context scaling** — Native contexts expanded from 4K to 256K–1M tokens.
* **Edge computing** — Gemma 4 E2B/E4B compress multimodal into 2.3B–4.5B effective compute.

## Source articles

1. The Big LLM Architecture Comparison (primary article)
2. From GPT-2 to gpt-oss: Analyzing Architectural Advances
3. From DeepSeek V3 to V3.2: Architecture, Sparse Attention, and RL Updates
4. A Dream of Spring for Open-Weight LLMs (2026 releases)

Last Updated: April 10, 2026
