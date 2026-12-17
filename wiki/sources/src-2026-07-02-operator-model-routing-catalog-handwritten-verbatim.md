---
title: "2026-07-02 — Operator handwritten model-routing catalog (verbatim)"
type: source-synthesis
domain: custom-tailored-model-group
status: synthesized
confidence: high
created: 2026-07-02
updated: "2026-07-02"
sources:
  - id: operator-handwritten-photo-2026-07-02
    type: raw-image-capture
    description: "Two handwritten photos sent by operator 2026-07-02 with note: 'new stuff are being added and we need to adapt and stay flexible on this side too'"
    file: raw/notes/2026-07-02-operator-model-routing-catalog-handwritten-verbatim.md
tags:
  - model-routing
  - hardware-tier
  - custom-tailored-model-group
  - operator-catalog
  - handwritten
  - ternary
  - bitnet
  - local-inference
---

# 2026-07-02 — Operator handwritten model-routing catalog (verbatim)

> **Source:** Two handwritten photos sent by the operator on 2026-07-02 with the message
> *"new stuff are being added and we need to adapt and stay flexible on this side too"*.
> Captured verbatim BEFORE synthesis per AGENTS.md Hard Rule #3 (log operator input before acting).
>
> This is an **evolving, tentative** catalog (crossings-out, `ou` = "or" alternatives,
> hardware-tier splits). Transcribed as faithfully as the handwriting allows;
> `[?]` marks an uncertain reading — do NOT treat any entry as canonical/fixed.
> Domain: local-inference model routing for the operator's Custom-Tailored Model Group
> mission ("Group of MoE models of various sizes and needs" + profiles + intelligence layer,
> 2026-05-04); ternary/BitNet-1.58-bit weighted. (Earlier draft mislabeled this "AICP"
> — the operator never said AICP; corrected to the actual mission this catalog serves.)

## Image 1 — workload × hardware-tier routing

### default: RTX 4090

- **Qwen-Coder Ternary** — 1.5B Inline Completion + 14B Chat & Refactoring
  - RLM-Code-Reasoner-8B
  - Thinking-Machines-Interaction-1B

### CPU

- TernLM-3-8B-Instruct-1.58B
- BGE-M3 (Embedding)
- Phi-3-Mini-Ternary

### RTX Pro

- BitNet-70B (1.58B) [[Instruct]] [[120B]]
  - Llama3-8B-Ternary
  - Mistral-2B-Ternary (size digit uncertain `[?]`)
  - Prism-ML-Ternary-Bonsai-70B
  - Deepseek-V3-Ternary (PT²-LLM)

### Orchestrator CPU

- Gemma-4-LiteRt-2B
- Spectra-TriLM-3.9B
- TernaLM3-15B-Instruct

### Analysis notes

- **RTX Pro:** BitNet-70B-132k-Context

### RTX 4090 (additional)

- Nexus-Spec-1.1B
- Deepseek-R1-Ternary-8B (a size was scribbled out before "8B")

### Agents

- Llama-3-Tiny-3B
- Mistral-Tiny-3B
  - **RTX Pro:** Mistral-Ternary-3x-70B

(**CPU:** TernaryLM-132M *ou* TRM-Recursive-Reasoner)

---

## Image 2 — scientific / merge / specialist catalog

### DNA

- **RTX Pro:** RoseTTAFold All-Atom (RFAA)
- **4090:** Evo (Arc Institute) *ou* HyenaDNA

### Protéine

- AlphaFold3 (*ou* ESMFold *ou* OpenFold)
  - [one word scribbled out]

### Particules

- Warp-Lang (NVIDIA)

### (boxed group — reasoning/validation)

- Document-Ternary-3B
- Recursive-Ref-Validator-2B
- Llama-3-thought-8B
- OpenThinking-7B

### Mergekit: Manipulation AI massifs (mass AI merging)

- Ent/it[?] Qwen2.5-32B-trit-uniform
- PrismML: Ternary Bonsai
- 1bitLLM/bitnet-b1.58-large
- Xinyuan/T-MoE-8x7B
- tiiuae/Falcon3-10B-1.58bit-prequantized-6f16 (*ou* Falcon-E-3B)
- Zihan Wang 314/coe [?]
- Qwen2.5-Coder-72B (1.58B)
- Bash-Tiny-Coder-1B · Flex-Prompt-Tiny-1B
- Security-Phi-3-Mini · StarCoder2-3B

### Right column (specialists)

- Linux-Kernel-Tiny-1.5B
- BitNet-Math-Expert-30B
- Tiny-Ternary-UI-3B
- Hive-Gate-7B
- TRM-Logic-Validator-2B
- OWASP-Ternary-3B
- HackerLM-tiny-3B
- LLaMA-Ternary-Context-1B
- Logic-Loop-8B
- CodeLlama-Ternary-34B
- Mistral-Large-Ternary-80B

---

## Operator framing

*"new stuff are being added and we need to adapt and stay flexible on this side too"*

The catalog is not fixed; the wiki structure that holds it must flex as models are added/swapped.
Echoes the sacrosanct directive *"everything evolves and everything is flexible"*
([[2026-04-24-new-ingestions-aidlc-firecrawl-youtube|directive, 2026-04-24]]).

---

## Key Insights

- **Hardware-tier routing:** The catalog maps models to specific hardware tiers (RTX 4090, CPU, RTX Pro, Orchestrator CPU) based on model size, quantization, and workload type.
- **Ternary/BitNet-1.58-bit weighting:** Most models use ternary or 1.58-bit quantization — a core part of the Custom-Tailored Model Group mission.
- **Evolving nature:** The handwritten, crossed-out style indicates active iteration; the wiki structure must support ongoing additions/swaps.
- **Domain split:** Image 1 covers general-purpose AI/agents; Image 2 splits into scientific (DNA/protein/particles), merge/ablation, and specialist (coding, security, logic) categories.
- **Flexibility principle:** The `ou` (or) alternatives in the handwritten notes reflect the operator's directive that everything must remain flexible and adaptive.

---

## Relationships

- **Builds on:** [[2026-05-04-custom-tailored-model-group-moe-intelligence-layer-and-root-ghostproxy-pain-point]] — establishes the Custom-Tailored Model Group mission that this routing catalog serves.
- **Relates to:** [[2026-07-02-selfdef-bulletproof-dashboards-directive-verbatim]] — both capture operator's direct inputs from the same timeframe.
- **Domain:** [[custom-tailored-model-group]] — this catalog is the operational expression of that domain's model management.
- **Pattern:** [[anti-vendor-lock-in-is-an-empirical-claim-when-every-stack-layer-has-paper-evidence]] — the catalog demonstrates staying independent while consuming from the frontier.

---

## Summary

Handwritten model routing catalog (2026-07-02) covering:

- **Hardware tiers:** default (RTX 4090), CPU, RTX Pro, Orchestrator CPU
- **Model families:** ternary/BitNet-1.58-bit weighted; Qwen, Llama, Mistral, DeepSeek,
  BitNet, Prism, Gemma, Spectra, TernaryLM, Evo, AlphaFold, OpenFold, Warp-Lang,
  Document-Ternary, Recursive-Ref-Validator, OpenThinking, Mergekit, and specialists
- **Use cases:** code completion/chat, embedding, agents, scientific (DNA/protein/particles),
  reasoning/validation, merge operations, specialist domains (Linux, math, UI, security,
  coding, logic)
- **Evolutionary note:** the catalog is intentionally tentative and flexible; the wiki
  structure must support ongoing additions/swaps as the Custom-Tailored Model Group
  mission evolves.
