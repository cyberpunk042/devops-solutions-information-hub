---
title: "Synthesis — TurboQuant-MLX: Running 122B Parameter MoE Models on MacBook M4 Max"
type: source-synthesis
domain: ai-models
status: draft
confidence: high
created: 2026-12-17
updated: 2026-12-17
sources:
  - id: turboquant-122b-llm-macbook-mlx
    type: article
    url: https://medium.com/data-science-collective/how-i-run-122b-parameter-llms-on-a-macbook-outperforming-mxfp4-and-standard-quantization-on-apple-0552ee3da1f7
    title: "How I Run 122B Parameter LLMs on a MacBook — Outperforming MXFP4 and Standard Quantization on Apple Silicon"
    author: Manjunath Janardhan
    ingested: 2026-04-08
tags:
  - quantization
  - apple-silicon
  - mlx
  - moe
  - turboquant
  - local-llm
  - consumer-hardware
---

## Summary

TurboQuant-MLX extends Google's TurboQuant quantization technique to Mixture-of-Experts (MoE) models for Apple Silicon, enabling 122B parameter MoE models to run at 44 tokens/second on a MacBook M4 Max (64GB RAM). The technique adapts model-aware quantization (tailored per layer/submodule architecture) rather than hardware-native formats like Apple's MXFP4, achieving superior performance over both hardware-native and generic affine quantization across multiple bit-widths. Support extends to mainstream MoE architectures: Mixtral, Qwen-MoE, and OpenAI GPT-OSS family.

---

## Key Insights

### 1. Model-Aware > Hardware-Native > Generic Quantization

The paper demonstrates a clear hierarchy:
- **Model-aware quantization (TurboQuant)**: Adapts per layer architecture (e.g., attention vs. feedforward, sparse MoE experts)
- **Hardware-native quantization (MXFP4)**: Apple's native mixed-precision format for Apple Silicon
- **Generic affine quantization**: Standard uniform bit-width reduction

TurboQuant-MLX outperforms both alternatives across bit-widths, indicating that quantization strategy should be tailored to model structure, not just hardware constraints.

### 2. MoE Architecture Enables Local 122B Models

Mixture-of-Experts activates only a subset of parameters per forward pass. A 122B MoE model may activate ~13B parameters per token despite the large total size, making it memory-feasible on consumer hardware (MacBook M4 Max, 64GB RAM) at 44 tok/s.

### 3. Performance Benchmark: 122B MoE on MacBook

| Hardware | Model | Performance | Notes |
|----------|-------|-------------|-------|
| MacBook M4 Max (64GB) | 122B MoE | 44 tok/s | TurboQuant-MLX, model-aware quantization |

### 4. Supported MoE Families

The implementation supports:
- **Mixtral** (Mistral's MoE)
- **Qwen-MoE** (Alibaba's MoE variant)
- **OpenAI GPT-OSS** (OpenAI's open-weight MoE family)

---

## Deep Analysis

### TurboQuant Methodology

TurboQuant extends Google's original technique by:
1. **Per-layer calibration**: Each layer/submodule receives tailored quantization parameters
2. **Expert-specific scaling**: MoE experts are quantized independently, preserving sparsity patterns
3. **Apple Silicon optimization**: Leverages MLX's automatic differentiation and Metal backend for GPU acceleration

The paper does not disclose exact bit-widths or calibration procedure beyond "model-aware adaptation."

### Comparison to Alternative Local Inference Paths

| Path | Framework | Format | Convenience | Performance | Notes |
|------|-----------|--------|-----------|-------------|-------|
| TurboQuant-MLX | MLX | Native | Manual setup | Maximum (44 tok/s on M4 Max) | Research-grade, requires coding |
| Ollama/GGUF | Ollama | GGUF | One-command | Moderate | Cross-platform, automatic quantization |

---

## Open Questions

- What is the quality degradation of TurboQuant at 2-bit vs 4-bit vs 8-bit for reasoning tasks specifically? (Requires: empirical benchmarking on MMLU, HumanEval, or GSM8K; no existing page documents bit-width-specific quality curves for TurboQuant)
- Can TurboQuant-MLX outputs be converted to GGUF format for Ollama distribution? (Requires: external research on format conversion feasibility; not covered in existing wiki pages)

---

## Relationships

- **RELATES TO**: [[src-airllm-layer-wise-inference-nvme-ssd-offload|Synthesis — AirLLM: Layer-Wise Inference with NVMe SSD Offload]]
- **RELATES TO**: [[src-unsloth-fast-lora-consumer-hardware|Synthesis — Unsloth: Fast LoRA Fine-Tuning on Consumer Hardware]]
- **RELATES TO**: [[local-llm-quantization|Local LLM Quantization]]
- **RELATES TO**: [[aicp|AICP]]
- **RELATES TO**: [[openfleet|OpenFleet]]

---

## Backlinks

[[local-llm-quantization|Local LLM Quantization]]
[[src-turboquant-122b-macbook|Synthesis — TurboQuant-MLX: Running 122B Parameter MoE Models on MacBook M4 Max]]
[[src-airllm-layer-wise-inference-nvme-ssd-offload|Synthesis — AirLLM: Layer-Wise Inference with NVMe SSD Offload]]
[[src-unsloth-fast-lora-consumer-hardware|Synthesis — Unsloth: Fast LoRA Fine-Tuning on Consumer Hardware]]
[[aicp|AICP]]
[[openfleet|OpenFleet]]
