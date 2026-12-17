---
title: "Supercharging LLM Inference on Google TPUs: Achieving 3X Speedups with Diffusion-Style Speculative Decoding"
type: source-synthesis
domain: research
status: synthesized
confidence: high
created: 2026-05-04
updated: 2026-12-10
sources:
  - id: google-devblog-2026-05-04
    type: article
    url: https://developers.googleblog.com/supercharging-llm-inference-on-google-tpus-achieving-3x-speedups-with-diffusion-style-speculative-decoding/
    accessed: 2026-05-08
tags:
  - google
  - tpu
  - inference
  - speculative-decoding
  - block-diffusion
  - dflash
  - vllm
  - jax
---

# Supercharging LLM Inference on Google TPUs: Achieving 3X Speedups with Diffusion-Style Speculative Decoding

Source: [[raw/articles/supercharging-llm-inference-on-google-tpus-achieving-3x-speedups-with-diffusion.md|Raw Article]]

> **Author**: Google Developers Blog  
> **Date**: May 4, 2026  
> **Institutional contributors**: UCSD research team led by Hao Zhang (co-inventor of paged attention), with Zhijian Liu, Jian Chen (Z Lab at UCSD)

---

## Summary

This article documents a breakthrough in speculative decoding for Google TPUs that achieves an average 3.13x speedup on TPU v5p, with peak speedups reaching nearly 6x for complex math tasks. The key innovation is DFlash, a diffusion-style speculative decoding method developed by UCSD researchers that replaces sequential token-by-token drafting with block diffusion, enabling an entire block of candidate tokens to be generated in a single O(1) forward pass.

The UCSD team integrated DFlash into the open-source vLLM TPU inference framework, achieving a 2.29x end-to-end serving speedup in head-to-head comparison with EAGLE-3, nearly doubling EAGLE-3's 1.30x gain. The implementation required deep optimization of memory bandwidth and matrix multiplication units, a dual-cache architecture for attention compatibility, and re-engineering to bridge metadata alignment between draft and target models.

---

## Key Insights

- **O(K) to O(1) drafting shift**: Standard speculative decoding uses autoregressive drafters that require K sequential forward passes for K tokens. DFlash uses block diffusion to produce a full block in one pass, eliminating the serial bottleneck.

- **Hardware K-Flat phenomenon**: On datacenter TPUs (v5p), verification cost is nearly identical for K=16 vs K=1024 tokens because weight loading dominates computation time. This makes "wider blocks" computationally free, shifting the research focus from quantity to quality.

- **Quality over quantity scaling**: Improving per-position acceptance probability (a) delivers 2–3x more speedup than increasing block size K. At current operating points, K=16 captures over 90% of theoretical maximum speedup.

- **Task predictability drives gains**: Structured reasoning tasks (math, coding) show slower positional decay and achieve higher acceptance rates, leading to larger speedups (up to 2.83x on mbpp coding tasks). Conversational chat shows sharper accuracy drops beyond the first few tokens.

- **Open-source integration**: DFlash has been submitted to vLLM's tpu-inference repo (PRs #1868, #1869, #1870) and is being extended to PyTorch serving paths via torchax proposer.

---

## Technical Implementation Highlights

### Dual-Cache Architecture for Attention

- Target model uses paged KV cache with Pallas kernels for high-performance serving
- Draft model uses specialized path with static on-device JAX arrays
- This preserves TPU-native performance while maintaining DFlash's non-causal block diffusion

### Intelligent Context Management

- DFlash draft model is "target-conditioned"—it watches target model's intermediate reasoning steps
- Power-of-2 padding strategy optimizes host-to-TPU transfers
- Context buffer growth is meticulously tracked to prevent duplicate processing or data loss

### Metadata Alignment Bridge

- DFlash is stateful across iterations (context buffers, KV cache positions, RoPE offsets)
- Original proposer metadata caused "sequence length inflation" misalignment
- Re-engineered proposer to synchronize strictly with true accepted token count

---

## Performance Benchmarks

### DFlash vs EAGLE-3 on TPU v5p

- **Model**: Llama-3.1-8B-Instruct (target) + z-lab/LLaMA3.1-8B-Instruct-DFlash-UltraChat (draft, K=10)
- **Comparison**: EAGLE-3 draft, K=2
- **Result**: DFlash achieves 2.29x speedup vs EAGLE-3's 1.30x
- **MBPP coding task**: 9.81ms/token → 3.48ms/token (2.83x improvement)

### Standalone JAX Benchmark on TPU v5p

- **Model**: Qwen/Qwen3-4B (target) + z-lab/Qwen3-4B-DFlash-b16 (draft, K=16)
- **Average speedup**: 3.13x across all datasets
- **Math500 (rigorous math)**: 8.02ms/token → 1.40ms/token (5.7x improvement)
- **HumanEval (coding)**: Over 3.5x improvement

---

## The Next Frontier

The research team outlines several extensions:

1. **Speculative Speculative Decoding (SSD)**: Using speculation caches to reduce latency in high-throughput environments
2. **Wider draft blocks**: Scaling beyond K=16 using TPU RL Stack Tunix and MaxText to capture richer context
3. **Diffusion-based target models**: Supporting non-autoregressive generation via newly developed high-performance JAX kernels
4. **PyTorch serving path**: Adding torchax proposer for compatibility

---

## Open-Source Integration

- **vLLM PR #1868**: DFlash Model and Proposer architecture
- **vLLM PR #1869**: End-to-end pipeline integration for speculative decoding
- **vLLM PR #1870**: Comprehensive CI and end-to-end testing frameworks

Code repository: [vLLM GitHub](https://github.com/vllm-project/vllm)

Colab Notebook: [Technical report and implementation details](https://colab.research.google.com/)

---

## Call for Research Proposals

This work was made possible by Google's TPU Builder program. Academic and open-source researchers interested in using TPUs for research, teaching, or open-source development can email tpu-builders-support@google.com to get in touch.

---

## Acknowledgements

- UCSD research team: Zhongyan Luo, Son Nguyen, Andy Huang
- Google Cloud engineers: Kyuyeun Kim, Brittany Rockwell, Chris Chan, Mitali Singh, Yixin Shi, Gang Ji's team
- Google Cloud support: Josh Gordon, Edgar Chen, Aditi Joshi, Shubha Rao, Mani Varadarajan, Joe Pamer, Fenghui Zhang, Hassan Sipra, Bill Jia

---

## Relationships

- RELATES TO: [[structured-prompt-driven-development-spdd|Structured Prompt-Driven Development]]
- RELATES TO: [[oolong-evaluating-long-context-reasoning-and-aggregation-capabilities|Oolong: Evaluating Long-Context Reasoning and Aggregation Capabilities]]
- RELATES TO: [[oolong-evaluating-long-context-reasoning-and-aggregation-capabilities|LongBench v2: Towards Deeper Understanding and Reasoning on Realistic Long-context Multitasks]]
- RELATES TO: [[recursive-language-models-alex-l-zhang|Recursive Language Models]]
- RELATES TO: [[openclaw-subscription-billing-proxy-source-raw-articles-zacdcookopenclaw-billing|OpenClaw Subscription Billing Proxy]]

## Backlinks

[[src-structured-prompt-driven-development-spdd|Structured Prompt-Driven Development]]
[[Oolong: Evaluating Long-Context Reasoning and Aggregation Capabilities]]
[[src-241215204-longbench-v2-towards-deeper-understanding-and-reasoning-on-realistic-l|LongBench v2: Towards Deeper Understanding and Reasoning on Realistic Long-context Multitasks]]
[[src-rlm-recursive-language-models-mit-oasys|Recursive Language Models]]
[[OpenClaw Subscription Billing Proxy]]
