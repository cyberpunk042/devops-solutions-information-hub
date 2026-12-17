---
title: "Recursive Language Models (RLMs) — Alex L. Zhang"
type: source-synthesis
domain: ai-inference
status: synthesized
confidence: high
maturity: seed
created: 2026-12-11
updated: 2026-12-11
sources:
  - id: recursive-language-models-alex-zhang
    type: article
    url: "https://alexzhang13.github.io/blog/2025/rlm/"
tags:
  - recursive-language-models
  - rlm
  - long-context
  - inference-scaling
  - context-rot
  - repl-environment
  - openai
  - gpt-5
  - ai-inference
layer: 2
---

# Recursive Language Models (RLMs) — Alex L. Zhang

## Summary

Distills Alex L. Zhang's blog post "Recursive Language Models" into the core concepts, architecture, experimental results, and operational implications. RLMs are an inference strategy where language models decompose and recursively interact with input context of unbounded length through REPL environments, enabling near-infinite context processing without context-rot degradation. The synthesis covers the REPL-based design, recursive self-query pattern, experimental results on OOLONG and BrowseComp-Plus, and the broader implications for test-time inference scaling.

> [!info] Source Reference
> | Attribute | Value |
> |-----------|-------|
> | Source | `alexzhang13.github.io/blog/2025/rlm/` |
> | Author | Alex L. Zhang (with Omar Khattab) |
> | Type | Article (blog post with benchmark results) |
> | Date published | October 2025 |
> | Paper | arXiv:2512.24601 |
> | Codebase | https://github.com/alexzhang13/rlm |

## Key Insights

> [!abstract] RLM as a functional interface atop a standard LM call
> An RLM (`RLM_M(q, C)`) presents the same API as a standard LM call but under the hood spawns recursive sub-queries over a REPL-stored context, deferring all decomposition decisions to the model itself rather than engineering them.

### REPL-stored context design

- The full context `C` is loaded into a Python REPL environment as a variable (e.g. `context = [...]`).
- The root LM (depth=0) never sees the full context directly; it only receives the query `q` and an indication that `C` exists in the REPL.
- The root LM outputs Python code blocks to interact with the REPL: read subsets, grep, run regex, or launch recursive calls.
- Recursive sub-queries (`RLM_M(ĥ, Ĉ)`) receive isolated environments with transformed subsets of the original context.

### Recursive self-query pattern

- The root LM can call a smaller LM (e.g. GPT-5-mini) via `RLM_M(ĥ, Ĉ)` inside the REPL, effectively spawning a depth=1 sub-RLM.
- This allows the root to delegate sub-tasks (e.g. "label each entry", "find needles in haystack") to specialized queries.
- The final answer is returned via `FINAL(answer)` or `FINAL_VAR(var_name)` tags.

## Experimental Results

> [!abstract] RLM(GPT-5-mini) outperforms GPT-5 on long-context tasks while being cheaper per query

### OOLONG benchmark (trec_coarse split)

- Task: Distributional queries over ~3000-6000 rows with embedded user IDs and instances.
- Queries with 132k context:
  - RLM(GPT-5-mini) **+114% accuracy** vs GPT-5 (34+ point improvement).
  - Median query cost similar to GPT-5 (some expensive outliers skew mean).
- Queries with 263k context:
  - RLM(GPT-5-mini) **+49% accuracy** vs GPT-5 (15+ point improvement).
  - GPT-5-mini alone degrades significantly, indicating context-rot severity for smaller models.

### BrowseComp-Plus (document-scale retrieval)

- Task: Multi-hop queries over pre-downloaded documents (~100K docs).
- Performance at increasing corpus sizes (20 random queries):
  - 10 docs: All methods achieve high accuracy.
  - 50 docs: RLM(GPT-5) maintains perfect accuracy; base GPT-5 degrades.
  - 100 docs: RLM(GPT-5) perfect; base GPT-5 drops sharply.
  - 1000 docs: **Only RLM(GPT-5) achieves perfect accuracy**; ablation (no recursion) at ~90%.
- Cost scales reasonably with context length for RLMs.

## Strategies Observed

RLMs spontaneously learn several context-decomposition strategies:

- **Peeking**: Read first N characters of context to infer structure.
- **Grep**: Look for keywords or regex patterns to narrow search space.
- **Partition + Map**: Chunk context and run multiple recursive calls over subsets (e.g. label each entry, then aggregate).
- **Summarization**: Summarize subsets for the root LM to make decisions.
- **Long-input, long-output**: One-shot tasks like git diff tracking or BibTeX generation via programmatic processing.

## Operational Implications

> [!note] Implementation status
> Alex's codebase `rlm` (https://github.com/alexzhang13/rlm) and minimal reference `rlm-minimal` provide working implementations. The official paper (arXiv:2512.24601) is available.

### Limitations (current implementation)

- **Synchronous recursion**: Each recursive call blocks; no async or prefix caching.
- **Runtime control**: No guarantees on total API cost or runtime per call.
- **Depth=1 only**: Root LM calls LMs (not RLMs); extending to deeper recursion is an easy change but not yet optimized.

### Future optimization opportunities

- **Systems**: Inference engines designed for RLM workloads (async recursion, prefix caching, batched calls).
- **Training**: Models fine-tuned to interact with REPL environments efficiently.
- **Cost/runtime limits**: Explicit controls to cap token usage and execution time.

## Relationships


## Open Questions (ingestion-level)

- **RLM depth expansion**: How to efficiently extend from depth=1 to depth=N recursively?
- **Cost controls**: Can we enforce strict API budget or wall-clock limits on RLM calls?
- **Model fine-tuning**: What training signals lead to more efficient decomposition strategies?
- **Non-code REPLs**: How do alternative environments (e.g. graph databases, file systems) compare?

## Backlinks

[[Recursive Language Models]] (original blog post)
[[Recursive Self-Aggregation (RSA)]]
[[MemGPT]]
[[ReAct]]
[[THREAD]]
[[Recursive LLM Prompts]]
[[OpenClaw]]
