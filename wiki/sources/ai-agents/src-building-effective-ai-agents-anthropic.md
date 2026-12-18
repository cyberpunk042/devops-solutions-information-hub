---
title: "Synthesis — Building Effective AI Agents — Anthropic Engineering"
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
maturity: seed
created: 2026-12-18
updated: 2026-12-18
sources:
  - id: building-effective-ai-agents-anthropic
    type: article
    title: "Building Effective AI Agents — Anthropic Engineering Blog"
    author: "Erik S., Barry Zhang"
    ingested: 2026-04-15
    published: 2024-12-19
    file: raw/articles/building-effective-ai-agents-anthropic.md
    url: "https://www.anthropic.com/engineering/building-effective-agents"
    description: "Anthropic engineering post distilling production experience from dozens of LLM-agent builds: simple composable patterns beat complex frameworks. Defines workflows vs agents, a taxonomy of building-block and workflow patterns (augmented LLM, prompt chaining, routing, parallelization, orchestrator-workers, evaluator-optimizer, autonomous agents), when to use each, and how to prompt-engineer agent-computer interfaces."
tags:
  - agent-design
  - workflows
  - orchestration
  - tool-design
  - agent-computer-interface
  - Anthropic
relationships:
  - verb: complements
    targets:
      - Meta-Harness
      - Effective harnesses for long-running agents
  - verb: enables
    targets:
      - Claude Agent SDK
      - Agent Orchestration Patterns
---

# Building Effective AI Agents (Anthropic Engineering)

> [!info] Source Reference
>
> | Attribute | Value |
> |-----------|-------|
> | Title | Building Effective AI Agents |
> | Authors | Erik S., Barry Zhang |
> | Published | 2024-12-19 |
> | URL | https://www.anthropic.com/engineering/building-effective-agents |
> | File | raw/articles/building-effective-ai-agents-anthropic.md |

## Summary

Anthropic's foundational engineering post on agent design, written after working with dozens of teams building LLM agents across industries. Its central finding: **the most successful implementations use simple, composable patterns rather than complex frameworks**. The post establishes an architectural distinction between **workflows** (LLMs and tools orchestrated through predefined code paths — predictable, consistent) and **agents** (LLMs that dynamically direct their own processes and tool usage — flexible, model-driven), and recommends finding the simplest solution possible, adding agentic complexity only when it demonstrably improves outcomes.

The taxonomy progresses from the foundational building block (the **augmented LLM** — retrieval, tools, memory) through five composable workflow patterns (prompt chaining, routing, parallelization, orchestrator-workers, evaluator-optimizer) up to fully autonomous agents. Each pattern ships with concrete "when to use" criteria and production examples. Appendix 1 covers the two domains where customers find the most agent value (customer support and coding agents); Appendix 2 is a treatise on **prompt-engineering your tools** and building a good **agent-computer interface (ACI)**.

## Key Insights

1. **Simplicity is the winning strategy** — Frameworks (Claude Agent SDK, Strands, Rivet, Vellum) speed up starting but obscure underlying prompts/responses and tempt over-complexity. Anthropic's advice: start by using LLM APIs directly; if you use a framework, understand the code under the hood — incorrect assumptions about what's under the hood are a common source of customer error.

2. **Workflows vs agents is the key architectural decision** — Workflows offer predictability for well-defined tasks; agents fit open-ended problems where the number of steps can't be predicted and you can't hardcode a fixed path. Agentic systems trade latency and cost for task performance — often a single optimized LLM call with retrieval and in-context examples is enough.

3. **Five composable workflow patterns cover most production needs**:
   - **Prompt chaining** — decompose into fixed sequential steps with programmatic gates between them; trades latency for accuracy (e.g., outline → check → write).
   - **Routing** — classify input and direct to specialized downstream prompts/tools; enables cost optimization (easy queries to small models, hard ones to capable models).
   - **Parallelization** — *sectioning* (independent subtasks in parallel, e.g., guardrail model separate from response model) or *voting* (same task repeatedly for diverse outputs, e.g., multi-prompt code vulnerability review).
   - **Orchestrator-workers** — a central LLM dynamically decomposes and delegates; key difference from parallelization is that subtasks are *not* pre-defined (e.g., multi-file coding changes, multi-source search).
   - **Evaluator-optimizer** — one LLM generates while another evaluates in a loop; fits when clear evaluation criteria exist and iterative refinement measurably improves the output (e.g., literary translation, deep search).

4. **Agents are just LLMs using tools in a loop** — Implementation is "often straightforward": an LLM using tools based on environmental feedback, until task completion or a stopping condition (e.g., max iterations). Ground truth from the environment (tool results, code execution) at each step is crucial; pause for human feedback at checkpoints or blockers. Autonomy brings higher cost and compounding-error risk — sandboxed testing plus guardrails are mandatory.

5. **Tool design deserves the same engineering effort as prompting** — > [!tip] Most important insight: Anthropic spent *more time optimizing their tools than the overall prompt* while building their SWE-bench agent. Rule of thumb: invest in the ACI (agent-computer interface) as much as vendors historically invested in HCI.

6. **ACI principles** — Keep tool formats close to what the model has seen naturally in internet text; avoid formatting overhead (diffs requiring line counts, JSON code with escaped newlines); give the model room to "think" before writing itself into a corner; include example usage, edge cases, input requirements, and clear boundaries between similar tools; **poka-yoke** the tools — e.g., requiring absolute filepaths eliminated a whole class of agent errors instantly.

7. **Two proven agent domains** — Customer support (conversational flow + tools for customer data/refunds/tickets; success measurable via resolutions — some companies price per successful resolution) and coding agents (solutions verifiable by automated tests, objective quality measurement, well-defined problem space; agents now solve real GitHub issues in SWE-bench Verified from the PR description alone, though human review remains crucial).

> [!warning] Compounding errors and cost — Autonomous agents operate for many turns and you "must have some level of trust in its decision-making." Anthropic's guard: extensive testing in sandboxed environments before production deployment.

## Deep Analysis Notes

The post is explicitly anti-precriptive: "These building blocks aren't prescriptive. They're common patterns that developers can shape and combine to fit different use cases." Its three core principles for building agents:

1. **Maintain simplicity** in agent design.
2. **Prioritize transparency** — explicitly show the agent's planning steps.
3. **Craft the ACI carefully** through thorough tool documentation and testing.

And the closing stance on frameworks: they help you get started quickly, "but don't hesitate to reduce abstraction layers and build with basic components as you move to production."

## Relationships

- [[Building Effective AI Agents (Anthropic)]] — the pattern-taxonomy concept page for this source (same material, elevated to a `pattern` page)
- [[Meta-Harness]] — this post's "agents as LLMs-in-a-loop with good tools" view complements harness-optimization research
- [[Effective harnesses for long-running agents]] — Anthropic's later post on the session/harness layer; the composable patterns here are the building blocks that harness manages across context windows
- [[Claude Agent SDK]] — one of the named frameworks; Anthropic recommends using LLM APIs directly first anyway
- [[Agent Orchestration Patterns]] — the workflow taxonomy (chaining/routing/parallelization/orchestrator/evaluator) feeds orchestration design

## Future work

- Whether the "start with APIs directly, shed framework abstractions in production" advice holds for the 2026 agent-stack ecosystem (OpenClaw, OpenFleet, multi-agent runtimes) or whether mature frameworks now internalize the abstractions safely.
- Testing the ACI/poka-yoke guidance (absolute paths, format choice) against local sovereign-model tool dispatch loops.