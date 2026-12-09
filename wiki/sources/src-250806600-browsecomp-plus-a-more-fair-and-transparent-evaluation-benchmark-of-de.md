---
title: "BrowseComp-Plus — A More Fair and Transparent Evaluation Benchmark of Deep-Research Agent"
aliases:
  - "BrowseComp-Plus — arXiv 2508.06600"
  - "BrowseComp-Plus — Chen et al."
type: source-synthesis
domain: ai-models
subdomain: evaluation
status: synthesized
confidence: high
maturity: seed
priority: P2
created: 2026-12-05
updated: 2026-12-05
last_reviewed: 2026-12-05
sources:
  - id: arxiv-2508.06600
    type: paper
    url: https://arxiv.org/abs/2508.06600
    arxiv_id: 2508.06600
    file: raw/articles/250806600-browsecomp-plus-a-more-fair-and-transparent-evaluation-benchmark-of-de.md
    description: "Original article on BrowseComp-Plus — Chen, Ma, Zhuang et al., Aug 8 2025 v1."
tags: [deep-research, evaluation, benchmark, retrieval, citation-accuracy, context-engineering, long-context, rag]
---

# BrowseComp-Plus — A More Fair and Transparent Evaluation Benchmark of Deep-Research Agent

**arXiv:** 2508.06600  
**Authors:** Chen, Zijian; Ma, Xueguang; Zhuang, Shengyao; Nie, Ping; Zou, Kai; Liu, Andrew; Green, Joshua; Patel, Kshama; Meng, Ruoxi; Su, Mingyi; Sharifymoghaddam, Sahel; Li, Yanxi; Hong, Haoran; Shi, Xinyu; Liu, Xuye; Thakur, Nandan; Zhang, Crystina; Gao, Luyu; Chen, Wenhu; Lin, Jimmy  
**Date:** August 8, 2025  
**DOI:** 10.48550/arXiv.2508.06600  

---

## Summary

BrowseComp-Plus is a benchmark derived from BrowseComp that addresses critical limitations in current deep-research agent evaluation: **black-box live web APIs** that hinder fair comparison and reproducibility. It employs a **fixed, carefully curated corpus** with human-verified supporting documents and mined challenging negatives, enabling well-controlled experiments. On BrowseComp-Plus, Search-R1 + BM25 achieves 3.86% accuracy, GPT-5 reaches 55.9%, and GPT-5 + Qwen3-Embedding-8B reaches **70.1% accuracy with fewer search calls**, demonstrating the benchmark's effectiveness in distinguishing deep-research systems.

---

## Key Insights

- **Black-box evaluation problem** — Current benchmarks (e.g., BrowseComp) rely on dynamic, opaque web APIs, making fair comparison and reproducibility impossible.
- **Controlled experimentation** — BrowseComp-Plus provides a fixed corpus with verified supporting docs and challenging negatives, isolating retriever contributions.
- **Retriever matters more than assumed** — GPT-5 + Qwen3-Embedding-8B (70.1%) outperforms GPT-5 alone (55.9%) with fewer search calls, highlighting retrieval's impact.
- **Open vs. closed models separable** — Search-R1 (open) + BM25 (3.86%) vs. GPT-5 (closed) (55.9%) shows clear performance gaps on a level playing field.
- **Multi-dimensional analysis** — Enables disentangled evaluation of retrieval effectiveness, citation accuracy, and context engineering in deep-research systems.

---

## Evaluation Results

| Model | Retriever | Accuracy | Search Calls |
|---|---|---|---|
| **Search-R1** (open) | BM25 | 3.86% | — |
| **GPT-5** (closed) | — | 55.9% | — |
| **GPT-5** | Qwen3-Embedding-8B | **70.1%** | Fewer |

---

## Benchmark Design

BrowseComp-Plus preserves BrowseComp's query structure while replacing the live web with a fixed corpus.

- **Fixed corpus** — Carefully curated, static document set.
- **Human-verified supporting docs** — Each query includes verified relevant documents.
- **Mined challenging negatives** — Hard negatives improve discrimination.
- **Result** — Well-controlled experiments to isolate component capabilities.

---

## Use Cases

- **Retriever comparison** — Isolate retrieval effectiveness without live-Web variables.
- **Citation accuracy analysis** — Trace how retriever quality affects citation faithfulness.
- **Context engineering** — Measure impact of prompt and context structuring changes.
- **Open vs. closed model benchmarking** — Fair comparison on equal footing.

---

## Project Links

- **Paper:** https://arxiv.org/abs/2508.06600  
- **DOI:** 10.48550/arXiv.2508.06600  

---

## Relationships

- RELATES TO: [[241215204-longbench-v2-towards-deeper-understanding-and-reasoning-on-realistic-l|LongBench v2 — Bai Tu Zhang et al.]] — Long-context evaluation; both enable controlled, reproducible benchmarking
- RELATES TO: [[oolong-evaluating-long-context-reasoning-and-aggregation-capabilities|OOLONG — Evaluating Long-Context Reasoning and Aggregation Capabilities]] — Complementary benchmark for agentic evaluation
- RELATES TO: [[7-levels-claude-code-rag|7 Levels of RAG with Claude Code]] — Deep-research evaluation tier context
- RELATES TO: [[ai-infrastructure-decision-framework-2026|AI Infrastructure Decision Framework 2026]] — Evaluation tier guidance

---

## Backlinks

[[src-241215204-longbench-v2-towards-deeper-understanding-and-reasoning-on-realistic-l|LongBench v2 — Bai Tu Zhang et al.]]
[[OOLONG — Evaluating Long-Context Reasoning and Aggregation Capabilities]]
[[7 Levels of RAG with Claude Code]]
[[ai-infrastructure-decision-framework-2026|AI Infrastructure Decision Framework 2026]]
