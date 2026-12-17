---
title: "Source — Recursive Language Models (RLMs) Blog Post (Alex L. Zhang, Oct 2025): an inference paradigm where LLMs handle near-infinite context by offloading it as a variable in a Python REPL environment and recursively calling themselves or other LLMs; OOLONG benchmark: RLM(GPT-5-mini) outperforms GPT-5 by >33% raw score (~114% increase) at ~263k tokens while maintaining similar API cost; BrowseComp-Plus deep research: RLM(GPT-5) maintains 100% accuracy at 1000 documents (~10M+ tokens) without retriever; strategies emerge: peeking, grepping, partition+map, summarization, one-shot long-output; limitations: blocking calls, no prefix caching, no cost/runtime guarantees; fundamentally different from agents: context-centric (LM decides how to decompose) vs problem-centric (human expert intuition); open minimal implementation: rlm-minimal"
type: source-synthesis
domain: ai-models
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-10
updated: 2026-12-10
sources:
  - id: recursive-language-models-alex-l-zhang-2025-10
    type: article
    url: https://alexzhang13.github.io/blog/2025/rlm/
    file: raw/articles/recursive-language-models-alex-l-zhang.md
    description: "Blog post by Alex L. Zhang (MIT OASYS), October 2025. Primary source. Describes RLMs as an inference paradigm where LLMs decompose and recursively interact with unbounded-length input context through a Python REPL environment that stores context as a variable. Includes results on OOLONG benchmark (RLM(GPT-5-mini) >33% raw score vs GPT-5 at 132k/263k tokens, ~114% improvement) and BrowseComp-Plus deep research task (RLM(GPT-5) maintains 100% accuracy at 1000 documents without retriever). Documents emerging RLM strategies: peeking, grepping, partition+map, summarization, one-shot long-output. Notes limitations: blocking calls, no prefix caching, no cost/runtime guarantees. Argues RLMs are fundamentally different from agents: context-centric (LM decides how to decompose) vs problem-centric (human expert intuition). References rlm-minimal as minimal implementation for builders."
  - id: rlm-github-alexzhang13
    type: documentation
    url: https://github.com/alexzhang13/rlm
    file: raw/articles/alexzhang13rlm.md
    description: "Repository README for the rlm library, supporting local/Docker/Modal/Prime/Daytona/E2B sandbox environments and OpenAI/Anthropic/OpenRouter/Portkey/vLLM model providers. Defines REPL functions (llm_query, rlm_query, FINAL_VAR, SHOW_VARS), configuration parameters (max_depth, max_iterations, max_budget, max_timeout, max_tokens, max_errors), error handling (BudgetExceededError, TimeoutExceededError, etc.), logging and visualization. This source covers the implementation details; the present blog post focuses on conceptual design, benchmark results, and the 'context-centric vs problem-centric' thesis."
  - id: rlm-arxiv-2512-24601
    type: paper
    url: https://arxiv.org/abs/2512.24601
    description: "Full paper (arXiv preprint). Contains formal definitions, more extensive experiments, and extended discussion. The blog post is a pre-publication announcement; the paper is the canonical reference."
tags:
  - recursive-language-models
  - rlm
  - long-context
  - inference-architecture
  - code-augmented-reasoning
  - repl-environments
  - benchmark-results
  - oolong
  - browsecomp-plus
  - context-rot
  - 2025
  - source-synthesis
  - context-centric
  - task-agnostic-inference
---

# Recursive Language Models (RLMs) — Blog Post Synthesis (Alex L. Zhang, Oct 2025)

> [!info] Reference Card
>
> | Field | Value |
> |---|---|
> | **Author** | Alex L. Zhang (MIT OASYS) |
> | **Published** | October 2025 |
> | **Primary URL** | https://alexzhang13.github.io/blog/2025/rlm/ |
> | **Repo** | https://github.com/alexzhang13/rlm |
> | **Paper** | https://arxiv.org/abs/2512.24601 |
> | **Core idea** | RLMs replace the canonical `llm.completion(prompt, model)` call with `rlm.completion(prompt, model)`; context is offloaded as a variable in a REPL environment that the LM can interact with and recursively call itself over |
> | **Key benchmark result (OOLONG)** | RLM(GPT-5-mini) outperforms GPT-5 by >33% raw score (~114% increase) at 132k tokens; maintains ~49% improvement at 263k tokens while cheaper per query |
> | **Key benchmark result (BrowseComp-Plus)** | RLM(GPT-5) maintains 100% accuracy at 1000 documents (~10M+ tokens) without retriever; baseline GPT-5 shows clear degradation as context scales |
> | **Emerging RLM strategies** | Peeking (grab first N chars), grepping (regex filtering), partition+map (chunk context, launch sub-calls), summarization, one-shot long-output |
> | **Limitations (stated)** | Blocking calls, no prefix caching, no cost/runtime guarantees |
> | **Fundamental thesis** | RLMs are context-centric (LM decides how to decompose) vs agents' problem-centric (human expert intuition) |

## Summary

Alex L. Zhang's blog post (October 2025) introduces **Recursive Language Models (RLMs)**, an inference paradigm where language models handle near-infinite context length by offloading the context as a variable in a Python REPL environment and recursively calling themselves or other LLMs. The paradigm replaces the canonical `llm.completion(prompt, model)` call with `rlm.completion(prompt, model)`, providing users the illusion of near-infinite context while the model internally manages, partitions, and recursively queries its input to avoid "context rot". The blog documents two key empirical results: (1) On the OOLONG benchmark, RLM(GPT-5-mini) outperforms GPT-5 by more than 33% raw score (~114% increase) at 132k tokens and ~49% at 263k tokens, while maintaining roughly the same API cost; (2) On a BrowseComp-Plus deep research task, RLM(GPT-5) maintains 100% accuracy at 1000 documents (~10M+ tokens) without a retriever, whereas baseline GPT-5 shows clear degradation as context scales.

The post documents several emergent strategies that RLMs adopt when interacting with long context: **peeking** (grabbing the first N characters), **grepping** (regex-based filtering), **partition+map** (chunking context and launching recursive sub-calls), **summarization**, and **one-shot long-output** (e.g., processing git diff histories programmatically). Limitations include blocking calls, no prefix caching, and no cost/runtime guarantees — though the author notes these are implementation gaps, not fundamental limitations.

Crucially, the post argues that RLMs are **fundamentally different from modern agents**: agents are designed based on human/expert intuition about how to decompose a problem (problem-centric), whereas RLMs defer the decomposition decision entirely to the language model itself (context-centric). The value proposition is that the LM, being trained on vast amounts of code and reasoning patterns, may discover more efficient decomposition strategies than hand-crafted agent scaffolds.

## Key Insights

1. **Context rot is a real, measurable failure mode that existing benchmarks miss.** The blog opens with an informal but telling example: a frontier model failed to remember a pumpkin joke it started yesterday, illustrating the well-known but hard-to-quantify "context rot" phenomenon. Standard needle-in-the-haystack benchmarks (RULER, etc.) show 90%+ accuracy on old models, but real-world scenarios (long Claude Code histories, extended chat sessions) show degradation. RLMs directly address this by never exposing the full context to a single model call.

2. **The REPL environment is the key innovation.** Context is offloaded as a `context` variable in a Python REPL notebook environment (similar to Jupyter). The root LM can read cells, write new cells, grep via regex, and crucially, call `rlm_query()` to spawn recursive sub-queries over portions of the context. This enables two benefits: (a) the root LM's context window rarely clogs because it only sees the query plus selected context snippets; (b) the LM has full control to view and transform the context, asking sub-queries to extract or summarize as needed.

3. **RLMs outperform on both context-length scaling and retrieval-free long-context tasks.** The OOLONG results (33%+ raw score improvement) demonstrate that RLMs mitigate context rot at scale (132k→263k tokens). The BrowseComp-Plus results (100% accuracy at 1000 documents vs baseline degradation) demonstrate that RLMs can match or exceed retrieval-based approaches (ReAct + BM25) on deep research tasks without requiring a retriever — the LM itself decides what parts of the corpus to attend to.

4. **Emergent strategies reveal how LLMs naturally decompose long context.** The post visualizes several RLM trajectories showing emergent patterns: peeking (grabbing first 2000 chars to understand structure), grepping (searching for keywords or regex patterns to narrow search), partition+map (chunking context and assigning sub-queries), summarization (compressing subsets for the root LM), and one-shot long-output (e.g., programmatically processing git diff histories). These are not hand-crafted agent scaffolds — they are learned behaviors that emerge from the LM's ability to interact with code execution.

5. **RLMs are context-centric, agents are problem-centric.** This is the central thesis distinguishing RLMs from existing agentic approaches. Agents typically encode human/expert intuition about how to break down a problem (e.g., "search → reason → act" loops). RLMs, by contrast, give the LM full control over how it decomposes the input — the decomposition emerges from the model's internal patterns, not from a pre-defined workflow. The blog argues that since LMs are trained on vast amounts of reasoning and code, they may discover more efficient decomposition strategies than human designers can articulate.

6. **The implementation is minimal and extensible.** The `rlm` repository provides an extensible inference engine supporting multiple sandbox environments (local, Docker, Modal, Prime, Daytona, E2B) and model providers (OpenAI, Anthropic, OpenRouter, Portkey, vLLM). The basic abstraction is `rlm.completion(prompt, model)`, which wraps a `llm.completion` call with a REPL environment and recursive calls. This makes RLMs easy to adopt — no changes to existing agent scaffolds are required.

7. **Open minimal implementation lowers the barrier to entry.** The blog points to `rlm-minimal` as a simple implementation for builders to extend. This is strategically important: unlike many research artifacts that require substantial infrastructure to reproduce, RLMs can be implemented in a few dozen lines of code. This enables rapid iteration and experimentation by the broader community.

## Deep Analysis

### Benchmark Setup and Results

#### OOLONG Benchmark (trec_coarse split)
- **Task**: Distributional queries over ~3000-6000 rows of entries with associated user IDs and unlabeled instances (model must infer labels to answer)
- **Example query**: Count how many data points should be classified as 'entity' for a specific set of user IDs
- **Models compared**: GPT-5, GPT-5-mini, RLM(GPT-5-mini), RLM(GPT-5) without sub-calls, ReAct + GPT-5 + BM25
- **Key findings**:
  - RLM(GPT-5-mini) outperforms GPT-5 by >33% raw score (~114% increase) at 132k tokens
  - At 263k tokens, RLM(GPT-5-mini) still outperforms GPT-5 by ~49% raw score
  - Performance of GPT-5-mini drops significantly at scale (indicating context rot is more severe for smaller models)
  - RLM(GPT-5-mini) maintains similar API cost to GPT-5 per query (some outliers are expensive, median is cheaper)

#### BrowseComp-Plus Deep Research Task
- **Task**: Multi-hop queries requiring associating information across several documents; answer is scattered across corpus
- **Example query**: Identify a trading card based on release year, rarity, deck usage, lore, legality, etc.
- **Setup**: Sampled 20 queries from BrowseComp-Plus; varied corpus size (10, 50, 100, 1000 documents); always included gold document
- **Models compared**: GPT-5 (full context), GPT-5 (truncated), GPT-5 + Pre-query BM25 (top 40 docs), RLM(GPT-5), RLM(GPT-5) without sub-calls, ReAct + GPT-5 + BM25
- **Key findings**:
  - RLM(GPT-5) maintains 100% accuracy at 1000 documents (~10M+ tokens)
  - RLM(GPT-5) without sub-calls achieves 90% accuracy at 1000 documents
  - Baseline GPT-5 shows clear degradation as document count increases
  - Cost per query of RLM(GPT-5) scales reasonably with context length

### Emerging RLM Strategies (Visualized)

1. **Peeking**: At the start of the RLM loop, the root LM does not see the context at all — it only knows its size. Similar to how a programmer will peek at a few entries when analyzing a dataset, the LM can peek at its context to observe any structure. Example: "Grab the first 2000 characters of the context."

2. **Grepping**: To reduce the search space of its context, rather than using semantic retrieval tools, the RLM with REPL can look for keywords or regex patterns to narrow down lines of interest. Example: "Look for lines with questions and IDs."

3. **Partition + Map**: There are many cases where the model cannot directly grep or retrieve information due to some semantic equivalence of what it is looking for. A common pattern is to chunk up the context into smaller sizes and run several recursive LM calls to extract an answer or perform semantic mapping.

4. **Summarization**: RLMs are a natural generalization of summarization-based strategies commonly used for managing the context window of LMs. RLMs commonly summarize information over subsets of the context for the outer LM to make decisions.

5. **Long-input, long-output**: A particularly interesting case is tasks that require long output generations (e.g., generating BibTeX for a long list of papers, tracking git diff histories). The RLM sometimes chooses to one-shot these tasks by programmatically processing the input sequence — avoiding the need for the model to have "huge multiplication" or "diff tracking" abilities.

### Architecture Overview

```
root LM (depth=0)
├── receives query q and context C
├── context stored as variable in Python REPL environment
├── can output code blocks to interact with environment
│   ├── read cells, write new cells, grep via regex
│   └── call rlm_query(prompt, model) to spawn sub-RLM (depth=1)
└── when confident, outputs FINAL(answer) or FINAL_VAR(var_name)
```

The environment abstraction allows flexibility:
- **Non-isolated**: `local` (same process via Python `exec`), `docker` (containerized)
- **Isolated**: `modal` (HTTP broker pattern), `prime`, `daytona`, `e2b`

### Formal Definition (Simplified)

A recursive language model `RLM_M(q, C)` over an environment `E`:
- Receives query `q` and context `C = [c_1, c_2, ..., c_m]`
- Returns a string output (same as `M(q, C)`)
- Provides a tool call `RLM_M(q̂, Ĉ)` to spawn an isolated sub-RLM
- Sub-RLM's final output is fed back into the caller's environment

The environment `E` determines the control flow of how the LM is prompted, queried, and handled. The specific instantiation uses a Python REPL environment that stores the input context `C` as a variable in memory.

## Implications for This Project's Vision

- **Context rot is a real constraint on current agent runtimes.** Pages like `agent-sdk-reference-python-claude-code-docs.md`, `devops-control-plane-docs-architecture.md`, and `openfleet-docs-architecture.md` assume long Claude Code histories or extended agent conversations scale linearly. The RLM results suggest that beyond a certain point (unquantified here, but presumably in the tens of thousands of tokens), performance degrades — and RLMs provide a concrete path to avoid this.

- **Agent scaffolds encode human intuition; RLMs discover LM-native patterns.** The existing synthesis pages on managed agents, effective harnesses, and skills-based workflows assume a human designer specifies how the agent should decompose tasks. RLMs suggest an alternative: let the LM decide. This has implications for the `skills-as-primary-extension-pattern.md` and `per-backend-circuit-breaker-with-failover-chain.md` pages — if the LM can discover efficient strategies on its own, perhaps fewer hand-crafted scaffolds are needed.

- **Retrieval may not be necessary for long-context reasoning.** The BrowseComp-Plus results show RLMs can match retrieval-based approaches (ReAct + BM25) without needing an external retriever. This challenges the assumption in `long-context` and `rag` pages that retrieval is a prerequisite for long-context reasoning. Local RLM-based runtimes could simplify architecture.

- **RLMs improve as base LMs improve.** The blog states: "If tomorrow, the best frontier LM can reasonably handle 10M tokens of context, then an RLM can reasonably handle 100M tokens of context (maybe at half the cost too)." This means RLMs are a scalable investment — they don't require new model architectures, just better base models.

- **Open minimal implementation enables rapid prototyping.** The `rlm-minimal` reference implementation lowers the barrier to entry for experimentation. This aligns with the project's goal of "open-source for all" — any local-weights model in the stack can potentially be used with RLMs without requiring proprietary APIs.

## Relationships

- **extends** `wiki/sources/ai-models/src-alexzhang13rlm.md` — This blog post is the conceptual announcement; the GitHub repo README is the implementation reference. The synthesis page for the repo focuses on the `rlm` library (sandbox environments, configuration, API); this post focuses on the paradigm, benchmark results, and the context-centric thesis.

- **extends** `wiki/sources/src-251224601-recursive-language-models.md` — The arXiv paper is the canonical reference; this blog post is the pre-publication announcement with early results. The paper contains more extensive experiments and formal definitions.

- **complements** `wiki/sources/src-250806600-browsecomp-plus.md` and `wiki/sources/src-251102817-oolong.md` — RLM results are measured on these benchmarks; the benchmark pages provide context for the task definitions and baseline scores.

- **complements** `wiki/sources/src-anthropic-effective-harnesses-long-running-agents.md` — Both discuss long-running agent execution, but RLMs provide an alternative to hand-crafted agent scaffolds by delegating decomposition to the LM itself.

- **independent-of** `wiki/sources/src-claude-code-hooks-reference.md` — Hooks are about extensibility points for agents; RLMs are about inference-time scaling. They operate at different layers.

- **may-invalidate-claims-in** pages that assume agent runtimes scale linearly with context length — RLMs suggest a threshold beyond which performance degrades (context rot), and an alternative path to scale.

- **enables** future principle-tier candidates: "context-centric inference (LM decides how to decompose) is a viable alternative to problem-centric scaffolds (human expert intuition)." and "retrieval is not a prerequisite for long-context reasoning."

## Open Questions

1. **What is the practical context-length limit?** The post demonstrates 10M+ tokens without degradation, but what happens at 100M+? Is there a soft limit where recursive depth becomes a bottleneck?

2. **How does RLM performance vary across model families?** Results are on GPT-5 and GPT-5-mini. Do RLMs work equally well on Claude, Qwen, Llama, etc.? The `rlm-minimal` implementation suggests yes, but empirical validation is needed.

3. **What's the cost/runtime tradeoff at scale?** The post notes blocking calls and no prefix caching — how severe is this in practice? Are there optimization opportunities (asynchronous calls, prefix caching) that would make RLMs competitive with retrieval for production use?

4. **Does the context-centric vs problem-centric distinction hold up in practice?** The post argues RLMs are fundamentally different from agents, but many existing agent frameworks (including some in this project) also defer decomposition decisions to the LM. Are the distinctions more about design philosophy than practical outcomes?

5. **How do RLMs handle multi-turn conversations?** The current experiments are single-turn queries. How does RLM performance degrade in multi-turn agent interactions where the context is accumulated over many turns?

## Backlinks

- `wiki/sources/ai-models/src-alexzhang13rlm.md`
- `wiki/sources/src-251224601-recursive-language-models.md`
- `wiki/sources/src-250806600-browsecomp-plus.md`
- `wiki/sources/src-251102817-oolong.md`
- `wiki/sources/src-anthropic-effective-harnesses-long-running-agents.md`
