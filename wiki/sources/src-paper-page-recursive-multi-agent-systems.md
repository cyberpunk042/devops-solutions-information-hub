---
title: Recursive Multi-Agent Systems
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
created: '2026-05-06'
updated: '2026-12-11'
sources:
  - id: paper-page-recursive-multi-agent-systems
    type: paper
    url: https://huggingface.co/papers/2604.25917
tags:
  - multi-agent systems
  - recursive scaling
  - latent-space computation
  - agent collaboration
  - gradient optimization
  - Stanford University
---

# Recursive Multi-Agent Systems

## Summary

RecursiveMAS extends recursive scaling principles from single models to multi-agent systems, enabling collaborative reasoning through iterative latent-space computations with improved efficiency and accuracy. The framework casts the entire multi-agent system as a unified latent-space recursive computation, connecting heterogeneous agents through a lightweight RecursiveLink module for cross-agent latent state transfer.

## Key Insights

### Recursive Scaling for Multi-Agent Systems

The core insight is that the same scaling principle that applies to looped language models—iteratively refining the same computation over latent states to deepen reasoning—can be applied to multi-agent collaboration. By treating the entire agent system as a unified recursive computation, RecursiveMAS enables:

- **In-distribution latent thought generation** across agents
- **Cross-agent latent state transfer** via the RecursiveLink module
- **Iterative whole-system co-optimization** through shared gradient-based credit assignment

### Architecture

The framework consists of:
- **Heterogeneous agents** connected as a collaboration loop
- **RecursiveLink module** - lightweight connector enabling latent state transfer
- **Inner-outer loop learning algorithm** for iterative co-optimization across recursion rounds

## Deep Analysis

### Theoretical Foundations

RecursiveMAS builds on the emergence of looped language models as a new scaling axis. By extending this principle to multi-agent systems, the authors ask: **Can agent collaboration itself be scaled through recursion?**

The theoretical analyses establish that:
- RecursiveMAS is **more efficient** than standard text-based MAS
- It maintains **stable gradients** during recursive training
- Runtime complexity is favorable compared to baseline approaches

### Empirical Performance

Evaluated across 9 benchmarks spanning mathematics, science, medicine, search, and code generation:

- **Average accuracy improvement**: 8.3%
- **Inference speedup**: 1.2×–2.4× end-to-end
- **Token usage reduction**: 34.6%–75.6%

### Implementation Details

- Code and data: https://recursivemas.github.io
- GitHub: https://github.com/RecursiveMAS/RecursiveMAS
- 4 representative agent collaboration patterns instantiated
- 11 authors from Stanford University

## Relationships

[[paper-page-recursive-multi-agent-systems]] DEPENDS ON [[source-synthesis-recursive-language-models]]
[[paper-page-recursive-multi-agent-systems]] BUILDS ON [[concept-recursive-scaling]]
[[paper-page-recursive-multi-agent-systems]] PART OF [[domain-ai-agents]]

## Open Questions

- How does RecursiveMAS scale to larger numbers of heterogeneous agents?
- What are the optimal RecursiveLink module architectures for different collaboration patterns?
- Can the inner-outer loop optimization be applied to other multi-agent frameworks?

## Sources

- Hugging Face Paper Page: https://huggingface.co/papers/2604.25917
- arXiv: https://arxiv.org/abs/2604.25917
- Project Page: https://recursivemas.github.io
- GitHub: https://github.com/RecursiveMAS/RecursiveMAS
