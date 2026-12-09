---
title: "Synthesis — Effective harnesses for long-running agents"
aliases:
  - "Synthesis — Effective harnesses for long-running agents"
  - "Effective harnesses for long-running agents"
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
maturity: seed
created: 2026-12-06
updated: 2026-12-06
sources:
  - id: effective-harnesses-long-running-agents-anthropic
    type: article
    url: https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents
    file: raw/articles/effective-harnesses-for-long-running-agents-anthropic.md
    description: "Anthropic engineering post describing a two-part solution for enabling Claude agents to make incremental progress across many context windows: an initializer agent that sets up the environment and a coding agent that makes incremental progress, leaving structured artifacts for the next session."
    authors:
      - Justin Young
    published: 2025-11-26
    ingested: 2026-04-15
    institutions:
      - Anthropic
tags:
  - agent-harnesses
  - long-running-agents
  - context-windows
  - incremental-progress
  - claude-agent-sdk
  - ai-agents
  - 2025
---

# Synthesis — Effective harnesses for long-running agents

## Summary

Anthropic's engineering team identified that out-of-the-box, even frontier coding models like Opus 4.5 running on the Claude Agent SDK fail to build production-quality web apps when given only high-level prompts, due to two failure patterns:

1. **One-shot tendency**: Attempting to implement an entire app in one session, exhausting context and leaving the next session with half-implemented, undocumented features.
2. **Premature completion**: Later sessions declare the job done after seeing progress has been made, without verifying end-to-end functionality.

The solution is a two-part harness:

- **Initializer agent** (first session): Sets up the environment: an `init.sh` script, a `claude-progress.txt` log, and an initial git commit.
- **Coding agent** (subsequent sessions): Makes incremental progress on one feature at a time, commits with descriptive messages, updates the progress file, and verifies the app still runs before starting.

The key insight is that agents need **structured artifacts** (feature list in JSON, progress log, git history, init script) to bridge context windows and avoid having to guess at prior work.

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | **Title** | Effective harnesses for long-running agents |
> | **URL** | https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents |
> | **Published** | 2025-11-26 |
> | **Type** | Engineering blog post |
> | **Author** | Justin Young |
> | **Institution** | Anthropic |
> | **Key insight** | Structured artifacts (init.sh, claude-progress.txt, git, JSON feature list) allow agents to bridge context windows incrementally |
> | **Release status** | Published |

## Key Insights

### 1. Two Failure Modes in Long-Running Agents

| Failure Mode | Symptom | Root Cause |
|--------------|---------|------------|
| One-shot attempt | Agent exhausts context mid-implementation, leaves half-finished features | No separation between environment setup and feature implementation |
| Premature completion | Agent declares project done without verifying end-to-end functionality | No clear feature list; agent lacks visibility into incomplete work |

### 2. Environment Setup by the Initializer Agent

The initializer agent creates:

- **init.sh**: Runs the development server and performs a basic end-to-end test.
- **claude-progress.txt**: Log of what each agent session accomplished.
- **features.json**: Structured JSON file with 200+ feature descriptions, all initially marked `passes: false`. Coding agents can only change the `passes` field, preventing accidental edits.

### 3. Coding Agent Workflow

Each coding session:

1. Gets bearings: `pwd`, read `claude-progress.txt`, read `features.json`
2. Reviews recent work: `git log --oneline -20`
3. Restarts server if `init.sh` exists, verifies basic functionality
4. Selects highest-priority failing feature
5. Makes one feature's change, commits with descriptive message
6. Updates `claude-progress.txt`
7. Self-verifies the feature end-to-end before marking `passes: true`

### 4. Critical Artifacts

| Artifact | Purpose | Format |
|----------|---------|--------|
| `claude-progress.txt` | Summary of recent work, state of current feature | Human-readable log |
| `git history` | Version control; enables revert and recovery | Git commits |
| `features.json` | Structured feature list; coding agents only toggle `passes` field | JSON |
| `init.sh` | Server startup + basic smoke test | Bash script |

### 5. Testing as Part of the Workflow

The post emphasizes that agents naturally skip end-to-end testing unless explicitly prompted. Anthropic solved this by:

- Providing browser automation tools (Puppeteer MCP)
- Prompting agents to test as a human user would
- Using screenshots to catch bugs that aren't obvious from code

Limitations remain (e.g., browser-native alerts invisible through Puppeteer).

## Relationships

- [[Effective harnesses for long-running agents]] — the source article this synthesis represents
- [[Meta-Harness]] — different approach to harness engineering (outer-loop search vs. human-designed pattern)
- [[Agent Harnesses]] — broader category of orchestration patterns
- [[Claude Agent SDK]] — the platform this pattern enables
- [[Incremental Progress]] — pattern of making small, verifiable changes across context windows
