---
title: "Synthesis — LongBench Pro: A More Realistic and Comprehensive Bilingual Long-Context Evaluation Benchmark"
aliases:
  - "Synthesis — LongBench Pro"
  - "LongBench Pro"
  - "LongBench-Pro"
  - "LongBench Pro benchmark"
type: source-synthesis
domain: ai-models
status: synthesized
confidence: high
maturity: seed
created: 2026-12-03
updated: 2026-12-03
sources:
  - id: longbench-pro-arxiv-2601.02872
    type: paper
    url: "https://arxiv.org/pdf/2601.02872"
tags:
  - ai-models
  - long-context
  - evaluation-benchmark
  - bilingual
  - english
  - chinese
  - reasoning
  - performance-metrics
---

# Synthesis — LongBench Pro: A More Realistic and Comprehensive Bilingual Long-Context Evaluation Benchmark

## Summary

LongBench Pro is a realistic, comprehensive, bilingual (English/Chinese) evaluation benchmark for long-context large language models, containing 1,500 naturally occurring samples spanning 11 primary tasks and 25 secondary tasks, with context lengths from 8k to 256k tokens. Its construction combines frontier LLM drafting with expert human validation to achieve authenticity at scale, enabling fine-grained analysis through three orthogonal dimensions: **context requirement** (full vs. partial), **length** (six levels), and **difficulty** (four calibrated levels). Evaluating 46 long-context LLMs reveals three key findings: (1) long-context optimization contributes more than parameter scaling; (2) effective context length is typically shorter than claimed, with cross-lingual misalignment; and (3) "thinking" paradigm benefits models trained with native reasoning, while mixed-thinking designs offer a Pareto trade-off.

## Key Insights

1. **Long-context optimization outperforms parameter scaling.** A long-context optimized Qwen3-4B-Instruct-2507 (256k tokens) scores 45.68, surpassing Qwen3-8B (44.34), and Qwen3-30B-A3B-Instruct-2507 (256k) scores 54.52, beating the larger Qwen3-32B (51.12). Extending effective context length is the primary driver of long-context comprehension improvement.

2. **Effective context length often falls short of claimed length.** MiniMax-Text-01 claims 4M context but scores only 45.00, worse than most 128k-context models. Claimed length reflects input capacity, while effective length reflects actual long-context understanding and processing capability — a significant gap exists between the two for many models.

3. **Cross-lingual performance is uneven and persistent.** GPT, Claude, Mistral, and Llama series perform better in English long-context tasks; GLM, Kimi, and MiniMax series show stronger Chinese long-context capabilities. Language alignment in current LLMs remains insufficient, though the gap narrows for high-performing models.

4. **Difficulty categories calibrate to model tiers.** Samples are labeled by ranking models into high/mid/low tiers and assigning difficulty based on tier performance:
   - **Extreme**: ≤1 high-performing model correct
   - **Hard**: ≤1 mid-performing model correct (after removing Extreme)
   - **Moderate**: ≤1 low-performing model correct (after removing Hard)
   - **Easy**: remaining samples
   This provides fine-grained analysis aligned with model capabilities.

5. **Thinking paradigm benefits models trained with native reasoning.** Thinking models (DeepSeek-R1, DeepSeek-V3.2, Qwen3-235B-A22B-Thinking-2507) show substantial gains: DeepSeek-V3.2 gains +16.15, Qwen3-235B-A22B-Thinking-2507 gains +3.20 over its non-thinking counterpart. Instruct models show minimal or negative gains when prompted to think — thinking is a post-training paradigm shift, not mere prompt engineering.

6. **Mixed-thinking models exhibit Pareto optimality.** Gemini-2.5-Flash (mixed) achieves 55.92 non-thinking vs. 67.41 thinking, approaching Gemini-2.5-Pro (thinking) at 73.42. DeepSeek-V3.2 (mixed) outperforms DeepSeek-R1 (thinking) in thinking mode. Mixed-thinking provides efficient robust baseline + capability boost when needed.

7. **Length saturation observed at 256k for state-of-the-art.** Gemini-2.5-Pro scores 74.50 at 8k tokens vs. 71.77 at 256k — minimal decline. Current bottleneck is not raw reading capacity but handling long-range dependencies and complex logical relationships.

8. **"Thinking" gains diminish on extreme difficulty.** Claude-4-Sonnet gains +15.36 on Easy samples (68.42→83.78) but only +4.13 on Extreme samples (42.92→47.05). Gemini-2.5-Flash gains +13.27 on Easy but +3.13 on Extreme. Extreme samples test combined long-context memory, integration, and reasoning — models still have significant room for improvement.

9. **Human-model collaborative construction achieves cost-quality balance.** The pipeline uses multiple frontier LLMs to draft questions, answers, rationales, and solution processes from authentic long documents; human annotators verify task alignment, answer correctness, and difficulty estimation. This achieves high realism (97.3% answer correctness) at lower cost than purely manual annotation.

10. **Top three models on LongBench Pro.** Gemini-2.5-Pro (73.42), GPT-5 (72.61), Claude-4-Sonnet (69.87) lead the evaluation. Among open-source models, DeepSeek-V3.2 (67.82) and Qwen3-235B-A22B-Thinking-2507 (66.97) are strongest, narrowing the gap to closed-source top tier to ~6 points.

## Deep Analysis

### Construction Pipeline

**Document Collection.** LongBench Pro curates naturally occurring long documents from public internet across diverse domains (news, medicine, science, literature, law, education) and formats (reports, tables, code, dialogues, lists, JSON). Documents are balanced across single/multi-document settings, English/Chinese, and six length buckets (8k/16k/32k/64k/128k/256k tokens), measured with Qwen tokenizer. Documents are assigned to a bucket if within ±20% of target length. All documents undergo human compliance review to exclude privacy-sensitive, copyrighted, or non-compliant content.

**Human-Model Collaborative Sample Generation.** Given a long document, multiple frontier LLMs (Gemini-2.5-Pro, GPT-5, Claude-4-Sonnet, DeepSeek-V3.2, Qwen3-235B-A22B-Thinking-2507) draft three candidate samples per target task definition and context requirement, including questions, reference answers, and design rationales with solution processes. Human annotators verify:
- Task alignment and context requirement based on provided rationale
- Answer correctness using accompanying solution processes
- Difficulty estimation using five drafting models (sample is challenging if at least one model answers incorrectly)
- Best sample selection or minimal edit to meet criteria

Each accepted sample undergoes expert-level review; failed cases must be revised until criteria are satisfied.

**Question Standardization.** Two standardized prompt templates per question:
- **Non-thinking prompt**: Direct answer required
- **Thinking prompt**: Explicit step-by-step reasoning before final answer

Both include task description, output requirements, and output example, uniformly instructing models to present answer elements line-by-line with "[Answer]" identifier for automated extraction.

**Answer Review.** Two independent annotators verify each sample. If either identifies a potential issue, an additional long-context expert evaluates and decides whether reconstruction is needed. Model predictions from five advanced models are also collected to improve recall.

**Difficulty Classification.** Models ranked by overall performance into three tiers (high/mid/low), with five representative models per tier selected for diversity. Difficulty levels defined by tier performance:
- **Extreme**: ≤1 high-performing model correct (summarization score >0.65 = correct)
- **Hard**: ≤1 mid-performing model correct (after removing Extreme)
- **Moderate**: ≤1 low-performing model correct (after removing Hard)
- **Easy**: remaining samples

### Task Framework

**11 Primary Tasks with 25 Secondary Categories.** Tasks are organized by context requirement dimension:
- **Full context**: requires integrating evidence across multiple distant spans (global integration, reasoning)
- **Partial context**: primarily relies on localized spans (localization, retrieval)

| Task | Description | Context Requirement | Metric |
|------|-------------|---------------------|--------|
| T1 Retrieval & Ranking | Retrieve content and rank most relevant first | Full/Partial | NDCG@k |
| T2 Sequencing & Structure Reconstruction | Restore timeline or logical order | Full/Partial | Pairwise Accuracy |
| T3 Evidence-Grounded QA | Answer fact/reasoning questions based on evidence | Full/Partial | Accuracy |
| T4 Summarization & Synthesis | Generate abstract summary under constraints | Full/Partial | SemSim, ROUGE-L |
| T5 Attribution & Citation Alignment | Bind correct sources to generated text | Full/Partial | F1 |
| T6 Aggregation & Clustering | Cluster and output statistics/examples/sort | Full/Partial | SubEM, F1 |
| T7 Consistency & Compliance Checking | Detect and locate contradictions/violations | Full/Partial | F1 |
| T8 Structured & Numeric Reasoning | Numerical calculations in structured text | Full/Partial | SubEM |
| T9 Version & Code Diff Analysis | Compare changes in different text/code versions | Full/Partial | F1 |
| T10 Rule Induction & In-Context Learning | Summarize rules and make decisions on new samples | Full/Partial | SubEM |
| T11 Dialogue Memory & Long-Horizon Tracking | Track and respond to dialogue history | Full/Partial | Accuracy |

### Data Statistics

- **Total samples**: 1,500 (balanced design: 5 samples per combination of 25 secondary tasks, 2 languages, 6 length buckets)
- **Length range**: 8k to 256k tokens
- **Attribute correctness**: 99.3% (300 sampled and audited)
- **Answer correctness**: 97.3% (300 sampled and audited)
- **Top performers**: Gemini-2.5-Pro (73.42), GPT-5 (72.61), Claude-4-Sonnet (69.87)
- **Open-source leaders**: DeepSeek-V3.2 (67.82), Qwen3-235B-A22B-Thinking-2507 (66.97)

### Evaluation Methodology

**Metrics** (all values in [0,1], reported as percentages):
- T1 (Retrieval & Ranking): NDCG@k
- T2 and T6.3 (ordering): Pairwise accuracy
- T3 and T11 (multiple-choice): Accuracy
- T5, T6.2, T7, T9 (multiple answer components): F1
- T6.1, T8, T10 (single canonical answer): SubEM
- T4 (Summarization): Semantic similarity (SemSim) + ROUGE-L (max over 3 reference summaries, weighted average)

**Inference Settings**:
- Thinking models: 256k context → 32k output; other models → 8k output
- Non-thinking models: 1k output uniformly
- Temperature = 1.0 for models without defaults
- Three inference runs reported as general performance (average) and upper-bound (Best-of-N, Pass@N)

### Limitations and Open Questions

- **Human-model collaborative construction** faces tension between verification accuracy and production efficiency at extreme scale — recursive critique schemes ("Critique-of-Critique") are being explored.
- **Cross-lingual alignment** remains imperfect despite narrowing gaps in high-performing models.
- **Effective vs. claimed context length** discrepancy persists across most models.
- **Extreme difficulty samples** still pose significant challenge — even top models achieve Pass@3 of only 10.68 on Extreme samples.

## Open Questions

- Can recursive critique schemes ("Critique-of-Critique") scale verification to handle ever-longer documents while maintaining accuracy?
- Will language alignment in long-context processing eventually achieve genuine cross-lingual consistency, or will language-specific optimization remain dominant?
- At what point does increasing context length (beyond 256k) begin to meaningfully improve performance, or has saturation already occurred for the current generation?
- Can the "thinking" paradigm be trained into instruct models, or is native reasoning capability a prerequisite that cannot be effectively transferred?
- What is the theoretical ceiling of mixed-thinking models — will they eventually surpass purely thinking models, or represent a distinct Pareto-optimal frontier?

## Relationships

- RELATES TO: [[src-oolong-evaluating-long-context-reasoning-and-aggregation-capabilities|Oolong — Evaluating Long Context Reasoning]] — comparative benchmark focusing on aggregation capabilities in long-context evaluation
- RELATES TO: [[src-recursive-language-models|Recursive Language Models]] — contrast in approaches: LongBench Pro measures long-context comprehension via retrieval/integration; recursive models improve reasoning via iterative refinement
- RELATES TO: [[src-meta-harness-end-to-end-optimization-of-model-harnesses|Meta Harness — End-to-End Optimization]] — similar emphasis on practical evaluation over synthetic benchmarks; both stress real-world performance over claimed metrics
- RELATES TO: [[src-longbench-v2-towards-deeper-understanding-and-reasoning-on-realistic-long-contex|LongBench v2 — Towards Deeper Understanding]] — predecessor benchmark; LongBench Pro expands task coverage, introduces bilingual support, and adds fine-grained difficulty calibration
- RELATES TO: [[src-browsecomp-plus-a-more-fair-and-transparent-evaluation-benchmark-of-deep-researc|BrowseComp Plus — Fair and Transparent Evaluation]] — parallel work on improving evaluation fairness; LongBench Pro adds bilingual dimension and difficulty calibration
- RELATES TO: [[src-claude-4-sonnet-model|Claude 4 Sonnet Model]] — third-place performer on LongBench Pro (69.87); benchmark demonstrates Claude-4-Sonnet's long-context reasoning strength

## Source Notes

The source is a preprint paper (arXiv:2601.02872) describing LongBench Pro's design, construction methodology, and comprehensive evaluation of 46 long-context LLMs. The paper is methodologically rigorous — it explicitly documents the human-model collaborative construction pipeline, provides full task taxonomy with metrics, and reports both general performance and upper-bound metrics (Best-of-N, Pass@N). The analysis is comprehensive, covering performance across task, length, context requirement, difficulty, and language dimensions.

Confidence is high for:
- Architecture and methodology descriptions (construction pipeline, task taxonomy)
- Performance numbers (46 models evaluated, three inference runs per model)
- Statistical validation (97.3% answer correctness on 300 sampled items)

Confidence is medium for forward-looking implications (e.g., future paradigm predictions), which are the authors' interpretations rather than empirically proven facts.

The benchmark context matters: scores are specific to long-context comprehension, not general intelligence. A 73.42 LongBench Pro score from Gemini-2.5-Pro and a 73.42 score from a hypothetical general LLM represent different capability profiles — one is a long-context specialist excelling at its home domain, the other is a generalist unexpectedly excelling at a narrow task.

## Backlinks

[[Oolong — Evaluating Long Context Reasoning]]
[[src-rlm-recursive-language-models-mit-oasys|Recursive Language Models]]
[[Meta Harness — End-to-End Optimization]]
[[LongBench v2 — Towards Deeper Understanding]]
[[BrowseComp Plus — Fair and Transparent Evaluation]]
[[Claude 4 Sonnet Model]]
