---
title: AI Models — Domain Overview
aliases:
  - "AI Models — Domain Overview"
type: domain-overview
domain: ai-models
layer: spine
status: synthesized
confidence: medium
maturity: growing
created: 2026-04-08
updated: 2026-12-30
sources:
  - id: probe-serving-plane-2026-12-30
    type: observation
    file: wiki/log/2026-12-30-serving-plane-muse-glimmer-stability-probe-2.md
    description: "Read-only probe 2026-12-30 ~11:39 UTC: active profile muse-glimmer-qwen4-dual stable since 2026-12-28 — :8082 vLLM Muse-Glimmer-1.5-30B-NVFP4 (gpu-logic, 524288 ctx), :8083 vLLM Qwen4-35B-A3B-NVFP4 (gpu-oracle, 524288 ctx), :8081 BitNet GGUF, :8084/:8085 BGE unchanged."
  - id: sovereign-os-live-ground-truth-2026-12-22
    type: observation
    project: sovereign-os
    path: /etc/sovereign-os/active-runtime-profile + gateway /v1/models :8081-:8085
    description: "Live read on ai-workstation 2026-12-22: active-runtime-profile = qwen4-nvfp4-dual-candidate; :8083 vLLM serving Qwen4-35B-A3B-NVFP4 (gpu-oracle, 512K ctx), :8082 llama-server serving Qwen4-35B-A3B-UD-Q4_K_XL GGUF (gpu-logic, 128K), :8081 llama-server serving BitNet b1.58 2B i2_s (pulse), :8084 BAAI-bge-m3 (gpu-embed) + :8085 bge-reranker-v2-m3 (gpu-rerank) via vLLM pooling."
tags: [domain-overview, ai-models]
---

# AI Models — Domain Overview

> [!warning] Dated refresh — 2026-12-30 (evolution-agent stale-knowledge pass)
> The 2026-12-22 refresh banner below is itself stale on one point: the active
> profile is no longer `qwen4-nvfp4-dual-candidate`. Since 2026-12-28 the box
> runs **`muse-glimmer-qwen4-dual`** — logic :8082 = Muse-Glimmer-1.5-30B-NVFP4
> (vLLM, 512K ctx, RTX 5090) + oracle :8083 = Qwen4-35B-A3B-NVFP4 (unchanged),
> re-verified stable 2026-12-30. See
> [[reference-sovereign-os-current-model-profile-2026-12|Sovereign-OS current
> models & active profile (2026-12)]] for the dated chain (adding ≠ discarding).

> [!warning] Dated refresh — 2026-12-22 (stale-knowledge pass)
> The body below was written 2026-04-13 and described a pre-sovereign-os
> ecosystem (AICP/OpenFleet/OpenArms as the live model consumers). Two things
> have moved since, kept per "adding ≠ discarding":
> 1. **The domain is no longer 1 page.** It now holds 8 pages, including the
>    [[reference-local-model-routing-catalog|Local Model Routing Catalog]]
>    (operator-authored task × hardware-tier matrix, banner-superseded for
>    live routing) and the [[reference-sovereign-os-current-model-profile-2026-12|Sovereign-OS current models & active profile (2026-12)]] ground-truth snapshot.
> 2. **The model ground truth has moved.** The live inference plane on SAIN-01
>    is sovereign-os: active profile `qwen4-nvfp4-dual-candidate` — Qwen4
>    NVFP4 oracle (:8083, 512K ctx) + Qwen4-35B-A3B GGUF logic (:8082), with
>    BitNet b1.58 on CPU/pulse (:8081) and BGE-M3 + reranker on vLLM
>    (:8084/:8085). OpenArms is deprecated (operator directive 2026-12-21:
>    *"an old idea no longer needed"*). The FAQ below still reflects the
>    April-2026 ecosystem view and is annotated, not rewritten.

## Summary

The ai-models domain covers LLMs, embeddings, quantization, fine-tuning, and model evaluation — the foundational layer that all agent and knowledge system operations depend on. With 1 concept page (Local LLM Quantization), it is the least developed domain in the wiki. The sparse coverage reflects the project's current focus: the ecosystem consumes models rather than building or evaluating them, so model knowledge is accumulated incidentally through other domains (AICP documents model routing, OpenFleet uses hermes-3b and bge-m3, LightRAG requires 32B+ context). The Local LLM Quantization page is well-sourced and establishes an important capability threshold: consumer hardware can now run 122B MoE models at usable speeds, and small models (Gemma 4 E4B, 9.6GB) now reliably handle multi-step agentic tool calling. This domain should grow significantly as AICP's LocalAI independence roadmap advances.

> [!info] Domain at a glance
>
> | Metric | Value |
> |--------|-------|
> | Concept pages | 1 |
> | Related model pages | [[model-local-ai|Model — Local AI ($0 Target)]] |
> | Decision pages | [[local-model-vs-cloud-api-for-routine-operations|Decision — Local Model vs Cloud API for Routine Operations]] |
> | Related lessons | 1 (Graph-Enhanced Retrieval Bridges Wiki and Vector Search) |

## State of Knowledge

> [!success] Capability Breakthrough
> Consumer hardware can now run 122B MoE models at usable speeds (44 tok/s on M4 Max), and small models like Gemma 4 E4B (9.6GB) reliably handle multi-step agentic tool calling — a capability that previously required much larger models.

**Strong coverage:**
- Local LLM Quantization — two-source synthesis covering TurboQuant-MLX (122B on MacBook M4 Max), Ollama/GGUF convenience path, Gemma 4 E2B/E4B/26B capabilities, MoE architecture enabling large local models, and AICP/OpenFleet integration implications. Confidence: medium (technical details solid, ecosystem integration implications are forward-looking).

**Thin coverage (known gaps drawn from other domains):**
- Embedding models — bge-m3, nomic-embed, text-embedding-3-large are all used in AICP and LightRAG but there is no dedicated comparison or selection guidance.
- Reranking models — bge-reranker-v2-m3 is referenced in LightRAG but not documented at depth.
- Model routing and complexity scoring — AICP's backend router implements complexity-based routing but the routing logic itself is documented in tools-and-platforms, not here where the model evaluation knowledge belongs.
- Fine-tuning — not covered at all; relevant as OpenFleet approaches Stage 4-5 of LocalAI independence.
- Model evaluation frameworks — no coverage of benchmarking methodologies, task-specific evaluation, or quality degradation measurement.
- Claude API specifics — context window sizes, token pricing, rate limits, model differences (Sonnet vs Opus vs Haiku) are assumed knowledge but not documented.

## Maturity Map

| Maturity | Pages |
|----------|-------|
| **growing** (1) | Local LLM Quantization |

Page assigned maturity. Styled with callout vocabulary. Has standard sections.

## Gaps

- **Embedding model comparison**: bge-m3 vs nomic-embed vs text-embedding-3-large — latency, quality, cost, and hardware requirements for wiki-scale indexing.
- **Model selection guide for agent tasks**: Which local model (Qwen3 family, Gemma4 family, Hermes) for which task (heartbeat processing, code review, deep analysis, embedding, reranking)?
- **Claude model tier guide**: Haiku vs Sonnet vs Opus for different task complexity levels — cost vs quality tradeoff documentation for the backend routing decision.
- **Fine-tuning viability**: Can fine-tuning on OpenFleet's 219 KB entries improve agent inference quality? Is this worth pursuing vs better prompting?
- **Quantization quality curves**: What is the practical quality degradation at 2-bit vs 4-bit vs 8-bit for reasoning, code generation, and agentic tool calling specifically?
- **Multi-model serving**: AICP runs 9 models simultaneously on LocalAI. What are the memory, latency, and throughput implications of concurrent model serving?

## Priorities

1. **Embedding model comparison** — Select the right model for wiki-scale LightRAG indexing; direct dependency for the LightRAG integration priority
2. **Model selection guide** — Document which model serves which task type across AICP's 9 loaded models; high operational value
3. **Claude model tier tradeoffs** — Cost vs quality vs speed for Haiku/Sonnet/Opus; feeds into AICP routing thresholds
4. **Quantization quality curves** — Systematic evaluation of TurboQuant bit-width vs reasoning quality; feeds AICP Stage 3-4
5. **Fine-tuning investigation** — Assess whether fine-tuning on ecosystem KB data is viable and cost-effective

## Key Pages

1. **[Local LLM Quantization](../../domains/ai-models/local-llm-quantization.md)** — The only page in this domain. Covers TurboQuant-MLX for 122B models on MacBook, Ollama/GGUF convenience path, Gemma 4 capability breakthrough, and ecosystem implications.

## FAQ

### Q: What local LLM models are currently in use across the ecosystem?
OpenFleet uses hermes-3b for agent inference and bge-m3 for embeddings. AICP runs 9 models including Qwen3, Gemma4 variants, and bge-reranker-v2-m3 for reranking. The Gemma 4 E4B model (9.6GB, 4-bit quantized) is the current recommended small model for agentic tool calling on consumer hardware. See [[local-llm-quantization|Local LLM Quantization]].

### Q: When does it make sense to run a 122B model locally vs using Claude API?
TurboQuant-MLX enables 122B MoE models on a MacBook M4 Max at usable speeds. For tasks requiring strong reasoning (deep analysis, complex code generation), the quality gap vs Claude Sonnet/Opus may still favor the API. For routine tasks (summaries, format conversion, simple Q&A), local models at 4-bit quantization are adequate and effectively free. See [[local-llm-quantization|Local LLM Quantization]].

### Q: What is the difference between Claude Haiku, Sonnet, and Opus for agent tasks?
This is a documented gap in the wiki — no dedicated comparison page exists yet. AICP's complexity scoring routes simpler tasks to cheaper tiers, but the routing thresholds and quality tradeoffs for each tier have not been formally documented. See the [[aicp|AICP]] page for current routing logic.

### Q: What embedding model should I use for LightRAG or wiki indexing?
bge-m3 is the current production choice in both AICP and OpenFleet. text-embedding-3-large (OpenAI) is the cloud alternative. A structured comparison of latency, quality, and hardware requirements for wiki-scale indexing does not yet exist in this wiki — it is a documented priority for this domain. See [[lightrag|LightRAG]].

### How This Connects — Navigate From Here

> [!abstract] From This Page → Related Knowledge
>
> | Direction | Go To |
> |-----------|-------|
> | **Model covering this domain** | [[model-local-ai|Model — Local AI ($0 Target)]] |
> | **Standards for this page type** | [[domain-overview-page-standards|Domain Overview Page Standards]] |
> | **Super-model (all models)** | [[super-model|Super-Model]] |
> | **System map** | [[methodology-system-map|Methodology System Map]] |
> | **Learning path** | [[methodology-fundamentals|Learning Path — Methodology Fundamentals]] |

## Relationships

- ENABLES: [[ai-agents-domain-overview|AI Agents — Domain Overview]]
- ENABLES: [[knowledge-systems-domain-overview|Knowledge Systems — Domain Overview]]
- ENABLES: [[tools-and-platforms-domain-overview|Tools And Platforms — Domain Overview]]
- ENABLES: [[automation-domain-overview|Automation — Domain Overview]]
- RELATES TO: [[devops-domain-overview|Devops — Domain Overview]]

## Backlinks

[[ai-agents-domain-overview|AI Agents — Domain Overview]]
[[knowledge-systems-domain-overview|Knowledge Systems — Domain Overview]]
[[tools-and-platforms-domain-overview|Tools And Platforms — Domain Overview]]
[[automation-domain-overview|Automation — Domain Overview]]
[[devops-domain-overview|Devops — Domain Overview]]
[[cross-domain-domain-overview|Cross-Domain — Domain Overview]]
