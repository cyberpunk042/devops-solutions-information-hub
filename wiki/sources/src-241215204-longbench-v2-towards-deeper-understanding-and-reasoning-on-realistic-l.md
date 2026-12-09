---
title: "LongBench v2 — Benchmark for Long-Context Understanding & Reasoning"
aliases:
  - "LongBench v2 — Bai Tu Zhang et al."
  - "LongBench v2 — arXiv 2412.15204"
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
  - id: arxiv-2412.15204
    type: paper
    url: https://arxiv.org/abs/2412.15204
    arxiv_id: 2412.15204
    file: raw/articles/241215204-longbench-v2-towards-deeper-understanding-and-reasoning-on-realistic-l.md
    description: "Original article on LongBench v2 — Bai, Tu, Zhang et al., Jan 3 2025 v2."
  - id: longbench-v2-project
    type: external
    file: https://github.com/thunlp/LongBench
    description: "LongBench v2 project repo — thunlp/LongBench."
tags: [long-context, benchmark, multiple-choice-qa, reasoning, code-repository-understanding, structured-data, long-dialogue-history, in-context-learning, o1-preview]
---

# LongBench v2 — Benchmark for Long-Context Understanding & Reasoning

**arXiv:** 2412.15204  
**Authors:** Bai, Yushi; Tu, Shangqing; Zhang, Jiajie; Peng, Hao; Wang, Xiaozhi; Lv, Xin; Cao, Shulin; Xu, Jiazheng; Hou, Lei; Dong, Yuxiao; Tang, Jie; Li, Juanzi  
**Date:** January 3, 2025 (v2), Dec 19, 2024 (v1)  
**DOI:** 10.48550/arXiv.2412.15204  
**Code:** https://github.com/thunlp/LongBench  

---

## Summary

LongBench v2 is a benchmark designed to assess the ability of LLMs to handle long-context problems requiring deep understanding and reasoning across real-world multitasks. It consists of **503 challenging multiple-choice questions**, with contexts ranging from **8k to 2M words**, across six major task categories:
- single-document QA
- multi-document QA
- long in-context learning
- long-dialogue history understanding
- code repository understanding
- long structured data understanding

To ensure breadth and practicality, data was collected from **nearly 100 highly educated individuals** with diverse professional backgrounds. Automated and manual review processes resulted in human experts achieving only **53.7% accuracy** under a 15-minute time constraint. The best-performing model, when directly answering the questions, achieves only **50.1%**; the o1-preview model (with longer reasoning) achieves **57.7%**, surpassing the human baseline by 4%.

---

## Key Insights

- **High difficulty, realistic multitasks** — 503 multiple-choice questions across 6 major categories, contexts 8k–2M words.
- **Human experts only 53.7%** — with 15-minute time limit; indicates true difficulty, not just token count.
- **Frontier models struggle** — best direct model: 50.1%; o1-preview (longer reasoning): 57.7% (>human by 4%).
- **Long-context + reasoning demand inference-time compute** — highlights importance of enhanced reasoning ability and scaling inference-time compute.
- **Multi-dimensional evaluation** — spans single-document, multi-document, dialogue, code, and structured data tasks.

---

## Task Categories

| Category | Description | Complexity profile |
|---|---|---|
| **Single-document QA** | QA over a single long document | Linear (scan + answer) |
| **Multi-document QA** | Multi-hop QA over several long docs | Linear (scan all + integrate) |
| **Long in-context learning** | Learning from long exemplar sequences | Variable (depends on learning signal) |
| **Long-dialogue history understanding** | Tracking state over extended conversations | Linear (dialogue turns) |
| **Code repository understanding** | Reasoning over large codebases | Variable (graph structure) |
| **Long structured data understanding** | Query/aggregate over long structured tables | Variable (query patterns) |

---

## Evaluation Results (Summary)

| Model | Accuracy | Notes |
|---|---|---|
| **Best-performing direct model** | 50.1% | When models answer directly (no scaffolds) |
| **o1-preview** | 57.7% | With longer reasoning; >human baseline by 4% |
| **Human experts (15 min)** | 53.7% | Indicates benchmark difficulty |

The gap between direct answering and o1-preview suggests **reasoning ability + inference-time compute** is critical for long-context challenges.

---

## Data Collection & Quality Control

- **Source:** ~100 highly educated individuals, diverse backgrounds.
- **Review:** Automated + manual processes.
- **Output:** 503 multiple-choice questions.
- **Difficulty:** Hard enough that experts only hit 53.7% accuracy under time pressure.

---

## Project Links

- **Paper:** https://arxiv.org/abs/2412.15204  
- **Code:** https://github.com/thunlp/LongBench  
- **DOI:** 10.48550/arXiv.2412.15204  

---

## Relationships

- RELATES TO: [[recursive-language-models|Recursive Language Models]] — RLM evaluation uses LongBench v2 (CodeQA split)
- RELATES TO: [[oolong-and-longbench-pro-long-context-benchmarks-rlm-anchors|OOLONG + LongBench Pro Benchmarks]]
- RELATES TO: [[browsecomp-plus-and-longbench-v2-rlm-table-1-benchmarks|BrowseComp+ + LongBench v2 Benchmarks]]
- RELATES TO: [[2026-consumer-hardware-ai-stack|2026 Consumer Hardware AI Stack]] — long-context evaluation tier
- RELATES TO: [[ai-infrastructure-decision-framework-2026|AI Infrastructure Decision Framework 2026]]

---

## Backlinks

[[src-rlm-recursive-language-models-mit-oasys|Recursive Language Models]]
[[OOLONG + LongBench Pro Benchmarks]]
[[BrowseComp+ + LongBench v2 Benchmarks]]
[[2026 Consumer Hardware AI Stack]]
[[ai-infrastructure-decision-framework-2026|AI Infrastructure Decision Framework 2026]]
