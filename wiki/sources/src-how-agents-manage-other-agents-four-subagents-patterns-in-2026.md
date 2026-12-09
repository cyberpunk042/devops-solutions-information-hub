---
title: "Synthesis — How Agents Manage Other Agents: Four Subagents Patterns in 2026"
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-06
updated: 2026-12-06
sources:
  - id: philschmid-subagent-patterns-2026
    type: article
    url: "https://www.philschmid.de/subagent-patterns-2026"
    file: raw/articles/how-agents-manage-other-agents-four-subagents-patterns-in-2026.md
    description: "Philipp Schmid's analysis of four subagent orchestration patterns in 2026, ordered by increasing level of control the main agent has over subagent lifecycle."
    author: Philipp Schmid
    published: 2026-05-05
    ingested: 2026-05-08
tags: [subagents, agent-orchestration, agent-patterns, multi-agent-systems, 2026, agent-lifecycle, source-synthesis]
---

# Synthesis — How Agents Manage Other Agents: Four Subagents Patterns in 2026

## Summary

Philipp Schmid's 2026 analysis documents **four hierarchical subagent orchestration patterns** that have emerged as models improved at planning, tool use, and multi-step instructions. The patterns are ordered by increasing level of control the main agent has over the subagent lifecycle: (1) **Inline Tool** — subagent as a function call; (2) **Fan-Out** — spawn agents and wait for results; (3) **Agent Pool** — persistent agents with messaging; (4) **Teams** — agents talk to each other directly. Each pattern represents a different tradeoff between simplicity, parallelism, and orchestration complexity, with the choice depending on model capability requirements.

## Key Insights

### 1. Inline Tool: Subagent as a Function Call

The simplest pattern where the main agent calls a tool that spawns a subagent and returns the result as the tool response. From the main agent's perspective, calling a subagent is identical to calling `read_file` or `run_command`.

- **Sync mode**: The tool call blocks until the subagent finishes. The result arrives as a normal tool response.
- **Async mode**: The tool returns immediately with an agent ID. The subagent's result is injected as a notification message when it finishes.

**Use cases**: Self-contained work such as research lookups, code reviews, file analysis, test generation.

**Limitations**: Works with any model that supports tool use, including smaller and cheaper ones. Results arrive as a single tool response (sync) or as an injected notification message (async). No way to send follow-up instructions, check progress, or cancel early. If the subagent misunderstands the task, you find out when the result comes back.

### 2. Fan-Out: Spawn Agents and Wait for Results

The main agent spawns subagents and collects results using a `wait_agent` tool. Unlike the inline tool, spawning and collecting are separate steps.

- **`spawn_agent`**: Dispatches work and returns immediately with an ID.
- **`wait_agent`**: Blocks until one or more agents finish.

The model controls sequencing — it can spawn agents and call `wait_agent` right away (effectively synchronous), or interleave its own work first (e.g., spawn agents, read files, then wait).

**Use cases**: Multiple independent tasks that can run concurrently. The main agent does not need intermediate results from one subagent to start another.

**Limitations**: The model needs to correctly decide when to wait. A model that calls `wait_agent` immediately after every spawn gets no benefit over Pattern 1. The value depends on the model's ability to interleave its own work between spawn and wait. Results are collected in batch via `wait_agent`, which returns all completed agent outputs since the last call. Still fire-and-forget: no way to send follow-up instructions or course-correct mid-task to subagents.

### 3. Agent Pool: Persistent Agents with Messaging

The main agent spawns long-lived subagents and communicates with them through messages. Agents persist across interactions.

**Tool surface**: `spawn_agent`, `send_message`, `wait_agent`, `list_agents`, `kill_agent`.

Unlike Pattern 2, agents are **stateful and interactive**. The main agent can send follow-up instructions, check status, and coordinate work between agents. The main agent sends a message, gets a response, and sends another message to the same agent. The agent retains its full conversation history.

**Use cases**: Multi-step workflows where agents need to collaborate. The main agent routes information between specialists. Supports both sequential (one agent at a time) and parallel (multiple agents between waits) coordination.

**Limitations**: The main agent must track multiple agent states, decide when to send follow-ups vs wait, and route information correctly. Smaller models lose track of which agent has which context, or forget to call `kill_agent` when done. Frontier models might handle 2-4 agents okayish.

### 4. Teams: Agents Talk to Each Other

Agents message each other directly without going through the main agent. The main agent sets up the team, defines roles, and steps back. Agents coordinate among themselves using direct messaging or a shared mailbox.

**Tool surface**: All above + cross-agent `send_message`. Each agent gets `send_message` in its own tool set and can address other agents by name or path.

From the main agent's perspective, the conversation is short: it sets up the team, kicks off the planner, and waits for the final report. Everything else happens inside the agents' own conversations.

**Use cases**: Large tasks where the coordination logic exceeds what a single agent can manage step-by-step.

**Limitations**: Every agent in the team needs frontier-class model capabilities, not just the main agent. Each team member must independently decide when to message teammates, what to include, and when to report back. Models can message the wrong agent, forget to report completion, or get stuck in loops. Beyond model capability, there are infrastructure challenges: cycle detection (A waits on B, B waits on A), conflict resolution (two agents edit the same file), and shutdown coordination. Debugging is hard because message chains between agents are difficult to trace and failures cascade.

## Deep Analysis

### Choosing a Pattern

| Pattern | Tools | Main Agent Role | Agent Lifetime | Model Requirement |
|---------|-------|-----------------|----------------|-------------------|
| Inline Tool | `call_agent` | Caller | Single task | Any model that can call tools |
| Fan-Out | `spawn_agent`, `wait_agent` | Dispatcher | Single task | Model that reasons about when to wait |
| Agent Pool | `spawn`, `send`, `wait`, `list`, `kill` | Coordinator | Multi-turn | Model that tracks multi-agent state across turns |
| Teams | All above + cross-agent send_message | Supervisor | Persistent | Frontier models for every agent |

### Result Collection Across Patterns

- **Pattern 1**: Returns results inline as a tool response.
- **Pattern 2**: Batches results via `wait_agent`.
- **Pattern 3**: Delivers results incrementally (per-message via `wait_agent`).
- **Pattern 4**: Surfaces only what agents explicitly report back; everything else stays inside inter-agent conversations.

### Practical Guidance

- **Start with Pattern 1**. Most tasks that feel like they need a multi-agent system work fine with a well-prompted inline tool call.
- **Move to Pattern 2** for genuinely independent parallel work.
- **Move to Pattern 3** when agents need to collaborate across multiple steps.
- **Pattern 4** is for when coordination logic exceeds what a single agent can manage.

Each step up requires a more capable model. With a smaller or cheaper model, stay with Pattern 1 or 2.

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | **Title** | How Agents Manage Other Agents: Four Subagents Patterns in 2026 |
> | **Author** | Philipp Schmid |
> | **Publisher** | philschmid.de |
> | **URL** | https://www.philschmid.de/subagent-patterns-2026 |
> | **Published** | 2026-05-05 |
> | **Type** | Tutorial / pattern catalog |
> | **Ingested** | 2026-05-08 |

## Relationships

- **EXTENDS** [[inline-tool-subagent-pattern|Inline Tool: Subagent as a Function Call]] — Foundation pattern for subagent orchestration
- **RELATES TO** [[fan-out-subagent-pattern|Fan-Out: Spawn Agents and Wait for Results]] — First step up in orchestration complexity
- **RELATES TO** [[agent-pool-subagent-pattern|Agent Pool: Persistent Agents with Messaging]] — Multi-turn coordination with stateful agents
- **RELATES TO** [[teams-subagent-pattern|Teams: Agents Talk to Each Other]] — Full delegation to self-coordinating agent teams
- **ENABLES** [[multi-agent-systems|Multi-Agent Systems]] — Core patterns for scaling agent orchestration
- **RELATES TO** [[agent-orchestration-patterns|Agent Orchestration Patterns]] — Context for subagent patterns in broader orchestration landscape

## Key Takeaways

1. **Pattern selection is model-capability driven**: Pattern 1 works with any tool-capable model; Pattern 4 requires frontier models for every agent.
2. **Result collection strategy changes across patterns**: Inline (single response), Fan-Out (batch via wait_agent), Agent Pool (incremental per-message), Teams (explicit only).
3. **Debugging complexity increases with pattern sophistication**: Pattern 1 has single-threaded flow; Pattern 4 has distributed message chains that are difficult to trace.
4. **Persistence matters**: Pattern 3 and 4 use long-lived agents with state retention; Pattern 1 and 2 use fire-and-forget agents.
5. **Orchestration overhead grows**: Pattern 1 has zero overhead (tool call); Pattern 4 requires careful coordination logic.

## Implementation Guidance

Organizations building multi-agent systems should:
- Start with Pattern 1 and verify it's insufficient before moving to more complex patterns
- Profile model capabilities per pattern requirements (not all agents need frontier models)
- Implement robust error handling for agent coordination failures
- Use Pattern 3 or 4 only when coordination logic genuinely exceeds single-agent capacity
- Document agent responsibilities and messaging protocols explicitly
- Add monitoring and tracing for agent message chains in Pattern 4

## References

- Original article: https://www.philschmid.de/subagent-patterns-2026
