---
title: "How did a 27M Model even beat ChatGPT? — HRM and TRM Recursive Models"
type: source-synthesis
domain: ai-models
status: synthesized
confidence: high
created: '2026-04-14'
updated: '2026-12-14'
sources:
  - id: raw/transcripts/how-did-a-27m-model-even-beat-chatgpt.txt
    type: file
    file: raw/transcripts/how-did-a-27m-model-even-beat-chatgpt.txt
tags:
  - hrm
  - trm
  - tiny-recursion-model
  - hierarchical-reasoning-model
  - recursion
  - arc-agi
  - 27m-model
  - 7m-model
  - small-models
  - recursive-language-model
---

# How did a 27M Model even beat ChatGPT? — HRM and TRM Recursive Models

**Source**: [[https://www.youtube.com/watch?v=ZgwHaI2C-9s]]

**Ingested**: 2026-04-14  
**Type**: youtube-transcript

---

## Summary

This transcript explains the emergence of HRM (Hierarchical Reasoning Model) and TRM (Tiny Recursion Model), two small-scale (27M and 7M parameters) models that outperform much larger LLMs on the ARC-AGI benchmark by using recursive reasoning instead of single-forward-pass prediction. The key insight is that iterative refinement with hierarchical control (fast-slow network alternation) allows small models to achieve AGI-like performance on logical puzzles.

---

## Key Insights

- **Recursive vs. single-pass**: LLMs predict everything in one forward pass; HRM/TRM iteratively refine an internal state until confident, allocating more compute to harder problems.
- **Two-timescale control**: Fast network tweaks scratchpad details; slow network makes strategic adjustments and decides when to halt.
- **Small model advantage**: TRM (7M) achieves 40% on ARC-AGI 1, beating Gemini 2.5 Pro and O3 Pro High, despite being 4× smaller than HRM and millions of times smaller than GPT-4.
- **Architecture trade-offs**: MLP-only TRM outperforms attention-based TRM on short-context tasks (9×9 Sudoku); attention-based TRM excels on long-context tasks (30×30 maze/ARC-AGI).

---

## HRM — Hierarchical Reasoning Model (27M Parameters)

| Aspect | Description |
|---|---|
| **Performance** | 32% on ARC-AGI, 2% on ARC-AGI 2 (beats Claude 4 Opus, GPT-5 mini low) |
| **Architecture** | Fast network (updates every microstep) + Slow network (updates at lower frequency) |
| **Training** | Waits for fast loop to settle, then computes gradients as though stable (heuristic shortcut) |
| **Runtime** | Small number of fast-slow cycles; halting head decides when to stop |
| **Critique** | Biological analogy (mouse cortex) not mechanistically proven; training equilibrium assumption weak |

### Algorithm Overview

```
1. Fast network tweaks hidden scratchpad using current input + provisional answer
2. After several microsteps, slow network wakes up:
   - Resets scratchpad
   - Makes strategic adjustment
   - Consults halting head to decide continue/stop
3. Repeat until halting head signals finish
```

---

## TRM — Tiny Recursion Model (7M Parameters)

| Aspect | Description |
|---|---|
| **Performance** | 40% on ARC-AGI 1, 6.2% on ARC-AGI 2 |
| **Improvements over HRM** | No biological analogy; clear functional separation (scratchpad vs. answer placeholder); trains on actual loop output |
| **Architecture** | Two working memories (scratchpad + answer placeholder); two-layer model (not 4+ layers) |
| **Training** | Runs fixed number of loop iterations, backpropagates through actual output (no equilibrium assumption) |

### Key Design Decisions

1. **Two memories only**: Collapsing scratchpad + answer into one state causes interference; adding more states increases complexity without benefit on small data.
2. **Two-layer model**: Adding layers increased overfitting; two layers generalize better (87.4% vs. 79.5% for four layers).
3. **MLP vs. Attention**: MLP-only TRM outperforms attention-based on short-context tasks; attention-based excels on long-context tasks.

---

## ARC-AGI Benchmark

| Aspect | Description |
|---|---|
| **Task** | Find pattern in example grids, predict output grid (IQ-test style) |
| **Not a language task** | Inputs/outputs are color grids only; no text generation |
| **Domain** | Highly restrictive, rule-based logical puzzles |
| **Misconception** | Models on ARC-AGI are not general LLMs; they specialize in pattern detection |

---

## Empirical Observations

- **Small model generalization**: By being recursive, TRM turns problems into small reusable edits on a canvas. Smaller models are harder to overfit on scarce data.
- **Layer scaling reversal**: LLMs scale generalization with size; TRM generalizes better with fewer layers (2 > 4).
- **Architecture simplicity**: Two-layer TRM with iterative refinement outperforms larger models on logical tasks.

---

## Relationships

- [[ai-models:recursive-language-model]]
- [[ai-models:arc-agi]]
- [[ai-models:small-models]]
- [[ai-models:iterative-refinement]]

## Backlinks

[[src-recursive-language-models.md|Recursive Language Models — RLM: Inference-Time Scaling for Arbitrary-Context LLMs]]
