---
title: "Synthesis — Recursive Language Models (Zhang, Kraska, Khattab Dec 2025): Inference-Time Scaling via External Prompt as REPL Environment"
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
maturity: seed
created: 2026-12-17
updated: 2026-12-17
sources:
  - id: arxiv-recursive-language-models-2512.24601
    type: paper
    url: https://arxiv.org/abs/2512.24601
    file: raw/papers/recursive-language-models.md
    description: "Recursive Language Models (Zhang, Kraska, Khattab — MIT CSAIL; arXiv 2512.24601 v2, 2025-12-27) — proposes RLMs: treat long prompts as external environment variables and allow LLM to programmatically examine, decompose, and recursively call itself. Demonstrates 2× performance gains at 10M+ token scale."
tags:
  - inference-time-scaling
  - long-context
  - recursive-self-call
  - external-environment
  - repl-environment
  - code-generation
  - arxiv-2512.24601
  - mit
  - qwen3
relationships:
  - verb: builds-on
    targets:
      - Natural-Language Agent Harnesses
      - Agent Memory
  - verb: compares-to
    targets:
      - OOLONG
      - LongBench V2
      - LongBench Pro
  - verb: enables
    targets:
      - Meta-Harness
---

# Recursive Language Models — Inference-Time Scaling via External Prompt as REPL Environment

> [!info] Source Reference
>
> | Attribute | Value |
> |-----------|-------|
> | Title | Recursive Language Models |
> | Authors | Alex L. Zhang, Tim Kraska, Omar Khattab |
> | Venue | MIT CSAIL, Cambridge, MA |
> | arXiv ID | 2512.24601 |
> | Date | 2025-12-27 |
> | Project | [alexzhang13/rlm](https://github.com/alexzhang13/rlm) |
> | PDF | https://arxiv.org/pdf/2512.24601 |

## Summary

Recursive Language Models (RLMs) address a fundamental limitation of frontier LLMs: **limited context windows** that exhibit steep quality degradation as prompts grow longer (the "context rot" phenomenon). Instead of extending the context window or compressing content, RLMs treat the user prompt as part of an **external environment** and allow the LLM to programmatically examine, decompose, and recursively call itself over snippets of the prompt.

Key achievements:
- **2 orders of magnitude beyond context windows**: RLMs successfully process inputs up to 10M+ tokens
- **Dramatic quality gains even for shorter prompts**: Outperforms vanilla frontier LLMs and common long-context scaffolds across four diverse long-context tasks while maintaining comparable cost
- **Native recursive training**: Post-training Qwen3-8B as RLM yields **28.3% average improvement**, approaching GPT-5 quality on three long-context tasks

> [!abstract] The thesis in one sentence
>
> Arbitrarily long prompts should not be fed into the neural network directly but should instead be treated as part of an external environment that the LLM can programmatically examine, decompose, and recursively call itself over — enabling unbounded input/output lengths through symbolic recursion and a persistent REPL.

---

## Key Insights

### 1. External Prompt as REPL Variable — The Core Design Principle

The fundamental insight is that prompts are not merely text to be tokenized and fed into a Transformer. Instead, RLMs:

1. Load the user prompt `P` as a **variable** inside a Read-Eval-Print Loop (REPL) programming environment
2. Permit the LLM to write code that peeks into and decomposes `P`
3. Allow the LLM to invoke itself recursively over programmatic snippets

This design enables:
- **Symbolic handle**: The model can manipulate the prompt without copying text into its context window
- **Unbounded output**: By storing results in variables, outputs exceed the model's output length limit
- **Symbolic recursion**: The model can loop over slices of the prompt and invoke itself on arbitrary transformations

### 2. Three Critical Design Choices That Enable Expressiveness

The paper contrasts RLMs with an "ineffective" alternative that shares superficial similarity but lacks critical capabilities:

| Choice | RLM | Ineffective Alternative |
|--------|-----|-------------------------|
| Prompt location | Outside model context as REPL variable | Inside model context from the start |
| Output generation | Write to variables, return final variable value | Autoregressive generation via Finish action |
| Recursion | Symbolic: code can invoke sub-RLM programmatically | Verbalized sub-calls only |

These three choices together enable RLMs to scale far beyond the base model's context and output limits.

### 3. Task Complexity Scales Differently — Benchmark Design Insight

The paper demonstrates that long-context performance depends on how task complexity scales with prompt length:

| Task Type | Complexity | Example | RLM Advantage |
|-----------|-----------|---------|---------------|
| **Constant** | O(1) needle | Needle-in-a-Haystack (S-NIAH) | RLM maintains performance |
| **Linear** | O(n) processing | OOLONG (transform+aggregate) | RLM significantly outperforms |
| **Quadratic** | O(n²) processing | OOLONG-Pairs | RLM achieves 58% vs <1% baseline |

This explains why frontier models succeed on S-NIAH but fail catastrophically on OOLONG-Pairs even at relatively short context lengths.

### 4. The REPL Environment Is Necessary — Sub-calls Provide Additional Benefits

The RLM ablation study confirms two critical components:

- **REPL environment** (offloading context as a variable): Necessary for handling long inputs. Even without sub-calls, the RLM can scale beyond the model's context limit and outperform other baselines on most long-context settings.

- **Recursive sub-calling**: Provides strong benefits on information-dense inputs. On OOLONG or OOLONG-Pairs, RLMs outperform the ablation without sub-calling by 10%-59%.

On tasks where processing costs scale with input context (like BrowseComp-Plus), RLMs make significant improvements: at 6M-11M tokens, RLM(GPT-5) achieves 91.3% vs 51.0% for CodeAct (+BM25), a **40.3-point improvement**.

### 5. Cost Efficiency — Comparable Median, High Variance Tails

RLM costs remain comparable to base LLM calls at the median:
- **RLM(GPT-5) median cost**: $0.99 on BrowseComp-Plus (1K docs)
- **Base model**: $0.13 but cannot fit the task in context (×)

However, RLMs have high variance due to differences in trajectory lengths:
- Some outlier RLM runs are significantly more expensive than base model queries
- The summary agent is up to 3× more expensive than RLMs while providing weaker performance

This reflects the tradeoff: RLMs iteratively interact with context until finding a suitable answer, leading to variable iteration counts depending on task complexity.

### 6. Model-Agnostic but Sensitive to Model Behavior

RLMs are a model-agnostic inference strategy, but different models exhibit different behaviors:

- **GPT-5 RLM**: Nearly solves BrowseComp-Plus tasks; conservative about sub-calling
- **Qwen3-Coder-480B RLM**: Struggles to solve half of BrowseComp-Plus tasks; launches sub-calls per line

The difference stems from system prompt tuning. With a fixed prompt across models, GPT-5 learns to be conservative about sub-calling, while Qwen3-Coder learns to launch one sub-call per line. This suggests RLM behavior is largely learned through prompting rather than inherent to the base model.

### 7. Training Native RLMs Yields Rapid Performance Improvements

The paper demonstrates that training a model to be natively recursive provides significant benefits:

- **RLM-Qwen3-8B** (trained on Qwen3-Coder-480B RLM trajectories): 28.3% average improvement over base Qwen3-8B as RLM
- Inference costs are much lower due to better decision making and fewer mistakes

The key insight is that being an effective sub-call model is roughly similar to being a general-purpose reasoning model, making training tractable even at small scale.

### 8. Emergent Patterns in RLM Trajectories

Even without explicit training, RLMs exhibit interesting context decomposition behavior:

1. **Chunking and recursive sub-calling**: RLMs defer unbounded-length reasoning chains to sub-LLM calls, chunking by newline or other heuristics
2. **Filtering via code execution**: RLMs use regex queries to search for chunks containing keywords or phrases they have priors about
3. **Variable-based output construction**: On long-output tasks, RLMs store sub-LLM outputs in variables and stitch them together to form a final answer

These patterns demonstrate that RLMs learn to decompose problems effectively even without explicit programming.

---

## Deep Analysis

### RQ1 vs. NLAH: Different Levels of Abstraction

The paper on Natural-Language Agent Harnesses (NLAHs) externalizes harness design-pattern layer as a portable natural-language artifact executed under a shared runtime (IHR). RLMs, conversely, externalize the **prompt itself** as an environment variable that the LLM can manipulate symbolically.

Both approaches share a philosophical alignment:
- **Externalize control logic**: Rather than burying it in controller code or implicit runtime conventions, both make it explicit and executable
- **Shared runtime semantics**: IHR and the RLM REPL provide shared assumptions that enable fair comparison and clean ablation
- **Portable artifacts**: Both treat their core abstraction (NLAH harness, RLM prompt) as first-class research artifacts

The key difference is level of abstraction:
- **NLAHs** operate at the harness orchestration level (stages, contracts, roles, adapters, failure taxonomy)
- **RLMs** operate at the inference-time computation level (prompt decomposition, recursive self-calls, symbolic manipulation)

Together, they suggest a future where both harness logic and inference-time strategies are portable, inspectable, and ablatable artifacts.

### The REPL vs. Sub-Agent Delegation

Prior work on self-delegation (Anthropic 2025, Sentient AI 2025, Schroeder et al. 2025) allows LLMs to invoke themselves as sub-agents, but they are handicapped by the underlying LLM's limited output lengths because they verbalize sub-calls autoregressively rather than producing them programmatically.

RLMs solve this by:
- Invoking sub-RLM calls **programmatically** via code execution in the REPL
- Allowing the model to loop over slices of the prompt and invoke itself on arbitrary transformations
- Enabling O(n) or even O(n²) sub-calls without expending context budget on verbalization

This is the key innovation that enables unbounded recursion depth and scale.

### Context Compression vs. Symbolic Manipulation

Context compaction (summarization, truncation) is a lossy compression strategy that discards information. RLMs preserve all input information by:

1. Keeping the full prompt in external storage (the REPL variable)
2. Only loading metadata about stdout into the model context (short prefix + length)
3. Enabling selective access to any part of the prompt via code execution

The RLM approach is lossless compression through symbolic manipulation rather than summarization.

---

## Open Questions

1. **Theoretical guarantees**: The paper provides empirical evidence of effectiveness but no formal convergence or sample complexity guarantees. What theoretical framework can explain why full trace access enables such dramatic speedups?

2. **Cross-domain generalization**: The discovered harnesses are specialized to their target benchmarks. Can the harness search process learn transferable harness patterns that generalize across tasks without re-optimization?

3. **Human-in-the-loop hybrid**: The proposer's behavior is explainable and debuggable (it makes interpretable hypotheses about confounded regressions). Can humans leverage this interpretability to guide the search (e.g., by setting higher-level goals or constraining the search space)?

4. **Theoretical guarantees**: The paper provides empirical evidence of effectiveness but no formal convergence or sample complexity guarantees. What theoretical framework can explain why full trace access enables such dramatic speedups?

5. **Scalability to deeper recursion**: The current experiments use max recursion depth of one (sub-calls are LLMs). Future work should investigate deeper levels of recursion or hybrid symbolic-neural approaches.

6. **Asynchronous execution**: The current implementation uses synchronous sub-calls inside a Python REPL. Alternative strategies involving asynchronous sub-calls and sandboxed REPLs could significantly reduce runtime and inference cost.

---

## Relationships

- **Harness Engineering** [[BUILDS ON]] — NLAHs externalize harness behavior as portable natural-language artifacts executed through a shared runtime. RLMs similarly expose the history as an external filesystem that the proposer can programmatically examine and decompose, enabling selective diagnosis of raw prior behavior.

- **Meta-Harness** [[BUILDS ON]] — While NLAHs externalize harness behavior as portable natural-language artifacts executed through a shared runtime, Meta-Harness *discovers* those harnesses automatically via outer-loop agentic search. Both recognize that harness engineering is a separable, optimizing concern.

- **Agent Memory** [[BUILDS ON]] — Recent work on memory and self-evolution shows that externalized control patterns can be decisive. RLMs formalize this by treating the prompt as an external environment that can be programmatically examined and decomposed.

- **LongBench V2** [[COMPARES TO]] — LongBench V2 evaluates long-context reasoning and aggregation capabilities. RLM's evaluation across four task types (constant, linear, quadratic complexity) informs how harness design impacts long-horizon performance on tasks requiring sustained context management.

- **OOLONG** [[RELATES TO]] — OOLONG requires transforming chunks of input and aggregating them. RLM's symbolic recursion and code execution enable efficient multi-step aggregation over long inputs.

- **LongBench Pro** [[RELATES TO]] — LongBench Pro is used for training RLM-Qwen3-8B. The training recipe (1000 samples from unrelated domains) shows that RLM behavior can be improved with minimal training data.

---

## Implementation Notes

The RLM implementation uses:
- **Python REPL** as the execution environment
- **System prompt** (Appendix C) that instructs the model to operate like an RLM
- **Sub-RLM function** that can be invoked programmatically within code
- **Metadata-only history**: Only constant-size metadata about stdout (short prefix + length) is appended to model history

The key insight is that this simple abstraction — external prompt as variable, symbolic recursion, metadata-only history — enables unbounded scaling while maintaining comparable or cheaper costs than base model calls.

---

## Limitations Acknowledged in Source

The paper acknowledges several limitations:

1. **Natural language is less precise than code** — Some harness mechanisms cannot be recovered faithfully from text, especially when they rely on hidden service-side state, proprietary schedulers, or training-induced behaviors not observable from released artifacts.

2. **Runtime contamination** — A strong shared runtime charter may absorb part of the behavior that one might otherwise attribute to harness text, making attribution ambiguous.

3. **Module-level ablation is not strict causal identification** — Textual representations can introduce confounds such as instruction salience and prompt length.

4. **High variance in trajectory lengths** — While median RLM runs are cheaper, some outlier runs are significantly more expensive due to variable iteration counts.

5. **Base model outperforms RLM in small context regime** — By construction, RLMs have more representation capacity but perform slightly worse on smaller inputs, suggesting a tradeoff point between when to use base LM vs RLM.

---

## References

- Zhang, A. L., Kraska, T., & Khattab, O. (2025). Recursive Language Models. arXiv:2512.24601.
- Bai, Y., Tu, S., Zhang, J., Peng, H., Wang, X., Lv, X., Cao, S., Xu, J., Hou, L., Dong, Y., Tang, J., & Li, J. (2025). Longbench v2: Towards deeper understanding and reasoning on realistic long-context multitasks. arXiv:2412.15204.
- Bertsch, A., Pratapa, A., Mitamura, T., Neubig, G., & Gormley, M. R. (2025). Oolong: Evaluating long context reasoning and aggregation capabilities. arXiv:2511.02817.
- OpenAI. (2024). Openai o1 system card. arXiv:2412.16720.
- Anthropic. (2025). Claude code: Subagents — modular ai workflows with isolated agent contexts.
- Schroeder, P., Morgan, N., Luo, H., & Glass, J. (2025). Thread: Thinking deeper with recursive spawning. arXiv:2405.17402.
