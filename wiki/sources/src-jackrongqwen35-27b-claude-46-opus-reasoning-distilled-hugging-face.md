---
title: Qwen3.5-27B-Claude-4.6-Opus-Reasoning-Distilled
type: source-synthesis
domain: AI
status: draft
confidence: high
created: 2026-04-15
updated: 2026-12-09
sources:
  - id: raw-article-jackrongqwen35-27b-claude-46-opus-reasoning-distilled-hugging-face
    type: article
    file: raw/articles/jackrongqwen35-27b-claude-46-opus-reasoning-distilled-hugging-face.md
    url: https://huggingface.co/Jackrong/Qwen3.5-27B-Claude-4.6-Opus-Reasoning-Distilled
    description: "Hugging Face model card for Jackrong/Qwen3.5-27B-Claude-4.6-Opus-Reasoning-Distilled, ingested 2026-04-15."
tags:
  - qwen3.5
  - reasoning
  - chain-of-thought
  - fine-tuning
  - unsloth
  - distillation
  - qwopus
---

# Qwen3.5-27B-Claude-4.6-Opus-Reasoning-Distilled

**Model Hub:** <https://huggingface.co/Jackrong/Qwen3.5-27B-Claude-4.6-Opus-Reasoning-Distilled>  
**Downloads (last month):** 588,732  
**Model size:** 27B parameters  
**Tensor type:** BF16 · F32 · Safetensors  
**License:** Apache-2.0  
**Region:** US  
**Languages:** English (en), Chinese (zh)  
**Ingested:** 2026-04-15  
**Synthesized:** 2026-12-09

---

## Summary

This page synthesizes the Hugging Face model card for **Qwen3.5-27B-Claude-4.6-Opus-Reasoning-Distilled**, a 27B-parameter reasoning model distilled primarily from Claude-4.6 Opus interactions. The model is built via Supervised Fine-Tuning (SFT) on high-quality reasoning distillation data, with a focus on structured Chain-of-Thought (CoT) logic and a strict `<think>` tag format.

It excels in offline analytical tasks, coding, math, and heavy logic prompting where transparent internal reasoning is valuable. Compared to the base model, it fixes crashes from unsupported "developer" roles, preserves thinking mode fully (no silent disabling), and runs autonomously for over 9 minutes—actively waiting for tool responses, reading outputs, and self-correcting errors.

---

## Key Insights

- **Structured thinking reduces redundancy** — Through deep distillation and structural imitation of Claude-4.6-Opus reasoning chains, the model adopts an efficient "Let me analyze this request carefully: 1..2..3..." pattern, significantly reducing redundant cognitive loops while preserving analytical depth.
- **Stable tool calling in 27B** — Among Qwen3.5 quantized models, only the 27B model distilled with Claude Opus reasoning demonstrates stable tool-calling performance (benchmarked by user @Chris Klaus).
- **Native Claude Code support** — Native support for the "developer" role, requiring no Jinja template patches or ChatML workarounds, making it truly plug-and-play in modern local coding agents.
- **Autonomy without stalls** — Capable of running continuously for over 9 minutes autonomously (with zero human intervention), whereas the base model often stalls or freezes mid-execution.

---

## Core Capabilities

- **Modular & Structured Thinking**: Inheriting traits from Opus-level reasoning, the model demonstrates confident parsing of the prompt, establishing an outlined plan in its `<think>` block sequentially rather than exploratory "trial-and-error" self-doubt.
- **Tool Calling**: Stable performance in tool-calling benchmarks; only the 27B distilled model shows stable performance among Qwen3.5 quantized models.
- **Hardware & Inference**: ~16.5 GB VRAM with Q4_K_M quantization; 29–35 tok/s generation speed; full 262K context with no compromises.
- **Autonomy**: Actively waits for tool responses, reads outputs, self-corrects errors, and can even automatically generate a README.

---

## Training Pipeline

```
Base Model (Qwen3.5-27B)
         │
         ▼
Supervised Fine-Tuning (SFT) + LoRA
         │
         ▼
Final Model (Claude-4.6-Opus-Reasoning-Distilled, text-only)
```

### Supervised Fine-Tuning (SFT)

- **Objective**: Inject high-density reasoning logic and establish a strict format for problem-solving involving an internal thinking state prior to outputting the final response.
- **Methodology**: Utilized **Unsloth** for highly efficient memory and compute optimization.
- **Format Enforcement**: All training samples normalized to the structure `<think> {internal reasoning} </think>\n {final answer}`.
- **Loss Strategy**: `train_on_responses_only` strategy, masking instructions so the loss is purely calculated over the generation of the `<think>` sequences and the subsequent solutions.

---

## Datasets Used

| Dataset Name | Description / Purpose |
|--------------|-----------------------|
| **nohurry/Opus-4.6-Reasoning-3000x-filtered** | Provides comprehensive Claude 4.6 Opus reasoning trajectories. |
| **Jackrong/Qwen3.5-reasoning-700x** | Additional curated reasoning samples to strengthen structured step-by-step problem solving and improve reasoning diversity. |

---

## Build Environment

- **Fine-tuning Framework**: Unsloth 2026.3.3
- **Core Dependencies**: Transformers 5.2.0

---

## Limitations

- **Hallucination Risk**: While reasoning is strong, the model remains an autoregressive LLM; external facts provided during the thinking sequence may occasionally contain hallucinations if verifying real-world events.
- **Preview Version**: The surrounding ecosystem (inference templates, fine-tuning pipelines, routing configurations, and tooling integrations) may not yet be fully mature or standardized.
- **Intended Scenario**: Best suited for offline analytical tasks, coding, math, and heavy logic-dependent prompting where the user needs to transparently follow the AI's internal logic.

---

## Release & Resources

- **GitHub Repository**: Jackrong-llm-finetuning-guide — Codebase and reproduction guide for local or Colab training.
- **Core Technical Document**: [[Qwopus3.5-27b Complete Fine-Tuning Guide (PDF)]] — Step-by-step walkthrough from model download to publishing.

---

## Relationships

- RELATES TO: [[src-recursive-language-models-mit-oasys|Recursive Language Models — RLM]]
- FEEDS INTO: [[qwen3-5-claude-4-6-opus-distilled-model-summary|Qwen3.5 Claude-4.6 Opus Distilled Model Summary]]

---

## Backlinks

[[Recursive Language Models — RLM]]
[[Qwen3.5 Claude-4.6 Opus Distilled Model Summary]]
