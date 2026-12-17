---
title: "Synthesis: A New AI Model Just Dropped With A CRAZY Claim"
type: source-synthesis
domain: frontier-ai-models
status: synthesized
confidence: medium
maturity: seed
created: 2026-05-06
updated: 2026-12-09
sources:
  - id: youtube-subq-claim
    type: video
    url: "https://www.youtube.com/watch?v=34I9hKjJbSM"
    title: "A New AI Model Just Dropped With A CRAZY Claim"
    channel: Timothy Karen (Anything LLM)
    ingested: 2026-05-06
tags:
  - subq
  - sparse-attention
  - 12-million-token
  - sub-quadratic
  - flash-attention
  - attention-mechanism
  - model-efficiency
  - frontier-ai-models
  - benchmarking
---

# Synthesis: A New AI Model Just Dropped With A CRAZY Claim

## Summary

YouTube creator Timothy Karen (Anything LLM) discusses a new model called SubQ from Sub Quadratic, claiming a 12 million token context window and 52x efficiency improvement over flash attention at 1 million tokens. The model uses a novel sparse attention architecture that pre-selects semantically related tokens rather than using local context windows. While benchmarks show promising results (81.8% on SWebench verified, 62-65.9% on MRCR), the lack of a technical report and apparent benchmarking inconsistencies raise skepticism about whether the 12 million token claim is fully realized in the published version.

> [!info] Source Reference
> | Attribute | Value |
> |-----------|-------|
> | Source | A New AI Model Just Dropped With A CRAZY Claim |
> | Type | YouTube transcript |
> | Author | Timothy Karen (Anything LLM) |
> | Date | 2026-05-06 |
> | Key claim | SubQ model claims 12M token context with 52x efficiency via sparse attention |

## Key Insights

> [!abstract] Sparse attention represents a significant evolution beyond flash attention
> Unlike flash attention which limits scope to local context windows, SubQ's sparse attention pre-selects tokens that are semantically related to the current prediction, potentially enabling much longer context without quadratic compute costs. However, the practical implementation and true 12M token capability remain unverified.

- **52x efficiency claim at 1M tokens**: The model claims 52x improvement over flash attention at 1 million context tokens, which would be transformative for local AI if verified.

- **SWebench verified result of 81.8%**: This frontier-level agentic coding score is competitive with top models like Opus 4.6/4.7, suggesting the sparse attention mechanism delivers real quality.

- **12M token context claim vs. 1M token benchmarks**: The published benchmarks use the "1 million preview" model, not the 12 million token version, raising questions about whether the full 12M claim has been realized or tested.

> [!warning] No technical report available for public review
> The most concerning aspect is the complete absence of a technical report — Timothy Karen explicitly states "everywhere you look for information, there's no technical report." Without this, the claims cannot be independently verified or reviewed by the research community.

> [!tip] Benchmarking inconsistencies suggest possible cherry-picking
> The video shows SubQ achieving 62% on MRCR while the website shows 65.9%, and the SWebench verified screenshot doesn't match the table shown. These deltas raise questions about whether higher-scoring competitors (Opus 4.6, GPT 5.5) were omitted from the video comparison.

## Deep Analysis

### Attention Mechanism Evolution

**Dense Attention (Standard)**  
Every token considers all prior tokens — quadratic complexity O(n²). Works well for short contexts but doesn't scale.

**Flash Attention**  
Reduces scope to local context windows (e.g., paragraph-level). Reduces compute but can lose information from distant relevant tokens.

**Sparse Attention (SubQ claim)**  
Pre-selects tokens anywhere in context that are semantically related to the current prediction. Uses a learned mechanism to identify relevant tokens regardless of position.

### Benchmark Results Summary

| Benchmark | Context | SubQ Score | Top Competitor | Notes |
|-----------|---------|------------|----------------|-------|
| SWebench verified | Full context | 81.8% | Opus 4.7 (highest) | Frontier-level agentic coding |
| MRCR (Long Context Retrieval) | 1M tokens | 62-65.9% | Not shown in video | SubQ uses 1M preview model |
| RULER | 128K tokens | 95% | Opus 4.6 (94.8%) | Expected high performance |

### Why 12M Token Context Matters

- **Entire Python 3.13 standard library**: ~5M tokens
- **Six months of React PRs**: ~7M tokens
- **12M tokens**: Effectively "infinite" for most practical workloads

### Technical Concerns

1. **No 12M token benchmarks**: All published benchmarks use 1M token context. If the 12M model isn't actually faster or more accurate at 1M tokens, the 12M claim is meaningless.

2. **150 tokens/sec speed**: The website claims this throughput but doesn't specify hardware. For comparison, this is reasonable for local inference but slow for production serving.

3. **"A fifth of the cost" claim**: Without details on model size, inference time, or hardware, this claim cannot be verified.

### Alternative Interpretation

The model may be using a form of "structured sparse attention" where:
- A small subset of tokens are selected per layer based on semantic relevance
- This selection is learned rather than heuristic-based
- The architecture maintains linear complexity rather than quadratic

## Open Questions

- Has the 12 million token context been demonstrated with actual inference, or is it theoretical capacity?
- Does the sparse attention mechanism require additional training or can it be applied to existing models?
- How does the 1M token preview model compare to flash attention baselines at the same context length?
- What is the true model size and parameter count? (The creator notes this isn't disclosed)
- Can the sparse attention mechanism be replicated or improved upon by the research community?

## Relationships

- RELATES TO: [[longbench-v2]] (context window evaluation benchmarks)
- RELATES TO: [[flash-attention]] (attention mechanism evolution)
- RELATES TO: [[oolong]] (long context reasoning tests)

## Backlinks

[[longbench-v2]]
[[flash-attention]]
[[oolong]]
