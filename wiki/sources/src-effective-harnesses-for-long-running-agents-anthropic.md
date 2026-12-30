---
title: "Synthesis — Effective harnesses for long-running agents — Anthropic Engineering"
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
maturity: seed
created: 2026-04-15
updated: 2026-12-30
sources:
  - id: effective-harnesses-for-long-running-agents-anthropic
    type: article
    title: "Effective harnesses for long-running agents — Anthropic Engineering Blog"
    author: Justin Young
    ingested: 2026-04-15
    file: raw/articles/effective-harnesses-for-long-running-agents-anthropic.md
    url: "https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents"
    description: "Engineering blog describing a two-part harness for long-running AI agents: an initializer agent that sets up environment scaffolding, and a coding agent that makes incremental progress across context windows while leaving clear artifacts for the next session."
tags:
  - agent-design
  - long-context
  - session-management
  - incremental-progress
  - environment-scaffolding
relationships:
  - verb: ENABLES
    targets:
      - "[[harness-engineering|Harness Engineering]]"
  - verb: COMPLEMENTS
    targets:
      - "[[src-building-claude-code-harness-engineering|Synthesis — Claude Code Harness Engineering]]"
  - verb: RELATES TO
    targets:
      - "[[agent-orchestration-patterns|Agent Orchestration Patterns]]"
      - "[[claude-code-context-management|Claude Code Context Management]]"
---

# Effective harnesses for long-running agents

> [!info] Source Reference
>
> | Attribute | Value |
> |-----------|-------|
> | Title | Effective harnesses for long-running agents |
> | Author | Justin Young |
> | Date | 2025-11-26 |
> | URL | https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents |
> | File | raw/articles/effective-harnesses-for-long-running-agents-anthropic.md |

## Summary

As AI agents become more capable, developers increasingly ask them to work across many context windows—tasks spanning hours or even days. The core challenge is that each new session begins with no memory of prior work, akin to engineers working in shifts without handoff. Anthropic developed a two-fold solution: an **initializer agent** that sets up the environment on the first run, and a **coding agent** that makes incremental progress in each session while leaving clear artifacts for the next.

This research led to the harness pattern used in the Claude Agent SDK for reliable long-horizon autonomous software engineering.

## Key Insights

1. **Environment scaffolding is critical** — A feature list in JSON format, an `init.sh` script, and a `claude-progress.txt` file allow subsequent agent sessions to understand the project state and continue where the previous session left off.

2. **Incremental progress beats one-shot attempts** — By prompting each coding agent to work on a single feature and commit the changes, the system avoids context exhaustion and makes progress traceable.

3. **End-to-end testing is non-negotiable** — Agents need explicit prompting and tools (e.g., Puppeteer MCP) to test features as a human user would, rather than relying solely on unit tests.

4. **Session onboarding matters** — Each coding agent should run a basic verification script before starting new work to catch undocumented bugs introduced by previous sessions.

> [!note] Layered update — 2026-12-30 (evolution-agent, cross-link closure)
> The relationship list below previously used placeholder `[[wikilink:...]]` targets that matched no pages in this vault. Per the hub's cross-link doctrine they are replaced with real vault links (adding ≠ discarding — the placeholder intent is preserved in each annotation). The source's own subject (the Claude Agent SDK harness) has no dedicated page; that is recorded, not invented.

## Relationships

- FEEDS INTO: [[harness-engineering|Harness Engineering]] — the initializer-agent + coding-agent two-part pattern is the long-running-agent evidence underpinning the page's convergence thesis; the page's own 2026-12-23 dated update predates this link
- RELATES TO: [[agent-orchestration-patterns|Agent Orchestration Patterns]] — the JSON feature-list + progress-file handoff is a concrete cross-session orchestration artifact; the "declaring victory too early" failure mode is the orchestration anti-pattern the patterns page names structurally
- RELATES TO: [[claude-code-context-management|Claude Code Context Management]] — "compaction isn't sufficient" is direct evidence for the context-management page's claim that context control, not window size, is the productivity lever
- RELATES TO: [[src-building-claude-code-harness-engineering|Synthesis — Claude Code Harness Engineering]] — sibling harness synthesis: this source covers long-running session management, that one covers guardrails and workflow verbs; both argue durable agent behavior comes from the control plane around the model

## Future work

Open questions include:
- Whether a single general-purpose coding agent or a multi-agent architecture (testing, QA, cleanup specialists) performs better
- Generalizing these lessons beyond full-stack web apps to scientific research or financial modeling

## Acknowledgements

Authored by Justin Young, with contributions from multiple Anthropic teams including code RL and Claude Code.

## Backlinks

[[harness-engineering|Harness Engineering]]
[[agent-orchestration-patterns|Agent Orchestration Patterns]]
[[claude-code-context-management|Claude Code Context Management]]
[[src-harness-engineering|Synthesis — Claude Code Harness Engineering]]
[[src-firecrawl-firecrawl|Synthesis — Firecrawl (firecrawl/firecrawl): Web Data API for AI Agents]]
