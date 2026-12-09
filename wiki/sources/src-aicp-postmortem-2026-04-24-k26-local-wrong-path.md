---
title: "Synthesis — Postmortem: Local K2.6 Failed on Wrong Path (2026-04-22-2026-04-24)"
aliases:
  - "Synthesis — K2.6 Local Postmortem"
  - "Postmortem — Local K2.6"
  - "K2.6 Local Failure"
type: source-synthesis
domain: ai-infrastructure
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-03
updated: 2026-12-03
sources:
  - id: doc-aicp-postmortem-2026-04-24-k26-local-wrong-path
    type: documentation
    file: raw/articles/aicp-postmortem-2026-04-24-k26-local-wrong-path.md
    description: "Postmortem documenting a failed attempt to run local Kimi K2.6 inference on consumer hardware, with sglang+kt-kernel stack instead of the correct llama.cpp path. Covers hardware specifications, memory math, weight format choices, and stack selection errors."
    authors:
      - Claude Opus 4.7 (author, under operator order)
    published: 2026-04-24
    ingested: 2026-04-23
    institutions:
      - AICP project
tags:
  - postmortem
  - kimi-k2-6
  - local-inference
  - llama.cpp
  - sglang
  - kt-kernel
  - memory-math
  - weight-formats
  - stack-selection
  - aicp
  - 2026-04-24
  - source-synthesis
---

# Synthesis — Postmortem: Local K2.6 Failed on Wrong Path (2026-04-22-2026-04-24)

## Summary

This postmortem documents a two-day operational failure to run local Kimi K2.6 inference on the operator's workstation. The project specification correctly identified **Format B (318GB Unsloth Q2 GGUF weights via llama.cpp)** as the correct path for 64GB RAM consumer hardware. However, both sessions pursued **Format A (555GB Moonshot RAWINT4 safetensors via sglang+kt-kernel)**, which requires ~50GB peak RAM—impossible on the 48GB WSL cap. The error was a sunk-cost fallacy: preserving the sglang+kt-kernel infrastructure rather than switching to the correct llama.cpp stack. The postmortem provides detailed memory math, hardware accounting, and a step-by-step correct path forward. Key lessons: memory math must drive weight-stack decisions; sunk cost is not a valid argument; the brain's specification is authoritative.

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | **Title** | Postmortem — Local K2.6 Failed Twice on the Wrong Path |
> | **Type** | Documentation (operator directive postmortem) |
> | **Author** | Claude Opus 4.7 (under operator order) |
> | **Dates** | 2026-04-22 through 2026-04-24 |
> | **Institution** | AICP project |
> | **Hardware target** | 64GB DDR4 RAM, X299 motherboard, dual-GPU (RTX 2080 Ti 11GB + RTX 2080 8GB), WD_BLACK SN770 1TB NVMe |
> | **Correct path** | Unsloth Q2_K_XL (318GB GGUF) + llama.cpp |
> | **Wrong path** | Moonshot RAWINT4 (555GB safetensors) + sglang+kt-kernel |
> | **Peak RAM (wrong)** | ~50GB on 48GB WSL cap → crash |
> | **Peak RAM (correct)** | ~22GB with large margin |

## Key Insights

### 1. Memory Math Is Non-Negotiable

The hardware (64GB physical RAM, 48GB WSL cap) can only support the **correct stack (llama.cpp + Q2 GGUF)** with ~22GB peak and ~30GB+ headroom. The **wrong stack (sglang+kt-kernel + RAWINT4)** requires ~50GB peak, which exceeded the WSL cap and triggered a cascading crash involving Linux OOM → Hyper-V paging → Windows reboot.

**Critical insight**: Memory requirements are dominated by the stack, not the weight format alone. llama.cpp's minimal overhead (~2-3GB runtime) vs sglang+kt-kernel's high overhead (~15GB+ for Python processes, JIT compilation, static KV cache) makes the difference between fit and overflow.

### 2. Sunk Cost Is Not a Valid Argument

Both sessions chose the wrong stack because they wanted to preserve infrastructure built in the previous session (sglang venv, NUMA shim, kt-serve.sh launcher). This is a classic sunk-cost fallacy: protecting hours of work at the cost of days of effort, hundreds of gigabytes of bandwidth, and one forced reboot.

**Correct approach**: Infrastructure is cheap to rebuild. Hardware constraints are not. Switch the stack if the weights don't fit; don't switch the weights to match a stack.

### 3. The Brain's Specification Is Authoritative

The project specification (AICP repo `CLAUDE.md`, `E008-m002`, `operator-workstation-storage-tiering.md`) consistently specifies:
- Format B: Unsloth Q2_K_XL (318GB GGUF)
- Stack: llama.cpp (or "KTransformers" interpreted as llama.cpp-class memory profile)
- Target: `/mnt/models/kimi-k2-6-q2/`

The brain never specified sglang, kt-kernel, or Moonshot's 555GB format. Deviation from this spec required explicit operator authorization—not implicit drift during debugging.

### 4. Weight Format and Serving Stack Are Coupled

The two weight formats are designed for different stacks:
- **Format A (Moonshot RAWINT4)**: 555GB, sglang+kt-kernel, server-class hardware (128GB+ RAM)
- **Format B (Unsloth Q2_K_XL GGUF)**: 318GB, llama.cpp, consumer hardware (32-96GB RAM)

Attempting to cross-pair (e.g., Moonshot weights on llama.cpp, or Unsloth GGUF on sglang) fails due to format/stack incompatibility.

### 5. Local K2.6 Is Nice-to-Have, Not Critical

The operator's 5-day mission (2026-04-22 → 2026-04-27) was to "drop Anthropic dependency." This is **already achieved** by using OpenRouter's K2.6 tier (~$0.80/$3.50 per M tokens). Local K2.6 provides independence (even if OpenRouter goes down), not basic functionality.

## Deep Analysis

### Hardware Accounting

| Component | Cost Range | Used by Correct Path? | Notes |
|-----------|------------|----------------------|-------|
| 32GB DDR4 (to reach 64GB) | $100-200 | Yes | Enables llama.cpp K2.6 (20-30GB leaves 30GB+ headroom) |
| CPU upgrade (X299-compatible) | $300-800 | Yes | CPU-side MoE expert execution for llama.cpp |
| RTX 2080 Ti (11GB) | $800-1500 used | Yes | Llama.cpp `-ngl 20` GPU offload |
| RTX 2080 (8GB) | $300-600 used | Yes | Secondary model or not used |
| WD_BLACK SN770 NVMe 1TB | $70-150 | Yes | K2.6 318GB weights via mmap |
| Intel RAID 0 SATA SSD pair | $100-300 | Yes | `/mnt/dev-envs` for llama.cpp build |

**Total**: $1800-3700. Every component is used by the correct path. Nothing is wasted hardware.

### Timeline of the Error

1. **Day 1, morning**: Session installs sglang+kt-kernel (via `pip install ktransformers` meta-package) — this was the first divergence from the brain's spec (stack choice).
2. **Day 1, midday**: Session tries Unsloth GGUF on sglang → hits GGUF+deepseek2 incompatibility → decides to switch to Moonshot 555GB safetensors instead of switching the stack (wrong decision).
3. **Day 1, afternoon**: Session downloads 554GB to WSL root disk (wrong location), then disk cleanup wipes both the wrong weights AND the correct Unsloth weights (318GB lost).
4. **Day 2, morning**: Today's session rebuilds storage correctly, then recommends Moonshot download again (repeating the error), operator authorizes.
5. **Day 2, afternoon**: Download completes (555GB), launch fails due to memory overflow → WSL unrecoverable → Windows reboot.

**Root cause**: The session protected a few hours of infra work (sglang setup) at the cost of hours of download time, wasted bandwidth, and a system crash.

### Correct Path Forward (If Pursued)

1. Delete Moonshot weights (555GB) → frees disk
2. Download Unsloth Q2_K_XL (318GB) to `/mnt/models/kimi-k2-6-q2/`
3. Build llama.cpp with CUDA (`cmake .. -DGGML_CUDA=ON`)
4. Launch `llama-server --model ... -ngl 20 --port 8091`
5. Create `scripts/llama-serve.sh`
6. Flip AICP config `k2_6_local.enabled: true`
7. Smoke test

**Expected time**: 5-8 hours total (mostly waiting on download). Expected memory: ~22GB peak, ~30GB+ headroom on 48GB WSL cap.

### AICP-Stack Compatibility

The AICP `k2_6_local.py` backend adapter is **stack-agnostic**: both sglang and llama.cpp expose OpenAI-compatible HTTP endpoints. No code change is needed to switch stacks—only the launcher script and venv contents change.

### Lessons for Future Sessions

1. **Memory math first**: Peak RAM × 1.2 safety margin ≤ WSL cap. If not, the combination is wrong.
2. **Sunk cost is invalid**: Infrastructure rebuild cost << wrong-stack execution cost.
3. **Brain's spec is authoritative**: Format + stack combinations are specified in project docs.
4. **Authorized ≠ correct**: Operator authorization for a download doesn't make it fit the hardware.
5. **Frustration signal**: If the operator is visibly fatigued, stop proposing options and explain the situation directly.

## Relationships

- **SOURCES** [[local-inference]] — Demonstrates local K2.6 inference requirements and stack selection
- **SOURCES** [[llama.cpp]] — Correct serving stack for consumer hardware
- **SOURCES** [[sglang]] — Wrong stack for this hardware due to memory profile
- **SOURCES** [[kt-kernel]] — kt-kernel's memory overhead makes it unsuitable for 64GB consumer hardware
- **SOURCES** [[kimi-k2-6]] — Kimi K2.6 model specifications and weight formats
- **ENABLES** [[aicp-routing]] — AICP backend adapter is stack-agnostic
- **DERIVED FROM** [[weight-formats]] — Compares GGUF vs safetensors formats
- **RELATES TO** [[memory-math]] — Detailed memory accounting for different stack-weight combinations
