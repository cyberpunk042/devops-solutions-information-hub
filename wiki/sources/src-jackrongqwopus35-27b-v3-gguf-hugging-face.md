---
title: "Synthesis: Jackrong/Qwopus3.5-27B-v3-GGUF · Hugging Face"
type: source-synthesis
domain: ai-ml
status: synthesized
confidence: high
maturity: seed
created: 2026-12-10
updated: 2026-12-10
sources:
  - id: jackrong-qwopus35-27b-v3-gguf
    type: model-card
    url: https://huggingface.co/Jackrong/Qwopus3.5-27B-v3-GGUF
    description: "Qwopus3.5-27B-v3 is a reasoning-enhanced 27B parameter model based on Qwen3.5-27B, optimized for act-then-refine agentic workflows with structural reasoning alignment and tool-calling reinforcement."
    author: Jackrong
    published: 2026-04-17
    ingested: 2026-04-17
tags:
  - qwopus
  - qwen3.5
  - reasoning
  - agentic
  - llm-fine-tuning
  - gguf
  - chain-of-thought
  - openclaw
layer: 1
---

# Synthesis: Jackrong/Qwopus3.5-27B-v3-GGUF · Hugging Face

## Summary

This synthesis distills the Hugging Face model card for **Qwopus3.5-27B-v3**, a 27B-parameter reasoning model based on Qwen3.5-27B and fine-tuned with Unsloth. The model emphasizes an **act-then-refine** paradigm for multi-step agentic workflows, replacing pre-action deliberation with execution-driven refinement. It achieves strong HumanEval benchmark results (95.73% strict score, 157/164 tasks), improves inference efficiency through shorter reasoning paths, and includes specialized tool-calling reinforcement optimized for frameworks like OpenClaw. Training uses structural alignment on curated, verifiable reasoning chains rather than distilling compressed traces from teacher models.

> [!info] Source Reference
> | Attribute | Value |
> |-----------|-------|
> | Source | `huggingface.co/Jackrong/Qwopus3.5-27B-v3-GGUF` |
> | Model base | Qwen3.5-27B |
> | Fine-tuning framework | Unsloth + TRL (LoRA, response-only training) |
> | Reasoning paradigm | Act-then-refine (execution-driven) |
> | Key application | Multi-step agentic workflows, tool-augmented systems |
> | Ingested | 2026-04-17 |

## Key Insights

> [!abstract] Paradigm shift: Reason-then-act → Act-then-refine
> Qwopus3.5-27B-v3 is designed for sequential decision-making where agents execute lightweight initial reasoning, act in the environment, and iteratively refine behavior based on feedback signals—mirroring Reflexion and Reflect-Retry-Reward research.

1. **Act-then-refine design principle:**
   - Pre-action overthinking is suboptimal for sequential decision-making.
   - Reflection grounded in execution outcomes (post-action correction) substantially improves performance.
   - Empirical gains: +34.7% on mathematical reasoning, +18.1% on function calling when using post-failure reflection + retry.

2. **Structural reasoning optimization (v3 vs v2):**
   - v2 used distillation of compressed CoT traces (from Claude), risking "fabricated" traces and surface-level imitation.
   - v3 trains on curated, verifiable reasoning chains to produce explicit, step-by-step, faithful intermediate steps.
   - Outcome: Transition from "answer imitation" to process-level reasoning learning, improving interpretability and robustness.
   - Tradeoff: CoT length is slightly longer in v3 due to more explicit intermediate steps.

3. **Tool-calling reinforcement:**
   - Specialized RL training for tool invocation, optimized for tool-augmented agent frameworks.
   - Strengthens stability in continuous task execution and proficiency in tool calls.
   - Explicitly designed for frameworks like OpenClaw.

4. **HumanEval benchmark (27B models):**
   - Evaluation under Unsloth runtime, bfloat16 precision, conservative manual adjudication.
   - Qwopus3.5-27B-v3 achieves **95.73% strict (157/164)**, outperforming:
     - Qwen3.5-27B: 94.51% strict (155/164)
     - Claude-Distilled-v2: 92.68% strict (152/164)
   - Improvement: +1.22 pp vs baseline Qwen3.5-27B.

5. **GGUF quantization availability:**
   - 2-bit Q2_K: 10.7 GB
   - 3-bit Q3_K_S/M/L: 12.1–14.3 GB
   - 4-bit Q4_K_S/M: 15.6–16.5 GB
   - 5-bit Q5_K_M: 19.2 GB
   - 6-bit Q6_K: 22.1 GB
   - 8-bit Q8_0: 28.6 GB
   - 16-bit BF16: 53.8 GB (full precision)

6. **Training pipeline:**
   - Base: Qwen3.5-27B
   - Fine-tuned with Unsloth (2x faster training)
   - SFT + LoRA (response-only training, masked on `<|im_start|>assistant\n<think>`)
   - Dataset: High-fidelity reasoning dataset, curated from premium open-source sources on Hugging Face.

## Operational considerations

### Use cases
- Offline analytical tasks, coding, math, heavy logic-dependent prompting
- Multi-step agentic workflows where execution feedback drives refinement
- Environments requiring transparent reasoning chains (step-by-step introspectability)

### Limitations & caveats
- **Hallucination risk**: Remains an autoregressive LLM; external facts may occasionally hallucinate if verifying real-world events.
- **Reasoning instability**: Independent project with limited infrastructure—CoT may occasionally exhibit loops or drift.
- **Test version**: Intended solely for learning, demonstration, and academic research—not production.

### Performance tradeoffs
- v3 produces slightly longer CoTs than v2 (explicit intermediate steps).
- Token efficiency improved: fewer generated tokens for comparable accuracy.
- MMLU-Pro performance matches or slightly exceeds Qwen3.5-27B despite post-training typically degrading general knowledge.

## Relationships

- BUILDS ON: [[qwen3.5]] — Qwopus3.5-27B-v3 is a fine-tune of Qwen3.5-27B

## Backlinks

[[qwen3.5]]
