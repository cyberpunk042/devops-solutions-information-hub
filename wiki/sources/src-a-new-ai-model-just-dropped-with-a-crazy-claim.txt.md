---
title: A New AI Model Just Dropped With A CRAZY Claim
type: source-synthesis
domain: ai-models
status: draft
confidence: high
created: '2026-05-06'
updated: '2026-12-13'
sources:
  - id: raw/transcripts/a-new-ai-model-just-dropped-with-a-crazy-claim.txt
    type: transcript
    file: raw/transcripts/a-new-ai-model-just-dropped-with-a-crazy-claim.txt
    url: https://www.youtube.com/watch?v=34I9hKjJbSM
    title: A New AI Model Just Dropped With A CRAZY Claim
    author: Timothy Karen
    published: '2026-05-06'
tags:
  - ai-models
  - long-context
  - attention-mechanisms
  - subquadratic
  - sparse-attention
---

# A New AI Model Just Dropped With A CRAZY Claim

**Source-synthesis of**: [[18-claude-code-token-hacks-in-18-minutes.txt]]

## Summary

On May 6, 2026, Timothy Karen (founder of Anything LLM) analyzed a claim by Sub Quadratic about a new model, SubQ, boasting a 12 million token context window and 52× efficiency improvement over FlashAttention. The video explains attention mechanisms, critically assesses the sparse attention architecture claim, and evaluates the published benchmarks (SWEbench Verified at 81.8%, MRCR V2 at 62%, RULER at 128K at 95%). The reviewer expresses skepticism due to lack of a technical report, benchmark inconsistencies, and unclear model versioning (1M vs 12M preview), but remains cautiously optimistic pending early-access evaluation.

## Key Claims

- **SubQ model**: 12M token context window, 52× faster than FlashAttention, ~⅕ the cost of Opus
- **Technical approach**: Sparse attention architecture (pre-selecting semantically related tokens anywhere in context)
- **Benchmarks**:
  - SWEbench Verified: 81.8% (comparable to Gemini/Opus 4.6–4.7 frontier level)
  - MRCR V2 (1M context retrieval): 62%
  - RULER (128K): 95%
- **Pricing**: Claimed as ~⅕ cost of leading models

## Attention Mechanism Explanations

### Dense (Regular) Attention

- Considers *every* prior token when predicting the next token
- Quadratic compute complexity
- Highest accuracy but doesn’t scale well to long contexts

### Flash Attention

- Reduces the scope of tokens that influence the next prediction
- Often limits to nearby tokens (e.g., same paragraph)
- Trades some accuracy for significantly improved compute
- Prone to “loss in the middle” context

### Sparse Attention

- Pre-selects tokens *semantically related* to the prediction target, regardless of position
- More powerful than FlashAttention in theory
- Extremely difficult to implement effectively in practice
- If successful, could enable very long context windows (e.g., 12M tokens) efficiently

## Critical Observations

1. **Lack of technical report** — No peer-reviewed or detailed technical documentation published
2. **Benchmark inconsistency** — The video’s SWEbench screenshot appears to show the 1M-preview model, not the 12M model, despite the promotional focus on 12M
3. **Model clarity** — Unclear whether released early-access is the 1M-preview or 12M model
4. **No independent 12M benchmarks** — None of the comparable models can test 12M context, so direct comparison is impossible
5. **Cautious optimism** — Reviewer plans to evaluate via early-access API; expects long-context local models to benefit if sparse attention proves viable

## Implications

- If verified, sparse attention could enable *local* million-token models at low cost
- Cloud inference may become cheaper if the approach generalizes
- Long-context retrieval and reasoning would see meaningful improvements across the ecosystem

## Key Insights

- The video provides a clear conceptual explanation of attention mechanisms (dense, flash, sparse) accessible to non-technical readers.
- Benchmark claims on the 1M-preview model appear solid (81.8% SWEbench Verified), but the promotional focus on the 12M model remains unverified.
- Sparse attention, if implemented correctly, represents a potentially significant software-level optimization that could make million-token contexts practical on consumer hardware.

## Relationships

- [[18-claude-code-token-hacks-in-18-minutes.txt]] — Source video (token management tips; context window limitations motivate demand for 12M-token models)
- [[meta-harness-end-to-end-optimization-of-model-harnesses.md]] — Related to model harness optimization and benchmarking
- [[recursive-language-models.md]] — Context window growth is a key enabler for recursive/long-context reasoning
- [[subquadratic-multi-source-ingestion-and-internal-cypher-langue-extension]] — Sub Quadratic appears as an existing project in the hub’s ecosystem
