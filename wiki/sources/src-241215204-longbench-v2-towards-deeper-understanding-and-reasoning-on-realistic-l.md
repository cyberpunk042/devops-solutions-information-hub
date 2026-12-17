---
title: "LongBench v2: Towards Deeper Understanding and Reasoning on Realistic Long-context Multitasks"
type: source-synthesis
domain: research
status: synthesized
confidence: high
created: 2026-12-09
updated: 2026-12-09
sources:
  - id: arxiv-2412.15204
    url: https://arxiv.org/abs/2412.15204
    type: paper
    accessed: 2026-12-09
  - id: arxiv-pdf-2412.15204
    url: https://arxiv.org/pdf/2412.15204
    type: pdf
    accessed: 2026-12-09
tags:
  - benchmark
  - long-context
  - reasoning
  - llm-evaluation
---

# LongBench v2: Towards Deeper Understanding and Reasoning on Realistic Long-context Multitasks

## Summary

LongBench v2 is a benchmark designed to assess LLMs' ability to handle long-context problems requiring deep understanding and reasoning across real-world multitasks. It consists of 503 challenging multiple-choice questions with contexts ranging from 8k to 2M words, spanning six major task categories.

## Background

Existing long-context benchmarks often focus on extractive questions that can be solved through simple retrieval, failing to reflect deep understanding capabilities. LongBench v2 addresses this by requiring models to deeply understand, learn, and reason based on information in long texts.

## Key Features

- **Length**: Contexts range from 8k to 2M words, with most under 128k
- **Difficulty**: Challenging enough that human experts achieve only 53.7% accuracy under a 15-minute time constraint
- **Coverage**: Six major task categories with 20 subtasks covering diverse realistic scenarios
- **Reliability**: All questions in multiple-choice format with manual verification

## Task Categories

1. **Single-Document QA**: Academic papers, literary novels, legal documents, financial reports, government reports, detective novels, event ordering
2. **Multi-Document QA**: Multi-news QA requiring reasoning across multiple documents
3. **Long In-context Learning**: User guide QA, new language translation, many-shot learning
4. **Long-dialogue History Understanding**: Agent history QA, dialogue history QA
5. **Code Repository Understanding**: Code repository QA
6. **Long Structured Data Understanding**: Table QA, knowledge graph reasoning

## Evaluation Results

- Human experts: 53.7% accuracy (15-minute limit)
- Best-performing model (direct answers): 50.1%
- o1-preview model (with longer reasoning): 57.7% — surpassing human baseline by 4%

## Key Insights

- **Deep reasoning required**: LongBench v2 requires models to deeply understand and reason based on information in long texts, not just retrieve answers directly
- **Human baseline competitive**: Human experts achieve 53.7% accuracy under 15 minutes, demonstrating the benchmark's difficulty
- **Inference-time compute matters**: o1-preview achieves 57.7% accuracy, surpassing human baseline, highlighting the importance of enhanced reasoning ability and scaling inference-time compute
- **Domain gaps**: Performance varies significantly across task categories, with models struggling most on long structured data understanding tasks
- **RAG limitations**: Even with retrieval-augmented generation, models cannot rely solely on retrieval, confirming the questions require deep comprehension

## Relationships

- [[longbench-pro-a-more-realistic-and-comprehensive-bilingual-long-context-evaluati]]
- [[benchmark]]
- [[long-context]]
- [[llm-evaluation]]
- [[reasoning]]
- [[paper]]

## Backlinks

[[src-supercharging-llm-inference-on-google-tpus-achieving-3x-speedups-with-diffusion|Supercharging LLM Inference on Google TPUs: Achieving 3X Speedups with Diffusion-Style Speculative Decoding]]
