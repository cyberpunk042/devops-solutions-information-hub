---
title: "Source — How did a 27M Model even beat ChatGPT?"
type: source-synthesis
domain: ai-models
status: synthesized
confidence: high
maturity: seed
created: 2026-04-14
updated: 2026-04-14
sources:
  - id: youtube-hrw27m-hierarchical-reasoning-2026
    type: transcript
    url: https://www.youtube.com/watch?v=ZgwHaI2C-9s
    title: How did a 27M Model even beat ChatGPT?
    outlet: YouTube
    ingest: 2026-04-14
tags:
  - recursive-models
  - hrm
  - trm
  - arc-agi
  - reasoning
  - model-architecture
  - 27m-parameters
  - hierarchy
---

# Source — How did a 27M Model even beat ChatGPT?

## Summary

A YouTube video explains HRM (Hierarchical Reasoning Model) and TRM (Tiny Recursion Model), two tiny models (27M and 7M parameters respectively) that achieve breakthrough performance on the ARC-AGI benchmark—outperforming much larger LLMs like Claude 4 Opus and GPT-5 mini. The key innovation is recursive reasoning: internal latent states repeatedly refined through alternating fast-slow network cycles, rather than one-pass prediction. This paradigm proves hard logical problems aren't exclusive to LLMs; small, purpose-built models excel at rule-based puzzles.

## Key Insights

1. **Model size isn't everything** — HRM (27M) and TRM (7M) beat billion+ parameter LLMs on ARC-AGI, demonstrating that logical puzzle-solving doesn't require massive scale.

2. **Recursion beats one-pass prediction** — The models maintain an internal scratchpad that is repeatedly refined across microsteps, allocating computational effort dynamically instead of spending equal effort per token.

3. **Two-timescale architecture** — Fast network tweaks hidden state incrementally; slow network occasionally resets and steers direction, inspired by brain multi-timescale cortical processes.

4. **Training stability matters** — TRM fixed HRM's assumed-equilibrium training shortcut by backpropagating through the actual loop output, not an imagined steady state.

5. **Layer count vs. recursion depth tradeoff** — For TRM, fewer layers (2) + more recursion generalized better than more layers (4) with the same parameter count.

## Deep Analysis

### Problem Setup — The ARC-AGI Benchmark

ARC-AGI requires AI to discover patterns in example grids and predict the next grid state. Like IQ tests, it measures fluid intelligence in a highly restricted, rule-based domain. Models on the benchmark include both language models (ChatGPT, Claude, GPT) and non-language models designed specifically for puzzle solving.

The illusion is that these models are comparable to general AI. In reality, HRM/TRM are specialized for grid pattern completion and cannot generate natural language or perform general reasoning tasks.

### HRM — Hierarchical Reasoning Model

HRM achieves 32% on ARC-AGI with only 27M parameters—beating Claude 4 Opus and GPT-5 mini low. Key components:

- **Fast network**: Updates hidden scratchpad incrementally per microstep using current input and provisional answer
- **Slow network**: Updates less frequently, resets scratchpad, makes strategic adjustments, consults halting head to decide when to stop
- **Training shortcut**: Computes gradients assuming fast loop settled to equilibrium, even though it only runs a few times

The paper draws biological parallels to mouse cortex organization, though the mechanistic similarity is not proven.

**Weaknesses identified:**
1. Biological analogy may be equivocating—mouse brain similarity isn't mechanistically proven
2. Hierarchical element is heuristic-based, not proven to be two-level
3. Training assumes equilibrium that may not be reached, estimating wrong gradients

### TRM — Tiny Recursion Model

Alexia created TRM to address HRM weaknesses, achieving 40% on ARC-AGI 1 with only 7M parameters (4× smaller than HRM).

Key improvements:
1. **Functional separation over biological analogy** — scratchpad and answer placeholder are functional, not brain-mimetic
2. **No assumed equilibrium** — trains on actual loop output, backpropagates through real iterations
3. **Two-layer design** — fewer layers generalized better (87.4% vs 79.5% for 4 layers)

TRM also discovered that:
- For simple tasks (9×9 Sudoku), MLP-only outperforms attention-based TRM
- For complex tasks (30×30 grids), attention-based TRM performs better
- Scaling up layers hurts generalization on small datasets (overfitting)

### Empirical Results Summary

| Model | Parameters | ARC-AGI 1 | ARC-AGI 2 | Notes |
|-------|------------|-----------|-----------|-------|
| HRM | 27M | 32% | 2% | Claude 4 Opus-level |
| TRM | 7M | 40% | 6.2% | GPT-5 Medium-level |
| Gemini 2.5 Pro | N/A | outperformed by TRM | — | — |
| O3 Pro High | N/A | outperformed by TRM | — | — |
| GPT-5 Medium | N/A | slight edge over TRM | — | — |

### Why This Matters for the Devops Ecosystem

1. **Local inference potential** — Tiny models (27M/7M) can solve complex logical puzzles without massive compute. For local AI routing, this suggests purpose-built reasoning models may be viable alternatives to full-scale LLMs for specific tasks.

2. **Architecture insight** — The fast-slow alternating network design offers a template for multi-step agentic workflows where refinement cycles improve output quality.

3. **Quantization friendliness** — Smaller models are easier to quantize and deploy locally. HRM/TRM's architecture may be more amenable to edge deployment than billion-parameter LLMs.

4. **Task-specific vs. general models** — The video argues that AGI isn't achieved by scaling general LLMs alone. For the devops ecosystem, this suggests hybrid architectures: small specialized models for specific reasoning tasks, large models for general orchestration.

## Open Questions

- Can HRM/TRM-style architectures be adapted to multi-turn dialogue or tool-use scenarios, or are they strictly single-puzzle solvers?
- Does the two-layer generalization advantage hold for other domains, or is it specific to small training datasets?
- How would these models perform when combined with RAG or external tool calling, rather than standalone puzzle solving?
- Can the recursive refinement pattern be integrated into existing agentic frameworks like Claude Code or AICP?

## Relationships

- RELATES TO: [[model-local-ai|Model — Local AI ($0 Target)]]
- RELATES TO: [[ai-models-domain-overview|AI Models — Domain Overview]]
- RELATES TO: [[aicp|AICP]]
- RELATES TO: [[agi-arc-agi-benchmark|Decision — AGI Benchmark Reality Check]]
- FEEDS INTO: [[model-local-ai|Model — Local AI ($0 Target)]]

## Backlinks

[[model-local-ai|Model — Local AI ($0 Target)]]
[[ai-models-domain-overview|AI Models — Domain Overview]]
[[aicp|AICP]]
[[Decision — AGI Benchmark Reality Check]]
