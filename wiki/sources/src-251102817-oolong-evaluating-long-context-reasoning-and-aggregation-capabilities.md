---
title: "OOLONG: Evaluating Long Context Reasoning and Aggregation Capabilities"
aliases:
  - "OOLONG Benchmark — arXiv 2511.02817"
  - "OOLONG-synth + OOLONG-real — Long Context Aggregation Tasks"
type: source-synthesis
domain: ai-evaluation
status: draft
confidence: high
maturity: seed
priority: P1
created: 2026-12-05
updated: 2026-12-05
last_reviewed: 2026-12-05
sources:
  - id: raw-paper-oolong-evaluating-long-context-reasoning-and-aggregation-capabilities
    type: paper
    url: https://arxiv.org/pdf/2511.02817
    arxiv_id: 2511.02817
    file: raw/papers/oolong-evaluating-long-context-reasoning-and-aggregation-capabilities.md
    description: "Original OOLONG paper — Bertsch, Pratapa, Mitamura, Neubig, Gormley (CMU), Nov 4 2025 preprint."
  - id: arxiv-2511.02817
    type: external
    file: https://arxiv.org/abs/2511.02817
    description: "Original arXiv paper (2511.02817) — Bertsch et al. (CMU), Nov 4 2025 preprint."
  - id: github-oolong
    type: external
    file: https://github.com/abertsch72/oolong
    description: "Data and evaluation harness — abertsch72/oolong."
  - id: critrolestats
    type: external
    file: https://www.critrolestats.com/
    description: "Fan project tracking Critical Role D&D statistics."
tags: [long-context, information-aggregation, multi-hop-reasoning, oolong, oolong-synth, oolong-real, critical-role, dnd-transcripts, long-context-evaluation, frontier-models, gpt-5, claude-sonnet-4, gemini-2-5-pro]
---

# OOLONG: Evaluating Long Context Reasoning and Aggregation Capabilities

**arXiv:** 2511.02817  
**Authors:** Bertsch, Amanda; Pratapa, Adithya; Mitamura, Teruko; Neubig, Graham; Gormley, Matthew R.  
**Institution:** Carnegie Mellon University, Language Technologies Institute  
**Date:** November 4, 2025 (preprint)  
**DOI:** /2511.02817v1  
**Code:** https://github.com/abertsch72/oolong  
**Data:** https://github.com/oolongbench/oolong-[synth, real]  

---

## Summary

OOLONG is a benchmark for long-context reasoning tasks that require analyzing individual chunks of text on an atomic level and then aggregating these analyses to answer distributional questions. Unlike prior benchmarks that focus on retrieval from one or more sections, OOLONG requires models to reason over large quantities of examples, perform both classification and counting in-context, and reason over temporal and user relations.

Even frontier models struggle on OOLONG, with GPT-5, Claude-Sonnet-4, and Gemini-2.5-Pro all achieving less than 50% accuracy on both splits at 128K context.

The benchmark is separated into two task sets:
- **OOLONG-synth**: Naturalistic synthetic tasks constructed from existing in-context learning datasets, enabling fine-grained control and ablation.
- **OOLONG-real**: Downstream setting using real conversational data (Critical Role D&D transcripts).

---

## Key Insights

- **Information aggregation is challenging** — Models struggle not because of labeling but because of identifying relevant context and aggregating results across large inputs.
- **Temporal reasoning is hardest** — Questions requiring date/month/year outputs show significantly lower performance.
- **Frontier models underperform at scale** — All evaluated models score under 50% at 128K context; performance drops with increasing context length.
- **DeepSeek R1 pathologies** — On information-dense OOLONG-synth, DeepSeek R1 exhibits high failure rates (60% no answer, 64% incomplete sentences).
- **Gemini 2.5 Pro API quirks** — The model exceeds max token count at longer contexts and returns empty output instead of partial credit.

---

## Key Concepts

### OOLONG-synth

A synthetic benchmark constructed from 10 common text classification datasets (Spam, TREC-QC-coarse, AGNews, App Reviews, Formality, IMDB reviews, HiTZ Negation, Yahoo Topics, MultiNLI, Metaphors) with between 2–10 labels.

**Three question types (increasing complexity):**
1. **Counting questions** — Statistical properties of label distribution (most frequent label, count per class).
2. **User information questions** — Cross-reference with user ID field.
3. **Timeline questions** — Changes in distribution before/after dates, between years/months.

**Context construction:**
- Target ~500K tokens per window.
- Sample label distribution to avoid models using global distribution clues.
- Sample date and user ID per instance (80% IDs in top 20% common, dates from ~40-month range).
- Each context window yields 25 questions (prompt caching).
- Two context windows per dataset → 50 questions per dataset, 400 total per test length.
- Tested at powers of 2 from 1K to 4M tokens.

### OOLONG-real

Questions derived from Critical Role D&D roleplaying game transcripts (first campaign: 115 episodes, 4–5 hours each).

**Source:** Critical Role Dungeons and Dragons Dataset (CRD3) + CritRoleStats fan annotations.

**Question types (Table 3):**
- **Counting** — Total rolls, crits, spell counts, character spell counts.
- **Enumeration** — First N spells, last spell per episode.
- **Indexing** — Cumulative totals, spell order by episode.

**Context windows:** 1–24 episodes (55K–1.3M tokens, real conversational data).

---

## Evaluation Setup

### Baseline (non-trivial)
1. n-way choice → select valid answer at random.
2. Numerical answer → return N/|L| (number of data points / label set size).
3. Date/user ID → sample from list in context.

### Parsing
- Task prompts specify output format.
- Best-effort extraction; if template not present, use last substring matching desired type.

### Scoring
- Label/date/user ID/comparison → exact match.
- Numerical answers → `score(ŷ) = 0.75^|y−ŷ|` (partial credit for close answers).
- List answers → set overlap.

### Key design note
OOLONG-synth *could* be solved iteratively (label each example, then aggregate), but this reflects real-world user behavior: queries are underspecified, users add context rather than subdivide tasks, and file-upload systems encourage single large blocks of context.

---

## Results (Table 4 Summary)

| Model | Avg. 8K–128K | 8K | 16K | 32K | 64K | 128K |
|---|---|---|---|---|---|---|
| **GPT-5** | **70.75** | 85.6 | 84.4 | 76.1 | 61.2 | **46.4** |
| **o3** | 62.37 | 86.8 | 79.5 | 63.2 | 44.9 | 37.5 |
| **GPT-5-mini** | 63.68 | 85.1 | 77.7 | 64.6 | **50.1** | 40.9 |
| **Claude-Sonnet-4** | 58.18 | 74.4 | 62.8 | 55.7 | 50.0 | **48.0** |
| **o4-mini** | 56.74 | 83.1 | 65.1 | 51.9 | 44.2 | 39.5 |
| **Gemini-2.5-Pro** | 55.29 | 88.1 | 70.0 | 56.8 | 36.6 | 25.1 |
| **GPT-5-nano** | 50.73 | 71.0 | 54.5 | 47.8 | 41.0 | 39.3 |
| **DeepSeek R1** | 13.11 | 13.9 | 13.7 | 12.9 | 13.2 | 11.9 |
| **Llama-4-Maverick** | 16.37 | 15.0 | 16.3 | 15.4 | 16.4 | 18.8 |

**Key observations:**
- All models < 50% at 128K (GPT-5 best at 46.4%, Claude-Sonnet-4 at 48.0%).
- Performance drops significantly with increasing context length.
- DeepSeek R1 struggles on OOLONG-synth (< random baseline) despite strong OOLONG-real performance.
- Gemini-2.5-Pro drops sharply at longer contexts (API max token issues, recitation filter).
- Even "high reasoning effort" offers little benefit beyond 64K.

### OOLONG-real (55K–175K tokens)
| Model | 55K | 118K | 175K |
|---|---|---|---|
| **GPT-5** | 58.7 | 45.7 | 36.5 |
| **Gemini-2.5-Pro** | 60.1 | 50.8 | 47.9 |
| **Claude-Sonnet-4** | 50.6 | 33.0 | 26.7 |

---

## Analysis

### Why is aggregation hard? (§4.1)

- **Identification bottleneck**, not labeling — Adding gold labels improves scores but gains shrink with length; improvement is 0.79–10.9 points.
- **Reasoning behavior matters less** — High vs low reasoning effort shows little difference beyond 64K.
- **Pathologies in DeepSeek R1** — 60% traces have no answer; 64% end incomplete; 17% debate task impossibility.

### Task-type breakdown (Figure 4)
- **Temporal questions** are consistently most difficult.
- **Date/month/year output** shows larger performance gaps between models (GPT-5 vs GPT-5-nano: >4×).
- Claude-Sonnet-4 relatively stronger on numerical reasoning.

### Differences between splits
- **Gemini-2.5-Pro** strong on OOLONG-real but drops on OOLONG-synth (max token exceeded → empty output).
- **DeepSeek R1** weak on OOLONG-synth (dense input triggers pathologies) but strong on OOLONG-real.

---

## Limitations

1. **Context length mismatch** — OOLONG-synth uses fixed token buckets; OOLONG-real uses episode counts.
2. **Data contamination risk** — IMDB reviews and similar datasets likely in training data.
3. **Synthetic vs real gap** — OOLONG-synth allows trivial decomposition (if models knew the structure); OOLONG-real does not.

---

## Release

The authors release:
- OOLONG data and evaluation harness
- Two splits: OOLONG-synth (synthetic ICL tasks) and OOLONG-real (Critical Role D&D)

---

## Relationships

- RELATES TO: [[src-recursive-language-models-mit-oasys|Recursive Language Models — RLM]]
- RELATES TO: [[src-250806600-browsecomp-plus-a-more-fair-and-transparent-evaluation-benchmark-of-de.md|BrowseComp+ Benchmark]]
- RELATES TO: [[src-241215204-longbench-v2-towards-deeper-understanding-and-reasoning-on-realistic-l.md|LongBench-v2 Benchmark]]
- FEEDS INTO: [[oolong-and-longbench-pro-long-context-benchmarks-rlm-anchors|OOLONG + LongBench Pro Benchmarks]]
- FEEDS INTO: [[browsecomp-plus-and-longbench-v2-rlm-table-1-benchmarks|BrowseComp+ + LongBench v2 Benchmarks]]
- FEEDS INTO: [[src-251224601-recursive-language-models.md|Recursive Language Models — RLM (OOLONG anchor)]]
- IMPLEMENTS PARADIGM: [[oolong-long-context-benchmark|Long Context Benchmark — OOLONG]]

---

## Backlinks

[[Recursive Language Models — RLM]]
[[BrowseComp+ Benchmark]]
[[LongBench-v2 Benchmark]]
[[OOLONG + LongBench Pro Benchmarks]]
[[BrowseComp+ + LongBench v2 Benchmarks]]
[[Recursive Language Models — RLM (OOLONG anchor)]]
[[Long Context Benchmark — OOLONG]]
