---
title: "Research — Claude Code 2.1.94→2.1.111 + Opus 4.7 launch"
type: source-synthesis
domain: notes
status: active
confidence: authoritative
created: 2026-04-16
updated: 2026-12-15
sources:
  - id: "2026-04-16-research-claude-code-2.1.94-to-2.1.111-and-opus-4.7"
    type: file
    file: "raw/notes/2026-04-16-research-claude-code-2.1.94-to-2.1.111-and-opus-4.7.md"
tags: [changelog, claude-code, opus-4.7, api-break, upgrade]
---

# Research — Claude Code 2.1.94→2.1.111 + Opus 4.7 Launch

## Summary

This source-synthesis documents the 2026-04-16 operator directive to backup Claude Code 2.1.94 before upgrading to 2.1.111 (stable 2.1.97), while planning for parallel runs to avoid breakage in `openarms` and `openfleet`. It details the major API and behavior changes introduced by Claude Opus 4.7 and the new CLI commands and environment variables added between 2.1.95 and 2.1.111.

## Operator Directive

> "The claude code cli has updated / release a new version but I want to make sure we backup the current version first. openarms and openfleet might fail after an update so we need to make sure a return to the old cli or even a parralel existant with the old version is possible."

> "This also probably mean that we are going to think about how we handle multiple model, we already had a dsicussion on this about backends and models tiers and such... so that things dont break for old version and so that we can even possibly use multiple in parralel so that they all work the way adapted to them. like the notion of context injection and size or type or size of directives and such."

## Current State (as of directive)

- **Current version:** 2.1.94
- **Latest version:** 2.1.111 (stable tag: 2.1.97)
- **Versions between:** 12 (2.1.95, 96, 97, 98, 100, 101, 104, 105, 107, 108, 109, 110, 111)
- **Backup location:** `~/.claude-code-backups/2.1.94/`
- **Parallel run:** `ln -s ~/.claude-code-backups/2.1.94/claude ~/.local/bin/claude-old`

## Claude Opus 4.7 — The Model Generation Shift

### What it IS

New model ID: `claude-opus-4-7`. Most capable GA model. 1M context window, 128K max output tokens. Excels at long-horizon agentic work, knowledge work, vision, and memory tasks.

### Breaking API changes

| Change | Old (4.6) | New (4.7) | Impact |
|---|---|---|---|
| **Extended thinking removed** | `thinking: {type: "enabled", budget_tokens: N}` | Returns 400 error | Any code using budget_tokens BREAKS |
| **Adaptive thinking only** | Extended OR adaptive | Adaptive only, OFF by default | Must set `thinking: {type: "adaptive"}` explicitly |
| **Thinking content omitted** | Included by default | Omitted by default | Products streaming reasoning see a long pause. Set `display: "summarized"` to restore |
| **Sampling params removed** | `temperature`, `top_p`, `top_k` | Returns 400 on non-default | Remove these params entirely |
| **New tokenizer** | Old tokenizer | ~1-1.35x more tokens (up to 35% more) | Update max_tokens, compaction triggers, budgets |

### New features

| Feature | What it does | Impact on ecosystem |
|---|---|---|
| **`xhigh` effort level** | Between high and max. Recommended for coding/agentic | New tier for harness cost optimization |
| **Task budgets (beta)** | Advisory token budget across full agentic loop. Model sees countdown. | Harness can control agent scope without hard cuts |
| **High-res images** | 2576px/3.75MP (was 1568px/1.15MP). 1:1 coordinate mapping | Better for computer use, screenshots |
| **Better memory** | Improved at writing/using file-system-based memory | Scratchpad/notes across turns more reliable |

### Behavior changes (NOT API-breaking but prompt-affecting)

- **More literal instruction following** — won't silently generalize. If you say "fix file A" it won't also fix file B even if B has the same bug
- **Response length calibrates to perceived task complexity** — not fixed verbosity
- **Fewer tool calls by default** — more reasoning. Raising effort increases tool usage
- **More direct, opinionated tone** — less validation-forward, fewer emoji
- **Fewer subagents spawned by default** — steerable through prompting
- **More regular progress updates** during long agentic traces

## Claude Code CLI Changes (2.1.95-2.1.111)

### New commands

| Command | What it does | Version |
|---|---|---|
| `/effort` interactive slider | Opens slider when called without args, includes xhigh | 2.1.111 |
| `/ultrareview` | Comprehensive parallel multi-agent code review | 2.1.111 |
| `/less-permission-prompts` | Scan transcripts, propose permission allowlists | 2.1.111 |
| `/tui` | Flicker-free rendering mode | 2.1.110 |
| `/team-onboarding` | Generate teammate ramp-up guide | 2.1.101 |
| `/proactive` | Alias for `/loop` | 2.1.105 |
| `/undo` | Alias for `/rewind` | 2.1.108 |

### New environment variables

| Variable | Purpose | Version |
|---|---|---|
| `ENABLE_PROMPT_CACHING_1H` | 1-hour prompt cache TTL | 2.1.108 |

## Key Insights

- **Backward compatibility is critical**: Operator directives demand keeping old CLI versions available for rollback or parallel runs, especially for long-running agents like `openarms` and `openfleet`.
- **Opus 4.7 is a hard break**: Extended thinking removal and sampling parameter deprecation mean any code, tooling, or harness using the old API will fail until updated.
- **Token inflation**: The new tokenizer can increase token counts by up to 35%; systems that rely on token budgets or compaction triggers must be recalibrated.
- **Effort levels expanded**: The new `xhigh` tier gives harness engineers a middle ground between `high` and `max` effort, allowing finer-grained cost/quality tradeoffs.
- **Task budgets (beta)**: The advisory token countdown across the full agentic loop lets harnesses control scope without hard cuts, improving reliability.

## Relationships

- [[2026-04-16-openarms-correction-health-lint-page-type]]
- [[2026-04-16-directive-brain-vs-second-brain-no-slop]]
- [[2026-05-06-claude-code-hook-stamp-bug-cached-config-vs-settings-local-hot-reload]]
- [[2026-04-16-research-claude-code-2.1.94-to-2.1.111-and-opus-4.7]]
