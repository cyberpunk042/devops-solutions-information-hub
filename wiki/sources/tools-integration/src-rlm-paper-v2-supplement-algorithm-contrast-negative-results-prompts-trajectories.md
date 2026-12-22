---
title: "Synthesis — RLM Paper v2 Supplement: Three Design Choices vs the 'Poor' Scaffold (Algorithm 1 vs 2), Six Observations, RLM-Qwen3-8B Trajectory Filtering Recipe, Negative Results, and Full Prompts (arXiv 2512.24601 v2)"
aliases:
  - "RLM Paper Supplement — Algorithm 1 vs 2"
  - "RLM Negative Results"
  - "RLM Full System Prompts"
  - "RLM-Qwen3-8B Filtering Recipe"
type: source-synthesis
domain: tools-integration
status: synthesized
confidence: high
maturity: seed
created: 2026-12-22
updated: 2026-12-22
last_reviewed: 2026-12-22
sources:
  - id: rlm-paper-pdf-v2
    type: paper
    url: https://arxiv.org/pdf/2512.24601
    file: raw/papers/recursive-language-models.md
    title: "Recursive Language Models — arXiv 2512.24601 v2 (28 Jan 2026), 1928-line full-PDF scrape"
    description: "Zhang, Kraska, Khattab (MIT CSAIL). This page synthesizes the sections NOT fully covered by existing RLM pages: the Algorithm 1 / Algorithm 2 design-choices contrast, emergent trajectory patterns, Appendix A (training-data filtering), Appendix B (negative results), Appendix C (full system prompts + baseline prompts), Appendix D (OOLONG-Pairs task construction), Appendix E (three worked trajectories), Appendix F (cost/runtime analysis)."
    ingested: 2026-04-27
  - id: rlm-deep-dive
    type: wiki
    file: wiki/sources/tools-integration/src-rlm-paper-deep-dive-table-1-training-recipe-six-observations.md
    description: "Existing deep-dive covering Table 1, the six observations, and the headline training recipe (48 H100 hrs / prime-rl / 1000 trajectories); this page supplements it, not duplicates it"
  - id: rlm-oasys-impl
    type: wiki
    file: wiki/sources/tools-integration/src-rlm-recursive-language-models-mit-oasys.md
    description: "Existing implementation-level synthesis (alexzhang13/rlm SDK, REPL semantics, backends)"
tags: [rlm, recursive-language-models, repl, algorithm-contrast, symbolic-recursion, negative-results, training-data-filtering, oolong-pairs, system-prompts, inference-paradigm, tools-integration, dec-2025-arxiv, supplement]
---

# Synthesis — RLM Paper v2 Supplement: Design Choices, Negative Results, Prompts, and Trajectories

## Summary

This page supplements the existing RLM paper deep-dive pages with the parts of
[arXiv 2512.24601 v2](https://arxiv.org/abs/2512.24601) (Zhang, Kraska, Khattab —
MIT CSAIL, v2 28 Jan 2026) that they did not fully cover: the paper's central
*design-choices* argument (Algorithm 1 vs a "deceptively similar" poor scaffold),
the emergent trajectory patterns (§4.1), the appendix-level detail on RLM-Qwen3-8B
training-data filtering, the Appendix B negative results, the full verbatim system
prompts for RLM and the baselines, the OOLONG-Pairs task construction, and three
worked example trajectories with their dollar costs. The core claim: an RLM differs
from a conventional agent scaffold in exactly three places — (1) the user prompt is
given to the model as a *symbolic handle* (a variable in a persistent REPL), never
copied into the root context window; (2) outputs are built *programmatically* in
REPL variables (via `FINAL_VAR`) rather than autoregressed, so output length is not
bounded by the base model's window; (3) sub-calls are *symbolically recursive* —
code inside the environment invokes the LM in loops over programmatic snippets of
the prompt, enabling Ω(|P|) or even Ω(|P|²) semantic work, whereas verbalized
sub-agent delegation can only fan out over a few explicitly enumerated tasks.

## Reference Card

> [!info] Source reference card
>
> | Field | Value |
> |---|---|
> | **Paper** | Recursive Language Models, arXiv 2512.24601 v2 (28 Jan 2026), 9 pages main + 33 appendix pages |
> | **Authors** | Alex L. Zhang · Tim Kraska · Omar Khattab — MIT CSAIL |
> | **Raw source** | `raw/papers/recursive-language-models.md` (1928-line full-PDF scrape, ingested 2026-04-27) |
> | **Code** | github.com/alexzhang13/rlm |
> | **Models evaluated** | GPT-5 (root) + GPT-5-mini (sub-calls); Qwen3-Coder-480B-A35B; Qwen3-8B + fine-tuned RLM-Qwen3-8B |
> | **Support** | Laude Institute, Prime Intellect, Modal Labs |
> | **Companion pages** | Table 1 deep-dive; OASYS implementation synthesis — both `tools-integration` |

## Key Insights

> [!tip] The three design choices that separate an RLM from every existing scaffold
>
> The paper makes its case by contrast. Algorithm 2 ("Alternate scaffold with
> standard (poor) design choices") also has sub-calls, external data access, and a
> code-execution action — but fails in three specific places:
>
> 1. **Prompt placement.** It puts the user prompt `P` directly into the LLM
>    history (`hist`), so it inherits the window limits and falls back to context
>    compaction. An RLM keeps `P` as a variable in environment `E` and only appends
>    *constant-size metadata* (length, short prefix, how to access parts) to the
>    root's history. This is what lets the root loop iterate indefinitely: at most
>    K/c root iterations for c-token trims, each launching arbitrarily many sub-calls.
> 2. **Output path.** It asks the model to autoregressively emit the final answer
>    (`Finish` action), capping output at the model's window. An RLM builds output
>    in REPL variables and returns `Final` — effectively unbounded output tokens
>    stitched from programmatic and sub-LM pieces (used heavily on OOLONG-Pairs).
> 3. **Recursion locus.** Its `Exec` and `sub_LLM` actions are separate, so the
>    sub-LLM can only be invoked on a few explicitly *verbalized* tasks. In an RLM,
>    code inside `E` invokes the sub-RLM *programmatically* — inside arbitrarily
>    large loops — enabling Ω(|P|) or Ω(|P|²) processes over all parts of the prompt.

**Emergent trajectory patterns (§4.1).** Untrained frontier models already exhibit
three reusable behaviors: (a) *chunking + recursive sub-calling* — decomposition is
usually just uniform chunking (Qwen3-Coder chunks a 1000+ line OOLONG context by
newline); (b) *filtering by code from model priors* — GPT-5 regex-searches for
keywords it has priors about (e.g. "festival", "La Union") without ever seeing the
full input, which is why huge inputs don't explode cost; (c) *variable-stitched long
outputs* — sub-LM outputs stored in variables and concatenated into a final answer.

**Complexity-ordered task suite.** The four tasks are deliberately ordered by how
processing cost scales with input length: S-NIAH (O(1) — find one needle),
OOLONG trec_coarse (linear — the answer depends on nearly every line),
OOLONG-Pairs (quadratic — 20 synthetically generated queries requiring *all pairs*
of entries), and LongBench-v2 CodeQA (fixed number of files per instance). The
paper's framing: effective context window is not a model constant — it degrades
earlier for more complex tasks, which is why GPT-5 scales fine on S-NIAH but fails
progressively sooner on the others (Figure 1).

> [!warning] Negative results (Appendix B) — things the authors tried that did NOT work
>
> - **One system prompt for all models doesn't work.** The GPT-5 prompt, reused for
>   Qwen3-Coder, produced runaway sub-calling (thousands of sub-calls per basic
>   task); Qwen3-Coder needed an added line warning it to batch ~200k chars per call.
> - **Models without strong coding ability fail as RLMs.** Qwen3-8B without fine-
>   tuning struggled (Table 1: base 4.0 on CodeQA vs 26.0 as RLM, but still far
>   below frontier).
> - **Thinking models with small output budgets fail.** Qwen3-235B-A22B improved on
>   OOLONG (30%→38%) but trajectories ran out of output tokens when thinking tokens
>   hit the per-call max, shrinking the RLM's advantage.
> - **Synchronous sub-calls are slow.** All LM calls in the experiments were
>   blocking/sequential; the authors attribute much of the runtime gap to this, not
>   to the paradigm.
> - **The FINAL()/FINAL_VAR() protocol is brittle.** Models sometimes output their
>   plan as a "final answer"; the authors expect trained-in RLMs to remove the need
>   for the tags altogether.

## Deep Analysis

### The training-data recipe in more detail (Appendix A)

The headline recipe (1,000 filtered trajectories, 48 H100 hours on prime-rl, batch
64 × 300 steps) has appendix-level specifics worth keeping:

- **Where the data came from:** RLM(Qwen3-Coder-480B-A35B) trajectories on 750
  English **LongBenchPro** tasks (an *unrelated* domain) — 2,250 candidate
  trajectories collected, filtered to 1,072 (dropping zero-scoring and
  single-turn ones), then each root turn split into a separate SFT sample
  (input = full history, output = the root model's step).
- **Two more filters:** turns beyond ~100k characters (Qwen3-8B's practical limit)
  were dropped, and a **programmatic template-repair pass** fixed common RLM-usage
  mistakes the teacher made — notably mixing up `FINAL(answer)` with
  `FINAL_VAR(repl-variable)`. 16% of turns used incorrect FINAL forms and 13%
  returned a REPL variable as a literal final answer. Fixing these "led to much
  better performance in the final RLM-Qwen3-8B."
- **The key training insight:** being a good *sub-call* leaf is roughly a
  general-purpose-reasoning skill, so the tractable target is only the **root**
  model's ability to operate the REPL and decide when to recurse. Leaf sub-calls
  are ordinary LM requests. The authors hypothesize RLM trajectories are a form of
  reasoning (cf. DeepSeek-R1/STaR bootstrapping) and call native-RLM training a new
  axis of scale.

### Full prompts and baseline details (Appendix C)

The verbatim prompts are in the raw file. Structural notes:

- **RLM(GPT-5) prompt** initializes the REPL with three things: a `context`
  variable ("extremely important information"), an `llm_query` function for a
  sub-LLM that "can handle around 500K chars", and `print()` for truncated stdout.
  It teaches an explicit strategy ladder — chunk → query per chunk → save answers to
  buffers → aggregate — with four worked examples (magic-number search, iterative
  book reading, uniform-chunk + aggregate, Markdown-header chunking). Final answers
  must use `FINAL(text)` or `FINAL_VAR(name)` "NOT in code".
- **RLM(no sub-calls) ablation prompt** drops `llm_query` and keeps only REPL +
  `print()`; it steers toward regex filtering and buffers instead of recursion.
- **Qwen3-8B prompt variant** was rewritten for the 32k window: sub-LLM capacity
  restated as ~100k chars, chunk examples shrunk (`context[:10000]` →
  `context[:1000]`), and batch-size guidance of ~10–15k chars per call.
- **CodeAct baselines** follow the standard THINK/ACT loop; the BM25 variant adds a
  `SEARCH(query)` action for BrowseComp+ (following the original benchmark paper).
  A subtlety: the **Summary agent baseline used GPT-5-nano for compaction** to keep
  costs sane — validated as comparable on 20 samples — which explains the cost
  asymmetry between the GPT-5 and Qwen3-Coder Summary-agent rows in Table 1
  (Qwen3-Coder's summarizer is ~20× more expensive on BrowseComp+).

### Benchmark-construction detail (Appendix D)

OOLONG-Pairs is not trivially derived from OOLONG: the authors noticed many
pair-aggregation questions could be solved by looking at each entry once
(inclusion–exclusion), so the 20 new queries explicitly demand *all pairs
(user_id_1, user_id_2) satisfying joint properties*, with date-threshold and
count constraints, forcing genuinely quadratic processing. Appendix D.2 adds a
20-query BrowseComp+ scaling study: only iterative methods (RLM, ReAct) stay
reasonable past 100 documents; RLM(GPT-5) holds perfect accuracy at 1,000
documents (8.3M tokens) with the no-recursion ablation at ~90%, and RLM inference
cost grows log-linearly — cheaper than even an extrapolated infinite-context GPT-5.

> [!example]- Three worked trajectories with costs (Appendix E)
>
> **E.1 — RLM(GPT-5) on BrowseComp-Plus Query_74 ($0.079, 1,000 docs / 8.3M
> tokens, multi-hop).** Three steps: regex-probe the document list (priors +
> prompt keywords like "beauty pageant", "festival") → one recursive sub-call on
> the interesting chunk (finds "Maria Dalmacio", stored in `answer6`) → two
> verification sub-calls, then `FINAL`. Correct, and almost comically cheap —
> the whole win comes from never reading the corpus into context.
>
> **E.2 — RLM(Qwen3-Coder) on OOLONG-Pairs Query_3 ($1.12, 32k tokens, a FAILURE).**
> The model actually *solves* the task in step 1 — semantic classification via
> sub-calls per chunk, then programmatic pair enumeration into a variable — but then
> spends steps 2–11 re-verifying and re-generating, its `FINAL_VAR()` attempt is
> rejected, and the answer it finally emits is a fresh root-model generation that is
> *wrong*: it never returned the correct variable it had already built. A textbook
> case of the brittle FINAL protocol (Appendix B) plus over-verification.
>
> **E.3 — RLM(Qwen3-Coder) on OOLONG Query_212 ($0.38, correct but wasteful).**
> Qwen3-Coder defines a classifier that issues **one sub-call per line** —
> thousands of sub-calls for one query, where GPT-5 makes ~10. Also notes Qwen3-Coder
> emits multiple code blocks per step (GPT-5 is more iterative), and the prompt's
> anti-runaway warning is what keeps this tractable at all.

### Cost and runtime shape (Observation 4 + Appendix F)

RLM cost distributions are **long-tailed**: the median RLM run is *cheaper* than
the median base-model run, but the 95th percentile overshoots anything a base call
costs, because trajectory length varies wildly with task complexity. Against the
Summary agent — the only baseline that actually ingests the whole corpus — RLMs are
up to **3× cheaper** with stronger performance across all tasks, because selective
viewing beats wholesale ingestion. All runtimes in the paper are with blocking,
sequential LM calls; the authors expect async sub-calls and sandboxed REPLs to cut
both runtime and tail cost substantially (Limitations §6). Max recursion depth was
one (sub-calls are plain LMs); deeper recursion and symbolic/neural-attention
hybrids are left as future work.

## Relationships

- EXTENDS [[src-rlm-paper-deep-dive-table-1-training-recipe-six-observations|RLM Paper Deep Dive — Table 1, Training Recipe, Six Observations]] — this page carries the appendix-level detail (design-choices contrast, filtering recipe, negative results, prompts, trajectories) that the Table 1 deep-dive summarized at headline level.
- IMPLEMENTED-BY [[src-rlm-recursive-language-models-mit-oasys|RLM — Recursive Language Models (MIT OASYS)]] — the SDK/REPL mechanics described there are the concrete instantiation of Algorithm 1 analyzed here.
- EVALUATES-ON [[src-oolong-paper-deep-dive-synth-real-leaderboard-cmu-frontier-fails-128k|OOLONG Paper Deep Dive]] — OOLONG trec_coarse is the linear-complexity anchor of the task suite; OOLONG-Pairs is the paper's quadratic extension.
- EVALUATES-ON [[src-browsecomp-plus-paper-deep-dive-fixed-corpus-table-1-oracle-citation-quality|BrowseComp-Plus Paper Deep Dive]] — the 1,000-document corpus configuration is RLM's deep-research evaluation.
- COMPARES-TO [[src-rlm-empirical-findings-oolong-browsecomp-rlm-qwen3-8b|RLM Empirical Findings — OOLONG, BrowseComp+, RLM-Qwen3-8B]] — the blogpost/abstract-level findings this v2 PDF substantiates.
- RELATES-TO [[src-alexzhang13rlm|alexzhang13/rlm]] — the reference implementation whose `llm_query`/`rlm_query` primitives realize the REPL semantics in Algorithm 1.

## Open Questions

> [!question] Unresolved (Requires: async/sandboxed RLM implementations)
>
> - How much of the RLM tail-cost and runtime penalty disappears with **asynchronous
>   sub-calls** and sandboxed REPLs? The paper only ran blocking/sequential.
> - Does **depth > 1 recursion** (sub-RLMs calling sub-RLMs) help or hurt? Only
>   depth-1 was evaluated; the SDK already supports deeper `rlm_query`.
> - Could natively-trained RLMs retire the brittle `FINAL`/`FINAL_VAR` tag protocol
>   entirely (the authors' stated hypothesis)?
> - The 28.3% median gain from RLM-Qwen3-8B came from an unrelated domain
>   (LongBenchPro) with only 1,000 trajectories — how far does that transfer hold
>   at larger model scales and with on-policy rollouts?