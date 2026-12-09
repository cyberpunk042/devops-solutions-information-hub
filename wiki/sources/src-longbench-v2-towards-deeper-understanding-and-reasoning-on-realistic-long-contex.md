---
title: "Synthesis — LongBench v2: Towards Deeper Understanding and Reasoning on Realistic Long-context Multitasks"
aliases:
  - "Synthesis — LongBench v2"
  - "LongBench v2"
  - "LongBench-2"
type: source-synthesis
domain: ai-models
status: synthesized
confidence: high
maturity: seed
created: 2026-12-03
updated: 2026-12-03
sources:
  - id: arxiv-2412-15204-longbench-v2
    type: paper
    url: https://arxiv.org/pdf/2412.15204
    arxiv_id: 2412.15204
    file: raw/papers/longbench-v2-towards-deeper-understanding-and-reasoning-on-realistic-long-contex.md
    description: "LongBench v2 is a challenging multitask benchmark for long-context understanding and reasoning, consisting of 503 multiple-choice questions across six major task categories with contexts from 8k to 2M words. Human experts achieve only 53.7% accuracy in 15 minutes; best-performing LLM achieves 57.7% with longer reasoning (o1-preview)."
    authors:
      - Bai, Yushi
      - Tu, Shangqing
      - Zhang, Jiajie
      - Peng, Hao
      - Wang, Xiaozhi
      - Lv, Xin
      - Cao, Shulin
      - Xu, Jiazheng
      - Hou, Lei
      - Dong, Yuxiao
      - Tang, Jie
      - Li, Juanzi
    published: 2024-12-19
    ingested: 2026-04-27
tags: [long-context, evaluation-benchmark, multiple-choice, multi-task, human-performance, chain-of-thought, o1-preview, tsinghua, 2024, 2025, source-synthesis]
---

# Synthesis — LongBench v2: Deeper Understanding and Reasoning on Realistic Long-context Multitasks

## Summary

LongBench v2 (arXiv:2412.15204, Dec 2024) is a challenging multitask benchmark for long-context LLM comprehension, comprising 503 multiple-choice questions across six major task categories with contexts ranging from **8k to 2M words**. Key design principles: (1) **Length** 8k–2M words (majority under 128k), (2) **Difficulty** human experts achieve only **53.7%** in 15 minutes (vs. 25% random), (3) **Coverage** six task categories across realistic scenarios, (4) **Reliability** multiple-choice format for precise evaluation. The paper demonstrates that current LLMs struggle significantly: best direct-answering model scores **50.1%**, while the o1-preview model with longer reasoning achieves **57.7%**, surpassing human experts by 4%. This highlights that **scaling inference-time compute and reasoning ability** are crucial for long-context reasoning. The benchmark is designed to push models beyond shallow retrieval into deep understanding and reasoning.

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | **Title** | LongBench v2: Towards Deeper Understanding and Reasoning on Realistic Long-context Multitasks |
> | **arXiv ID** | 2412.15204 |
> | **Published** | 2024-12-19 |
> | **URL** | https://arxiv.org/pdf/2412.15204 |
> | **Type** | Preprint paper (21 pages) |
> | **Authors** | Bai, Yushi; Tu, Shangqing; Zhang, Jiajie; Peng, Hao; Wang, Xiaozhi; Lv, Xin; Cao, Shulin; Xu, Jiazheng; Hou, Lei; Dong, Yuxiao; Tang, Jie; Li, Juanzi |
> | **Institutions** | Tsinghua University (lead); Zhipu.AI |
> | **Questions** | 503 multiple-choice |
> | **Context range** | 8k–2M words (median 54k, avg 104k) |
> | **Task categories** | 6 major, 20 subtasks |
> | **Human accuracy** | 53.7% (15-min limit) |
> | **Best LLM accuracy** | 57.7% (o1-preview, with CoT) |
> | **Construction effort** | 97 annotators; 24 reviewers; ~100,000 CNY |

## Key Insights

### 1. Existing Benchmarks Lack Deep Reasoning

> "Existing long-context benchmarks fail to reflect long-context LLMs’ deep understanding capabilities across diverse tasks. They often focus on extractive questions where answers are directly found in the material, a challenge easily handled by modern long-context models."

This is the paper's core thesis: previous benchmarks (LongBench, ZeroSCROLLS, LooGLE, ∞-bench, Ruler, HELMET) primarily test shallow retrieval or synthetic tasks, not real-world deep comprehension. The benchmark gap motivates LongBench v2.

### 2. Four Design Principles

1. **Length**: 8k–2M words, majority under 128k (matches current LLM context windows)
2. **Difficulty**: Human experts achieve only 53.7% in 15 minutes (vs. 25% random guessing)
3. **Coverage**: Six realistic task categories
4. **Reliability**: Multiple-choice format eliminates fuzzy metrics like F1/ROUGE

The human baseline is the key innovation — by requiring human experts to spend significant time (median 8.9 min, 53.7% accuracy), the benchmark ensures questions are genuinely challenging.

### 3. Six Task Categories, 20 Subtasks

| Category | Description | Subtasks |
|----------|-------------|----------|
| **Single-Document QA** | Academic, literary, legal, financial, governmental, detective, event ordering | 8 subtasks |
| **Multi-Document QA** | Requires synthesizing evidence from multiple documents | 5 subtasks |
| **Long In-Context Learning** | Learning new skills from long context (user guides, translation, many-shot) | 3 subtasks |
| **Long-Dialogue History Understanding** | Agent or user-LLM conversation memory | 2 subtasks |
| **Code Repository Understanding** | Multi-file code comprehension and reasoning | 1 subtask |
| **Long Structured Data Understanding** | Tables and knowledge graphs | 2 subtasks |

The **detective QA** and **event ordering** subtasks are particularly novel — they require narrative comprehension and temporal reasoning.

### 4. Data Construction Pipeline (Five-Step Review)

1. **Document Collection**: Annotators upload personally used documents (papers, textbooks, novels) via platform
2. **Data Annotation**: Propose multiple-choice question with question, options, answer, evidence
3. **Automated Review**: Three 128k-context LLMs (GPT-4o-mini, GLM-4-Air, GLM-4-Flash); if all correct, reject
4. **Manual Review**: Human experts download files and attempt to answer within 3 min (easy) or 15 min (hard). Reject if human answers correctly too quickly.
5. **Data Revision**: Failed cases go back to annotator; 5 revision limit before termination

The **incentive system** encourages quality: base 100 CNY only for passed data; length rewards (20/40/50 CNY for >32k/64k/>128k); difficulty rewards (50 CNY for hard-set data where ≥2 models fail and human needs >10 min).

### 5. Performance Gap Between Models

| Model | Accuracy | Notes |
|-------|----------|-------|
| **o1-preview** | **57.7%** | Best overall; exceeds human (53.7%) |
| GPT-4o | 50.1% | Best non-reasoning model |
| GPT-4o-mini | 29.3% | Struggles significantly |
| Llama-3.1-70B | 31.6% | Large open-source lags proprietary |
| Qwen2.5-72B | 39.4% | Strong open-source performer |
| GLM-4-9B | 30.2% | Small models perform near random |

**Key observation**: The **o1-preview vs GPT-4o gap** (57.7% vs 50.1%, +7.6 pp) is attributable to longer reasoning. This supports the thesis that **scaling inference-time compute** is essential for long-context reasoning.

### 6. Chain-of-Thought (CoT) Improvements

CoT (explicit reasoning before final answer) yields:
- **+3.4% average improvement** for open-source models
- **+8.5% improvement** for o1-mini vs GPT-4o-mini
- **+7.6% improvement** for o1-preview vs GPT-4o

This reinforces that **reasoning effort** matters more than raw model quality for long-context tasks.

### 7. RAG Does Not Solve the Problem

RAG with 128k retrieved context:
- Qwen2.5: +4.1% with RAG (best at 32k)
- GPT-4o: **-0.6%** with RAG vs full context

**Conclusion**: The benchmark questions are **not solvable via retrieval alone**. Models must read, integrate, and reason across the full context.

### 8. Effective Context Length < Claimed Length

Models perform best on **shorter contexts (<32k)**, not longest. Even the best model (o1-preview) scores **5.6% below human** in the 32k–128k range, despite having claimed 200k+ context.

This suggests the bottleneck is not raw reading capacity but **long-range dependency handling and complex logical reasoning** over extended spans.

### 9. Human Baseline Is Critical

Human experts achieve **53.7% accuracy in 15 minutes** (median solving time 8.9 min). This is:
- **2.1× random guessing** (25%)
- **Higher than any LLM** (57.7% o1-preview is the first to surpass humans)
- A meaningful target: models must **surpass human experts**, not just achieve high F1

The benchmark's human baseline makes it **grounded in real-world difficulty** rather than synthetic difficulty.

## Deep Analysis

### Why Human Experts Struggle

The median 8.9-minute solving time and 53.7% accuracy indicate questions are genuinely challenging, not trivial. This is the benchmark's most important feature — many previous benchmarks were "solved" by retrieval models (perfect Needle-in-a-Haystack recall), but LongBench v2 forces genuine reading comprehension.

### The o1-preview Breakthrough

o1-preview's 57.7% vs 50.1% for GPT-4o (+7.6 pp) is the first LLM to **surpass human experts**. The paper attributes this to longer reasoning, not just larger capacity. This suggests:
- Reasoning paradigm shift matters more than model size
- Inference-time compute scaling is effective for long-context tasks
- Current models are "reasoning-limited," not "capacity-limited"

### Task Performance by Category

| Task Category | Human | Best LLM (o1-preview) | Gap |
|---------------|-------|----------------------|-----|
| Single-Doc QA | 53.7% | 64.6% | +10.9 pp |
| Multi-Doc QA | 36% | 62.6% | +26.6 pp |
| Long ICL | 63% | 65.3% | +2.3 pp |
| Dialogue History | 79% | 55.0% | -24.0 pp |
| Code Repo | 44% | 58.1% | +14.1 pp |
| Structured Data | 73% | 51.1% | -21.9 pp |

**Observation**: Models excel at **single-document QA** but lag significantly on **dialogue history** and **structured data**. This suggests LLMs have learned document reading but not conversation tracking or table/structured-data integration.

### LongBench v2 vs LongBench Pro

| Aspect | LongBench v2 | LongBench Pro |
|--------|--------------|---------------|
| **Papers** | 503 questions | 1,500 questions |
| **Languages** | English only | English + Chinese |
| **Task categories** | 6 major, 20 subtasks | 11 primary, 25 secondary |
| **Difficulty calibration** | Human baseline only | Human + model tier calibration |
| **Length range** | 8k–2M words | 8k–256k tokens |
| **Best performer** | o1-preview (57.7%) | Gemini-2.5-Pro (73.42%) |
| **Open-source leader** | Qwen2.5-72B (39.4%) | DeepSeek-V3.2 (67.82%) |

LongBench Pro is the **successor benchmark** with expanded scale, bilingual support, and more sophisticated difficulty calibration. v2 established the human-baseline approach; Pro refined it with collaborative human-model construction.

## Relationships

- **PREDECESSOR TO**: [[src-longbench-pro-a-more-realistic-and-comprehensive-bilingual-long-context-evaluati|LongBench Pro]] — v2 established the human-baseline approach; Pro expands with bilingual support and difficulty calibration
- **RELATES TO**: [[src-browsecomp-plus-a-more-fair-and-transparent-evaluation-benchmark-of-deep-researc|BrowseComp-Plus]] — parallel work on evaluation fairness; both emphasize human-verified difficulty and controlled experimentation
- **RELATES TO**: [[src-oolong-evaluating-long-context-reasoning-and-aggregation-capabilities|Oolong — Evaluating Long Context Reasoning]] — comparative benchmark focusing on aggregation capabilities; LongBench v2 emphasizes multi-task coverage
- **SOURCES**: [[long-context-models]] — v2 provides the definitive evaluation framework for long-context LLM performance measurement
- **SOURCES**: [[chain-of-thought-prompts]] — Demonstrates CoT provides +3.4% average improvement for open-source models; reasoning effort matters

## Backlinks

[[LongBench Pro]]
[[BrowseComp Plus]]
[[Oolong — Evaluating Long Context Reasoning]]
[[long-context-models]]
[[chain-of-thought-prompts]]

## Source Notes

**Confidence: high** for:
- Architecture and methodology (6 categories, 20 subtasks, five-step pipeline)
- Performance numbers (46 models evaluated, multiple inference settings)
- Human baseline (15-min limit, 53.7% accuracy, 97 annotators, 24 reviewers)

**Medium confidence** for forward-looking claims (e.g., "models will eventually surpass humans on all categories") — these are author interpretations, not empirically proven facts.

**Context matters**: v2 measures long-context **comprehension and reasoning**, not general intelligence. A 57.7% score reflects proficiency on this specific benchmark, not overall LLM capability.

**Limitations noted by authors**:
- Benchmark size (503 samples) may be vulnerable to randomness
- English-only (no cross-lingual evaluation)
- Length distribution uneven across tasks (hard to compare across length ranges)

The paper's construction methodology (human-model collaborative, rigorous review, human baseline) sets a new standard for long-context evaluation. Future benchmarks should adopt these practices.
