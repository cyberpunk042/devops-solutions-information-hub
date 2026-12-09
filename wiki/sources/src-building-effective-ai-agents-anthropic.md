---
title: "Synthesis: Building Effective AI Agents (Anthropic)"
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
maturity: seed
created: 2026-12-06
updated: 2026-12-06
sources:
  - id: anthropic-building-effective-agents
    type: article
    url: "https://www.anthropic.com/engineering/building-effective-agents"
    ingested: 2026-04-15
tags:
  - ai-agents
  - llm-patterns
  - workflow-patterns
  - anthropic
  - orchestration
  - tool-use
layer: 1
---

# Synthesis: Building Effective AI Agents (Anthropic)

## Summary

Anthropic's engineering team distills lessons from dozens of customer deployments and internal agent building into a practical taxonomy of six agentic workflow patterns and best practices for tool design. The core thesis: successful agents use simple, composable patterns—not complex frameworks. Start with LLM APIs directly; add frameworks only after understanding their abstraction layer.

> [!info] Source Reference
> | Attribute | Value |
> |-----------|-------|
> | Source | `anthropic.com/engineering/building-effective-agents` |
> | Author | Erik S., Barry Zhang |
> | Date | 2024-12-19 |
> | Type | engineering blog |
> | Ingested | 2026-04-15 |

## Key Insights

> [!abstract] Architectural distinction: workflows vs agents
> Workflows orchestrate LLMs and tools through **predefined code paths**. Agents let the LLM **dynamically direct** its own process and tool usage, maintaining control over how tasks are accomplished.

1. **Augmented LLM is the foundational building block**
   - LLMs with retrieval, tools, and memory
   - Modern models actively select queries, tools, and retention strategy
   - Recommended implementation: Model Context Protocol (MCP) for third-party tool integration

2. **Six workflow patterns, from simple to complex**

   | Pattern | When to use | Example |
   |---------|-------------|---------|
   | **Prompt chaining** | Task cleanly decomposes into fixed subtasks | Generate marketing copy → translate; outline → verify criteria → write |
   | **Routing** | Distinct categories benefit from specialized prompts | Customer service queries → refund/technical/general; easy questions → Haiku, hard → Sonnet |
   | **Parallelization** | Subtasks run independently or multiple perspectives needed | Guardrails (one instance processes, another screens); evals (different aspects) |
   | **Orchestrator-workers** | Subtasks aren't predictable upfront | Coding (unknown files/changes); multi-source search |
   | **Evaluator-optimizer** | Clear evaluation criteria + iterative refinement helps | Literary translation; complex search needing multiple rounds |
   | **Autonomous agents** | Open-ended problems, many steps, dynamic tool usage | SWE-bench coding agent; Claude computer-use reference |

3. **When *not* to use agents**
   - Agentic systems trade latency and cost for better performance
   - For many apps, optimizing single LLM calls with retrieval and in-context examples is enough
   - Start simple; add multi-step agentic systems only when simpler solutions fall short

4. **Framework guidance**
   - Frameworks (Claude Agent SDK, AWS Strands, Rivet, Vellum) simplify low-level tasks
   - They often add abstraction layers that obscure prompts and responses, making debugging harder
   - Recommended path:
     1. Start with LLM APIs directly (patterns implemented in a few lines)
     2. If using a framework, understand the underlying code
     3. Incorrect assumptions about what's under the hood are a common source of errors

5. **Tool design best practices (Agent–Computer Interface)**
   - Spend as much effort on ACI as on HCI
   - Put yourself in the model's shoes: is it obvious how to use this tool?
   - Include example usage, edge cases, input format requirements, clear boundaries
   - Test how the model uses your tools in a workbench
   - Poka-yoke your tools: change arguments to make mistakes harder
   - Example fix: require absolute file paths instead of relative paths (fixed model mistakes after root directory moves)

6. **Two particularly promising applications**
   - **Customer support**: Chatbot interface + tool integration (customer data, order history, knowledge base) + programmatically actions (refunds, ticket updates); success measured by user-defined resolutions
   - **Coding agents**: Verifiable through automated tests; iterate using test results as feedback; SWE-bench Verified benchmark solved via pull request description alone; human review still required for broader system alignment

## Design Principles

> [!quote] Three core principles for agent success (per Anthropic)
> 1. **Maintain simplicity** in agent design
> 2. **Prioritize transparency** by explicitly showing the agent's planning steps
> 3. **Craft your Agent–Computer Interface (ACI)** through thorough tool documentation and testing

## Operational Scaffold Notes for root-ghostproxy

- **Pattern selection**: For M005 inline IPS topology work, start with **prompt chaining** (fixed pipeline: detect → analyze → recommend) and **parallelization** (multiple rule sets reviewed independently). Add orchestrator-workers only if unpredictable file changes are required.
- **Tool design**: For Suricata configuration management, require absolute paths (`suricata.yaml` is in `/etc/suricata/`) and provide explicit diff vs full-file edit examples to guide the model.
- **Frameworks**: Claude Code's built-in agent loop already implements a workable agent pattern; extend via skills (SKILL.md) rather than external SDKs.
- **Guardrails**: Use **Evaluator-optimizer** for high-stakes changes (IPS rule injection, af-packet config), where one LLM proposes, another evaluates against the SDD spec before applying.

## Open Questions (ingestion-level, not module-level)

- **Agent–Computer Interface spec**: How to structure tool definitions in the SDD workflow to ensure models can reliably produce diffs vs full-file edits?
- **Multi-stage synthesis**: How to chain prompt stages where later stages review earlier outputs against the SDD spec (Evaluator-optimizer)?
- **Inline IPS workflow pattern**: Does the inline bridge topology (two af-packet peers) map to a single agent or multiple coordinated agents (orchestrator-workers)?
- **Claude Code integration**: Which of these six patterns does Claude Code's built-in agent loop actually implement? Is it a hybrid?

## Relationships

- BUILDS ON: [[claude-code|Claude Code]] — the agent runtime powering the entire ecosystem
- BUILDS ON: [[harness-engineering|Harness Engineering]] — 13 guardrail rules and enforcement levels for autonomous agents
- BUILDS ON: [[spec-driven-development|Spec-Driven Development]] — spec-first workflow converging with Anthropic's "predictable outputs" theme
- BUILDS ON: [[per-role-command-architecture|Per-Role Command Architecture]] — role-specific commands align with Anthropic's "specialized prompts" recommendation
- USED BY: [[root-ghostproxy-m005-first-specialized-feature-module|M005 — First specialized feature module]]
- USED BY: [[src-polarproxy|PolarProxy synthesis]] — inline bridge topology decision informed by workflow pattern choice
- RELATES TO: [[declarative-agent-programming-spectrum-five-layers-spec-skill-context-hook-harness-unified-and-integration-matrix-across-tools|Declarative Agent Programming Spectrum]] — 5-layer unified architecture maps to Anthropic's building blocks

## Backlinks

[[claude-code|Claude Code]]
[[harness-engineering|Harness Engineering]]
[[spec-driven-development|Spec-Driven Development]]
[[per-role-command-architecture|Per-Role Command Architecture]]
[[M005 — First specialized feature module]]
[[PolarProxy synthesis]]
[[Declarative Agent Programming Spectrum]]
