---
title: Everything I Learned Training Frontier Small Models — Maxime Labonne, Liquid AI
type: source-synthesis
domain: ai-models
status: synthesized
confidence: high
created: 2026-12-10
updated: 2026-12-10
sources:
  - id: maxime-labonne-liquid-ai-transcript
    type: youtube-transcript
    url: https://www.youtube.com/watch?v=fLUtUkqYHnQ
tags:
  - edge-models
  - small-language-models
  - training-recipes
  - on-device-ai
  - liquid-ai
---

## Summary

This transcript captures Maxime Labonne's presentation on training frontier small models at Liquid AI. The talk emphasizes that small models (350M–24B parameters) are not merely scaled-down versions of large models—they have distinct characteristics and require specialized architectures, training recipes, and optimization strategies. Key themes include memory-bound inference, latency sensitivity, task specialization, and the unique challenges like "doom looping" that arise when training tiny reasoning models.

## Key Insights

- **Hardware-driven architecture**: Edge models are memory-bound on phones and embedded devices, leading to unusual parameter distributions (e.g., embedding layers comprising 60–90% of parameters in Gemma 3 270M).
- **Gated short convolutions**: LFM 2's architecture uses gated short convolutions that outperform sliding window attention, gated delta nets, and other alternatives on both CPU and GPU throughput benchmarks.
- **Pre-training scale paradox**: LFM 2.5 350M was pre-trained on 28T tokens, far exceeding Chinchilla-optimal compute allocation—performance still scales with more pre-training tokens even at 350M scale.
- **Doom looping**: A critical failure mode in tiny reasoning models (up to 50% on hard tasks) requiring dedicated solutions: on-policy data generation with jury scoring during DPO, and verifiable-reward RL with n-gram repetition penalties.
- **Agentic reinforcement learning**: Small models excel at tool-augmented tasks—web search and recursive execution弥补 their low knowledge capacity better than raw parameter scaling.

## Deep Analysis

### Architecture Differences

Labonne analyzes Gemma 3 270M and Gemma 2.5 0.8B, noting their embedding layers dominate total parameters:
- Gemma 3 270M: 63% embedding, 37% effective
- Gemma 2.5 0.8B: 29% embedding, 71% effective

This is an artifact of distillation from large teacher models with expansive vocabularies. Liquid's LFM 2 architecture reduces embedding dominance to ~10%, freeing effective parameters for reasoning.

The gated short convolution block achieves better latency than:
- Sliding window attention (Gemma 3)
- Gated delta net (Gemma 2.5)
- Gated linear attention
- Group query attention

Profiling on AMD Ryzen and Samsung Galaxy S25 Ultra confirms throughput advantages.

### Training Pipeline

LFM 2.5 follows:
1. Pre-training: 28T tokens
2. Mid-training
3. SFT: narrow task focus (data extraction, tool use)
4. Preference alignment: on-policy DPO with jury scoring
5. RL: verifiable rewards + repetition penalty

Crucially, the 28T-token pre-training contradicts naive Chinchilla scaling—performance continues to grow with token count even at 350M scale, aligning with Roberts et al.'s new test-time scaling laws.

### Doom Looping

Doom looping (infinite word repetition) plagues tiny reasoning models on complex tasks. Labonne reports:
- Pre-training: ~16% doom loop ratio
- SFT: little improvement
- After DPO: significant reduction
- After RL: "almost nonexistent"

Solution 1: On-policy data generation during DPO produces diverse rollouts (temperature sampling); a jury model scores them, rejecting doom-looped responses.

Solution 2: RL with verifiable rewards (e.g., "extract a final answer") implicitly penalizes loops; adding n-gram repetition penalties further reduces loops.

### Agentic Use Case

Small models lack knowledge capacity but excel at agentic tasks when augmented with:
- Web search tools for fact retrieval
- Recursive execution for long-context workarounds

Labonne argues this underexplored paradigm—tiny models + agentic tooling—is more productive than scaling to larger base models.

### Maturity Assessment

- **Codebase**: Actively developed (LFM 2.5 released, LFM 3 in progress)
- **Documentation**: Presentation captures production experience and lessons
- **Adoption**: Models on Hugging Face, targeting in-car, privacy-sensitive, and latency-critical deployments

---

## Relationships

- [[Recursive Language Models]] - COMPARES TO - Labonne's talk references recursive execution as a workaround for small-model context limits.
- [[OpenArms]] - RELATES TO - OpenArms' local-first gateway and device nodes align with Liquid AI's on-device deployment goals.
- [[OpenArms Methodology Evolution 2026-04-09]] - PARALLELS - Evolution of assistant framework priorities toward efficiency and local execution.
