---
title: "Synthesis — BrowseComp-Plus: A More Fair and Transparent Evaluation Benchmark of Deep-Research Agent"
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
maturity: seed
created: 2026-12-17
updated: 2026-12-17
sources:
  - id: arxiv-browsecomp-plus-2508.06600
    type: paper
    url: https://arxiv.org/abs/2508.06600
    file: raw/papers/browsecomp-plus-a-more-fair-and-transparent-evaluation-benchmark-of-deep-researc.md
    description: "BrowseComp-Plus: A More Fair and Transparent Evaluation Benchmark of Deep-Research Agent (Chen et al., arXiv 2508.06600, 2025-08-08) — introduces a benchmark derived from BrowseComp that employs a fixed, carefully curated corpus to enable controlled experimentation. Demonstrates that retrieval quality is the dominant performance lever for deep-research agents."
tags:
  - evaluation-benchmark
  - deep-research-agent
  - retrieval-evaluation
  - llm-agent
  - reasoning
  - multi-turn-query
  - browsecomp
  - arxiv-2508.06600
  - component-analysis
  - reproducibility
relationships:
  - verb: derives-from
    targets:
      - BrowseComp
  - verb: extends
    targets:
      - Deep-Research agent
      - Natural-Language Agent Harnesses
  - verb: relates-to
    targets:
      - OOLONG
      - Recursive Language Models
---

# BrowseComp-Plus — A More Fair and Transparent Evaluation Benchmark of Deep-Research Agent

> [!info] Source Reference
>
> | Attribute | Value |
> |-----------|-------|
> | Title | BrowseComp-Plus: A More Fair and Transparent Evaluation Benchmark of Deep-Research Agent |
> | Authors | Chen, Zijian; Ma, Xueguang; Zhuang, Shengyao; Nie, Ping; Zou, Kai; Liu, Andrew; Green, Joshua; Patel, Kshama; Meng, Ruoxi; Su, Mingyi; Sharifymoghaddam, Sahel; Li, Yanxi; Hong, Haoran; Shi, Xinyu; Liu, Xuye; Thakur, Nandan; Zhang, Crystina; Gao, Luyu; Chen, Wenhu; Lin, Jimmy |
> | Venue | University of Waterloo, CSIRO, Independent, CMU, University of Queensland |
> | arXiv ID | 2508.06600 |
> | Date | 2025-08-08 |
> | Project page | https://texttron.github.io/BrowseComp-Plus/ |

## Summary

BrowseComp-Plus is a benchmark derived from BrowseComp that addresses critical limitations in evaluating Deep-Research agents—systems that integrate large language models (LLMs) with web search tools for complex, reasoning-intensive queries. The original BrowseComp relies on black-box live web search APIs, which introduces fairness and transparency issues: dynamic, opaque APIs hinder fair comparisons and reproducibility, while the lack of a fixed corpus makes it impossible to isolate retriever contributions. BrowseComp-Plus introduces a **fixed, carefully curated corpus** of 100,195 documents with human-verified supporting documents and mined challenging negatives, enabling controlled experimentation and component analysis.

Key achievements demonstrated by the benchmark:
- Open-source model Search-R1 with BM25 achieves 3.86% accuracy vs. GPT-5's 55.9%
- Integrating GPT-5 with Qwen3-Embedding-8B retriever boosts accuracy to 70.1% with fewer search calls
- Oracle retrieval (perfect) enables 93.5% accuracy on gpt-4.1, revealing significant headroom
- Better retrievers not only improve accuracy but also reduce search calls and API costs

> [!info] Benchmark Statistics
>
> | Metric | Value |
> |--------|-------|
> | Corpus size | 100,195 documents |
> | Queries | 830 (filtered from 1,005 verified) |
> | Avg. evidence docs/query | 6.1 |
> | Avg. negative docs/query | 76.28 |
> | Avg. gold docs/query | 2.9 |
> | Avg. words/doc | 5,179 |
> | Avg. chars/doc | 32,296 |

## Key Insights

### 1. Fair Comparison Requires Fixed Corpora

Current evaluations of deep-research agents often conflate agent system performance with the effectiveness of their retrieval components, making it difficult to achieve fair and consistent comparisons across systems. This entanglement severely undermines the reproducibility of experiments, which is a key requirement for rigorous evaluation.

BrowseComp-Plus solves this by providing a fixed, human-verified corpus that allows researchers to evaluate the retrieval and LLM components independently, facilitating detailed analysis of each component's impact on the final answer quality.

### 2. Transparency of Retrieval Process

Transparency comes from two aspects: the retrieval algorithm and the target retrieval corpus. The current evaluation pipelines obtain supporting documents through black-box web search APIs that operate over the entire internet, which are highly dynamic in content and consistently evolving over time. The lack of a controlled retrieval process hinders the evaluation of retrieval models' contribution to deep-research agents.

BrowseComp-Plus provides a fixed, carefully curated document corpus that remains stable across experiments, enabling consistent benchmarking of retrieval models.

### 3. Accessibility Through Fixed Corpora

The dependence on commercial web search APIs introduces substantial practical constraints, including high operational costs and variability in retrieval quality. These issues not only limit accessibility but also introduce unnecessary complexity and uncertainty in benchmarking.

BrowseComp-Plus eliminates reliance on dynamic web APIs, significantly reducing costs and enhancing reproducibility. The benchmark includes the evaluation scripts and baselines publicly to facilitate reproducible research.

### 4. Component Analysis Enables Diagnostics

The benchmark enables three critical diagnostics:
- **Retriever evaluation**: Measure retrieval effectiveness independently using Cranfield-style evaluation with precision, recall, and nDCG metrics
- **Agent evaluation**: Evaluate LLM agents' reasoning and tool orchestration capabilities
- **End-to-end evaluation**: Measure the full agent-retriever system performance

### 5. Retrieval Quality is the Dominant Performance Lever

Across all models tested, stronger retrieval consistently leads to higher final accuracy. For example:
- gpt-5 with BM25: 55.9% accuracy, 23.23 search calls
- gpt-5 with Qwen3-Embedding-8B: 70.12% accuracy, 21.74 search calls

This represents a 14.2 point improvement simply by upgrading the retriever, demonstrating that retrieval engineering is more impactful than LLM upgrades in this context.

## Deep Analysis

### Construction Pipeline

#### Evidence Document Gathering

1. **Initial scraping**: Use OpenAI o3 model to retrieve supporting web pages for each BrowseComp question-answer pair
2. **Human verification**: Annotators verify that each clue is sufficiently justified by the supporting documents and label text spans in the documents that justify each clue
3. **Quality control**: 830 of 1,005 question-answer pairs passed human verification (the most common failure was inability to gather sufficient evidence within reasonable effort)

#### Hard Negative Mining

1. **Query decomposition**: Prompt GPT-4o to break down each question into simpler, self-contained sub-queries (7 on average per original query)
2. **Web search**: Send sub-queries to Google Search API and scrape up to 100 results per query
3. **Final corpus**: After deduplication, arrive at 100,195 documents with 830 queries

### Retrieval Methods Evaluated

| Method | Type | Description |
|--------|------|-------------|
| BM25 | Lexical | Classic sparse lexical retriever matching queries to documents based on term statistics |
| Qwen3-Embedding | Dense | Dense embedding retriever (0.6B, 4B, 8B sizes) built on Qwen3 foundation model |
| ReasonIR | Dense | Dense embedding trained specifically for reasoning-intensive retrieval via synthetic data generation |

### End-to-End Agent Performance

The benchmark evaluates multiple proprietary and open-source LLMs paired with different retrievers:

**Key findings:**
- Proprietary models (gpt-4.1, o3, gpt-5, Sonnet-4, Opus-4, Gemini) demonstrate high answer accuracy
- Open-source models (Qwen3-32B, SearchR1-32B) lag significantly behind proprietary models
- gpt-oss-120B in high reasoning mode achieves 42.89% accuracy, surpassing Opus 4

**Accuracy by retriever quality** (gpt-5 example):
- BM25: 55.90%
- Qwen3-Embedding-8B: 70.12% (+14.2 points)

**Search call efficiency**:
- Stronger retrievers reduce the number of search calls by approximately 1–3 for most proprietary models
- This translates to lower API costs and reduced latency

### Citation Quality Analysis

The benchmark also evaluates citation quality—the coverage, precision, and recall of document citations attributed by agents during answer generation:

| LLM | Retriever | Citation Coverage | Precision | Recall |
|-----|-----------|-------------------|-----------|--------|
| gpt-5 | BM25 | 94.9% | 71.8% | 51.3% |
| gpt-5 | Qwen3-Embed-8B | 98.0% | 83.4% | 62.3% |

Stronger retrievers provide more relevant and informative documents, leading to higher citation coverage and precision.

## Open Questions

1. **Scalability to larger harnesses** — The paper demonstrates BrowseComp-Plus on relatively small corpora (100k documents). How does the method scale to web-scale evaluation without prohibitive costs?

2. **Cross-domain generalization** — The discovered retrieval patterns are specialized to their target benchmarks. Can retrieval models generalize across tasks without retraining?

3. **Human-in-the-loop hybrid** — The interpretability of the benchmark allows humans to diagnose why agents fail. Can humans leverage this to guide agent development (e.g., by setting higher-level goals or constraining the search space)?

4. **Theoretical guarantees** — The paper provides empirical evidence of effectiveness but no formal convergence or sample complexity guarantees. What theoretical framework can explain why fixed corpora enable such dramatic speedups?

5. **Out-of-distribution tool-use** — If an agent is optimized using a BM25 search tool, how well does its performance generalize when switched to an embedding-based search tool?

## Relationships

- **BrowseComp** [[DERIVES FROM]] — BrowseComp-Plus extends the original BrowseComp with a fixed, human-verified corpus
- **Deep-Research agent** [[SOURCES]] — Provides evaluation framework for deep-research capabilities
- **Natural-Language Agent Harnesses** [[EXTENDS]] — The benchmark enables controlled evaluation of harness designs
- **OOLONG** [[RELATES TO]] — Both focus on long-context evaluation and aggregation strategies
- **Recursive Language Models** [[RELATES TO]] — Both study how external resources (prompts/trace history) affect agent behavior
- **Retrieval** [[SOURCES]] — Enables systematic analysis of retrieval effectiveness in agent context
- **LLM-agent-tool-use** [[SOURCES]] — Measures tool-use behavior and efficiency
- **Context-engineering** [[SOURCES]] — Evaluates context truncation impact (512 tokens vs full documents)

## Open Questions

- **Scalability to larger harnesses** — The paper demonstrates Meta-Harness on relatively small harnesses (tens of thousands of tokens). How does the method scale to full agent frameworks with hundreds of thousands of tokens or more?

- **Cross-domain generalization** — The discovered harnesses are specialized to their target benchmarks. Can the Meta-Harness search process learn transferable harness patterns that generalize across tasks without re-optimization?

- **Human-in-the-loop hybrid** — The qualitative behavior section shows the proposer making interpretable hypotheses about confounded regressions. Can humans leverage this interpretability to guide the search (e.g., by setting higher-level goals or constraining the search space)?

- **Theoretical guarantees** — The paper provides empirical evidence of effectiveness but no formal convergence or sample complexity guarantees. What theoretical framework can explain why full trace access enables such dramatic speedups?
