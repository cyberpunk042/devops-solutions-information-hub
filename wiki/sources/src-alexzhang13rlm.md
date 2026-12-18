---
title: "Recursive Language Models (alexzhang13/rlm) — Inference Engine for RLM Research"
aliases:
  - "Recursive Language Models (alexzhang13/rlm) — Inference Engine for RLM Research"
  - "alexzhang13/rlm"
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
maturity: seed
created: 2026-12-18
updated: 2026-12-18
sources:
  - id: alexzhang13rlm
    type: documentation
    file: raw/articles/alexzhang13rlm.md
    ingested: 2026-04-27
    url: "https://github.com/alexzhang13/rlm"
tags:
  - rlm
  - inference-engine
  - recursive-self-call
  - repl-environment
  - long-context
  - openai-client
  - anthropic-client
  - vllm
  - modal
  - prime-sandboxes
  - docker-repl
  - local-repl
relationships:
  - verb: implements
    targets:
      - Recursive Language Models
  - verb: extends
    targets:
      - Natural-Language Agent Harnesses
  - verb: uses
    targets:
      - Meta-Harness
      - Agent Memory
---

# Recursive Language Models (alexzhang13/rlm) — Inference Engine for RLM Research

## Summary

The `alexzhang13/rlm` repository is the reference open-source implementation of **Recursive Language Models (RLMs)**, providing an extensible inference engine for experimenting with and deploying RLMs on standard API-based and local LLMs. It implements the core thesis that prompts should be treated as external environment variables (REPL) rather than fed directly into the model, enabling unbounded input/output lengths through symbolic recursion and code-augmented reasoning.

Key capabilities:
- **Task-agnostic inference paradigm**: Works with any API-based or local LLM via pluggable backends and environments
- **Multiple sandbox types**: Local in-process, Docker container, and cloud sandboxes (Modal, Prime, Daytona, E2B)
- **Trajectory logging and visualization**: Full replay of iterations and sub-calls for debugging
- **Configurable limits and safety**: Budget, timeout, token, error thresholds with graceful failure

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

The implementation contrasts RLMs with an "ineffective" alternative that shares superficial similarity but lacks critical capabilities:

| Choice | RLM | Ineffective Alternative |
|--------|-----|-------------------------|
| Prompt location | Outside model context as REPL variable | Inside model context from the start |
| Output generation | Write to variables, return final variable value | Autoregressive generation via Finish action |
| Recursion | Symbolic: code can invoke sub-RLM programmatically | Verbalized sub-calls only |

These three choices together enable RLMs to scale far beyond the base model's context and output limits.

### 3. Task Complexity Scales Differently — Benchmark Design Insight

Long-context performance depends on how task complexity scales with prompt length. RLMs excel at tasks where:
- The model must examine, decompose, and synthesize information across the entire prompt
- Complexity grows sub-linearly with prompt length due to programmatic decomposition
- Symbolic recursion enables efficient traversal of large inputs

### 4. Sandbox Isolation Patterns — Two Communication Models

Environments use different patterns based on whether they run in-process or remotely:

| Environment Type | Communication Pattern | Use Case |
|------------------|----------------------|----------|
| Local/Non-isolated | TCP socket (length-prefixed JSON) | Same-machine execution |
| Isolated/Cloud | HTTP broker (Flask endpoints) | Remote sandbox execution |

The broker pattern enables cloud sandboxes to poll the host for requests and return responses through HTTP tunnels.

---

## Relationships

| Relationship | Target | Rationale |
|--------------|--------|----------|
| Implements | [[Recursive Language Models]] | This repository is the reference implementation of the RLM concept from the arXiv paper |
| Extends | [[Natural-Language Agent Harnesses]] | RLMs provide a new type of harness that uses code execution and recursion |
| Uses | [[Meta-Harness]] | The RLM runtime orchestrates multiple components (LMHandler, Environment) as a meta-harness |
| Uses | [[Agent Memory]] | Trajectory logging enables memory replay and debugging of recursive reasoning |

---

## Quick Setup

```bash
pip install rlms
```

Example usage with GPT-5-nano:

```python
from rlm import RLM

rlm = RLM(
    backend="openai",
    backend_kwargs={"model_name": "gpt-5-nano"},
    verbose=True,
)

print(rlm.completion("Print me the first 100 powers of two, each on a newline.").response)
```

For development setup using `uv`:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
uv init && uv venv --python 3.12
uv pip install -e .
```

---

## REPL Environments

The RLM supports two types of execution environments:

### Non-Isolated (Local)
- **Default**: `LocalREPL` runs in the same process via Python `exec()`
- Shares the host virtual environment
- Suitable for local low-risk tasks

### Isolated (Cloud Sandboxes)
| Sandbox | Provider | Notes |
|---------|----------|-------|
| Docker | Self-hosted | Containerized execution |
| Modal | Modal Labs | Requires `modal` SDK and authentication |
| Prime | Prime Intellect | Beta; currently slow runtimes |
| Daytona | Daytona | Cloud-based sandbox |
| E2B | E2B | Cloud-based sandbox |

Configuration example:

```python
rlm = RLM(
    environment="modal",
    environment_kwargs={
        "app_name": "my-rlm-app",
        "timeout": 600,
    },
)
```

### Isolated Environment Architecture

Isolated environments use an HTTP broker pattern because they cannot directly connect to the host's socket server:

1. A Flask server runs inside the sandbox as a broker
2. The broker exposes endpoints: `/enqueue`, `/pending`, `/respond`
3. The host polls the broker for pending requests and forwards them to the LMHandler
4. Responses are delivered back through the broker tunnel

---

## Model Providers

Native backend support:

| Backend | Type | Required Args |
|---------|------|---------------|
| `openai` | API | `model_name`, optional `api_key`, `base_url` |
| `anthropic` | API | `model_name`, optional `api_key` |
| `openrouter` | Router | `model_name`, `api_key`, optional `base_url` |
| `portkey` | Router | `model_name`, `api_key`, optional `base_url` |
| `vllm` | Local | `model_name`, `base_url` |

For local models, vLLM interfaces with the OpenAI-compatible client.

---

## Core API

### RLM Constructor

```python
RLM(
    backend="openai",
    backend_kwargs={"model_name": "gpt-4o"},
    environment="local",
    environment_kwargs=None,
    depth=0,
    max_depth=1,
    max_iterations=30,
    max_budget=None,
    max_timeout=None,
    max_tokens=None,
    max_errors=None,
    custom_system_prompt=None,
    other_backends=None,
    other_backend_kwargs=None,
    logger=None,
    verbose=False,
    persistent=False,
    custom_tools=None,
    custom_sub_tools=None,
    compaction=False,
    compaction_threshold_pct=0.85,
    on_subcall_start=None,
    on_subcall_complete=None,
    on_iteration_start=None,
    on_iteration_complete=None,
)
```

### Key Parameters

| Parameter | Description |
|-----------|-------------|
| `max_depth` | Maximum recursion depth for nested RLM calls. When `depth >= max_depth`, `rlm_query()` falls back to `llm_query()`. |
| `max_iterations` | Maximum REPL iterations before forcing a final answer. |
| `max_budget` | Maximum USD cost; raises `BudgetExceededError` if exceeded. |
| `max_timeout` | Maximum seconds; raises `TimeoutExceededError` if exceeded. |
| `max_tokens` | Maximum tokens; raises `TokenLimitExceededError` if exceeded. |
| `max_errors` | Maximum consecutive errors; raises `ErrorThresholdExceededError` if exceeded. |
| `compaction` | Enable conversation compression when context grows too large. |
| `custom_tools` | Tools available in the REPL environment. |

### REPL Functions

The following functions are available to model-generated code:

| Function | Description |
|----------|-------------|
| `llm_query(prompt, model=None)` | Single plain LM completion (no REPL, no iteration). |
| `llm_query_batched(prompts, model=None)` | Batched plain LM completions. |
| `rlm_query(prompt, model=None)` | Spawn a child RLM with its own REPL. Falls back to `llm_query` at max depth. |
| `rlm_query_batched(prompts, model=None)` | Spawn multiple child RLMs. |
| `FINAL_VAR(variable_name)` | Return a REPL variable as the final answer. |
| `SHOW_VARS()` | List all user-created variables. |
| `print(...)` | Print output visible to the model. |

---

## Error Handling

RLM follows a "fail fast" philosophy:

- Missing required arguments → immediate `ValueError` or `AssertionError`
- No graceful fallbacks; every conditional needs justification
- All exceptions are importable from the top-level package

| Exception | Raised when |
|-----------|-------------|
| `BudgetExceededError` | `max_budget` exceeded |
| `TimeoutExceededError` | `max_timeout` exceeded |
| `TokenLimitExceededError` | `max_tokens` exceeded |
| `ErrorThresholdExceededError` | `max_errors` consecutive errors |
| `CancellationError` | `KeyboardInterrupt` during completion |

If `max_iterations` is exhausted without a `FINAL_VAR()` answer, the model is prompted one more time to provide a final answer based on the conversation history.

---

## Logging and Visualization

### Trajectory Logging

```python
from rlm.logger import RLMLogger

logger = RLMLogger(log_dir="./logs")
rlm = RLM(..., logger=logger)
result = rlm.completion(prompt)

# Access full trajectory
result.metadata  # Full run config + all iterations and sub-calls
```

### Visualizer

A Node.js-based visualizer inspects JSONL logs:

```bash
cd visualizer/
npm run dev  # localhost:3001
```

The visualizer displays code blocks, sub-LM calls, and root-LM calls for debugging.

---

## Development

### Code Style

- **Formatting**: Strict `ruff` enforcement (`ruff check --fix .`)
- **Typing**: Explicit types preferred
- **Naming**: Methods `snake_case`, Classes `PascalCase`, Constants `UPPER_CASE`
- **Error handling**: Fail fast, fail loud — no defensive programming

### Testing

```bash
uv run pytest
```

### Pre-commit Hooks

```bash
uv run pre-commit install
```

---

## Architecture

An RLM completion involves three cooperating pieces:

1. **RLM** (`rlm/core/rlm.py`) — the main loop that drives iteration
2. **LMHandler** (`rlm/core/lm_handler.py`) — per-completion TCP server routing LM API calls
3. **Environment** (e.g., `LocalREPL`) — Python execution environment where model-generated code runs

```
┌──────────────────────────────────────────────────────────────┐
│ RLM.completion(prompt)                                       │
│ 1. Spawn LMHandler (TCP server on localhost, auto port)      │
│ 2. Create LocalREPL (in-process exec() namespace)            │
│ 3. Iterate:                                                  │
│    a. Send message history → LM backend → get response       │
│    b. Extract ```repl``` code blocks from response           │
│    c. Execute code in LocalREPL                               │
│    d. Append stdout/stderr to message history                 │
│    e. Repeat until FINAL_VAR or limits exceeded               │
│ 4. Tear down handler and environment                         │
└──────────────────────────────────────────────────────────────┘
```

Socket protocol for non-isolated environments uses length-prefixed JSON over TCP.

---

## Usage Examples

### Full Configuration

```python
import os
from rlm import RLM, TimeoutExceededError

logger = RLMLogger(log_dir="./logs")

rlm = RLM(
    backend="anthropic",
    backend_kwargs={
        "api_key": os.getenv("ANTHROPIC_API_KEY"),
        "model_name": "claude-sonnet-4-20250514",
    },
    environment="local",
    max_depth=2,
    max_iterations=40,
    max_timeout=120.0,
    max_budget=1.0,
    max_errors=5,
    custom_tools={
        "fetch_data": {"tool": my_fetch_fn, "description": "Fetch data from API"},
    },
    compaction=True,
    logger=logger,
    verbose=True,
)

try:
    result = rlm.completion(prompt=massive_document)
    print(result.response)
    print(result.metadata)  # Full trajectory
except TimeoutExceededError as e:
    print(f"Timed out after {e.elapsed:.1f}s, partial: {e.partial_answer}")
```

---

## Relevant Reading

- **[Dec '25]** [Recursive Language Models arXiv](https://arxiv.org/abs/2512.24601)
- **[Oct '25]** [Recursive Language Models Blogpost](https://alexzhang13.github.io/blog/2025/rlm/)

### Citation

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

---

*Synthesized from GitHub README — alexzhang13/rlm, ingested 2026-04-27*
