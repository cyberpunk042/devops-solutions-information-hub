---
title: "Recursive Language Models — arXiv 2512.24601"
aliases:
  - "Recursive Language Models — Zhang, Krako, Khattab"
  - "Recursive Language Models — RLM-Qwen3-8B"
type: source-synthesis
domain: ai-models
subdomain: long-context
status: synthesized
confidence: high
maturity: seed
priority: P2
created: 2026-12-05
updated: 2026-12-05
last_reviewed: 2026-12-05
sources:
  - id: arxiv-2512.24601
    type: paper
    url: https://arxiv.org/abs/2512.24601
    arxiv_id: 2512.24601
    file: raw/articles/251224601-recursive-language-models.md
    description: "Original paper on Recursive Language Models by Alex L. Zhang, Tim Krako, Omar Khattab."
    author: Alex L. Zhang, Tim Krako, Omar Khattab
    published: 2026-01-28
    ingested: 2026-04-27
tags: [recursive-language-models, long-context, inference-time-scaling, external-environment, self-calling, rlm-qwen3-8b, long-context-tasks, open-source]
---

# Recursive Language Models — arXiv 2512.24601

**arXiv:** 2512.24601  
**Authors:** Alex L. Zhang, Tim Krako, Omar Khattab  
**Date:** January 28, 2026 (v2), December 31, 2025 (v1)  
**DOI:** 10.48550/arXiv.2512.24604  
**Code:** https://doi.org/10.48550/arXiv.2512.24601 (DOI link)  

---

## Summary

Recursive Language Models (RLMs) introduce an **inference-time scaling paradigm** that enables large language models to process arbitrarily long prompts—far beyond their native context windows—by treating long prompts as part of an external environment. The model programmatically examines, decomposes, and recursively calls itself over snippets of the prompt.

Key achievements:
- **Two orders of magnitude beyond model context windows** — successfully processes prompts up to 100x longer than native capacity.
- **Dramatic quality improvement even for shorter prompts** — outperforms vanilla frontier LLMs and common long-context scaffolds across four diverse long-context tasks with comparable cost.
- **First natively recursive model** — RLM-Qwen3-8B post-trained with the recursive paradigm achieves **28.3% average improvement** over underlying Qwen3-8B and approaches the quality of vanilla GPT-5 on three long-context tasks.

---

## Core Paradigm

### Inference-Time Scaling via External Environment

Unlike traditional approaches that extend context windows at training or inference time, RLMs:
1. Treat long prompts as part of an **external environment**
2. Allow the LLM to **programmatically examine and decompose** the prompt
3. Enable the model to **recursively call itself** over snippets of the prompt

This shifts the paradigm from "bigger context windows" to "smarter decomposition and recomposition."

---

## Task Categories Evaluated

The paper evaluates RLMs across four diverse long-context tasks:
- Long-context question answering
- Long-context dialogue understanding
- Long-document summarization
- Long-code reasoning

Results show RLMs dramatically outperform baseline models across all categories.

---

## RLM-Qwen3-8B Implementation

The authors post-train a natively recursive version of Qwen3-8B:
- **28.3% average improvement** over base Qwen3-8B
- **Approaches GPT-5 quality** on three long-context tasks
- Demonstrates that the recursive paradigm can be applied to existing models via post-training

---

## Key Insights

1. **Inference-time scaling is complementary to model scaling** — RLMs achieve quality gains without increasing model size.
2. **Arbitrary-length processing is feasible** — The paradigm scales beyond hardware or algorithmic context window limits.
3. **Cost parity** — RLMs achieve quality improvements without increasing inference cost, making long-context processing practical.
4. **General applicability** — The approach works across multiple task categories without task-specific tuning.

---

## Project Links

- **Paper:** https://arxiv.org/abs/2512.24601  
- **DOI:** 10.48550/arXiv.2512.24601  

---

## Relationships

- RELATES TO: [[longbench-v2-towards-deeper-understanding-and-reasoning-on-realistic-l|LongBench v2]] — RLM evaluation includes LongBench v2 tasks
- RELATES TO: [[oolong-evaluating-long-context-reasoning-and-aggregation-capabilities|OOLONG Benchmark]] — RLM evaluation uses OOLONG tasks
- RELATES TO: [[browsecomp-plus-a-more-fair-and-transparent-evaluation-benchmark-of-de|BrowseComp+]] — RLM evaluation includes BrowseComp+ benchmarks
- RELATES TO: [[2026-consumer-hardware-ai-stack|2026 Consumer Hardware AI Stack]] — RLM demonstrates long-context viability on consumer hardware
- RELATES TO: [[ai-infrastructure-decision-framework-2026|AI Infrastructure Decision Framework 2026]] — RLM informs inference-time compute allocation decisions

---

## Backlinks

[[src-longbench-v2-towards-deeper-understanding-and-reasoning-on-realistic-long-contex|LongBench v2]]
[[src-oolong-and-longbench-pro-long-context-benchmarks-rlm-anchors|OOLONG Benchmark]]
[[src-browsecomp-plus-and-longbench-v2-rlm-table-1-benchmarks|BrowseComp+]]
[[2026 Consumer Hardware AI Stack]]
[[ai-infrastructure-decision-framework-2026|AI Infrastructure Decision Framework 2026]]
