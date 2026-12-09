---
title: "Synthesis — BrowseComp-Plus: A More Fair and Transparent Evaluation Benchmark of Deep-Research Agent (arXiv 2508.06600, 2026-08-08)"
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-03
updated: 2026-12-03
sources:
  - id: arxiv-2508-06600-browsecomp-plus
    type: paper
    url: https://arxiv.org/pdf/2508.06600
    arxiv_id: 2508.06600
    file: raw/papers/browsecomp-plus-a-more-fair-and-transparent-evaluation-benchmark-of-deep-researc.md
    description: "Original paper on BrowseComp-Plus, a benchmark derived from BrowseComp employing a fixed, carefully curated corpus for controlled experimentation and component-focused evaluation of deep research agents."
    authors:
      - Chen, Zijian
      - Ma, Xueguang
      - Zhuang, Shengyao
      - Nie, Ping
      - Zou, Kai
      - Liu, Andrew
      - Green, Joshua
      - Patel, Kshama
      - Meng, Ruoxi
      - Su, Mingyi
      - Sharifymoghaddam, Sahel
      - Li, Yanxi
      - Hong, Haoran
      - Shi, Xinyu
      - Liu, Xuye
      - Thakur, Nandan
      - Zhang, Crystina
      - Gao, Luyu
      - Chen, Wenhu
      - Lin, Jimmy
    published: 2025-08-08
    ingested: 2026-04-27
tags: [deep-research-agent, evaluation-benchmark, browsecomp, retrieval-evaluation, llm-agent-tool-use, context-engineering, arxiv, 2508.06600, 2025, 2026-08-08, source-synthesis]
---

# Synthesis — BrowseComp-Plus: Fair and Transparent Evaluation Benchmark for Deep-Research Agents

## Summary

BrowseComp-Plus is a benchmark derived from [[BrowseComp]] that addresses critical limitations in current deep-research evaluation methodologies by employing a fixed, carefully curated corpus rather than relying on black-box live web search APIs. The paper introduces a 100,195-document corpus with 830 queries, each annotated with human-verified supporting documents and hard negatives, enabling controlled experimentation and component-focused evaluation of deep research agents. Key findings demonstrate that retrieval quality substantially impacts final accuracy: replacing BM25 with Qwen3-Embedding-8B improves gpt-5 accuracy from 55.9% to 70.1% while reducing search calls. The benchmark enables systematic analysis of retrieval–agent interactions and highlights gaps in current retrieval models for reasoning-intensive queries.

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | **Title** | BrowseComp-Plus: A More Fair and Transparent Evaluation Benchmark of Deep-Research Agent |
> | **arXiv ID** | 2508.06600 |
> | **Published** | 2025-08-08 |
> | **URL** | https://arxiv.org/pdf/2508.06600 |
> | **Type** | Preprint paper (14 pages) |
> | **Authors** | Chen, Zijian; Ma, Xueguang; Zhuang, Shengyao; Nie, Ping; Zou, Kai; Liu, Andrew; Green, Joshua; Patel, Kshama; Meng, Ruoxi; Su, Mingyi; Sharifymoghaddam, Sahel; Li, Yanxi; Hong, Haoran; Shi, Xinyu; Liu, Xuye; Thakur, Nandan; Zhang, Crystina; Gao, Luyu; Chen, Wenhu; Lin, Jimmy |
> | **Institutions** | University of Waterloo (lead); CSIRO; Independent; Carnegie Mellon University; The University of Queensland |
> | **Corpus** | 100,195 documents (fixed, human-verified); 830 queries |
> | **Evidence docs/query** | 6.1 average |
| **Negatives/query** | 76.28 average |
| **Gold docs/query** | 2.9 average |
| **Avg document length** | 5,179.2 words (32,296.2 chars) |
| **Construction effort** | 400+ hours (14 student annotators) |

## Key Insights

### 1. Fixed Corpus for Reproducibility

Unlike BrowseComp which uses dynamic web search APIs, BrowseComp-Plus employs a **fixed, carefully curated corpus** of 100,195 documents with human-verified supporting evidence for each query. This eliminates black-box API variability and enables reproducible, controlled experiments.

### 2. Component-Focused Evaluation

Each query includes:
- **Supporting documents** — human-verified evidence for reasoning steps
- **Hard negatives** — distracting documents mined via web search
- **Gold documents** — documents containing the final answer

This structure enables **independent evaluation** of retrieval and LLM components.

### 3. Retrieval–Agent Interaction Analysis

The benchmark enables systematic analysis of how different retrievers affect agent performance across multiple LLMs (both proprietary and open-source).

## Key Findings

### End-to-End Performance

| LLM | Retriever | Accuracy | Search Calls |
|-----|-----------|----------|--------------|
| gpt-5 | BM25 | 55.9% | 23.2 |
| gpt-5 | Qwen3-Embed-8B | **70.1%** | 21.7 |
| o3 | BM25 | 49.3% | 25.9 |
| o3 | Qwen3-Embed-8B | 63.5% | 24.0 |
| Sonnet-4 | BM25 | 14.3% | 10.0 |
| Sonnet-4 | Qwen3-Embed-8B | **36.8%** | 9.0 |
| Qwen3-32B | BM25 | 3.5% | 0.9 |
| Search-R1 | BM25 | 3.9% | 1.8 |

**Observation**: Open-source models lag proprietary models in interactive tool usage despite comparable performance when given documents directly — gap is in **interleaved reasoning and tool orchestration**, not raw reasoning capacity.

### Retrieval Effectiveness

| Retriever | Recall@5 (evidence) | Recall@100 (evidence) | Recall@1000 (evidence) |
|-----------|---------------------|-----------------------|------------------------|
| BM25 | 1.2% | 4.7% | 13.7% |
| Qwen3-Embed-8B | 14.5% | 47.7% | 76.7% |
| Qwen3-Embed-8B (gold) | 18.5% | 55.8% | 83.5% |

**Model size scaling law** observed within Qwen3 embedding family.

### Oracle Retrieval (Perfect Retriever)

- gpt-4.1 with all positive documents: **93.5%** accuracy
- Qwen3-32B with all positive documents: **83.3%** accuracy

Confirms corpus quality (answers are answerable from positive documents); highlights gap is in tool orchestration.

### Retriever Quality Impact

Replacing BM25 with Qwen3-Embedding-8B:
- gpt-5 accuracy: **55.9% → 70.1%** (+14.2 pp)
- Sonnet-4 accuracy: **14.3% → 36.8%** (>2×)
- Search calls reduced by **1–3** on average
- Lower API cost (fewer tokens)

### Citation Quality (gpt-5 + Qwen3-Embed-8B)

- Coverage: **98.0%**
- Precision: **83.4%**
- Recall: **62.3%**

### Reasoning Effort Impact (gpt-oss family)

Increasing reasoning effort (low → medium → high):
- Improves accuracy and recall substantially
- Increases search calls dramatically (trade-off)
- Reduces calibration error

### Full Document Reader

Enabling whole-document reading:
- gpt-4.1 accuracy: **35.4% → 43.6%**
- Qwen3-32B accuracy: **10.4% → 11.7%**

Effectiveness depends on agent capability to recognize when and how to use the tool.

### Corpus Size Ablation

Augmenting with **10× larger Fineweb corpus** (9.7M documents):
- BM25 performance improves (better IDF estimation)
- Neural retrievers degrade (unjudged top-ranked documents treated as non-relevant)
- Answer accuracy **does not improve** for embedding-based retrievers

**Conclusion**: Original 100K-document corpus provides robust evaluation.

## Deep Analysis

BrowseComp-Plus reveals that retrieval quality is the dominant performance lever for deep-research agents. Even when equipped with the same LLM, changing from BM25 to Qwen3-Embedding-8B improves accuracy by 14+ percentage points. This suggests that future improvements should focus on retrieval-engineering rather than just LLM optimization.

The oracle retrieval results (93.5% for gpt-4.1 with perfect retrieval) show that the current gap is primarily in the retrieval component, not the reasoning LLM. This implies:
- Retriever development is underfunded relative to its impact
- Open-source retrievers (Qwen3-Embedding-8B) can rival or exceed commercial APIs
- The retrieval–reasoning trade-off is under-explored in current systems

The "Open Research Directions" section outlines specific avenues for future work:
- Retriever–Agent co-optimization (learning how retrieval affects agent learning)
- Out-of-distribution tool use generalization
- Federated search orchestration
- Agent-specific retrieval models
- High-precision retrieval for reducing search iterations

## Relationships

- **DERIVES FROM** BrowseComp — BrowseComp-Plus is derived from the original BrowseComp benchmark
- **ENABLES** [[evaluation-benchmarks]] — Provides the first robust evaluation framework for retrieval–agent interaction analysis
- **SOURCES** [[Deep-Research agent]] — Directly evaluated deep-research agent capabilities
- **SOURCES** [[retrieval]] — Systematically analyzes retrieval effectiveness in agent context
- **SOURCES** [[llm-agent-tool-use]] — Examines tool-use behavior and efficiency in agent systems
- **SOURCES** [[context-engineering]] — Demonstrates context truncation impact (512 tokens vs full documents)
