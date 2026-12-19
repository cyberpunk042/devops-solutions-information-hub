---
title: "Synthesis — Building Claude Code with Harness Engineering"
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: medium
created: 2026-12-19
updated: 2026-12-19
sources:
  - id: building-claude-code-harness-engineering
    type: article
    title: "Building Claude Code with Harness Engineering"
    author: Fareed Khan
    ingested: 2026-04-08
    file: raw/articles/building-claude-code-harness-engineering.md
    url: "https://levelup.gitconnected.com/building-claude-code-with-harness-engineering-d2e8c0da85f0"
    description: "Article combining Fareed Khan's harness-engineering patterns for Claude Code with research on the Chachamaru127 claude-code-harness community framework: a 5-verb workflow, a TypeScript guardrail engine with 13 rules, multi-agent execution, and the CLI-over-MCP integration trend."
tags:
  - harness-engineering
  - claude-code
  - guardrails
  - multi-agent
  - cli-over-mcp
  - agent-design
relationships:
  - verb: RELATES_TO
    targets:
      - "[[src-effective-harnesses-for-long-running-agents-anthropic|Effective harnesses for long-running agents]]"
      - "[[src-rethinking-ai-agents-the-rise-of-harness-engineering|Rethinking AI agents — the rise of harness engineering]]"
      - "[[src-meta-harness-end-to-end-optimization-of-model-harnesses|Meta-Harness end-to-end optimization]]"
  - verb: EXAMPLES
    targets:
      - "[[harness-engineering|Harness Engineering]]"
maturity: seed
---

# Synthesis — Building Claude Code with Harness Engineering

> [!info] Source Reference
> Fareed Khan, *Building Claude Code with Harness Engineering* (Level Up Coding), captured 2026-04-08. Synthesized together with the author's notes on the Chachamaru127 `claude-code-harness` GitHub project.

## Summary

The article defines **harness engineering** as building structured control systems around an LLM coding agent — not mere prompt engineering, but runtime guardrails, quality validation, and rerunnable verification that keep development on a defined path. It grounds the concept in two sources: Anthropic's own Claude Code architecture, and the community `claude-code-harness` framework that implements the same patterns.

## Key Insights

### Anthropic's Claude Code harness internals
- **Streaming agent loop**: a single-threaded master loop driving perception → reasoning → tool-execution cycles.
- **Permission-governed tool dispatch**: a typed registry mapping tool names to handlers with strict input schemas.
- **Context management layer**: keeps the model focused across arbitrarily long sessions.
- Commercial context: Claude Code crossed $1B annualized revenue within 6 months of launch.

### The claude-code-harness community framework
- **5-verb workflow**: `/harness-setup` (initialize rules + command surfaces) → `/harness-plan` (ideas into documented plans with acceptance criteria) → `/harness-work` (parallel workers with self-checks and review) → `/harness-review` (4-perspective analysis: security, performance, quality, accessibility) → `/harness-release` (CHANGELOG, version tags, GitHub Release).
- **TypeScript guardrail engine (13 rules, R01–R13)**: denial rules block `sudo`, `.git`/`.env` writes, force-push, and protected-branch pushes; query rules flag out-of-scope writes and destructive operations; security rules prevent `--no-verify` and direct main/master modification; post-execution rules warn against assertion tampering and `it.skip` patterns.
- **Advanced execution**: "Breezing" (Agent Teams) adds automated multi-agent runs with Planner + Critic roles; Codex Engine integration enables parallel implementation alongside Claude Code; `/harness-work all` is an experimental full loop (plan → implement → review → commit).

### CLI over MCP
The article reports the trend of **CLI + Skills over MCP** for tool integration: CLIs are more token-efficient (skills load only when relevant), produce fewer hallucinations, and cost less — a Playwright CLI-vs-MCP comparison found CLI cheaper and more accurate.

### Knowledge-base pattern
Rather than stuffing docs into context, use **NotebookLM as an external knowledge base**: the agent fetches from it only when needed, keeping context clean and staying grounded in provided sources.

## Why it matters

This is a compact, practitioner-level articulation of the same harness-engineering thesis the vault already tracks from Anthropic engineering and Meta-Harness research: durable agent behavior comes from the control plane around the model (loops, typed dispatch, guardrails, verification), not the model alone. Its distinctive contributions are the concrete 13-rule guardrail taxonomy and the explicit CLI-over-MCP economics.

## Limitations

Confidence is medium: the raw capture is a digest (47 lines) blending the article with project research, and several claims (revenue figure, benchmark comparisons) are reported second-hand without primary verification.
## Relationships

- [[src-effective-harnesses-for-long-running-agents-anthropic|Effective harnesses for long-running agents]] — RELATES_TO: both argue durable agent behavior comes from the control plane around the model; Anthropic's piece focuses on long-running session management, this one on guardrails and workflow verbs.
- [[src-rethinking-ai-agents-the-rise-of-harness-engineering|Rethinking AI agents — the rise of harness engineering]] — RELATES_TO: names the same industry trend (harness engineering) this article operationalizes for Claude Code.
- [[src-meta-harness-end-to-end-optimization-of-model-harnesses|Meta-Harness end-to-end optimization]] — RELATES_TO: the 5-verb workflow and guardrail engine are hand-designed cases of what Meta-Harness seeks to optimize automatically.
- [[harness-engineering|Harness Engineering]] — EXAMPLES: this source is a worked example of the harness-engineering pattern for coding agents.
