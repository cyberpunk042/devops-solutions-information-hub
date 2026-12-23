---
title: "Concept — Long-Context Evaluation Benchmarks: Aggregation Over Retrieval, Effective-vs-Claimed Context, Fixed-Corpus Fairness, and Inference-Time Compute"
aliases:
  - "Long-Context Evaluation Benchmarks"
  - "LongBench / OOLONG / BrowseComp-Plus Benchmark Cluster"
type: concept
layer: 1
maturity: seed
domain: ai-models
status: synthesized
confidence: high
created: 2026-12-23
updated: 2026-12-23
sources:
  - id: src-longbench-v2-synth
    type: wiki
    file: wiki/sources/src-longbench-v2-towards-deeper-understanding-and-reasoning-on-realistic-long-contex.md
    title: "Synthesis — LongBench v2 (Bai et al. Dec 2024 / Jan 2025 v2): 503 questions, 8K–2M words, humans 53.7% under 15-min constraint, o1-preview 57.7% beats humans by 4%"
    ingested: 2026-12-17
  - id: src-oolong-synth
    type: wiki
    file: wiki/sources/src-oolong-evaluating-long-context-reasoning-and-aggregation-capabilities.md
    title: "Synthesis — OOLONG (Bertsch et al. Nov 2025): 2-split aggregation benchmark; GPT-5 / Claude-Sonnet-4 / Gemini-2.5-Pro all below 50% at 128K"
    ingested: 2026-12-17
  - id: src-longbench-pro-synth
    type: wiki
    file: wiki/sources/src-longbench-pro-a-more-realistic-and-comprehensive-bilingual-long-context-evaluati.md
    title: "Synthesis — LongBench Pro (Chen et al. Jan 2026): 1,500 bilingual samples, 11×25 task taxonomy, 46-model evaluation, three findings"
    ingested: 2026-12-17
  - id: src-browsecomp-plus-deep-dive
    type: wiki
    file: wiki/sources/tools-integration/src-browsecomp-plus-paper-deep-dive-fixed-corpus-table-1-oracle-citation-quality.md
    title: "Synthesis — BrowseComp-Plus Paper Deep Dive (arXiv 2508.06600 v1, Aug 2025): fixed 100K corpus, oracle 93.49%, retriever-swap findings"
    ingested: 2026-04-27
  - id: src-rlm-abstract-capture
    type: wiki
    file: wiki/sources/ai-models/src-251224601-recursive-language-models.md
    title: "Synthesis — Recursive Language Models (arXiv 2512.24601 abstract capture): RLM-Qwen3-8B +28.3% on these benchmark families"
    ingested: 2026-12-20
tags:
  - long-context
  - evaluation
  - benchmarks
  - aggregation
  - retrieval
  - effective-context-length
  - inference-time-scaling
  - retrieval-evaluation
  - benchmark-design
  - source-synthesis
relationships:
  - verb: SYNTHESIZES
    targets:
      - "[[src-longbench-v2-towards-deeper-understanding-and-reasoning-on-realistic-long-contex|Synthesis — LongBench v2: Towards Deeper Understanding and Reasoning on Realistic Long-context Multitasks]]"
      - "[[src-oolong-evaluating-long-context-reasoning-and-aggregation-capabilities|Synthesis — OOLONG (Bertsch et al. Nov 2025): 2-Split Aggregation Benchmark, Frontier Models Fail Below 50% at 128K, DeepSeek-R1 Pathology]]"
      - "[[src-longbench-pro-a-more-realistic-and-comprehensive-bilingual-long-context-evaluati|Synthesis — LongBench Pro: A Realistic Bilingual Long-Context Benchmark with 1,500 Samples and Multi-Dimensional Taxonomy]]"
      - "[[src-browsecomp-plus-paper-deep-dive-fixed-corpus-table-1-oracle-citation-quality|Synthesis — BrowseComp-Plus Paper Deep Dive: Fixed 100K Corpus, Oracle 93.49%, Citation Quality, API Cost]]"
  - verb: RELATES TO
    targets:
      - "[[evaluation-benchmarks|Evaluation Benchmarks — Measuring Deep-Research Agent Capability]]"
      - "[[src-251224601-recursive-language-models|Synthesis — Recursive Language Models (arXiv 2512.24601 abstract capture)]]"
---

# Concept — Long-Context Evaluation Benchmarks: Aggregation Over Retrieval, Effective-vs-Claimed Context, Fixed-Corpus Fairness, and Inference-Time Compute

## Summary

This concept page synthesizes the four long-context / deep-research benchmark papers already
synthesized in this vault into a single cross-cutting view. No new raw source was ingested;
the substance comes from the existing Layer-1 syntheses of **LongBench v2** (arXiv 2412.15204),
**OOLONG** (arXiv 2511.02817), **LongBench Pro** (arXiv 2601.02872), and
**BrowseComp-Plus** (arXiv 2508.06600). Four converging claims emerge:

1. **Retrieval-style long-context tasks are saturated; aggregation is the frontier.**
   Most older long-context evaluations "rely on retrieval from one or more sections of the
   context, which allows nearly all of the context tokens to be disregarded as noise" (OOLONG
   abstract). OOLONG replaces retrieval with *atomic chunk analysis + distributional
   aggregation* (classification, counting, temporal/user relations), and even frontier models
   — GPT-5, Claude-Sonnet-4, Gemini-2.5-Pro — all score **below 50% at 128K on both splits**.
   The capability gap is aggregation over large quantities of examples, not finding a needle.

2. **Effective context length is shorter than claimed context length.** LongBench Pro's
   46-model evaluation finds that "long-context optimization contributes more to long-context
   comprehension than parameter scaling," that "effective context length is typically shorter
   than the claimed context length, with pronounced cross-lingual misalignment," and that the
   "thinking" paradigm helps primarily natively-reasoning-trained models, with mixed-thinking
   designs offering a promising Pareto trade-off. Vendor headline windows should be treated as
   upper bounds, not operating points.

3. **Inference-time compute — not bigger windows — is what beats the human baseline.**
   LongBench v2 (503 multiple-choice questions, 8K–2M words, six task categories) put human
   experts at **53.7%** under a 15-minute constraint; the best direct-answering model reached
   only **50.1%**, while **o1-preview with longer reasoning hit 57.7%, surpassing humans by
   4%**. The benchmark's own conclusion: long-context challenges require "enhanced reasoning
   ability and scaling inference-time compute." This is the empirical anchor for the RLM line
   of work (Recursive Language Models, arXiv 2512.24601), which treats the long prompt as an
   external environment and scales inference-time recursion instead of context — RLM-Qwen3-8B
   gains **+28.3% average** over base Qwen3-8B on exactly these task families.

4. **Fair deep-research evaluation requires a fixed, transparent corpus.** BrowseComp-Plus
   exists because live-web-API evaluation fails on **fairness** (dynamic, opaque APIs hinder
   reproducible comparison) and **transparency** (no control over the corpus prevents isolating
   retriever contributions). With a fixed curated corpus, human-verified supporting documents,
   and mined hard negatives, the benchmark can decouple retrieval from reasoning: Search-R1 +
   BM25 achieves **3.86%** while GPT-5 achieves **55.9%**, and swapping GPT-5's retriever to
   Qwen3-Embedding-8B lifts accuracy to **70.1% with fewer search calls**. Retrieval quality —
   not raw LLM reasoning — is the dominant lever for deep-research agents.

## Key Insights

### Benchmark-design spectrum

| Benchmark | What it varies | Fixed corpus? | Headline result |
|-----------|---------------|---------------|-----------------|
| LongBench v2 | Depth of reasoning over 8K–2M words, 6 task categories | Yes (natural docs) | o1-preview 57.7% > humans 53.7% (reasoning wins) |
| OOLONG | Aggregation over many atomic analyses (synth + real splits) | Yes | Frontier models < 50% at 128K on both splits |
| LongBench Pro | Bilingual realism (EN/EN, 8K–256K), 11×25 task taxonomy | Yes (naturally occurring) | Effective < claimed context length; long-context optimization > parameter scaling |
| BrowseComp-Plus | Retriever × agent decoupling for deep research | Yes (100K curated docs) | GPT-5 55.9% → 70.1% with better retriever, fewer calls |

## Deep Analysis

### Operational reading for a local-inference fleet

- **Do not select models on claimed context length.** LongBench Pro's finding 2 says the
  usable window is shorter than advertised and language-dependent; the routing catalog
  ([[reference-local-model-routing-catalog|Local Model Routing Catalog]]) should treat
  context claims as marketing until measured on the actual workload language.
- **Aggregation-heavy workloads (fleet-log summarization, corpus-wide counting, temporal
  analysis) are the hardest long-context class** and are where inference-time techniques
  (recursion, decomposition, external-prompt-as-environment) pay off — not naive window
  extension.
- **For any retrieval-augmented pipeline, the retriever is the first optimization lever.**
  The +14-point swing from a retriever swap (BM25 → Qwen3-Embedding-8B) exceeds most model
  swaps, and cheaper in search calls.

### Provenance and scope

This page is a Layer-1 concept synthesis of existing source-synthesis pages only. It promotes
nothing: the underlying papers, the RLM training-data thread, and the anti-vendor-lock-in
evidence chain all remain where they were. Benchmark numbers quoted here are abstract-level
claims from the four papers as captured in `raw/` and relayed by the linked syntheses; the
deep-dive pages hold the per-table detail.

## Relationships

- **SYNTHESIZES:** [[src-longbench-v2-towards-deeper-understanding-and-reasoning-on-realistic-long-contex|LongBench v2 synthesis]] · [[src-oolong-evaluating-long-context-reasoning-and-aggregation-capabilities|OOLONG synthesis]] · [[src-longbench-pro-a-more-realistic-and-comprehensive-bilingual-long-context-evaluati|LongBench Pro synthesis]] · [[src-browsecomp-plus-paper-deep-dive-fixed-corpus-table-1-oracle-citation-quality|BrowseComp-Plus deep dive]]
- **RELATES TO:** [[evaluation-benchmarks|Evaluation Benchmarks (deep-research agents)]] — the deep-research-focused concept page; this page adds the long-context-reasoning axis (aggregation, effective length, inference-time compute).
- **RELATES TO:** [[src-251224601-recursive-language-models|RLM abstract-capture synthesis]] — the inference-time-scaling response to the aggregation gap these benchmarks measure.

---

*Synthesized 2026-12-23 from existing wiki syntheses (no new raw ingestion). Concept only — no maturity promotion; lesson/pattern/decision promotion belongs to human review.*