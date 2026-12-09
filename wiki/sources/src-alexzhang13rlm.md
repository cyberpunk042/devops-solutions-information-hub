---
title: "Source — Recursive Language Models (RLMs)"
type: source-synthesis
domain: ai-models
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-05
updated: 2026-12-05
sources:
  - id: alexzhang13rlm
    type: documentation
    url: https://github.com/alexzhang13/rlm
    file: raw/articles/alexzhang13rlm.md
    description: "Repository documentation for Recursive Language Models, an inference paradigm enabling LLMs to programmatically examine, decompose, and recursively call itself over arbitrarily long contexts. Introduces the rlm library supporting various sandbox environments and model providers."
    author: Alex L. Zhang with Tim Kraska and Omar Khattab
    published: 2026-01-03
    ingested: 2026-04-27
tags:
  - recursive-language-models
  - rlm
  - long-context
  - inference-architecture
  - code-augmented-reasoning
  - sandbox-environments
  - modal
  - prime
  - docker
  - 2026
  - source-synthesis
---

# Source — Recursive Language Models (RLMs)

## Summary

Recursive Language Models (RLMs) are a task-agnostic inference paradigm that enables language models to handle near-infinite length contexts by programmatically examining, decomposing, and recursively calling itself over its input. The `rlm` repository provides an extensible inference engine for using RLMs around standard API-based and local LLMs, supporting multiple sandbox environments (local, Docker, Modal, Prime, Daytona, E2B) and model providers (OpenAI, Anthropic, OpenRouter, Portkey, vLLM). The paradigm replaces the canonical `llm.completion(prompt, model)` call with `rlm.completion(prompt, model)`, offloading context as a variable in a REPL environment that the LM can interact with and launch sub-LM calls inside of. The initial experiments and idea were proposed in a blogpost in 2025, with expanded results in an arXiv preprint.

## Key Insights

### 1. RLM Inference Paradigm

RLMs enable near-infinite context by:

- **Context as variable**: Context is offloaded as a `context` variable in a REPL environment
- **Self-recursion**: The model can call itself recursively via `rlm_query()` and `rlm_query_batched()`
- **Programmatic decomposition**: The LM programmatically examines and decomposes its input
- **Infinite depth**: Sub-calls spawn their own REPL environments, enabling arbitrary recursion depth

### 2. REPL Environments

Two types of REPL environments are supported:

#### Non-isolated
- `local` (default): Runs in the same process via Python `exec`, uses the same virtual environment
- `docker`: Containerized execution using a Docker image (default `python:3.11-slim`)

#### Isolated
- `modal`: Uses Modal Sandboxes with HTTP broker pattern for communication
- `prime`: Uses Prime Intellect Sandboxes (beta)
- `daytona`: Uses Daytona sandboxes
- `e2b`: Uses E2B sandboxes

### 3. Model Provider Support

Native support for:
- OpenAI (GPT models)
- Anthropic (Claude models)
- OpenRouter
- Portkey
- vLLM (local models)

### 4. Architecture: Environment ↔ LM Handler Communication

#### Socket Protocol (Non-Isolated)
- Length-prefixed JSON over TCP sockets (4-byte big-endian prefix)
- `LMHandler` acts as a multi-threaded TCP server
- `LocalREPL` communicates directly via socket connections

#### HTTP Broker Pattern (Isolated)
- Sandboxes expose a Flask broker server via encrypted tunnel
- Code in sandbox posts to `/enqueue`, host polls `/pending`, host posts response to `/respond`
- State persistence via `dill` serialization

### 5. Key Configuration Parameters

| Parameter | Default | Description |
|-----------|---------|-------------|
| `backend` | `"openai"` | LM provider backend |
| `environment` | `"local"` | Execution environment |
| `max_depth` | `1` | Maximum recursion depth |
| `max_iterations` | `30` | Maximum REPL iterations |
| `max_budget` | `None` | Maximum USD cost |
| `max_timeout` | `None` | Maximum wall-clock seconds |
| `max_tokens` | `None` | Maximum total tokens |
| `max_errors` | `None` | Maximum consecutive REPL errors |

### 6. REPL Functions

Available to model-generated code:
- `llm_query(prompt, model=None)`: Plain single LM completion (no REPL, no iteration)
- `llm_query_batched(prompts, model=None)`: Batched plain LM completions
- `rlm_query(prompt, model=None)`: Recursive child RLM call (falls back to `llm_query` at max depth)
- `rlm_query_batched(prompts, model=None)`: Batched recursive child RLM calls
- `FINAL_VAR(variable_name)`: Return a REPL variable as the final answer
- `SHOW_VARS()`: List all user-created variables

### 7. Customization

- `custom_tools`: Custom functions/data available in the REPL
- `custom_sub_tools`: Custom tools for child RLMs (inherited by default)
- `custom_system_prompt`: Override the default RLM system prompt
- `compaction`: Automatically summarize conversation history when tokens exceed threshold
- `persistent`: Reuse the same environment across multiple completions

### 8. Error Handling

RLM follows a "fail fast" philosophy with explicit exceptions:
- `BudgetExceededError`: `max_budget` exceeded
- `TimeoutExceededError`: `max_timeout` exceeded
- `TokenLimitExceededError`: `max_tokens` exceeded
- `ErrorThresholdExceededError`: `max_errors` consecutive errors
- `CancellationError`: `KeyboardInterrupt` during completion

### 9. Logging and Visualization

- `RLMLogger`: Captures trajectory metadata (iterations, code blocks, sub-calls)
- Visualizer: Node.js/shadcn/ui app to inspect `.jsonl` trajectory files

## Source Reference

Original paper: [Recursive Language Models arXiv 2512.24601](https://arxiv.org/abs/2512.24601)

Blogpost: [Recursive Language Models Blogpost](https://alexzhang13.github.io/blog/2025/rlm/)

Repository: [github.com/alexzhang13/rlm](https://github.com/alexzhang13/rlm)

Citation:
```bibtex
@misc{zhang2026recursivelanguagemodels,
      title={Recursive Language Models},
      author={Alex L. Zhang and Tim Kraska and Omar Khattab},
      year={2026},
      eprint={2512.24601},
      archivePrefix={arXiv},
      primaryClass={cs.AI},
      url={https://arxiv.org/abs/2512.24601},
}
```

## Relationships

- **SOURCES** [[recursive-language-models]] — Core concept page
- **ENABLES** [[long-context]] — Near-infinite context handling via recursion
- **SOURCES** [[inference-architecture]] — RLM runtime and LM handler design
- **SOURCES** [[code-augmented-reasoning]] — REPL-based code execution pattern
- **SOURCES** [[sandbox-environments]] — Local, Docker, Modal, Prime sandbox support
- **SOURCES** [[model-providers]] — OpenAI, Anthropic, vLLM integration
- **RELATED** [[longbench-v2]] — Benchmark evaluation results
- **RELATED** [[longbench-pro]] — Extended bilingual evaluation

## Key Takeaways

1. **Task-agnostic inference paradigm** — RLMs enable LLMs to handle arbitrarily long contexts without context window limits by recursively calling itself over its input
2. **Flexible execution environments** — Support for local (same-process), Docker (containerized), and cloud sandboxes (Modal, Prime, Daytona, E2B) with both socket and HTTP broker patterns
3. **Extensible architecture** — New environments and LM clients can be added by implementing the interface defined in the repository
4. **Controlled recursion** — Configurable `max_depth` and `max_iterations` prevent runaway execution while enabling deep problem decomposition
