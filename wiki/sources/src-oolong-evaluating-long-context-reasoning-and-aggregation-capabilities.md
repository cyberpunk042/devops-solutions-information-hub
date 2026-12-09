---
title: "Synthesis — Oolong: Evaluating Long Context Reasoning and Aggregation Capabilities"
aliases:
  - "Synthesis — Oolong"
  - "Oolong Benchmark"
  - "Oolong Evaluation"
type: source-synthesis
domain: ai-models
status: synthesized
confidence: high
maturity: seed
created: 2026-12-03
updated: 2026-12-03
sources:
  - id: arxiv-2511.02817-oolong
    type: paper
    url: https://arxiv.org/pdf/2511.02817
    arxiv_id: 2511.02817
    file: raw/papers/oolong-evaluating-long-context-reasoning-and-aggregation-capabilities.md
    description: "Original paper introducing Oolong, a benchmark for long-context reasoning and aggregation tasks requiring atomic-level analysis of text chunks and aggregation to answer distributional questions."
    authors:
      - Bertsch, Amanda
      - Pratapa, Adithya
      - Mitamura, Teruko
      - Neubig, Graham
      - Gormley, Matthew R.
    published: 2025-11-04
    ingested: 2026-04-27
    institutions:
      - Carnegie Mellon University, Language Technologies Institute
tags:
  - long-context
  - evaluation-benchmark
  - reasoning
  - aggregation
  - distributional-questions
  - cmu
  - lti
  - arxiv-2511-02817
  - 2025
  - 2026-11-04
---

# Synthesis — Oolong: Evaluating Long Context Reasoning and Aggregation Capabilities

## Summary

Oolong is a benchmark for evaluating long-context reasoning tasks that require **analyzing individual chunks of text on an atomic level and then aggregating these analyses to answer distributional questions**. Unlike prior long-context benchmarks that rely on retrieval from one or more sections of context (allowing nearly all tokens to be disregarded as noise), Oolong requires models to process the entire input and perform in-context classification and counting. The benchmark is split into two task sets: **Oolong-synth** (naturalistic synthetic tasks with ablatable components) and **Oolong-real** (reasoning over real-world conversational data from Dungeons & Dragons transcripts). Even frontier models struggle on Oolong: GPT-5, Claude-Sonnet-4, and Gemini-2.5-Pro all achieve less than 50% accuracy on both splits at 128K context. The authors release the data and evaluation harness to enable further development of models that can reason over large quantities of text.

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | **Title** | Oolong: Evaluating Long Context Reasoning and Aggregation Capabilities |
> | **arXiv ID** | 2511.02817 |
> | **Submitted** | 4 Nov 2025 |
> | **Published** | 2025-11-04 |
> | **URL** | https://arxiv.org/pdf/2511.02817 |
> | **Type** | Preprint paper (14 pages) |
> | **Authors** | Amanda Bertsch, Adithya Pratapa, Teruko Mitamura, Graham Neubig, Matthew R. Gormley |
> | **Institutions** | Carnegie Mellon University, Language Technologies Institute |
> | **Task sets** | Oolong-synth (naturalistic synthetic), Oolong-real (real-world D&D transcripts) |
> | **Question types** | Counting, User, Timeline (temporal) |
> | **Models evaluated** | GPT-5, GPT-5-mini, GPT-5-nano, o3, o4-mini, Claude-Sonnet-4, Gemini-2.5-Pro, DeepSeek-R1, Llama-4-Maverick |
> | **Key finding** | All frontier models <50% at 128K; performance drops with context length; temporal reasoning most challenging |
> | **Release status** | Data and evaluation harness released |

## Key Insights

### 1. Oolong Solves a Different Problem Than NIAH-style Benchmarks

The abstract explicitly contrasts Oolong with existing benchmarks:

> "While several carefully designed long-context evaluations have recently been released, these evaluations tend to rely on retrieval from one or more sections of the context, which allows nearly all of the context tokens to be disregarded as noise."

**Key distinction**: Needle-in-haystack (NIAH) and RULER-style benchmarks test retrieval — find the single relevant section. Oolong tests **dense access reasoning** — every chunk contributes, aggregation is required.

### 2. Two Task Sets: Synth and Real

| Task Set | Approach | Use Case |
|----------|----------|----------|
| **Oolong-synth** | Naturalistic synthetic tasks over ICL datasets | Component ablation, controlled experimentation |
| **Oolong-real** | Real-world conversational data (D&D transcripts) | Naturalistic reasoning, real-world complexity |

**Oolong-synth**: Uses 10 text classification datasets (Spam, TREC-QC, AGNews, App Reviews, Formality, IMDB, HiTZ, Yahoo Topics, MultiNLI, Metaphors). Questions test counting, user-based filtering, and temporal reasoning over artificially constructed contexts.

**Oolong-real**: Uses Critical Role D&D transcripts with human-annotated gold answers. Questions ask about dice rolls, spells cast, and character statistics — requiring aggregation over unscripted, naturalistic conversation.

### 3. Three Question Types

All questions require identifying relevant segments, performing a subtask at each segment, and aggregating results:

| Type | Description | Example |
|------|-------------|---------|
| **Counting** | Statistical properties of label distribution | "Which label is most common?" "How many instances have label X?" |
| **User** | Cross-reference with user ID field | "Which user is most represented?" "Which user has the most instances with label X?" |
| **Timeline** | Temporal reasoning about changes over time | "Was label X more common before date Y?" "Which month did label X first become most common?" |

### 4. Performance Landscape

From Table 4 (128K context):

| Model | Oolong-synth Avg | Oolong-real Avg |
|-------|------------------|-----------------|
| **GPT-5** | 46.36 | 36.53 |
| **o3** | 37.45 | 33.57 |
| **GPT-5-mini** | 40.85 | 29.90 |
| **Claude-Sonnet-4** | 48.02 | 32.98 |
| **o4-mini** | 39.53 | 21.77 |
| **GPT-5-nano** | 39.31 | 26.82 |
| **DeepSeek-R1** | 11.87 | 20.81 |
| **Llama-4-Maverick** | 18.80 | 1.62 |

**All models <50% at 128K** — even the strongest (GPT-5 at 46.36%) is well below ceiling.

### 5. Temporal Reasoning Is the Hardest

Figure 4 shows performance breakdown by question type:

| Type | GPT-5-nano | GPT-5-mini | GPT-5 | o4-mini | o3 | Claude-Sonnet-4 |
|------|------------|------------|-------|---------|----|-----------------|
| **Counting** | ~70% | ~80% | ~85% | ~83% | ~87% | ~74% |
| **User** | ~60% | ~70% | ~80% | ~70% | ~78% | ~63% |
| **Timeline** | ~35% | ~50% | ~65% | ~45% | ~55% | ~50% |

**Timeline questions consistently hardest** — models struggle with before/after date reasoning.

### 6. Pathology: DeepSeek-R1 Below Random Baseline

DeepSeek-R1 achieves **13.11% average on Oolong-synth**, below the algorithmic random baseline. Manual inspection reveals:

- 60% of traces provide no answer at all
- 64% end in incomplete sentences (run out of context)
- 17% debate task impossibility
- 4% refuse to respond completely

**Root cause**: Overly agentic strategy of labeling every example before identifying relevant ones exhausts context.

### 7. Oolong-synth Enables Ablation

Because Oolong-synth uses independent examples from source datasets, researchers can:

- Vary context length (powers of 2 from 1K to 4M)
- Provide gold labels in-context to isolate aggregation from classification
- Ablate components systematically

Figure 5 shows that providing gold labels improves accuracy but only by 10.9 to 0.79 points — suggesting the bottleneck is aggregation, not classification.

### 8. Oolong-real: Real-World Conversational Reasoning

The Oolong-real dataset:

- Uses Critical Role D&D transcripts (115 episodes)
- Human-annotated gold answers via CritRoleStats
- Questions about dice rolls, spells, character statistics
- Context windows: 1-24 episodes (55K-1.3M tokens)

This is "not simple to reframe as an iterative task" — unlike Oolong-synth, the input cannot be trivially decomposed.

## Deep Analysis

### Construction Pipeline

**Oolong-synth**:
1. Collect 10 text classification datasets (2-10 labels each)
2. Filter mislabeled examples (screen out examples both GPT-4.1-nano and Llama-4-Maverick get wrong)
3. Sample context windows with controlled distribution over labels
4. Add metadata: date, user ID
5. Generate questions (counting, user, timeline)
6. Use same context window for 25 questions (prompt caching)

**Oolong-real**:
1. Collect Critical Role transcripts from CRD3 dataset
2. Use human-annotated statistics from CritRoleStats
3. Design questions covering single and multi-episode analysis
4. Generate gold answers via human-annotated stats

### Evaluation Details

**Parsing**: Task prompts specify output format. Best-effort extraction; if template missing, use last substring matching desired type.

**Scoring**:
- Exact match for labels, dates, user IDs, comparisons
- Numerical: `score = 0.75 * |y - ŷ|` (partial credit for close answers)
- Set overlap for list answers

**Random baseline**: Algorithmic, not uniform:
- n-way choice: select from valid answers uniformly
- Numerical answer: return N/|L| (count divided by label set size)
- Date/user ID: sample from context

### Why This Task Is Hard

From Section 1:

> "Each individual subtask is easy to perform for both humans and LLMs. The key challenge is to break down the task into individual subtasks and to aggregate the results of these subtasks."

**Multi-step reasoning**: The benchmark measures *long-context reasoning*, not *single-step reasoning*. Frontiers models excel at classification and counting in isolation, but struggle when they must:

1. Identify relevant segments across 128K+ tokens
2. Perform classification/counting at each segment
3. Aggregate results numerically

This is O(N) reasoning — every chunk matters — not O(1) retrieval.

### Aggregation vs Classification

The ablation in Figure 5 shows that providing gold labels improves accuracy but the gap between GPT-5-nano and GPT-5 persists regardless. This suggests:

- The performance difference is not primarily due to misclassification errors
- The true bottleneck is identification and aggregation of information over long context

### Gemini-2.5-Pro Pathology

Gemini-2.5-Pro excels on Oolong-real but falls below random on Oolong-synth at longer contexts. Two API-specific failure modes:

1. **Output token limit exceeded**: No tokens returned if max token count exceeded during reasoning
2. **Recitation filter**: Returns empty output if substantial regurgitation detected

Neither behavior occurs on Oolong-real because D&D transcripts are less likely to trigger filters.

## Relationships

- **DERIVES FROM** [[LongBench v2 — Towards Deeper Understanding and Reasoning on Realistic Long Context]] — both measure long-context reasoning; Oolong emphasizes aggregation over retrieval
- **DERIVES FROM** [[BrowseComp Plus — Fair and Transparent Evaluation]] — both provide controlled, reproducible evaluation; Oolong focuses on distributional reasoning
- **ENABLES** [[evaluation-benchmarks]] — Provides the first benchmark specifically designed for information aggregation over long context
- **RELATES TO** [[src-recursive-language-models|Recursive Language Models]] — RLM-Qwen3-8B achieves 56.5% on Oolong `trec_coarse` split at 131K (114% improvement over base GPT-5)
- **RELATES TO** [[LongBench Pro — A More Realistic and Comprehensive Bilingual Long Context Evaluation]] — Parallel benchmark; LongBench Pro uses human-model collaborative construction, Oolong uses synthetic + real splits
- **RELATES TO** [[Ruler]] — RULER tests multi-hop tracing and aggregation tasks; Oolong is more focused on distributional aggregation
- **RELATES TO** [[Helmet]] — HELMET expands RULER to include downstream task evaluation; Oolong is purely long-context aggregation focused

## Backlinks

[[LongBench v2 — Towards Deeper Understanding and Reasoning on Realistic Long Context]]
[[BrowseComp Plus — Fair and Transparent Evaluation]]
[[evaluation-benchmarks]]
[[Recursive Language Models]]
[[LongBench Pro — A More Realistic and Comprehensive Bilingual Long Context Evaluation]]
[[Ruler]]
[[Helmet]]
[[2026 Consumer Hardware AI Stack]]
[[ai-infrastructure-decision-framework-2026|AI Infrastructure Decision Framework 2026]]

## Source Notes

The source is a CMU/LTI research paper introducing Oolong, a benchmark for long-context reasoning and aggregation. The paper is methodologically rigorous:

**High confidence**:
- Task design (counting, user, timeline question types)
- Construction pipeline (ICL dataset filtering, context window sampling)
- Leaderboard results (9 models, multiple context lengths)
- Pathology analysis (DeepSeek-R1 traces, Gemini API failures)
- Ablation results (label-providing study, short-context performance)

**Medium confidence** (authors' interpretation):
- "Information aggregation is the bottleneck" — plausible but hard to prove definitively
- "Frontier models struggle" — empirically supported by the 46.36% ceiling
- "We release the data and evaluation harness" — pending external verification

The benchmark context matters: scores are specific to **long-context information aggregation**, not general intelligence. A 46.36% Oolong score from GPT-5 reflects capability on this specific task class, not overall model quality. Oolong is to long-context aggregation what BigBench is to broad capability testing — it defines a narrow but important performance surface.

Confidence is high for Layer 1 synthesis (task design, construction, leaderboard). Deeper dives (full trace analysis, prompt templates, evaluation harness code) would require ingesting the paper PDF and any released code.
