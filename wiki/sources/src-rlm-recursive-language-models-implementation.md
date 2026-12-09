---
title: "RLM Implementation — Recursive Language Models SDK (alexzhang13/rlm)"
aliases:
  - "RLM SDK — MIT OASYS Implementation"
  - "RLM Reference — alexzhang13/rlm GitHub"
  - "RLM Python Library — rlm package"
type: source-synthesis
domain: ai-models
status: synthesized
confidence: high
maturity: seed
priority: P2
created: 2026-12-04
updated: 2026-12-04
last_reviewed: 2026-12-04
sources:
  - id: raw-article-alexzhang13rlm
    type: documentation
    file: raw/articles/alexzhang13rlm.md
    description: "GitHub README with deep fetch — alexzhang13/rlm repository, MIT OASYS lab. Ingested 2026-04-27."
  - id: github-rlm
    type: external
    file: https://github.com/alexzhang13/rlm
    description: "Official repository — Recursive Language Models implementation."
  - id: paper-recursive-language-models
    type: paper
    file: raw/papers/recursive-language-models.md
    description: "Original paper — Zhang, Kraska, Khattab (MIT CSAIL), arXiv 2512.24601."
tags:
  - recursive-language-model
  - rlm
  - inference-engine
  - repl-environment
  - long-context
  - sandbox-environment
  - python-library
  - openai-client
  - anthropic-client
  - vllm
  - modal-sandbox
  - prime-sandbox
  - docker-repl
  - local-repl
---

# RLM Implementation — Recursive Language Models SDK (alexzhang13/rlm)

**Source:** https://github.com/alexzhang13/rlm  
**Maintainer:** Alex L. Zhang, Tim Kraska, Omar Khattab (MIT OASYS lab)  
**Ingested:** 2026-04-27  
**Type:** Python SDK with reference implementation  

---

## Summary

The `alexzhang13/rlm` repository is the reference implementation of Recursive Language Models (RLMs) — an inference paradigm that treats prompts as an external environment and allows LLMs to programmatically examine, decompose, and recursively call themselves over snippets of input. This SDK provides a task-agnostic `RLM` class that replaces `llm.completion(prompt, model)` with `rlm.completion(prompt, model)`, supporting multiple execution environments (local, Docker, Modal, Prime, Daytona, E2B) and LM backends (OpenAI, Anthropic, Portkey, OpenRouter, vLLM).

The SDK includes:
- A core `RLM` class with iterative REPL execution and sub-call support
- Multiple REPL environments (non-isolated: `local`, `docker`; isolated: `modal`, `prime`, `daytona`, `e2b`)
- LM client integration for major providers via TCP socket protocol
- Trajectory logging with JSONL visualizer
- Comprehensive documentation for contributors

---

## Key Insights

- **RLM treats prompts as an environment** — The prompt is loaded as a `context` variable in a persistent REPL, enabling the LLM to manipulate it without polluting the context window.
- **Symbolic recursion via code execution** — Code running inside the REPL can invoke LLMs on programmatically constructed transformations, storing intermediate results symbolically.
- **Unbounded input/output via sub-calls** — By offloading context to variables and using `rlm_query()` to spawn child RLMs, inputs and outputs scale beyond the base model's context window.
- **Task-agnostic inference** — The same `RLM` class works across diverse long-context tasks without task-specific prompting.

---

## Architecture

### Core Components

```
┌─────────────────────────────────────────────────────────────┐
│  RLM.completion(prompt)                                     │
│                                                             │
│  1. Spawn LMHandler (TCP server, auto port)                │
│  2. Create LocalREPL (in-process exec namespace)           │
│  3. Iterate:                                               │
│     a. Send history → LM backend → get response            │
│     b. Extract ```repl``` code blocks                       │
│     c. Execute code in LocalREPL                            │
│     d. Append stdout to history                             │
│     e. Repeat until FINAL_VAR or limits exceeded           │
│  4. Tear down handler and environment                       │
└─────────────────────────────────────────────────────────────┘
```

### LM Handler

The `LMHandler` is a multi-threaded TCP socket server that routes LM API calls from code executing inside the REPL. Every `completion()` call spins up a fresh handler:

- **Binding:** `127.0.0.1:0` (OS auto-assigns port)
- **Protocol:** 4-byte big-endian length prefix + UTF-8 JSON payload
- **Routing:** Based on `model` and `depth` fields in the request

### REPL Environments

| Environment | Type | Description | Use Case |
|-------------|------|-------------|----------|
| `local` (default) | Non-isolated | Same-process `exec()` | Development, low-risk tasks |
| `docker` | Non-isolated | Containerized via Docker image | Isolated from host deps |
| `modal` | Isolated | Cloud sandbox via Modal | Production, multi-tenant |
| `prime` | Isolated | Cloud sandbox via Prime Intellect | Production, security-sensitive |
| `daytona` | Isolated | Cloud sandbox via Daytona | Production, ephemeral workloads |
| `e2b` | Isolated | Cloud sandbox via E2B | Production, ephemeral workloads |

### LM Backends

| Backend | Required kwargs | Notes |
|---------|-----------------|-------|
| `openai` | `model_name` | Default; supports OpenAI API |
| `anthropic` | `model_name` | Claude models |
| `portkey` | `model_name`, `api_key` | Router platform |
| `openrouter` | `model_name`, `api_key` | Router platform |
| `vllm` | `model_name`, `base_url` | Local server |

---

## API Reference

### RLM Class Constructor

```python
RLM(
    backend: str = "openai",
    backend_kwargs: dict | None = None,
    environment: str = "local",
    environment_kwargs: dict | None = None,
    depth: int = 0,
    max_depth: int = 1,
    max_iterations: int = 30,
    max_budget: float | None = None,
    max_timeout: float | None = None,
    max_tokens: int | None = None,
    max_errors: int | None = None,
    custom_system_prompt: str | None = None,
    other_backends: list[str] | None = None,
    other_backend_kwargs: list[dict] | None = None,
    logger: RLMLogger | None = None,
    verbose: bool = False,
    persistent: bool = False,
    custom_tools: dict[str, Any] | None = None,
    custom_sub_tools: dict[str, Any] | None = None,
    compaction: bool = False,
    compaction_threshold_pct: float = 0.85,
    on_subcall_start: Callable | None = None,
    on_subcall_complete: Callable | None = None,
    on_iteration_start: Callable | None = None,
    on_iteration_complete: Callable | None = None,
)
```

### REPL Functions

Inside the REPL, the following functions are available:

| Function | Description |
|----------|-------------|
| `llm_query(prompt, model=None)` | Single plain LM completion (no REPL, no iteration) |
| `llm_query_batched(prompts, model=None)` | Batched plain LM completions |
| `rlm_query(prompt, model=None)` | Recursive child RLM (or fallback to `llm_query` at max depth) |
| `rlm_query_batched(prompts, model=None)` | Batched recursive child RLMs |
| `FINAL_VAR(variable_name)` | Return a REPL variable as the final answer |
| `SHOW_VARS()` | List all user-created variables |
| `print(...)` | Print output visible to the model in the next iteration |

### RLMChatCompletion Response

```python
@dataclass
class RLMChatCompletion:
    root_model: str              # Model name used
    prompt: str | dict           # Original input
    response: str                # Final answer
    usage_summary: UsageSummary  # Token usage
    execution_time: float        # Total seconds
    metadata: dict | None        # Full trajectory (if logger provided)
```

---

## Quick Start

```bash
# Install from PyPI
pip install rlms

# Basic usage
python3 -c "
from rlm import RLM
rlm = RLM(backend='openai', backend_kwargs={'model_name': 'gpt-5-nano'})
print(rlm.completion('Print first 100 powers of two.').response)
"
```

---

## Development

### Setup

```bash
# Install uv (first time)
curl -LsSf https://astral.sh/uv/install.sh | sh

# Setup project
uv init && uv venv --python 3.12
source .venv/bin/activate

# Install in editable mode
uv pip install -e .

# For Modal sandbox support
uv pip install -e ".[modal]"

# For Prime sandbox support
uv pip install -e ".[prime]"
```

### Checklist Before PR

```bash
# Style + lint
uv run ruff check --fix .
uv run ruff format .
uv run pre-commit run --all-files

# Tests
uv run pytest
```

---

## Logging & Debugging

### Enable Logging

```python
from rlm import RLM
from rlm.logger import RLMLogger

logger = RLMLogger(log_dir="./logs")
rlm = RLM(..., logger=logger)

result = rlm.completion("...")
# Logs saved to ./logs/rlm_TIMESTAMP_UUID.jsonl
```

### Visualizer

```bash
cd visualizer/
npm install
npm run dev  # Opens at localhost:3001
```

Upload `.jsonl` log files to visualize iteration timeline, code execution, sub-LM calls, and token usage.

---

## Relationships

- RELATES TO: [[src-recursive-language-models|Recursive Language Models — Paper (arXiv 2512.24601)]]
- RELATES TO: [[oolong-and-longbench-pro-long-context-benchmarks-rlm-anchors|OOLONG + LongBench Pro Benchmarks]]
- RELATES TO: [[browsecomp-plus-and-longbench-v2-rlm-table-1-benchmarks|BrowseComp+ + LongBench v2 Benchmarks]]
- RELATES TO: [[2026-consumer-hardware-ai-stack|2026 Consumer Hardware AI Stack]] — long-context tier
- RELATES TO: [[ai-infrastructure-decision-framework-2026|AI Infrastructure Decision Framework 2026]]

---

## Backlinks

[[Recursive Language Models — Paper (arXiv 2512.24601)]]
[[OOLONG + LongBench Pro Benchmarks]]
[[BrowseComp+ + LongBench v2 Benchmarks]]
[[2026 Consumer Hardware AI Stack]]
[[ai-infrastructure-decision-framework-2026|AI Infrastructure Decision Framework 2026]]
