---
title: "Recursive Language Models — RLM: Inference-Time Scaling for Arbitrary-Context LLMs"
aliases:
  - "Recursive Language Models — MIT CSAIL RLM"
  - "Recursive Language Models — Zhang Kraska Khattab"
  - "RLM Paper — arXiv 2512.24601"
type: source-synthesis
domain: ai-models
status: draft
confidence: high
maturity: seed
priority: P1
created: 2026-12-03
updated: 2026-12-03
last_reviewed: 2026-12-03
sources:
  - id: raw-paper-recursive-language-models
    type: paper
    url: https://arxiv.org/pdf/2512.24601
    arxiv_id: 2512.24601
    file: raw/papers/recursive-language-models.md
    description: "Original paper on Recursive Language Models (RLMs) — Zhang, Kraska, Khattab (MIT CSAIL), Jan 29 2026 preprint."
  - id: arxiv-2512.24601
    type: external
    file: https://arxiv.org/abs/2512.24601
    description: "Original arXiv paper (2512.24601) — Zhang, Kraska, Khattab (MIT CSAIL), Jan 29 2026 preprint."
  - id: github-rlm
    type: external
    file: https://github.com/alexzhang13/rlm
    description: "Reference implementation — alexzhang13/rlm."
tags: [inference-time-scaling, long-context, recursive-language-model, rlm, repl-environment, symbolic-recursion, context-window-scaling, gpt-5, qwen3-coder, longbench-pro, oolong, browsecomp-plus, codeqa]
---

# Recursive Language Models — RLM: Inference-Time Scaling for Arbitrary-Context LLMs

**arXiv:** 2512.24601  
**Authors:** Zhang, Alex L., Kraska, Tim, Khattab, Omar  
**Institution:** MIT CSAIL  
**Date:** January 29, 2026 (preprint)  
**DOI:** /2512.24601v2  
**Code:** https://github.com/alexzhang13/rlm  

---

## Summary

Recursive Language Models (RLMs) are a general inference paradigm that treats long prompts as part of an external environment and allows the LLM to programmatically examine, decompose, and recursively call itself over snippets of the prompt. RLMs successfully process inputs up to two orders of magnitude beyond model context windows and, even for shorter prompts, dramatically outperform the quality of vanilla frontier LLMs and common long-context scaffolds across four diverse long-context tasks while maintaining comparable cost.

The authors also post-train the first natively recursive language model, **RLM-Qwen3-8B**, which outperforms the underlying Qwen3-8B model by **28.3% on average** and approaches the quality of vanilla GPT-5 on three long-context tasks.

---

## Key Insights

- **RLMs treat prompts as an external environment** — The prompt is loaded as a variable inside a persistent REPL, enabling the LLM to programmatically examine, decompose, and recursively call itself over snippets without polluting the context window.
- **Symbolic recursion is essential** — Code running inside the REPL can invoke the LLM on programmatically constructed transformations (e.g., loops over prompt slices), storing intermediate results symbolically.
- **RLMs scale beyond context windows** — Successfully process inputs up to two orders of magnitude beyond the base model's context window while outperforming existing scaffolds by up to 2×.
- **Training a natively recursive model is feasible** — A small 8B model fine-tuned with ~1,000 filtered trajectories improves by 28.3% on average across four long-context tasks.
- **Cost remains comparable to base LM** — Median RLM cost is lower than base LM; variance is higher due to trajectory length differences.

---

## Key Concepts

### RLM Paradigm

RLMs treat user prompts as part of the *environment* rather than feeding them directly into the neural network. Key design choices:

1. **Symbolic handle to the prompt** — The prompt is loaded as a variable inside a persistent REPL (Read-Eval-Print Loop) environment, so the model can manipulate it without copying into the context window.
2. **Programmatic recursion** — Code running inside the environment can invoke the LLM on programmatically constructed transformations (e.g., inside loops), storing intermediate results symbolically.
3. **Unbounded input/output** — By offloading context to a variable and using sub-calls, RLMs achieve effectively unbounded input and output tokens.

### Algorithm Overview

```
Input: prompt P
Output: response Y
1. state ← InitREPL(prompt=P)
2. state ← AddFunction(state, sub_RLM M)
3. hist ← [Metadata(state)]
4. while True:
5.     code ← LLM M(hist)
6.     (state, stdout) ← REPL(state, code)
7.     hist ← hist ∥ code ∥ Metadata(stdout)
8.     if state[Final] is set: return state[Final]
```

The model iteratively generates code that operates on the prompt variable, executes it in the REPL, and only keeps metadata (not the full text) in its context window. Once the `Final` variable is set, the iteration stops and its value is returned.

---

## Evaluation Benchmarks

| Benchmark | Task Description | Complexity |
|---|---|---|
| **S-NIAH** | Single needle-in-haystack — find a specific phrase/number in unrelated text | O(1) information |
| **BrowseComp-Plus (1K)** | Multi-hop QA on DeepResearch questions (150 eval instances, 1000 docs input) | Linear (O(n)) |
| **OOLONG** | Transform chunks semantically then aggregate (trec_coarse split, 50 tasks) | Linear (O(n)) |
| **OOLONG-Pairs** | Aggregate *pairs* of chunks (20 new queries) | Quadratic (O(n²)) |
| **LongBench-v2 CodeQA** | Multi-choice code repository understanding | Fixed |

**Key insight from §3.1:** Task difficulty depends on how complexity scales with context length. Frontier models can solve constant-complexity S-NIAH at 1M+ tokens but fail faster on linear/quadratic tasks even at shorter lengths.

---

## Results (Table 1 Summary)

| Model | CodeQA | BrowseComp+ (1K) | OOLONG | OOLONG-Pairs | Cost (GPT-5) |
|---|---|---|---|---|---|
| **GPT-5 (base)** | 24.0% | 0.0% | 44.0% | 0.1% | $0.14 |
| **RLM(GPT-5)** | 62.0% | 91.3% | 56.5% | 58.0% | $0.11±$0.10 |
| **RLM(GPT-5) no sub-calls** | 58.0% | 88.0% | 36.0% | 43.9% | $0.18±$0.56 |
| **Qwen3-Coder-480B (base)** | 20.0% | 0.0% | 36.0% | 0.1% | $0.06 |
| **RLM(Qwen3-Coder)** | 56.0% | 44.7% | 48.0% | 23.1% | $0.92±$1.23 |
| **Qwen3-8B (base)** | 4.0% | 0.0% | 0.0% | 0.1% | $0.01 |
| **RLM-Qwen3-8B (fine-tuned)** | 32.0% | 14.0% | 32.0% | 5.2% | $0.02±$0.02 |

* RLMs demonstrate strong performance well beyond the base model's context window (e.g., BrowseComp+ up to 11M tokens).
* Even for shorter prompts, RLMs outperform base LMs (OOLONG: +28.4% GPT-5, +33.3% Qwen3-Coder).
* Sub-calls are critical on information-dense tasks (OOLONG/OOLONG-Pairs gains: 10%-59%).
* RLM costs are comparable or lower at the median, but have higher variance due to trajectory lengths.

---

## Emergent Patterns in RLM Trajectories (§4.1)

1. **Chunking & recursive sub-calling** — RLMs decompose prompts and call sub-LMs on slices; for 1000+ lines (OOLONG), chunks were by newline.
2. **Filtering via regex** — RLMs use regex queries to search for chunks containing keywords without seeing the full context.
3. **Variable stitching** — For long-output tasks, RLMs store sub-LM outputs in REPL variables and stitch them into the final answer.

---

## Training RLMs (Small-Scale)

The paper demonstrates that explicitly training a model to be used as an RLM provides rapid performance improvements:

- **Recipe:** Filtered 2,250 trajectories from RLM(Qwen3-Coder-480B), apply per-turn SFT on LongBenchPro (English split, 750 tasks).
- **Training:** ~1,000 filtered samples → 300 steps, batch 64, 48 H100 hours (~$48-100 USD).
- **Result:** RLM-Qwen3-8B outperforms base Qwen3-8B by **28.3% on average** across four tasks, with lower inference costs due to better decision making.

Key insight: Being an effective sub-call model is roughly similar to being a general-purpose reasoning model, so training can be made tractable by focusing on improving the root model's ability to manipulate the REPL and launch recursive calls.

---

## Observations

1. **RLMs scale to 10M+ tokens** and outperform existing scaffolds by up to 2× while maintaining comparable or cheaper costs.
2. **The REPL is necessary** for handling long inputs; sub-calling provides strong benefits on information-dense inputs.
3. **LM performance degrades faster** as input length and problem complexity increase; RLM performance scales better.
4. **RLM costs remain comparable** to base LM at median, but have high variance due to trajectory length differences.
5. **Model-agnostic strategy**, but different models exhibit different behavior (e.g., GPT-5 vs Qwen3-Coder on BrowseComp+).
6. **Cross-domain generalization** — Training on one domain (LongBenchPro) improves downstream performance on OOLONG, BrowseComp+, CodeQA, OOLONG-Pairs.

---

## Limitations & Future Work (§6)

- **Under-explored:** Natural long-context tasks, optimal RLM implementation mechanisms.
- **Implementation variants:** Async sub-calls, sandboxed REPLs, deeper recursion levels.
- **Training direction:** Explicitly train models to reason as RLMs could be a new axis of scale for next-gen LLMs.

---

## Relationships

- RELATES TO: [[oolong-and-longbench-pro-long-context-benchmarks-rlm-anchors|OOLONG + LongBench Pro Benchmarks]]
- RELATES TO: [[browsecomp-plus-and-longbench-v2-rlm-table-1-benchmarks|BrowseComp+ + LongBench v2 Benchmarks]]
- RELATES TO: [[src-rlm-qwen3-8b-v0-1-released-on-huggingface-mit-license|RLM-Qwen3-8B Released]]
- IMPLEMENTS PARADIGM: [[rlm-qwen3-8b-vs-qwen3-6-27b-tier-0-long-context-candidate|Tier-0 Candidate Comparison]] — Composition Path
- BACKEND: [[src-rlm-recursive-language-models-mit-oasys|RLM Implementation — alexzhang13/rlm SDK]]
- FEEDS INTO: [[2026-consumer-hardware-ai-stack|2026 Consumer Hardware AI Stack]] — long-context tier
- FEEDS INTO: [[ai-infrastructure-decision-framework-2026|AI Infrastructure Decision Framework 2026]]

---

## Backlinks

[[OOLONG + LongBench Pro Benchmarks]]
[[BrowseComp+ + LongBench v2 Benchmarks]]
[[RLM-Qwen3-8B Released]]
[[Tier-0 Candidate Comparison]]
[[RLM Implementation — alexzhang13/rlm SDK]]
[[2026 Consumer Hardware AI Stack]]
[[ai-infrastructure-decision-framework-2026|AI Infrastructure Decision Framework 2026]]
