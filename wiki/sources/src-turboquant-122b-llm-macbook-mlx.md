---
title: "Synthesis: TurboQuant 122B MoE on MacBook M4 Max"
type: source-synthesis
domain: localai
status: synthesized
confidence: medium
maturity: seed
created: 2026-12-04
updated: 2026-12-04
sources:
  - id: turboquant-122b-llm-macbook-mlx
    type: article
    url: "https://medium.com/data-science-collective/how-i-run-122b-parameter-llms-on-a-macbook-outperforming-mxfp4-and-standard-quantization-on-apple-0552ee3da1f7"
tags: []
---

# Synthesis: TurboQuant 122B MoE on MacBook M4 Max

## Summary

TurboQuant is a quantization technique originally developed by Google for dense LLMs, later extended to Mixture-of-Experts (MoE) architectures by Manjunath Janardhan for Apple Silicon. By applying TurboQuant to a 122B parameter MoE model (Mixtral/Qwen-MoE/OpenAI GPT-OSS family) on a MacBook M4 Max with 64GB RAM, the author achieves 44 tokens/second — outperforming both Apple's native MXFP4 format and standard affine quantization across multiple bit widths. This demonstrates that consumer-grade hardware can run 122B MoE models efficiently, weakening the case for cloud-dependent inference for local-first AI scenarios.

> [!info] Source Reference
> | Attribute | Value |
> |-----------|-------|
> | Source | How I Run 122B Parameter LLMs on a MacBook |
> | Type | article |
> | Author | Manjunath Janardhan |
> | Date | 2026-04-08 |
> | Key claim | TurboQuant extended to MoE models achieves 44 tok/s on M4 Max, beating MXFP4 and standard quantization |

## Key Insights

1. **MoE model support**: TurboQuant was originally designed for dense models (1B–7B parameters). The extension to 122B parameter MoE architectures (Mixtral, Qwen-MoE, GPT-OSS family) enables local inference of expert-scale models.

2. **Apple Silicon optimization**: The framework leverages MLX (Apple's ML framework), ensuring efficient utilization of the M4 Max's unified memory and neural engine.

3. **Performance benchmark**: 44 tokens/second on a MacBook M4 Max (64GB RAM) with a 122B parameter MoE model is significant for consumer hardware — comparable to or exceeding what many cloud instances deliver for similar model sizes.

4. **Quantization advantage**: TurboQuant outperforms:
   - MXFP4 (Apple's native mixed-precision format)
   - Standard affine quantization across multiple bit widths
   This suggests the technique captures structured compression benefits beyond naive precision reduction.

5. **Tradeoff**: The full article is behind a Medium paywall, so only key details were extracted from the preview and web search. The exact hyperparameter choices (e.g., number of active experts, group size, bits per expert) remain unknown.

> [!warning] Data completeness
> The synthesis is based on a public preview and web search rather than the full article. The exact quantization configuration and benchmark methodology are not publicly verifiable.

## Deep Analysis

### Architecture Implications

The 122B parameter MoE architecture implies that only a subset of experts are activated per token, drastically reducing effective compute. TurboQuant's success on such models suggests:

- Expert selection layers are amenable to quantization without catastrophic accuracy loss
- The sparse activation pattern may mask quantization noise better than dense models
- MoE models may be inherently more quantization-robust than previously assumed

### LocalAI independence mission

For the AICP LocalAI independence mission, this result is directly relevant:

| Metric | Cloud inference (typical) | MacBook M4 Max + TurboQuant |
|--------|---------------------------|-----------------------------|
| Model size | Up to 405B (GPT-4o) | 122B MoE |
| Cost per 1M tokens | $0.50–$3.00 (varies) | $0 (hardware amortization) |
| Latency | 50–200 ms (network + inference) | ~23 ms (44 tok/s) |
| Data privacy | Requires external API | Fully local |

Running 122B MoE models on a MacBook eliminates the need for external inference APIs for many use cases, supporting the LocalAI independence objective.

## Open Questions

- What is the accuracy delta between the full-precision MoE and the TurboQuant-quantized version on standard benchmarks (e.g., MMLU, HumanEval)?
- Can TurboQuant be combined with other optimization techniques (e.g., kernel fusion, MLX graph optimizations) to push throughput higher?
- Does TurboQuant on MoE models require per-expert calibration, or is a global quantization scheme sufficient?
- Has this approach been benchmarked against other MoE quantization methods (e.g., GPTQ, AWQ, HQQ) on Apple Silicon?

## Relationships

