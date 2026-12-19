---
title: "Synthesis — HRM/TRM: Tiny Recursive Models (27M/7M parameters) Beat Frontier LLMs on ARC-AGI — Latent-Space Recursion, Two-Timescale Networks, and the Anti-Scaling Data Point (transcript-derived)"
aliases:
  - "Synthesis — HRM and TRM"
  - "Synthesis — HRM/TRM — Tiny Recursion Models"
  - "HRM/TRM Tiny Recursion Models"
  - "How did a 27M model even beat ChatGPT?"
type: source-synthesis
domain: ai-models
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-19
updated: 2026-12-19
sources:
  - id: src-hrm-trm-tiny-recursion-models
    type: youtube-transcript
    url: https://www.youtube.com/watch?v=ZgwHaI2C-9s
    file: raw/transcripts/how-did-a-27m-model-even-beat-chatgpt.txt
    title: "How did a 27M Model even beat ChatGPT? (YouTube transcript)"
    ingested: 2026-04-14
    description: "Transcript-derived synthesis. A demystification video covering the HRM (Hierarchical Reasoning Model) paper and its successor TRM (Tiny Recursion Model), including how each works mechanically, the critique of HRM's heuristic justifications, and the anti-scaling empirical findings (2 layers beating 4; depth over width for recursion). Sponsor read (HubSpot AI business playbook) excluded as non-substantive."
tags: [hrm, trm, tiny-recursion-models, hierarchical-reasoning-model, arc-agi, recursion, latent-space, two-timescale, anti-scaling, small-models, 27m-parameters, 7m-parameters, inference-time-compute, overfitting, ai-models, source-synthesis, transcript-derived]
relationships:
  - verb: COMPARES TO
    targets:
      - src-rlm-recursive-language-models-mit-oasys
  - verb: COMPARES TO
    targets:
      - src-qwopus-claude-opus-reasoning-distilled-qwen-27b
  - verb: RELATES TO
    targets:
      - concept-1bit-ternary-weights
  - verb: RELATES TO
    targets:
      - concept-speculative-decoding-block-diffusion
  - verb: FEEDS INTO
    targets:
      - model-local-ai
---

# Synthesis — HRM/TRM: Tiny Recursive Models

> [!info] Source reference card
>
> | Field | Value |
> |---|---|
> | **Source type** | YouTube transcript (transcript-derived synthesis — substance, not verbatim) |
> | **Video** | "How did a 27M Model even beat ChatGPT?" — https://www.youtube.com/watch?v=ZgwHaI2C-9s |
> | **Captured** | 2026-04-14 (`raw/transcripts/how-did-a-27m-model-even-beat-chatgpt.txt`) |
> | **Models covered** | HRM (Hierarchical Reasoning Model, 27M params) · TRM (Tiny Recursion Model, 7M params) |
> | **Headline scores** | HRM: 32% ARC-AGI-1, 2% ARC-AGI-2 · TRM: 40% ARC-AGI-1, 6.2% ARC-AGI-2 |
> | **Comparators quoted** | Claude 4 Opus, GPT-5 mini low, Gemini 2.5 Pro, o3 Pro High, GPT-5 Medium |

## Summary

This synthesis captures a transcript's demystification of two tiny recursive models that upended the "bigger is better" scaling narrative on the ARC-AGI benchmark. **HRM (Hierarchical Reasoning Model)**, at only **27 million parameters** (~35,000× smaller than GPT-4's known ≥1T), scored 32% on ARC-AGI-1 — better than Claude 4 Opus and GPT-5 mini-low — and 2% on the harder ARC-AGI-2, by refusing to predict answers in a single forward pass. Instead it maintains an internal latent state ("scratchpad") that is **repeatedly refined**, driven by two networks running at different speeds: a fast low-level network that makes small tweaks each microstep, and a slow high-level network that periodically resets the scratchpad, makes a strategic adjustment, and consults a halting head to decide whether to continue. A one-month-successor paper, **TRM (Tiny Recursion Model)** at **7M parameters** (~4× smaller than HRM), addressed HRM's heuristic weaknesses and reached **40% on ARC-AGI-1 and 6.2% on ARC-AGI-2** — beating Gemini 2.5 Pro and o3 Pro High, close behind GPT-5 Medium. The video's central caveats matter as much as its headlines: these are **task-specialized models** trained specifically on puzzle-like, rule-based domains (ARC grids, Sudoku), incapable of language generation — they are not "superintelligence," but proof that hard logical problems are not a domain only solvable by LLMs. The most operator-relevant empirical finding is **anti-scaling behavior**: adding layers (4-layer: 79.5%) *hurt* vs. fewer layers with more recursion (2-layer: 87.4%) — the opposite of modern LLM scaling — because with scarce training data a smaller model resists overfitting while recursion converts reasoning into a sequence of small reusable edits on a canvas.

## Key Insights

### 1. The benchmark illusion — read the fine print before believing "beat ChatGPT"

> [!warning] These models do not speak.
> ARC-AGI's framing makes every competitor look like it is on a level with ChatGPT, but HRM/TRM are **not language models**. Their inputs and outputs are color grids. They were trained specifically for ARC-AGI-style logical puzzles and cannot generate words or do anything general. The correct conclusion is not "27M params beat the giants at everything" — it is "a highly efficient model excels at logical problems under a highly restrictive, clearly defined, rule-based setting." No other small model has ever come close to this performance, though.

### 2. HRM's mechanism — two-timescale recursion with a halting head

- **Fast network (low-level):** every microstep it tweaks a hidden **scratchpad** using the current input plus the current provisional answer.
- **Slow network (high-level):** after several fast tweaks it wakes up, resets the scratchpad, makes a bigger strategic adjustment to steer what the fast network does next, and consults a **halting head** — keep going or stop and read out the final answer.
- **Training shortcut:** gradients are computed as if the fast inner loop had settled to a stable state (equilibrium), instead of backpropagating through every microstep — a memory/compute saver whose correctness assumption is the crux of TRM's critique.
- **Effort allocation:** unlike an LLM, which spends equal compute per token regardless of difficulty (1+1 costs the same as a proof step), the recursive loop lets computational effort be allocated where the problem demands it.
- The design is justified by **temporal separation in the brain** (multi-timescale cortical processes → "hierarchical" reasoning), with a brain-correspondence section comparing HRM's latent dimensionality to mouse cortex.

### 3. The critique — HRM's justifications are heuristic, and TRM fixes them functionally

Researchers dissatisfied with HRM's ambiguity (Alexia, per the transcript) wrote TRM to address three weaknesses:

> [!tip] TRM's functional (non-biological) justification for two working memories
> You do not need a brain analogy. You need **two working memories with different rules**: a higher-level thinking scratchpad and a separate answer placeholder. It is a clear *functional* separation — collapse them into one state and the thinking scratchpad and answer placeholder interfere with each other. Add more states and you add control knobs that do not help on small data and make learning *less* stable (empirically verified in TRM's results).

- **Against the biology analogy:** the mouse-cortex comparison is equivocation — the similarity is that they "look similarly organized" in latent space, not proven mechanistically or empirically.
- **Against "hierarchical reasoning":** HRM's hierarchy is an *interpretation* of latent-space dynamics, not a proven under-the-hood mechanism; the design could have more than two levels of latent features.
- **Against the equilibrium assumption:** in practice the fast loop runs only a few times and has not settled, so HRM's gradients can misestimate the true unrolled gradient. **TRM trains on the loop it actually runs**: a small fixed number of updates, read the output on the last real pass, backpropagate through it. The behavior learned is "polish the canvas a few times until it looks right," not "pretend an exact equilibrium exists."
- Once TRM crosses a confidence threshold it shows the answer — recursion-then-verify as the release condition.

### 4. TRM's scaling anomaly — depth *down*, recursion *up*

> [!abstract] The anti-scaling result
> Increasing layers from 2 to 4 **dropped** performance (79.5% vs 87.4%) and increased overfitting. Decreasing layers and increasing the recursive process made the model *better*. This is completely opposite to modern LLMs, where generalization scales with model size. Explanation offered: with scarce training data, a smaller model is harder to overfit, and recursion turns the job into a sequence of small reusable edits on a canvas — so not having many parameters is a *benefit*: harder to memorize, easier to generalize, yet enough iterative thinking to solve rules a single forward pass from a small network would miss.

- **Attention is task-dependent:** on 9×9 Sudoku, TRM performed *better without attention* (MLP only); on mazes and ARC-AGI's 30×30 grids, attention-based TRM performed better. Proposed explanation: self-attention is much better at long context; MLP is more generalizable and flexible when context length is not overwhelming.

### 5. Convergence with this vault's existing threads

> [!tip] Three independent data points converge: training methodology and compute *structure* dominate parameter count for structured reasoning tasks.
> HRM/TRM (27M/7M beating frontier LLMs on ARC-AGI via recursive refinement), [[src-qwopus-claude-opus-reasoning-distilled-qwen-27b|Qwopus]] (27B reasoning-distilled beating 41B on coding), and [[src-autobe-compiler-verified-backend-generation|AutoBE]] (Qwen 25× cheaper than GPT-4-class with equivalent verified output). The 27M-vs-27B two-orders-of-magnitude span converging on the same principle is itself the signal.

This synthesis also feeds the local-AI routing thesis: for structured reasoning tasks with defined problem spaces, sub-gigabyte models with recursive inference may match much larger models at a fraction of VRAM — see [[model-local-ai|Model — Local AI ($0 Target)]] (Stage 3 VRAM ceiling "may be a false ceiling for certain task categories").

## Deep Analysis

### What recursion-in-latent-space actually is (and is not)

The mechanism family here is **iterative refinement of a latent state**, not autoregressive token generation. HRM and TRM both keep a working representation (canvas/scratchpad) that is edited repeatedly; the difference between them is (a) how the refinement schedule is justified (biology vs. functional separation), (b) how gradients are computed during training (assumed-equilibrium vs. actual-unrolled-loop), and (c) size (27M vs 7M). Both models "think" by spending *inference-time compute* on hard steps — the same axis as reasoning-effort settings in frontier LLMs, but structurally baked into the architecture rather than prompted.

### Relation to RLM — a different recursion axis

[[src-rlm-recursive-language-models-mit-oasys|RLM (Recursive Language Models, MIT OASYS)]] recurses in **language/REPL space**: an LM programmatically decomposes its input and calls itself through code over a context variable. HRM/TRM recurse in **latent space**: no language, no external substrate, just repeated internal refinement of a continuous state. The two are complementary evidence that recursion — not scale — is the emerging lever for hard problems, at entirely different abstraction layers. The RLM deep-dive and empirical-findings pages in this vault already cross-reference this synthesis as the contrast case.

### Why this matters for the sovereign/local-AI stack

1. **Benchmark literacy:** ARC-AGI results for HRM/TRM are in-domain (task-specialized training) and must not be read as general-capability claims — consistent with [[open-model-evaluation-framework|Open-Model Evaluation Framework]]'s red-flag list (single benchmark, gamed framing).
2. **Hardware floor:** 7M–27M parameter models with recursive inference trivially fit any operator hardware; if the ARC-AGI-style task class (grid transformation, rule discovery) matters to any pipeline, a tiny recursive model is the cheapest possible tier — far below the 27B local tier.
3. **Anti-overfitting design rule for small-data domains:** when training data is scarce, prefer *more recursion, fewer layers*. This inverts the default deep-learning instinct and is directly applicable to fine-tuning small models on narrow operator datasets.
4. **Cost-efficiency portfolio:** recursion ([[concept-speculative-decoding-block-diffusion|speculative decoding]], quantization [[concept-1bit-ternary-weights|1-bit ternary weights]], and recursive-inference models) are three orthogonal levers on the same cost curve; this vault tracks all three.

> [!question] Open question — what is the ceiling of recursive models?
> The transcript closes by asking how far latent-space recursion can scale and how it can be improved. Unresolved from the source: whether the two-timescale/two-memory structure generalizes beyond ARC-style grids to broader reasoning tasks, and whether TRM's "train on the loop you actually run" discipline transfers to larger recursive architectures. (Requires: HRM/TRM follow-up papers and any ARC-AGI-2 leaderboard movement.)

## Relationships

- COMPARES TO: [[src-rlm-recursive-language-models-mit-oasys|Synthesis — RLM (Recursive Language Models)]] (different recursion: latent-space refinement vs language/REPL-space recursion)
- COMPARES TO: [[src-qwopus-claude-opus-reasoning-distilled-qwen-27b|Synthesis — Qwopus (27B reasoning-distilled beats 41B)]] (same principle — methodology over parameter count — at 27B vs 27M)
- RELATES TO: [[concept-1bit-ternary-weights|1-bit Ternary Weights]] (alternative cost-efficiency strategy — recursion vs quantization)
- RELATES TO: [[concept-speculative-decoding-block-diffusion|Speculative Decoding via Block Diffusion]] (alternative compute-efficiency strategy)
- FEEDS INTO: [[model-local-ai|Model — Local AI ($0 Target)]] (recursion may dissolve the Stage 3 VRAM ceiling for structured-reasoning task categories)
- FEEDS INTO: [[if-you-can-verify-you-converge|Lesson — If You Can Verify, You Converge]] (recursive verify-then-halt as a convergent instance; TRM's confidence-threshold readout is verification-by-iteration)
- RELATES TO: [[open-model-evaluation-framework|Open-Model Evaluation Framework]] (ARC-AGI in-domain training as a benchmark-literacy case study)

## Backlinks

[[Synthesis — RLM (Recursive Language Models)]]
[[Synthesis — Qwopus (27B reasoning-distilled beats 41B)]]
[[concept-1bit-ternary-weights|1-bit Ternary Weights]]
[[concept-speculative-decoding-block-diffusion|Speculative Decoding via Block Diffusion]]
[[model-local-ai|Model — Local AI ($0 Target)]]
[[if-you-can-verify-you-converge|Lesson — If You Can Verify, You Converge]]
[[open-model-evaluation-framework|Open-Model Evaluation Framework]]
