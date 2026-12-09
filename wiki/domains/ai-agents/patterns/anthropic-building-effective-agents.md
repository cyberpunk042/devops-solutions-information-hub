---
title: "Building Effective AI Agents (Anthropic)"
aliases:
  - "Building Effective AI Agents"
  - "Anthropic Agent Patterns"
type: pattern
layer: 2
maturity: growing
domain: ai-agents
status: synthesized
confidence: high
created: 2026-12-06
updated: 2026-12-06
sources:
  - id: src-building-effective-ai-agents-anthropic
    type: article
    url: "https://www.anthropic.com/engineering/building-effective-agents"
    file: raw/articles/building-effective-ai-agents-anthropic.md
    title: "Building Effective AI Agents \ Anthropic"
    ingested: 2026-04-15
    authors: ["Erik S.", "Barry Zhang"]
    published: "2024-12-19"
tags: [agents, workflows, patterns, Anthropic, augmentation, tools, memory, prompt-chaining, routing, parallelization, orchestrator-workers, evaluator-optimizer]
---

# Building Effective AI Agents (Anthropic)

> [!info] Reference Card
>
> | Aspect | Details |
> |--------|---------|
> | Source | [Anthropic Engineering](https://www.anthropic.com/engineering/building-effective-agents) |
> | Published | 2024-12-19 |
> | Authors | Erik S., Barry Zhang |
> | Focus | Agentic system patterns for LLMs |
> | Key Insight | Simplicity wins: composable patterns beat complex frameworks |

## Summary

Anthropic's "Building Effective AI Agents" distills years of hands-on experience building and observing LLM agents across dozens of production deployments. The central thesis is that **the most successful implementations use simple, composable patterns rather than complex frameworks**. The article distinguishes between workflows (predefined code paths) and agents (LLM-driven dynamic processes), then provides a taxonomy of six agentic patterns that progress from simple to complex: augmented LLM (foundation), prompt chaining, routing, parallelization, orchestrator-workers, and autonomous agents. Each pattern is accompanied by concrete use cases, implementation guidance, and clear guidance on when to use (or avoid) each approach. The article also covers tool prompt engineering as a critical component of agent success and outlines three core principles for building effective agents: maintain simplicity, prioritize transparency, and carefully craft your agent-computer interface (ACI).

## Pattern Description

The article defines agentic systems as either **workflows** (LLMs and tools orchestrated through predefined code paths) or **agents** (LLMs dynamically directing their own processes and tool usage, maintaining control over how they accomplish tasks). The six patterns progress from simple to complex:

1. **Augmented LLM** — Single LLM enhanced with retrieval, tools, and memory. The foundational building block.
2. **Prompt Chaining** — Task decomposed into fixed subtasks; each LLM call processes previous output with programmatic gates.
3. **Routing** — Input classification directs to specialized followup task.
4. **Parallelization** — Multiple LLM calls run simultaneously; outputs aggregated via sectioning (independent subtasks) or voting (multiple perspectives).
5. **Orchestrator-Workers** — Central LLM dynamically breaks down tasks, delegates to worker LLMs, synthesizes results (flexible, subtasks not pre-defined).
6. **Autonomous Agent** — LLM plans and operates independently, pausing for human feedback at checkpoints.

The article also emphasizes three core principles: maintain simplicity, prioritize transparency, and craft your agent-computer interface (ACI) through thorough tool documentation and testing.

## Instances

| Instance | Description | Use Case |
|----------|-------------|----------|
| **Claude Code** | Anthropic's official CLI coding agent implementing agentic patterns | Multi-file editing, SWE-bench task resolution |
| **Computer use reference implementation** | Claude using a computer to accomplish tasks with feedback loops | Autonomous task completion with GUI interaction |
| **Customer support agent** | Chatbot with tool integration for data retrieval and actions | Issue resolution with refund/ticket management |
| **SWE-bench agent** | Solves GitHub issues from PR descriptions alone | Real-world coding task automation |
| **Multi-agent team (orchestrator + workers)** | Central orchestrator delegates to specialized workers | Complex multi-file code changes |

## When To Apply

> [!tip] Apply these patterns when:
>
> - **Augmented LLM**: Simple queries, basic automation, or when single LLM calls + retrieval suffice
> - **Prompt Chaining**: Tasks with clear sequential stages (outline → write → translate)
> - **Routing**: Complex tasks with distinct categories (e.g., customer query types)
> - **Parallelization**: Speed improvement via parallel subtasks or multi-perspective validation (e.g., guardrails, evals)
> - **Orchestrator-Workers**: Complex tasks where subtasks are unpredictable (e.g., multi-file coding changes)
> - **Autonomous Agent**: Open-ended problems with unknown step count, where LLM operates for many turns

The key question: "When more complexity is warranted, workflows offer predictability and consistency for well-defined tasks, whereas agents are the better option when flexibility and model-driven decision-making are needed at scale."

## When Not To

> [!warning] Avoid these patterns when:
>
> - **Augmented LLM**: Tasks requiring multi-step reasoning or tool orchestration beyond single-call capability
> - **Prompt Chaining**: Tasks where step order must adapt dynamically based on intermediate results (not fixed subtasks)
> - **Routing**: Tasks where categories overlap significantly or classification is ambiguous
> - **Parallelization**: Tasks where later steps critically depend on earlier step results
> - **Orchestrator-Workers**: Simple tasks where overhead outweighs benefit, or when strict workflow control is required
> - **Autonomous Agent**: Tasks requiring immediate deterministic output or where untrusted LLM decisions pose risk

> [!bug]- Framework caution: Avoid complex frameworks unless you understand the underlying code — they create abstraction layers that obscure prompts and responses, making debugging harder.

## Relationships

- [[Anthropic Agent Patterns]] — broader collection of agent-related concepts
- [[Design.md Pattern]] — parallel pattern for UI consistency
- [[Claude Code]] — reference implementation of agentic coding

## Open Questions

> [!question] (Requires: further research)
>
> - How does the cost/benefit analysis change for multi-agent teams (e.g., orchestrator + 5 workers + evaluator) vs single-agent approaches?
> - What are the empirically measured latency and cost thresholds where orchestrator-workers becomes preferable to prompt chaining?
> - How do guardrail requirements change as agent autonomy increases? What are the minimum guardrail patterns for production agents?

## Deep Analysis

### Workflow vs Agent Architecture Distinction

Anthropic draws an important architectural distinction between workflows and agents:

**Workflows** are systems where LLMs and tools are orchestrated through predefined code paths. They offer predictability and consistency for well-defined tasks but lack flexibility for unexpected intermediate results.

**Agents** are systems where LLMs dynamically direct their own processes and tool usage, maintaining control over how they accomplish tasks. They offer flexibility and model-driven decision-making at scale but trade latency and cost for better task performance.

The key question when choosing between them: "When more complexity is warranted, workflows offer predictability and consistency for well-defined tasks, whereas agents are the better option when flexibility and model-driven decision-making are needed at scale."

### Tool Specification Quality Determines Agent Success

The article emphasizes that tool definitions deserve as much prompt engineering attention as overall prompts. A good tool definition often includes:

- Example usage
- Edge cases
- Input format requirements
- Clear boundaries from other tools

The authors spent more time optimizing tools than the overall prompt when building their agent for SWE-bench. One concrete example: they found that models would make mistakes with tools using relative filepaths after moving out of the root directory. The fix was to change the tool to always require absolute filepaths—after which the model used this method flawlessly.

### Framework Abstraction Tradeoffs

While frameworks (Claude Agent SDK, Strands Agents SDK, Rivet, Vellum) simplify low-level tasks, they create abstraction layers that can obscure underlying prompts and responses. This is the most common source of customer error.

**Recommendation:** Developers should start with LLM APIs directly—many patterns can be implemented in a few lines of code. If using a framework, ensure you understand what's under the hood.

### Three Core Principles Summarized

1. **Maintain simplicity in design** — Many applications work well with single LLM calls + retrieval. Don't add complexity unless simpler approaches fail.

2. **Prioritize transparency** — Show the agent's planning steps explicitly. Understand what frameworks do under the hood.

3. **Craft your agent-computer interface (ACI)** — Design tools with the same care as human-computer interfaces (HCI). Include examples, edge cases, and poka-yoke design.

### When Agents Provide the Most Value

Agents add the most value for tasks that:
- Require both conversation and action
- Have clear success criteria
- Enable feedback loops
- Integrate meaningful human oversight

Two particularly promising applications:
1. **Customer support** — Combines chatbot interfaces with tool integration for pulling data and taking actions, with success measured by user-defined resolutions.
2. **Coding agents** — Verifiable through automated tests, iterative via test results, well-defined problem space, objectively measurable output quality.
