---
title: I Finally Solved Claude Code Skill Chaining (85% Less Context)
type: source-synthesis
domain: tooling
status: synthesized
confidence: high
created: '2026-05-08'
updated: '2026-12-11'
sources:
  - id: yt-JdqJ2ekWt8M
    type: youtube-transcript
    url: https://www.youtube.com/watch?v=JdqJ2ekWt8M
    file: raw/transcripts/i-finally-solved-claude-code-skill-chaining-85-less-context.txt
tags:
  - claude-code
  - skill-chaining
  - context-optimization
  - sub-agents
---

# I Finally Solved Claude Code Skill Chaining (85% Less Context)

Source [[wikilink:src-i-finally-solved-claude-code-skill-chaining-85-less-context.md]]

This note synthesizes a YouTube transcript explaining a three-layer approach to efficient skill chaining in Claude Code, dramatically reducing context bloat and token consumption in long-running orchestration workflows.

## Summary

The creator contrasts a monolithic "v1" skill (all steps in one skill, running in the main conversation) with a refined "v2" design using **context fork**, **file handoff**, and **command placeholders**. The v1 approach dumped every tool response into the main context, causing exponential compounding over multiple runs. The v2 design isolates each sub-task in its own forked sub-agent, stashes only essential data between steps in temporary files, and uses programmatic command placeholders (`!` backticks) to inject data at zero token cost.

### Three-Layer Efficiency

1. **Context fork** — Enable `fork: true` in skill YAML to run sub-agents in isolated windows, discarding tool responses on exit. The orchestrator receives only a one-line summary per step.

2. **File handoff** — Within each fork, write minimal structured data (e.g., `profile.json`, `signals.json`) to a temp directory. Each downstream step reads only its input file, not raw scraped data. This cuts bloat by orders of magnitude.

3. **Command placeholders** — Use `!` with backticks (e.g., `` `cat profile.json` ``) to inject data programmatically before Claude runs. The shell executes the command and substitutes the output, avoiding any token cost for reading files.

### Measured Impact

- **V1**: ~51K tokens added to main context per run.
- **V2**: ~5–8K tokens added to main context per run.
- **85% reduction** in context burn for the same orchestration flow.

### When to Apply

Use this pattern for skills that:
- Run frequently (daily or more)
- Have multiple sequential steps
- Process variable data (e.g., lead research pipelines)

For low-frequency, simple tasks, the simpler monolithic approach may still suffice.

## Key Insights

- **Fork isolation** is crucial: Each sub-skill runs in its own context window, preventing tool responses from polluting the main conversation.
- **Minimal handoff files** beat full data dumps: Stashing 200 tokens of structured data instead of full scraped profiles avoids bloating downstream steps.
- **Programmatic injection** is free: Command placeholders run before model execution, so no reasoning or token cost is incurred.
- **Orchestrator pattern**: The main skill orchestrates sub-skills, each responsible for one narrow task and one output file.
- **Cleanup hygiene**: Schedule a cron to purge temp directories regularly to avoid stale or massive file accumulation.

## Relationships

- RELATES TO: [[18-claude-code-token-hacks-in-18-minutes|18 Claude Code Token Hacks in 18 Minutes]]
- RELATES TO: [[src-claude-code-token-hacks-in-18-minutes|18 Claude Code Token Hacks in 18 Minutes]]

## Backlinks

[[src-18-claude-code-token-hacks-in-18-minutes.txt|18 Claude Code Token Hacks in 18 Minutes]]
[[src-skill-chaining-in-claude-os-is-insane-dont-fall-behind|Skill Chaining in Claude OS is INSANE (Don't Fall Behind!)]]
