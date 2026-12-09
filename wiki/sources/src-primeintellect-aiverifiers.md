---
title: "Source — primeintellect/verifiers: Environments for LLM Reinforcement Learning"
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-06
updated: 2026-12-06
sources:
  - id: primeintellect-verifiers-github
    type: repository
    url: "https://github.com/PrimeIntellect-ai/verifiers"
tags:
  - llm-reinforcement-learning
  - rl-envs
  - verifiers
  - prime-rl
  - llm-training
  - evaluation-frameworks
  - multi-turn-agents
  - tool-environments
  - sandbox-environments
  - rubrics
  - reward-functions
---

# Source — primeintellect/verifiers: Environments for LLM Reinforcement Learning

## Summary

`verifiers` is a Python library for creating environments to train and evaluate LLMs using reinforcement learning. It provides a composable architecture where environments combine datasets, harnesses (tools/sandboxes/context management), and reward functions (rubrics) to run models on specific tasks. The library is tightly integrated with the [Environments Hub](https://app.primeintellect.ai/dashboard/environments), [PRIME-RL](https://github.com/PrimeIntellect-ai/prime-rl) training framework, and [Hosted Training](https://app.primeintellect.ai/dashboard/training) platform. It supports single-turn and multi-turn interactions, MCP tools, sandbox environments, and browser automation via Stagehand's CUA primitives.

## Key Insights

### 1. The Environment Triad: Dataset + Harness + Rubric

Every Verifiers environment is a self-contained Python module that exposes a `load_environment()` function returning an `Environment` instance. The environment combines three core components:

- **Dataset**: Task inputs (typically from Hugging Face datasets library) with optional `answer`, `info` columns
- **Harness**: The model's runtime context — tools, sandboxes, context management, token tracking, session state
- **Rubric**: Reward functions and metrics for scoring model performance

This triad is the fundamental abstraction: environments are portable, self-contained, and can be installed via `prime env install` or published to the Environments Hub.

### 2. Composable Environment Types

The environment hierarchy is built on `MultiTurnEnv` (even `SingleTurnEnv` is just `max_turns=1`). Higher-level environment types add capabilities:

- `ToolEnv` / `MCPEnv`: Stateless tool calling (for ephemeral tool invocations)
- `StatefulToolEnv`: Per-rollout state persistence (sims, DB handles, sessions)
- `SandboxEnv`: Containerized execution with sandbox lifecycle management
- `BrowserEnv`: Browser automation via Stagehand's CUA primitives (auto-deployed CUA server in sandbox)

This allows mixing and matching capabilities: a `ToolEnv` inside a `SandboxEnv` runs tools inside an isolated container.

### 3. Rubrics as First-Class Scoring Abstraction

Rubrics are not just reward functions — they are scoring engines that:

- Combine multiple reward functions with custom weights
- Track metrics (via `weight=0` "metrics-only" functions)
- Support group-based rewards (for pass@k, diversity bonuses across rollouts from the same example)
- Provide shared objects (parsers, judges) to reward functions by name
- Support `RubricGroup` to merge multiple rubrics (e.g., `MathRubric` + `JudgeRubric`)

Reward functions request data by naming arguments: `completion`, `prompt`, `answer`, `info`, `state`, plus shared objects. Group functions use plural argument names (`completions`, `prompts`, `answers`, `infos`) and return a list of scores.

### 4. Multi-Turn Rollout Architecture

The core interaction pattern is the rollout loop in `MultiTurnEnv`:

1. Initialize state (reset, load dataset row, build initial prompt)
2. Loop: model→environment→model until `stop_condition` triggers
3. Score with rubric, return metrics

The loop handles stop conditions (max turns, token budget, specific messages), error handling, cleanup/teardown, and early termination signaling. Environments implement custom interaction protocols by subclassing and overriding methods like `env_response()` and `stop_condition()`.

### 5. The Prime CLI as the Primary Interface

All user workflows go through the `prime` CLI:

- `prime lab setup`: Initialize workspace with `AGENTS.md`, `CLAUDE.md`, skills, and config templates
- `prime env init`: Create new environment from template
- `prime env install`: Install environment into workspace
- `prime eval run`: Run evaluation (saves results to private Evaluations tab by default)
- `prime env push`: Publish environment to Environments Hub

The CLI is the "golden path" — agents should not suggest ad-hoc workflows outside this structure.

### 6. Workspace Structure Is Idiomatic

The `prime lab setup` command produces a consistent workspace layout:

```
configs/
  endpoints.toml         # OpenAI-compatible API endpoint configuration
  rl/                    # Example training configs (Hosted Training)
  eval/                  # Example multi-environment eval configs
  gepa/                  # Example prompt optimization configs
.prime/
  skills/                # Bundled workflow skills (create/browse/review/eval/GEPA/train/brainstorm)
environments/
  AGENTS.md              # Documentation for AI coding agents (downloaded to lab workspaces)
AGENTS.md                # Top-level contributor guidance for this repo
CLAUDE.md                # Claude-specific pointer to AGENTS.md
```

Environments live under `environments/<env_name>/` with `pyproject.toml`, implementation, and README.

### 7. Evaluation Is the Default Path

`prime eval run` is the canonical evaluation path:

- Saves results automatically to the private Evaluations tab
- Produces `prime eval tui` browser for browsing evals and rollout details
- Uses Prime Inference by default (configurable API endpoints via `endpoints.toml`)

Agents should NOT add opt-out flags like `--skip-upload` unless explicitly requested — this keeps runs visible in the Evaluations tab and via `prime eval tui`.

### 8. Environment Modules Are Installable

Each environment is a Python module (under `environments/<env_name>/`) that exposes `load_environment(**kwargs)`. This pattern allows:

- Versioning via `pyproject.toml`
- Dependency isolation
- Reusability across projects via `prime env install`
- Multi-repo registry for cross-repo search

### 9. Agent Skills Are Bundled and Primary

The `prime lab setup` command downloads skills from `.prime/skills/` as the primary entrypoint for AI coding agents. The bundled skills cover: `create`, `browse`, `review`, `eval`, `GEPA`, `train`, `brainstorm`.

Agents should use the bundled skills first for these workflows before ad-hoc approaches.

## Deep Analysis

### Architecture Overview

```
┌─────────────────────────────────────────────────────────────────────────┐
│                         Verifiers Ecosystem                             │
├─────────────────────────────────────────────────────────────────────────┤
│  Environments (datasets + harnesses + rubrics)                          │
│  │                                                                        │
│  ├── SingleTurnEnv / MultiTurnEnv (core rollout loop)                   │
│  │   ├── ToolEnv / MCPEnv (stateless tools)                             │
│  │   │   └── StatefulToolEnv (per-rollout state)                        │
│  │   ├── SandboxEnv (containerized execution)                           │
│  │   └── BrowserEnv (Stagehand CUA primitives)                          │
│  │       └── CUASandboxMode (auto-deployed Fastify server)              │
│  │                                                                        │
│  └── Rubrics (scoring + metrics)                                        │
│      ├── Reward functions (single/group, weighted/metrics-only)         │
│      ├── Shared objects (parsers, judges)                               │
│      └── RubricGroup (merge multiple rubrics in parallel)               │
└─────────────────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                         Prime CLI (primary interface)                   │
├─────────────────────────────────────────────────────────────────────────┤
│  prime lab setup    prime env init    prime env install                │
│  prime eval run     prime env push    prime eval tui                     │
│  prime rl run (Hosted Training)                                         │
└─────────────────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                         Integration Stack                               │
├─────────────────────────────────────────────────────────────────────────┤
│  Environments Hub (app.primeintellect.ai/dashboard/environments)        │
│  PRIME-RL (training framework)                                          │
│  Hosted Training (app.primeintellect.ai/dashboard/training)             │
└─────────────────────────────────────────────────────────────────────────┘
```

### Environment Development Pattern

**Template:**
```python
# environments/my_env/my_env.py
import verifiers as vf

def load_environment(dataset_name: str = 'gsm8k') -> vf.Environment:
    # Dataset
    dataset = vf.load_example_dataset(dataset_name)
    
    # Parser (extract structured output)
    parser = vf.XMLParser(fields=["reasoning", "answer"])
    
    # Reward functions
    async def correct_answer(completion, answer) -> float:
        completion_ans = completion[-1]['content']
        return 1.0 if parser.parse_answer(completion) == answer else 0.0
    
    async def length_penalty(completion) -> float:
        response = completion[-1]['content']
        return 1.0 if len(response) < 500 else 0.5
    
    rubric = vf.Rubric(
        funcs=[correct_answer, length_penalty],
        weights=[1.0, 0.2],
        parser=parser
    )
    
    return vf.SingleTurnEnv(dataset=dataset, parser=parser, rubric=rubric)
```

**Key points:**
- Validate external API keys with `vf.ensure_keys(...)` in `load_environment()`
- Environments must expose `load_environment(...)` with optional arguments
- `vf.ensure_keys(...)` provides explicit early failures for missing credentials

### Rubric Design Patterns

**Shared Objects (Parsers, Judges):**
```python
parser = vf.XMLParser(["reasoning", "answer"])
rubric = vf.Rubric(funcs=[my_reward_func], parser=parser)

async def my_reward_func(completion, parser) -> float:
    parsed = parser.parse_answer(completion)
    # parsed.reasoning, parsed.answer available
    ...
```

**JudgeRubric for LLM-based Scoring:**
```python
judge_rubric = vf.JudgeRubric(judge_model="gpt-4.1-mini")

async def judge_correctness(prompt, completion, answer, judge) -> float:
    verdict = await judge(prompt, completion, answer)
    return 1.0 if "yes" in verdict.lower() else 0.0

judge_rubric.add_reward_func(judge_correctness)
```

**Group-Based Rewards (Diversity Bonus):**
```python
async def diversity_bonus(completions) -> list[float]:
    """Reward unique responses within a group."""
    responses = [c[-1]["content"] for c in completions]
    unique = set(responses)
    return [0.2 if responses.count(r) == 1 else 0.0 for r in responses]

rubric = vf.Rubric(funcs=[correct_answer, diversity_bonus])
```

### CLI Integration Pattern

**Configuration (endpoints.toml):**
```toml
[openai]
type = "openai"
base_url = "https://api.openai.com/v1"
api_key = "sk-..."
default_model = "gpt-4.1"
```

**Usage:**
```bash
prime eval run my-env -m openai/gpt-4.1-mini -n 5
```

### Multi-Turn Environment Pattern

```python
class MyCustomEnv(vf.MultiTurnEnv):
    def __init__(self, dataset, rubric, tools, **kwargs):
        super().__init__(dataset=dataset, rubric=rubric, **kwargs)
        self.tools = tools
    
    def initialize_state(self, row, rng):
        state = super().initialize_state(row, rng)
        state["turn"] = 0
        state["tool_history"] = []
        return state
    
    def env_response(self, messages, rng):
        # Call tools, update state, build response
        ...
        return [{"role": "assistant", "content": response}]
    
    def stop_condition(self, messages, state):
        return state["turn"] >= self.max_turns or "TERMINATE" in messages[-1]["content"]
```

### Agent Guidance for This Workspace

**From `AGENTS.md` (repo development):**
- Always run `uv run pre-commit install` before making changes
- Run documented contributor checks: `uv run ruff check --fix .`, `uv run pytest tests/`, `uv run pre-commit run --all-files`
- Keep changes aligned with documented architecture (`verifiers/`, `environments/`, `configs/`, `tests/`, `docs/`)
- Prefer a single clear path; deprecate/remove inferior paths

**From `assets/agents/end_user_best_practices.md` (lab workspaces):**
- Treat `.prime/skills/` as the canonical skill entrypoint
- Keep endpoint aliases in `./configs/endpoints.toml` and use `endpoint_id`
- NEVER initialize environment source code manually; ALWAYS use `prime env init`
- Use the Prime CLI for all environment lifecycle operations
- Treat `prime eval run` as the default eval path; don't add `--skip-upload` unless explicitly requested
- Never begin environment development before `prime lab setup` has been run
- Keep each environment self-contained under `environments/<env_name>/`
- Follow environment best practices strictly (`load_environment(...)`, `vf.ensure_keys(...)`)
- Use `prime env push --path` only after local eval behavior is verified

## Open Questions

- How does the `vf-tui` terminal UI for browsing evals and rollout details work internally? Is it a separate package or bundled with verifiers?
- What is the relationship between `prime-rl` and the `verifiers` library? Are they the same package or separate?
- How does the Environments Hub synchronization work? Is it bidirectional (pull from hub into local workspaces)?
- What's the status of the "GEPA" (Gradient-based Environment Prompt Adaptation) feature mentioned in the bundled skills?

## Relationships

- RELATES TO: [[model-ecosystem|Model — Ecosystem Architecture]] (Verifiers' composable environment design maps to our multi-layer agent architecture)
- RELATES TO: [[model-quality-failure-prevention|Model — Quality and Failure Prevention]] (rubrics as multi-criteria quality gates; group-based rewards for pass@k alignment)
- RELATES TO: [[agent-workflow-patterns|Agent — Workflow Patterns]] (MultiTurnEnv as a reference implementation of the agent loop pattern)

## Backlinks

[[model-ecosystem|Model — Ecosystem Architecture]]
[[model-quality-failure-prevention|Model — Quality and Failure Prevention]]
[[Agent — Workflow Patterns]]
