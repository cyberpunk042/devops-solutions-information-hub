---
title: "Synthesis — Claude Code Best Practices — Comprehensive Guide"
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-10
updated: 2026-12-10
sources:
  - id: shanraisshan-claude-code-best-practice
    type: documentation
    url: https://github.com/shanraisshan/claude-code-best-practice
    file: raw/articles/shanraisshanclaude-code-best-practice.md
    description: "Comprehensive guide to Claude Code best practices covering agents, commands, skills, hooks, workflows, and daily habits for efficient AI-assisted development."
    author: shanraisshan
    published: 2026-04-06
    ingested: 2026-04-08
tags:
  - claude-code
  - best-practices
  - agent-architecture
  - command-workflows
  - skill-design
  - development-habits
  - productivity
---

# Synthesis — Claude Code Best Practices — Comprehensive Guide

## Summary

This repository is a community-curated comprehensive guide to Claude Code best practices, aggregating tips, patterns, and workflows from the creator (Boris Cherny), core team members (Thariq, Cat, Lydia, Noah), and other practitioners. It covers the full spectrum from foundational concepts (Subagents, Commands, Skills, Hooks, MCP) to advanced techniques (Ralph Wiggum Loop, cross-model workflows, auto mode) and daily habits for maximizing productivity with Claude Code v2.1.92+.

## Key Insights

**1. The A/C/S architecture forms the core extension system.**

Claude Code's extensibility rests on three primitives:
- **Agents (A)**: Autonomous actors in fresh isolated context — custom tools, permissions, model, memory, and persistent identity
- **Commands (C)**: Simple user-invoked prompt templates for workflow orchestration (slash commands)
- **Skills (S)**: Configurable, preloadable, auto-discoverable knowledge with context forking and progressive disclosure

**2. Hooks extend beyond the agentic loop.**

Hooks are user-defined handlers that run outside the main agentic loop on specific events (PreToolUse, PostToolUse, Stop, on-demand). They enable auto-formatting, permission routing, usage measurement, and more — extending Claude Code's behavior without modifying core workflows.

**3. Workflow orchestration follows Command → Agent → Skill patterns.**

The orchestration workflow demonstrates how a Command (e.g., `/weather-orchestrator`) invokes an Agent with a Skill, creating a layered pattern for complex multi-step tasks while keeping context clean and focused.

**4. Memory and instructions have practical limits.**

CLAUDE.md files should target under 200 lines per file. For monorepos, use multiple CLAUDE.md files (ancestor + descendant loading) or `.claude/rules/` to split large instructions. Domain-specific rules wrapped in `<important if="...">` tags help prevent Claude from ignoring critical instructions.

**5. Tool use efficiency follows the "do it once, build it forever" principle.**

Any task performed more than once a day should be turned into a Skill or Command. This builds a reusable library of workflows that compound over time, reducing cognitive load and ensuring consistency.

## Core Concepts

### Agent System

| Component | Location | Description |
|-----------|----------|-------------|
| Subagents | `.claude/agents/<name>.md` | Autonomous actors in fresh isolated context |
| Agent Teams | built-in (env var) | Multiple agents working in parallel on same codebase |
| Memory | `CLAUDE.md`, `.claude/rules/`, `~/.claude/rules/` | Persistent context via CLAUDE.md files and `@path` imports |
| Checkpointing | automatic (git-based) | Automatic tracking of file edits with rewind |

### Extension Points

| Feature | Location | Description |
|---------|----------|-------------|
| Commands | `.claude/commands/<name>.md` | User-invoked prompt templates for workflows |
| Skills | `.claude/skills/<name>/SKILL.md` | Configurable knowledge with progressive disclosure |
| Hooks | `.claude/hooks/` | User-defined handlers running outside agentic loop |
| MCP Servers | `.claude/settings.json`, `.mcp.json` | Model Context Protocol connections |
| Plugins | distributable packages | Bundles of skills, agents, hooks, MCP servers |

### Advanced Features

| Feature | Status | Description |
|---------|--------|-------------|
| Power-ups | v2.1.90 | Interactive lessons teaching Claude Code features |
| Ultraplan | beta | Cloud-based plan drafting with browser review |
| Claude Code Web | beta | Cloud-based tasks with no local setup |
| No Flicker Mode | beta | Flicker-free alt-screen rendering |
| Computer Use | beta | Let Claude control your screen |
| Auto Mode | beta | Background safety classifier replaces manual prompts |
| Channels | beta | Push events from Telegram/Discord/webhooks |
| Slack | built-in | Mention @Claude in team chat |
| Code Review | beta | Multi-agent PR analysis |
| GitHub Actions | built-in | CI/CD automation |
| Chrome | beta | Browser automation via Claude |
| Scheduled Tasks | built-in | `/loop` for local, `/schedule` for cloud recurring tasks |
| Voice Dictation | beta | Push-to-talk speech input (20-language support) |
| Agent Teams | beta | Parallel development with shared task coordination |
| Remote Control | built-in | Continue sessions from any device |

## Tips and Tricks

### Prompting (3)

- **Challenge Claude**: "grill me on these changes and don't make a PR until I pass your test" or "prove to me this works"
- **After mediocre fix**: "knowing everything you know now, scrap this and implement the elegant solution"
- **Bug fixes**: Claude fixes most bugs by itself — paste the bug, say "fix", don't micromanage

### Planning/Specs (6)

- Always start with [plan mode](https://code.claude.com/docs/en/common-workflows)
- Start with minimal spec, ask Claude to interview you using AskUserQuestion tool
- Always make phase-wise gated plans with multiple tests (unit, automation, integration)
- Spin up a second Claude to review your plan as a staff engineer
- Write detailed specs and reduce ambiguity before handing work off
- Prototype > PRD — build 20-30 versions instead of writing specs

### CLAUDE.md (7)

- Target under 200 lines per CLAUDE.md file
- Wrap domain-specific rules in `<important if="...">` tags
- Use [multiple CLAUDE.md](best-practice/claude-memory.md) for monorepos
- Use `.claude/rules/` to split large instructions
- Any developer should be able to launch Claude and have it work on first try
- Keep codebases clean and finish migrations (partially migrated frameworks confuse models)
- Use `settings.json` for harness-enforced behavior (attribution, permissions, model)

### Agents (4)

- Have feature-specific sub-agents with skills instead of general QA/backend engineer
- Say "use subagents" to throw more compute at a problem
- Use [agent teams with tmux](https://code.claude.com/docs/en/agent-teams) and [git worktrees](https://x.com/bcherny/status/2025007393290272904) for parallel development
- Use [test time compute](https://code.claude.com/docs/en/sub-agents) — separate context windows improve results

### Commands (3)

- Use commands for workflows instead of sub-agents
- Use slash commands for every "inner loop" workflow you do many times a day
- If you do something more than once a day, turn it into a Skill or Command

### Skills (9)

- Use `context: fork` to run skills in isolated subagents
- Skills are folders, not files — use references/, scripts/, examples/ subdirectories
- Build a Gotchas section in every skill (highest-signal content)
- Skill description field is a trigger, not a summary
- Don't state the obvious — focus on what pushes Claude out of default behavior
- Don't railroad Claude — give goals and constraints, not prescriptive step-by-step
- Include scripts and libraries in skills for composition
- Embed `` `command` `` in SKILL.md to inject dynamic shell output

### Hooks (5)

- Use on-demand hooks in skills for safety blocks
- Measure skill usage with PreToolUse hook to find popular/undertriggering skills
- Use PostToolUse hook to auto-format code
- Route permission requests to Opus via a hook
- Use Stop hook to nudge Claude to keep going or verify work

### Workflows (7)

- Avoid agent dumb zone, do manual `/compact` at max 50%
- Use `/model` to select model and reasoning, `/context` to see context usage
- Always use thinking mode true and Output Style Explanatory in `/config`
- Use ultrathink keyword in prompts for high effort reasoning
- `/rename` important sessions and `/resume` them later
- Use [Esc Esc or /rewind](https://code.claude.com/docs/en/checkpointing) to undo when off-track

### Workflows Advanced (6)

- Use ASCII diagrams for architecture understanding
- Use `/loop` for local recurring monitoring (up to 3 days), `/schedule` for cloud recurring
- Use Ralph Wiggum plugin for long-running autonomous tasks
- Use wildcard syntax for permissions (`Bash(npm run *)`, `Edit(/docs/**)`)
- Use `/sandbox` to reduce permission prompts (84% reduction internally)
- Invest in product verification skills (signup-flow-driver, checkout-verifier)

### Git / PR (5)

- Keep PRs small and focused — p50 of 118 lines
- Always squash merge PRs for clean linear history
- Commit often — at least once per hour
- Tag @claude on coworker's PR to auto-generate lint rules
- Use `/code-review` for multi-agent PR analysis

### Debugging (7)

- Take screenshots and share with Claude when stuck
- Use MCP (Claude in Chrome, Playwright, Chrome DevTools) for browser visibility
- Ask Claude to run the terminal as a background task for better debugging
- Use `/doctor` to diagnose installation/config issues
- Error during compaction: select 1M token model, then run `/compact`
- Use cross-model for QA (e.g., Codex for plan review)
- Agentic search (glob + grep) beats RAG

### Utilities (5)

- Use iTerm/Ghostty/tmux terminals instead of IDEs (VS Code/Cursor)
- Use `/voice` or Wispr Flow for voice prompting (10x productivity)
- Use claude-code-hooks for feedback
- Use status line for context awareness and fast compacting
- Explore `settings.json` features like Plans Directory and Spinner Verbs

### Daily (2)

- Update Claude Code daily
- Start your day by reading the [changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)

## Development Workflows

The repository documents 10 major development workflows, ranked by GitHub stars:

| Workflow | Stars | Plan | A | C | S | Description |
|----------|-------|------|---|---|---|-------------|
| Everything Claude Code | 142k | planner | 47 | 82 | 182 | Comprehensive framework |
| Superpowers | 137k | writing-plans | 5 | 3 | 14 | TDD-first, Iron Laws |
| Spec Kit | 86k | speckit.plan | 0 | 9+ | 0 | Spec-driven development |
| gstack | 65k | autoplan | 0 | 0 | 34 | Role personas |
| Get Shit Done | 48k | gsd-planner | 24 | 68 | 0 | Fresh 200K contexts |
| BMAD-METHOD | 44k | bmad-create-prd | 0 | 0 | 39 | Full SDLC |
| OpenSpec | 38k | opsx:propose | 0 | 11 | 0 | Delta specs |
| oh-my-claudecode | 25k | ralplan | 19 | 0 | 36 | Teams orchestration |
| Compound Engineering | 13k | ce-plan | 50 | 4 | 42 | Compound Learning |
| HumanLayer | 10k | create_plan | 6 | 27 | 0 | RPI, context engineering |

## Relationships

- **PROVIDES** [[claude-code|Claude Code]] — Comprehensive guide to Claude Code features and workflows
- **RELATES TO** [[agent-architecture|Agent Architecture]] — Subagents, agents, and agent teams
- **RELATES TO** [[skill-design|Skill Design]] — Skills, commands, and hooks
- **RELATES TO** [[development-habits|Development Habits]] | Daily habits, debugging, utilities
- **SOURCES** [[harness-engineering|Harness Engineering]] — CLAUDE.md, settings, and configuration patterns

## Key Takeaways

1. **A/C/S architecture** — Subagents (autonomous), Commands (invoked), Skills (reusable knowledge)
2. **Hooks extend behavior** — Run outside agentic loop for auto-formatting, permission routing, usage measurement
3. **Do it once, build it forever** — Turn frequent tasks into Skills/Commands
4. **Context management** — Keep CLAUDE.md under 200 lines, use multiple files for monorepos
5. **Workflow patterns** — Command → Agent → Skill for complex multi-step tasks
6. **Tool efficiency** — Use `/model` to select appropriate model, thinking mode true for transparency
7. **Debugging** — Take screenshots, use MCP for browser visibility, agentic search beats RAG
8. **Daily habits** — Update daily, read changelog, use voice dictation for 10x productivity

## Backlinks

[[claude-code|Claude Code]]
[[agent-architecture|Agent Architecture]]
[[skill-design|Skill Design]]
[[development-habits|Development Habits]]
[[harness-engineering|Harness Engineering]]
