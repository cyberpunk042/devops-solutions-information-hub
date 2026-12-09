---
title: "Synthesis — Building Claude Code with Harness Engineering"
type: source-synthesis
domain: agent-systems
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-05
updated: 2026-12-05
sources:
  - id: gitconnected-building-claude-code-harness-engineering
    type: article
    url: https://levelup.gitconnected.com/building-claude-code-with-harness-engineering-d2e8c0da85f0
    file: raw/articles/building-claude-code-harness-engineering.md
    description: "InfoWorld guide outlining harness engineering patterns for Claude Code. Covers streaming agent loop, permission-governed tool dispatch, context management, and CLI over MCP for tool integration."
    author: Fareed Khan
    published: 2026-04-08
    ingested: 2026-04-08
tags: [claude-code, harness-engineering, agent-systems, cli-tools, mcp, tool-integration, 2026, source-synthesis]
---

# Synthesis — Building Claude Code with Harness Engineering

## Summary

This article presents **harness engineering** as a discipline for building structured control systems around LLM coding agents. Not merely prompt engineering, harness engineering encompasses runtime guardrails, quality validation, and rerunnable verification to keep development on a defined path. The article combines anthropic engineering practices with community implementations (Chachamaru127 project) to outline a 5-verb workflow, TypeScript-based guardrail engine (13 rules), and key architectural insights including CLI over MCP for tool integration and NotebookLM for external knowledge grounding.

## Key Insights

### 1. Core Harness Components (Anthropic Engineering)

The article identifies four essential components of the Claude Code harness:

- **Streaming agent loop** — single-threaded master loop driving perception → reasoning → tool execution cycles
- **Permission-governed tool dispatch** — typed registry mapping tool names to handlers with strict input schemas
- **Context management layer** — keeps model focused across arbitrarily long sessions
- **Quality validation and rerunnable verification** — runtime guardrails ensuring development stays on path

### 2. CLI over MCP for Tool Integration

The article references a clear trend toward CLI+Skills over MCP for tool integration:

- CLI is more token-efficient (skills only load when relevant)
- Produces fewer hallucinations
- Costs less
- Playwright CLI vs MCP comparison showed CLI was cheaper and more accurate

### 3. External Knowledge Base Pattern

Using NotebookLM as an external knowledge base instead of stuffing docs into context:

- Claude fetches from NotebookLM only when needed
- Keeps context clean
- Sources grounded — only uses what you provided

## 5-Verb Workflow (Chachamaru127 Project)

The community implementation defines a structured 5-verb workflow:

1. **`/harness-setup`** — initialize project with rules and command surfaces
2. **`/harness-plan`** — convert ideas to documented plans with acceptance criteria
3. **`/harness-work`** — implement via parallel workers with self-checks and review
4. **`/harness-review`** — 4-perspective analysis (security, performance, quality, accessibility)
5. **`/harness-release`** — package into CHANGELOG, version tags, GitHub Release

## TypeScript Guardrail Engine (13 Rules R01-R13)

The Chachamaru127 project implements guardrails via 13 TypeScript rules:

### Denial Rules
- Block `sudo`, `.git/.env` writes, force-push, protected-branch pushes

### Query Rules
- Flag writes outside project scope
- Flag destructive operations

### Security Rules
- Prevent `--no-verify`
- Prevent direct main/master modifications

### Post-execution
- Warn against assertion tampering
- Warn against `it.skip` patterns

## Advanced Execution

### Breezing (Agent Teams)

Automated multi-agent with Planner + Critic roles.

### Codex Engine Integration

Parallel implementation alongside Claude Code.

### /harness-work all

Experimental full loop (plan → implement → review → commit).

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | **Title** | Building Claude Code with Harness Engineering |
> | **Author** | Fareed Khan |
> | **Publisher** | LevelUp GitConnected |
> | **URL** | https://levelup.gitconnected.com/building-claude-code-with-harness-engineering-d2e8c0da85f0 |
> | **Published** | 2026-04-08 |
> | **Type** | Technical guide |
> | **Ingested** | 2026-04-08 |

## Key Concepts

### Harness Engineering

The practice of building structured control systems around an LLM coding agent. Not just prompt engineering — runtime guardrails, quality validation, and rerunnable verification that keep development on a defined path.

## Relationships

- **ENABLES** [[claude-code]] — Provides structured control framework for Claude Code
- **SOURCES** [[agent-systems]] — Core patterns for LLM agent infrastructure
- **SOURCES** [[cli-tools]] — CLI over MCP tool integration guidance
- **RELATED** [[harness-engineering-patterns]] — Broader pattern collection
- **RELATED** [[external-knowledge-base]] — NotebookLM knowledge grounding pattern

## Key Takeaways

1. **Harness engineering ≠ prompt engineering** — runtime guardrails and quality validation are essential
2. **CLI over MCP** — more token-efficient, fewer hallucinations, lower cost
3. **External knowledge** — NotebookLM as groundable external knowledge base instead of context stuffing
4. **Structured workflow** — 5-verb workflow provides clear development lifecycle boundaries
5. **Guardrail automation** — TypeScript-based rule engine enforces safety and quality at runtime

## Implementation Guidance

Organizations should:

- Adopt the 5-verb workflow for consistent development cadence
- Implement TypeScript guardrail rules (R01-R13) for automated safety
- Prefer CLI tools over MCP for tool integration
- Use NotebookLM for external, groundable knowledge access
- Implement 4-perspective review (security, performance, quality, accessibility)

## References

- Original article: https://levelup.gitconnected.com/building-claude-code-with-harness-engineering-d2e8c0da85f0
- Chachamaru127 project: https://github.com/Chachamaru127/claude-code-harness (referenced)

---

*Ingested from Building Claude Code with Harness Engineering, 2026-04-08*
