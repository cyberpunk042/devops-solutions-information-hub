---
title: "Synthesis — Meta-Harness: End-to-End Optimization of Model Harnesses"
aliases:
  - "Synthesis — Meta-Harness"
  - "Meta-Harness"
  - "End-to-End Optimization of Model Harnesses"
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
maturity: seed
created: 2026-12-03
updated: 2026-12-03
sources:
  - id: arxiv-2603.28052-meta-harness
    type: paper
    url: https://arxiv.org/pdf/2603.28052v1
    arxiv_id: 2603.28052
    file: raw/papers/meta-harness-end-to-end-optimization-of-model-harnesses.md
    description: "Original paper introducing Meta-Harness, an outer-loop system that searches over harness code for LLM applications using a coding-agent proposer with filesystem access to full experience history."
    authors:
      - Lee, Yoonho
      - Nair, Roshen
      - Zhang, Qizheng
      - Lee, Kangwook
      - Khattab, Omar
      - Finn, Chelsea
    published: 2026-03-30
    ingested: 2026-04-15
    institutions:
      - Stanford University
      - KRAFTON
      - MIT
tags:
  - agent-harnesses
  - harness-engineering
  - outer-loop-optimization
  - coding-agents
  - automated-prompt-optimization
  - ai-agents
  - arxiv-2603-28052
  - 2026
---

# Synthesis — Meta-Harness: End-to-End Optimization of Model Harnesses

## Summary

The paper introduces **Meta-Harness**, an outer-loop system that searches over harness code for LLM applications. Harness engineering—the practice of refining the code that determines what information to store, retrieve, and present to an LLM—matters as much as the model itself, yet remains largely manual. Prior text optimizers are poorly matched because they compress feedback too aggressively (memoryless, scalar scores only, short summaries). Meta-Harness addresses this by exposing **full history** to an agentic proposer through a filesystem, enabling selective diagnosis of raw prior code and execution traces.

Across three domains (online text classification, retrieval-augmented math reasoning, and agentic coding), discovered harnesses match or beat best-in-class hand-engineered baselines while using fewer context tokens. The key insight is that richer access to prior experience—full code, scores, and execution traces—enables automated harness engineering.

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | **Title** | Meta-Harness: End-to-End Optimization of Model Harnesses |
> | **arXiv ID** | 2603.28052 |
> | **Submitted** | 30 Mar 2026 |
> | **Published** | 2026-03-30 |
> | **URL** | https://arxiv.org/pdf/2603.28052v1 |
> | **Type** | Preprint paper (14 pages) |
> | **Authors** | Yoonho Lee, Roshen Nair, Qizheng Zhang, Kangwook Lee, Omar Khattab, Chelsea Finn |
> | **Institutions** | Stanford University, KRAFTON, MIT |
> | **Key insight** | Full filesystem access to prior experience enables automated harness engineering |
> | **Release status** | Paper published on arXiv |

## Key Insights

### 1. Harness Engineering Matters as Much as Model Weights

The paper argues that harness engineering—designing the code that determines what information to store, retrieve, and present to the model—is as important as the model weights themselves. A well-designed harness can produce a 6× performance gap on the same benchmark. Yet this discipline remains largely manual.

### 2. Prior Text Optimizers Fail at Harness Engineering

Existing text optimization methods (OPRO, TextGrad, AlphaEvolve, GEPA, TTT-Discover) are poorly matched to harness engineering because they:
- Condition only on the current candidate or scalar scores
- Restrict feedback to short templates or LLM-generated summaries
- Operate with only 100–30,000 tokens of context per optimization step

Harnesses act over long horizons: a single choice about what to store, when to retrieve it, or how to present it can affect behavior many reasoning steps later. Compressed feedback often removes the information needed to trace downstream failures to earlier harness decisions.

### 3. Meta-Harness Exposes Full History via Filesystem

Meta-Harness gives the proposer (a coding agent) **full filesystem access** to all prior candidates' source code, scores, and execution traces. Unlike compressed summaries, the proposer can:
- Inspect raw code and execution traces
- Use standard tools (`grep`, `cat`) to query the history
- Identify confounded edits and causal failure modes

In practice, the proposer reads a median of **82 files per iteration** and references over 20 prior candidates per step. A single evaluation can produce up to 10,000,000 tokens of diagnostic information.

### 4. Results Across Three Domains

#### Online Text Classification

- Improves over Agentic Context Engineering (ACE) by **7.7 points** while using **4× fewer context tokens**.
- Matches the next-best text optimizer's final accuracy after just 4 proposals (vs. 40–60 for prior methods).
- Median 50.0%, Best 56.7% accuracy vs. 34.6/41.3 (scores-only) and 34.9/38.7 (scores+summary).

#### Retrieval-Augmented Math Reasoning

- On 200 IMO-level math problems across five held-out models, the discovered retrieval harness improves pass@1 by **4.7 points on average** over no retrieval.
- Outperforms BM25 sparse retrieval by **1.3 points overall** while avoiding regressions observed with dense retrieval.

#### Agentic Coding (TerminalBench-2)

- On Claude Opus 4.6: **76.4% pass rate**, surpassing hand-engineered Terminus-KIRA (74.7%), ranking #2 among all Opus 4.6 agents.
- On Claude Haiku 4.5: **37.6% pass rate**, outperforming the next-best (Goose, 35.5%)—#1 among all Haiku 4.5 agents.

The discovered TerminalBench-2 harness adds an **environment bootstrap** that eliminates 2–4 exploratory turns spent discovering available tools.

### 5. Practical Implementation Lessons

- **Write a good skill**: Iterating on skill quality had a larger effect on search quality than changing iteration count or population size.
- **Start with a baseline harness**: Keep the search set small enough for roughly 50 full evaluations.
- **Log everything in a queryable format**: Use machine-readable formats (JSON), organize artifacts hierarchically.
- **Automate evaluation outside the proposer**: A separate harness should score candidates.

## Relationships

- [[Meta-Harness]] — the arXiv paper this synthesis represents
- [[Natural-Language Agent Harnesses]] — related work on portable harness orchestration
- [[Agent Harnesses]] — broader category of orchestration patterns
- [[Harness Engineering]] — discipline of designing robust harness code
- [[Outer-Loop Optimization]] — the search paradigm Meta-Harness implements
- [[Coding Agents]] — the proposer type Meta-Harness leverages
