---
title: "Synthesis — OOLONG (Bertsch et al. Nov 2025): 2-Split Aggregation Benchmark, Frontier Models Fail Below 50% at 128K, DeepSeek-R1 Pathology"
type: source-synthesis
domain: tools-integration
status: processing
confidence: medium
maturity: seed
created: 2026-12-17
updated: 2026-12-17
sources:
  - id: arxiv-oolong-2511.02817
    type: paper
    url: https://arxiv.org/abs/2511.02817
    file: raw/papers/oolong-evaluating-long-context-reasoning-and-aggregation-capabilities.md
    description: "OOLONG: Evaluating Long Context Reasoning and Aggregation Capabilities (Bertsch, Pratapa, Mitamura, Neubig, Gormley — CMU; arXiv 2511.02817 v1, 2025-11-04) — introduces a benchmark requiring multi-step information aggregation over long inputs; even frontier models achieve <50% accuracy at 128K."
tags:
  - long-context
  - benchmark
  - multi-step-reasoning
  - information-aggregation
  - evaluation
  - cmu
  - arxiv-2511.02817
  - critical-role
  - d-and-d
relationships:
  - verb: builds-on
    targets:
      - Natural-Language Agent Harnesses
  - verb: compares-to
    targets:
      - BrowseComp-Plus
---

# OOLONG — Evaluating Long Context Reasoning and Aggregation Capabilities

> [!info] Source Reference
>
> | Attribute | Value |
> |-----------|-------|
> | Title | OOLONG: Evaluating Long Context Reasoning and Aggregation Capabilities |
> | Authors | Amanda Bertsch, Adithya Pratapa, Teruko Mitamura, Graham Neubig, Matthew R. Gormley |
> | Venue | Carnegie Mellon University, Language Technologies Institute |
> | arXiv ID | 2511.02817 |
> | Date | 2025-11-04 |
> | Project | [abertsch72/oolong](https://github.com/abertsch72/oolong) |
> | Data | [oolongbench/oolong-[synth, real]](https://github.com/oolongbench) |

---

## Summary

The OOLONG benchmark addresses a critical gap in long-context evaluation: most existing tasks rely on retrieval from one or a few sections of the context, allowing nearly all tokens to be disregarded as noise. OOLONG introduces **information aggregation over long inputs** — models must identify relevant segments, perform a subtask at each segment (e.g., classification), and then aggregate results to produce a final answer. Even frontier models struggle: GPT-5, Claude-Sonnet-4, and Gemini-2.5-Pro all achieve **<50% accuracy on both splits at 128K context**.

The benchmark has two splits:

| Split | Data | Description |
|-------|------|-------------|
| **OOLONG-synth** | Synthetic (ICL datasets) | Naturalistic synthetic tasks with fine-grained control over reasoning components; allows ablation studies |
| **OOLONG-real** | Real-world (Critical Role D&D transcripts) | Challenging questions over unscripted, long-form conversational data that cannot be trivially decomposed |

Key findings:
- **Temporal questions** are the most challenging for models, highlighting difficulty in temporal reasoning.
- **Reasoning effort** (high vs low) shows diminishing returns beyond 64K context — high effort slightly underperforms low effort at 256K on OOLONG-synth.
- **DeepSeek-R1** performs poorly on OOLONG-synth (below random baseline) despite doing well on OOLONG-real — pathologies include running out of context tokens and debating task intractability.
- **Gemini-2.5-Pro** excels on OOLONG-real but fails at longer OOLONG-synth contexts due to output token budget overruns and recitation filters.

---

## Key Insights

### 1. Aggregation as a Bottleneck, Not Classification

The paper argues that long-context tasks require three capabilities:
1. **Identify** relevant segments of input
2. **Classify/categorize** each segment
3. **Aggregate** results numerically (counting, summing, etc.)

Even when individual subtasks are trivial, the *aggregation* step becomes the bottleneck as context length grows. The authors confirm this via an ablation: providing gold labels in-context improves accuracy, but the improvement is modest (0.79–10.9 points), indicating the primary challenge is not classification error accumulation but rather identification and aggregation over long inputs.

### 2. Task Decomposition Matters

The benchmark is designed to be **non-trivially decomposable** — unlike Needle-in-a-Haystack (which could be solved by labeling each sentence individually), OOLONG-real data (unscripted D&D transcripts) cannot be easily split into component pieces. This forces models to perform multi-step reasoning in a single pass.

### 3. Temporal Reasoning Is the Hardest Subtask

On OOLONG-synth, **temporal questions** are consistently the most challenging for models, highlighting difficulty in temporal reasoning. This is reflected in both answer-type breakdowns and task-type comparisons.

### 4. Reasoning Effort Has Diminishing Returns

Specifying a higher reasoning effort is only useful for short contexts (≤64K). After 64K context length, high reasoning effort slightly underperforms low effort on OOLONG-synth — likely because the model commits to an enumeration strategy that exhausts context budget.

### 5. DeepSeek-R1 Pathology: Over-Planning

DeepSeek-R1 performs poorly on OOLONG-synth (below random baseline) despite doing well on OOLONG-real. Traces reveal pathologies including:
- 60% of traces provide no answer at all
- 64% end in incomplete sentences (context budget exhaustion)
- 17% spend time debating whether the task is impossible
- 4% refuse to respond completely

The issue appears to be that DeepSeek-R1's strategy of labeling every example before identifying relevant ones runs out of context tokens on information-dense synthetic tasks.

---

## Deep Analysis

### Task Taxonomy

#### OOLONG-synth

| Type | Description | Example |
|------|-------------|---------|
| **Counting** | Statistical properties of label distribution | "How many examples have label X?" |
| **User information** | Cross-reference with user ID field | "How many actions by user X?" |
| **Timeline** | Changes before/after dates, between years/months | "How many spell casts after 2024-06?" |

Context lengths: 1K to 4M tokens (powers of 2), with ~50 questions per dataset or 400 total in test split per context length.

#### OOLONG-real

| Type | Description |
|------|-------------|
| **Counting** | Total rolls, crits, spell casts per episode or across episodes |
| **Enumeration** | First N spells, last spell per episode (comma-separated list) |
| **Indexing** | Cumulative totals, Nth occurrence across episodes |

Context windows: 1–24 episode transcripts (55K–1.3M tokens), derived from Critical Role Season 1 (115 episodes).

### Leaderboard Results (128K context)

| Model | OOLONG-synth Avg | OOLONG-real Avg |
|-------|------------------|-----------------|
| GPT-5 | 61.24 | 47.00 |
| o3 | 44.86 | 37.45 |
| GPT-5-mini | 50.14 | 40.85 |
| Claude-Sonnet-4 | 50.04 | 48.02 |
| Gemini-2.5-Pro | 36.56 | 52.95 |
| o4-mini | 44.15 | 39.53 |
| GPT-5-nano | 41.02 | 39.31 |
| DeepSeek R1 | 13.20 | 32.00 |
| Llama-4-Maverick | 18.80 | 2.07 |

**Critical observation:** All evaluated models score **under 50% at 128K** on at least one split — there remains substantial headroom for long-context aggregation capabilities.

### Methodological Choices

- **Parsing:** Task prompts specify output format. On failure, extract last substring matching expected answer type.
- **Scoring:** Exact match for labels/dates/IDs/comparisons. Numerical answers get partial credit via `score(ˆy) = 0.75*|y−ˆy|`.
- **Random baseline:** Algorithmic, context-aware (e.g., return N/|L| for N examples and L labels).
- **Iterative solution warning:** The benchmark is designed to be *non-trivially decomposable* — unlike Needle-in-a-Haystack (which could be solved by labeling each sentence individually), OOLONG-real data (unscripted D&D transcripts) cannot be easily split into component pieces.

---

## Open Questions

- Can we design a synthetic benchmark that better isolates the aggregation bottleneck from classification difficulty?
- What architectural changes would enable models to better handle temporal reasoning over long contexts?
- Can iterative external memory (e.g., database queries) overcome the context exhaustion pathology observed in DeepSeek-R1?

---

## Relationships

- **BUILDS ON:** [[src-arxiv-natural-language-agent-harnesses|Synthesis — Natural-Language Agent Harnesses]]
- **COMPARES TO:** [[src-browsecomp-plus-a-more-fair-and-transparent-evaluation-benchmark-of-deep-researc|Synthesis — BrowseComp-Plus]]
- **USED BY:** [[src-oolong-and-longbench-pro-long-context-benchmarks-rlm-anchors|Synthesis — OOLONG + LongBench Pro: Long-Context Benchmarks Anchoring the RLM Thread]]
