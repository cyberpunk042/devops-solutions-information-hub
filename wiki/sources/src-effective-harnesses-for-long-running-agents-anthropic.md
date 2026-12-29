---
title: "Synthesis — Effective harnesses for long-running agents — Anthropic Engineering"
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
maturity: seed
created: 2026-04-15
updated: 2026-04-15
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
  - verb: enables
    targets:
      - Claude Agent SDK
      - Long-Context Engineering
      - Agent Skills
  - verb: complements
    targets:
      - Meta-Harness
      - Recursive Language Models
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

## Relationships

- [[wikilink:ai-agents]] — This page belongs to the AI agents domain
- [[wikilink:agent-design-patterns]] — Contains patterns for building reliable, multi-session agents
- [[wikilink:long-context-reasoning]] — Addresses challenges of working across limited context windows
- [[wikilink:claude-agent-sdk]] — The harness described here is used in the Claude Agent SDK

## Future work

Open questions include:
- Whether a single general-purpose coding agent or a multi-agent architecture (testing, QA, cleanup specialists) performs better
- Generalizing these lessons beyond full-stack web apps to scientific research or financial modeling

## Acknowledgements

Authored by Justin Young, with contributions from multiple Anthropic teams including code RL and Claude Code.

## Backlinks

[[src-firecrawl-firecrawl|Synthesis — Firecrawl (firecrawl/firecrawl): Web Data API for AI Agents]]
