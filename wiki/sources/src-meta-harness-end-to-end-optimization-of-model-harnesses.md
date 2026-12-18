---
title: "Synthesis — Meta-Harness: End-to-End Optimization of Model Harnesses"
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
maturity: seed
created: 2026-12-17
updated: 2026-12-17
sources:
  - id: arxiv-meta-harness-2603.28052
    type: paper
    url: https://arxiv.org/abs/2603.28052
    file: raw/papers/meta-harness-end-to-end-optimization-of-model-harnesses.md
    description: "Meta-Harness: End-to-End Optimization of Model Harnesses (Lee et al., arXiv 2603.28052, 2026-03-30) — introduces an outer-loop agentic system that searches over harness code for LLM applications by exposing full history through a filesystem. Demonstrates 7.7 point improvement over ACE on text classification using 4× fewer context tokens, 4.7 point gain on 200 IMO math problems, and surpasses best hand-engineered baselines on TerminalBench-2."
tags:
  - harness-engineering
  - agent-optimization
  - agentic-coding
  - long-context
  - terminalbench
  - text-classification
  - retrieval-augmented
  - arxiv-2603.28052
  - meta-learning
  - credit-assignment
relationships:
  - verb: builds-on
    targets:
      - OOLONG
      - Recursive Language Models
  - verb: extends
    targets:
      - Natural-Language Agent Harnesses
---

# Meta-Harness — End-to-End Optimization of Model Harnesses

> [!info] Source Reference
>
> | Attribute | Value |
> |-----------|-------|
> | Title | Meta-Harness: End-to-End Optimization of Model Harnesses |
> | Authors | Lee, Yoonho; Nair, Roshen; Zhang, Qizheng; Lee, Kangwook; Khattab, Omar; Finn, Chelsea |
> | Venue | Stanford / MIT / KRAFTON |
> | arXiv ID | 2603.28052 |
> | Date | 2026-03-30 |
> | Project page | https://yoonholee.com/meta-harness/ |
> | Code | https://github.com/stanford-iris-lab/meta-harness-tbench2-artifact |

## Summary

Meta-Harness is an **outer-loop agentic system** that searches over harness code for LLM applications. Rather than compressing feedback into summaries or scalar scores, it exposes **full history**—source code, scores, and execution traces of all prior candidates—through a filesystem that the proposer accesses via standard developer tools. This enables selective diagnosis of raw prior behavior rather than learning from lossy compressed signals. The system demonstrates **10× faster optimization** than prior text optimizers (OpenEvolve, TTT-Discover), matches their final accuracy with 60 fewer proposals, and surpasses hand-engineered baselines on TerminalBench-2 (76.4% pass rate for Opus 4.6) while using 4× fewer context tokens on text classification.

> [!info] Source Reference
>
> | Benchmark | Improvement | Context Savings | Base Model |
> |-----------|-------------|-----------------|------------|
> | Online text classification (LawBench, S2D, USPTO-50k) | +7.7 points vs ACE | 4× fewer tokens | Proprietary |
> | Retrieval-augmented math reasoning (200 IMO problems) | +4.7 points avg | — | Five held-out models |
> | TerminalBench-2 (Haiku 4.5) | 37.6% pass rate (#1 reported) | — | Claude Haiku 4.5 |
> | TerminalBench-2 (Opus 4.6) | 76.4% pass rate (#2 reported) | — | Claude Opus 4.6 |

## Key Insights

1. **Harness engineering matters as much as model weights** — Changing the harness around a fixed LLM can produce a **6× performance gap** on the same benchmark. The harness—the code that determines what information to store, retrieve, and present to the model—often matters as much as the model itself.

2. **Full execution traces are essential for effective search** — Ablation shows the proposer needs access to raw execution traces, not just scores or summaries. Scores-only reaches 34.6 median accuracy, scores-plus-summary reaches 34.9, while full Meta-Harness (with trace access) reaches **50.0 median** and **56.7 best**. Summaries compress away diagnostically useful details.

3. **FileSystem-based history beats compressed feedback** — Prior text optimizers (OPRO, TextGrad, AlphaEvolve, GEPA, Feedback Descent, TTT-Discover) operate with 100–30,000 tokens of feedback per step. Meta-Harness produces up to **10,000,000 tokens** of diagnostic information per evaluation—three orders of magnitude more. This is possible because the proposer reads a median of **82 files per iteration**, referencing over 20 prior candidates.

4. **Coding agent + filesystem access enables selective diagnosis** — The proposer is a coding agent (not a raw LLM) that can invoke developer tools and modify code. It decides which prior artifacts to inspect via standard operations (grep, cat) rather than ingesting them as a single prompt. This enables search over full harness implementations rather than predefined context-management procedures.

5. **Speed vs. quality tradeoff is favorable** — Meta-Harness matches prior text optimizers with **10× fewer full evaluations** and surpasses their final accuracy by more than 10 points on text classification. This demonstrates that richer access to prior experience enables more efficient harness engineering.

6. **The proposer's behavior is explainable and debuggable** — In the text classification run, early iterations combined structural fixes with prompt-template edits and observed regressions. The proposer then explicitly hypothesized that the regressions were confounded by shared prompt interventions, isolated structural changes from prompt rewrites, and pivoted toward safer additive modifications that became the best candidate. This provides qualitative evidence that the search is not just effective but also interpretable.

## Deep Analysis

### Comparison to Prior Text Optimization Methods

| Method | Feedback format | MTok/iter | Key limitation for harness engineering |
|--------|----------------|-----------|---------------------------------------|
| OPRO | Window past (solution, score) pairs | 0.002 | Memoryless, short-horizon |
| TextGrad | Last textual feedback | 0.015 | Only current artifact |
| AlphaEvolve | Window program database + scores | 0.022 | Restricted to predefined scaffold |
| GEPA | Summary reflective feedback | 0.008 | Lossy compression |
| Feedback Descent | Summary comparison + text | 0.012 | Aggregates away details |
| TTT-Discover | Window previous solution fragment | 0.026 | Limited scope |
| **Meta-Harness** | **Full all logs and scores** | **10.0** | **None — full filesystem access** |

### Search Loop Architecture

1. **Propose** — An agentic proposer reads the filesystem containing all prior candidates' source code, execution traces, and scores, then proposes a new harness.
2. **Evaluate** — The proposed harness is executed on evaluation tasks, producing scores and traces.
3. **Log** — All logs (proposed code, reasoning traces, evaluation scores) are stored in a new filesystem directory, and the loop repeats.

The proposer's interface is deliberately minimal: no fixed scaffold, no archive, no persistent memory. Instead, it has unrestricted filesystem access to prior experience, letting it decide what information to inspect.

### Domain Coverage

The paper evaluates on three domains:

1. **Online text classification** (LawBench, Symptom2Disease, USPTO-50k) — Demonstrates Pareto frontier improvement over ACE (7.7 points at 4× fewer context tokens).

2. **Retrieval-augmented math reasoning** (200 IMO-level problems) — Single discovered harness improves accuracy by 4.7 points on average across five held-out models.

3. **Agentic coding** (TerminalBench-2) — Discovers a harness achieving 76.4% pass rate for Opus 4.6 (#2 among all agents) and 37.6% for Haiku 4.5 (#1 among reported agents).

### Relationship to Other Work

- **External memory and adaptive access** — Prior work (RAG, interleaved retrieval, memory-based agents, RLMs) treats large knowledge sources as external resources accessed adaptively. Meta-Harness uses a similar pattern but for harness engineering, where the proposer selectively inspects a large external history.

- **Executable code search** — Meta-Harness searches over domain-specific harnesses (prompt construction, retrieval, state update strategies) rather than fixed scaffolds. It gives the proposer unrestricted filesystem access rather than a hand-designed search loop.

- **Text optimization** — Meta-Harness is most closely related to ProTeGi, TextGrad, OPRO, GEPA, AlphaEvolve, and Feedback Descent. However, these methods optimize text artifacts using compressed feedback, while Meta-Harness optimizes complete executable procedures using full experience history.

## Open Questions

- **Scalability to larger harnesses** — The paper demonstrates Meta-Harness on relatively small harnesses (tens of thousands of tokens). How does the method scale to full agent frameworks with hundreds of thousands of tokens or more?

- **Cross-domain generalization** — The discovered harnesses are specialized to their target benchmarks. Can the Meta-Harness search process learn transferable harness patterns that generalize across tasks without re-optimization?

- **Human-in-the-loop hybrid** — The qualitative behavior section shows the proposer making interpretable hypotheses about confounded regressions. Can humans leverage this interpretability to guide the search (e.g., by setting higher-level goals or constraining the search space)?

- **Theoretical guarantees** — The paper provides empirical evidence of effectiveness but no formal convergence or sample complexity guarantees. What theoretical framework can explain why full trace access enables such dramatic speedups?

## Relationships

- **Natural-Language Agent Harnesses** [[BUILDS ON]] — While NLAHs externalize harness behavior as portable natural-language artifacts executed through a shared runtime, Meta-Harness *discovers* those harnesses automatically. Both recognize that harness engineering is a separable, optimizing concern.

- **Recursive Language Models** [[EXTENDS]] — RLMs treat prompts as external environment variables and allow recursive self-calls. Meta-Harness similarly exposes the history as an external filesystem that the proposer can programmatically examine and decompose.

- **OOLONG** [[RELATES TO]] — The OOLONG benchmark (Bertsch et al.) requires transforming chunks of input and aggregating them. Meta-Harness's harness optimization approach could be applied to discover better aggregation strategies for long-context tasks.

- **TerminalBench-2** [[EVALUATES]] — The paper uses TerminalBench-2 as a discovery problem, demonstrating that automatic search can achieve frontier performance on this contested long-horizon benchmark.
