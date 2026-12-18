---
title: "Synthesis — LongBench v2: Towards Deeper Understanding and Reasoning on Realistic Long-context Multitasks"
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
maturity: seed
created: 2026-12-17
updated: 2026-12-17
sources:
  - id: arxiv-longbench-v2-2412.15204
    type: paper
    url: https://arxiv.org/abs/2412.15204
    file: raw/papers/longbench-v2-towards-deeper-understanding-and-reasoning-on-realistic-long-contex.md
    description: "LongBench v2: Towards Deeper Understanding and Reasoning on Realistic Long-context Multitasks (Bai et al., arXiv 2412.15204, 2024-12-20) — introduces a challenging multitask benchmark with 503 multiple-choice questions requiring deep understanding across six major task categories. Demonstrates that the best open models achieve only 50.1% accuracy while o1-preview reaches 57.7%, surpassing human baseline by 4%."
tags:
  - evaluation-benchmark
  - long-context
  - reasoning
  - multi-task
  - multiple-choice
  - human-performance
  - open-source
  - proprietary-models
  - arxiv-2412.15204
relationships:
  - verb: extends
    targets:
      - LongBench
  - verb: compares-to
    targets:
      - OOLONG
      - Recursive Language Models
      - Meta-Harness
  - verb: relates-to
    targets:
      - Long-context understanding
      - Inference-time scaling
      - Chain-of-thought
      - Reasoning models
---

# LongBench v2 — A Challenging Multitask Benchmark for Long-context Understanding and Reasoning

> [!info] Source Reference
>
> | Attribute | Value |
> |-----------|-------|
> | Title | LongBench v2: Towards Deeper Understanding and Reasoning on Realistic Long-context Multitasks |
> | Authors | Bai, Yushi; Tu, Shangqing; Zhang, Jiajie; Peng, Hao; Wang, Xiaozhi; Lv, Xin; Cao, Shulin; Xu, Jiazheng; Hou, Lei; Dong, Yuxiao; Tang, Jie; Li, Juanzi |
> | Venue | Tsinghua University, Zhipu.AI |
> | arXiv ID | 2412.15204 |
> | Date | 2024-12-20 |
> | Project page | https://longbench2.github.io |

## Summary

LongBench v2 is a benchmark designed to assess LLMs' ability to handle long-context problems requiring **deep understanding and reasoning** across realistic multitasks. Unlike earlier long-context benchmarks that focus on extractive questions easily solved by modern models (e.g., Needle-in-a-Haystack), LongBench v2 emphasizes deep comprehension through 503 challenging multiple-choice questions across six major task categories: single-document QA, multi-document QA, long in-context learning, long-dialogue history understanding, code repository understanding, and long structured data understanding.

The benchmark achieves challenging difficulty through rigorous data collection: 97 annotators with diverse academic backgrounds contributed data, with 24 professional reviewers verifying quality and difficulty. The criteria require questions to be (1) appropriately phrased with objective answers, (2) sufficiently difficult that all three evaluated LLMs cannot answer correctly simultaneously, and (3) unsolvable by human reviewers within 3 minutes even with search tools.

Key evaluation results:
- Best open-source model (Qwen2.5-72B-Instruct): 39.4% accuracy
- Best proprietary model (GPT-4o-2024-08-06): 50.1% accuracy
- o1-preview-2024-09-12: 57.7% accuracy, surpassing human baseline (53.7%) by 4%
- Random guessing baseline: 25% accuracy

> [!abstract] The thesis in one sentence
>
> Long-context models can achieve high accuracy on extractive benchmarks but still struggle with deep comprehension tasks requiring reasoning over long texts, as demonstrated by a rigorously curated benchmark where even the best models achieve only 57.7% accuracy on average.

## Key Insights

### 1. Human-Level Performance is Achievable with Enhanced Reasoning

The o1-preview model, which incorporates longer reasoning during inference, achieves 57.7% accuracy—surpassing human experts' 53.7% under a 15-minute time limit. This result highlights the importance of enhanced reasoning ability and scaling inference-time compute to tackle long-context challenges. The gap between direct answering (50.1%) and CoT reasoning (57.7%) for the best model demonstrates that explicit reasoning during inference significantly improves long-context understanding.

### 2. Task Category Distribution Reveals Model Capabilities

Performance varies significantly across task categories:
- Best performance: Single-document QA (where models approach human performance)
- Largest gap with humans: Long structured data understanding
- Best proprietary model outperforms humans in single-doc and multi-doc QA but lags in structured data

This suggests models have seen more document-type data during training compared to long structured data, resulting in poorer understanding of the latter.

### 3. Chain-of-Thought Provides Consistent Improvement

Incorporating explicit reasoning (CoT) results in an average 3.4% improvement for open-source models. Scaling test-time compute with longer reasoning shows further improvements: o1-preview vs. GPT-4o (+7.6%) and o1-mini vs. GPT-4o-mini (+8.5%). This confirms that reasoning time is a critical dimension for long-context performance.

### 4. Retrieval-Augmented Generation Has Limited Benefit

RAG experiments show that Qwen2.5 and GLM-4-Plus show no significant improvement as retrieval context increases beyond 32k. Only GPT-4o effectively leverages longer retrieval context (128k), yet still lags behind its overall score without RAG (-0.6%). These findings suggest that current models fall short in effectively utilizing and reasoning with information in context windows longer than 32k, and that the questions in LongBench v2 are challenging and cannot be solved solely through retrieval.

### 5. Memory of Context is Minimal for Most Tasks

When providing only questions without the accompanying long context, most models achieve accuracy ranging from 25% to 30%, comparable to random guessing. This confirms that models must actively read and comprehend the provided long material rather than relying on memorization of previously seen data.

### 6. Difficulty Classification Reveals Benchmark Quality

The benchmark classifies data as "Easy" (192) or "Hard" (311) based on whether models and humans can answer correctly within time limits. The "Hard" set represents 62% of the benchmark, indicating the difficulty level is well-calibrated. The "Long" length range (>128k) contains 108 entries (21.5%), showing a relatively balanced distribution.

## Deep Analysis

### Task Categories and Subtasks

| Category | Subtasks | #Data | Median Words |
|----------|----------|-------|--------------|
| Single-Document QA | Academic Paper, textbook, Literary Novel, Legal, Financial, Governmental, Detective, Event ordering | 175 | 51k |
| Multi-Document QA | Academic Papers, Legal, Financial, Governmental, Multi-news | 125 | 34k |
| Long In-context Learning | User guide QA, New language translation, Many-shot learning | 81 | 71k |
| Long-dialogue History Understanding | Agent history QA, Dialogue history QA | 39 | 25k |
| Code Repository Understanding | Code repo QA | 50 | 167k |
| Long Structured Data Understanding | Table QA, Knowledge graph reasoning | 33 | 49k |

### Data Collection Pipeline

1. **Document Collection**: 97 annotators upload personal documents (papers, textbooks, novels) according to task type. Platform checks length (>8k words) and overlap with existing annotations.

2. **Data Annotation**: Annotators propose multiple-choice questions with four choices, groundtruth answer, and supporting evidence. Questions must avoid counting, simple retrieval, overly professional topics, and deliberately tricky problems.

3. **Automated Review**: Three LLMs (GPT-4o-mini, GLM-4-Air, GLM-4-Flash) answer questions. If all three answer correctly, the question is rejected as too easy.

4. **Manual Review**: Human experts attempt to answer with search tools. Questions must remain unsolved after 3 minutes, or they are rejected. Experts can respond "I don't know" after 15 minutes.

5. **Data Revision**: Rejected data requires revision. Cycle terminates after 5 revisions without passing.

### Reward Mechanism

To incentivize high-quality data:
- Base reward: 100 CNY only if data passes review
- Length incentives: +20, +40, +50 CNY for passed data >32k, >64k, >128k words
- Difficulty reward: +50 CNY for "hard set" data where at least two of three models fail and human cannot solve within 10 minutes
- Human expert review: 25 CNY per review

### Evaluation Setup

- Models evaluated: 10 open-source (128k context window) + 7 proprietary
- Truncation: Middle truncation for sequences exceeding context window
- Settings: Zero-shot and zero-shot + CoT
- Fair comparison: Qwen2.5 series evaluated without YaRN

### Performance by Model Type

**Open-source models** show significant scaling:
- Qwen2.5-7B: 27.0% → Qwen2.5-72B: 39.4%
- Llama-3.1-8B: 30.0% → Llama-3.1-70B: 31.6%
- GLM-4-9B: 30.2% → GLM-4-Plus: 44.3%

**Proprietary models** maintain lead:
- GPT-4o-mini: 29.3% → GPT-4o: 50.1%
- o1-mini: 37.8% → o1-preview: 57.7%

### Human Performance Baseline

- Overall accuracy: 53.7% within 15 minutes
- Performance varies by length: 47.2% (<32k) to 59.1% (32k-128k)
- 8% of data elicits "I don't know" response after 15 minutes

## Open Questions

1. **Scalability to larger harnesses** — The paper demonstrates LongBench v2 on benchmarks up to 2M words. How does performance scale to web-scale long-context problems without prohibitive costs?

2. **Cross-domain generalization** — The discovered patterns are specialized to their target benchmarks. Can models generalize across diverse long-context tasks without retraining?

3. **Human-in-the-loop hybrid** — The interpretability of the benchmark allows humans to diagnose why agents fail. Can humans leverage this to guide agent development (e.g., by setting higher-level goals or constraining the search space)?

4. **Theoretical guarantees** — The paper provides empirical evidence of effectiveness but no formal convergence or sample complexity guarantees. What theoretical framework can explain why inference-time scaling enables such dramatic improvements?

5. **Alignment with evaluator behavior** — When does extra process structure improve final benchmark acceptance versus when does it create locally convincing but benchmark-misaligned solutions? Can we predict alignment failure a priori?

## Relationships

- **LongBench** [[EXTENDS]] — LongBench v2 extends the original LongBench with more challenging multitasks and deeper understanding requirements
- **OOLONG** [[COMPARES TO]] — Both evaluate long-context reasoning and aggregation capabilities; LongBench v2 includes OOLONG-style reasoning tasks
- **Recursive Language Models** [[RELATES TO]] — RLMs treat prompts as external environment variables and allow recursive self-calls; LongBench v2 provides a benchmark for evaluating such long-context reasoning
- **Meta-Harness** [[RELATES TO]] — Meta-Harness discovers harness patterns for long-context tasks; LongBench v2 evaluates long-context performance
- **Chain-of-thought** [[ENHANCES]] — CoT improves LongBench v2 performance by 3.4% on average, demonstrating the value of explicit reasoning
- **Inference-time scaling** [[ENHANCES]] — o1-preview achieves 57.7% vs. GPT-4o's 50.1%, showing the benefit of longer reasoning time
- **Reasoning models** [[ENHANCES]] — Enhanced reasoning ability is crucial for long-context understanding as demonstrated by the 4% human-surpassing gap
- **Retrieval-augmented generation** [[LIMITS]] — RAG shows limited benefit on LongBench v2, suggesting the benchmark cannot be solved solely through retrieval

## Limitations Acknowledged in Source

The paper acknowledges several limitations:

1. **Benchmark size**: 503 samples may not be sufficiently large, leading to less stable results more vulnerable to randomness. Resource constraints limit expansion (cost: 100,000 CNY, time: >2 months).

2. **Language**: Dataset is limited to English only, not capturing performance across multiple languages.

3. **Length distribution inconsistencies**: Length distribution across different tasks is uneven, making fair comparison of model performance across length intervals difficult. Recommendations: conduct comparisons between models on a per-interval basis.

---

*Synthesized from: Bai et al., "LongBench v2: Towards Deeper Understanding and Reasoning on Realistic Long-context Multitasks" (arXiv 2412.15204, 2024-12-20)*
