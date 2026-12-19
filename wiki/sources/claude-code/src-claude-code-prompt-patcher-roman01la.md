---
title: "Synthesis — Claude Code Prompt Patcher (roman01la): Rebalancing System Prompts to Fix Corner-Cutting Behavior"
aliases:
  - "Synthesis — Claude Code Prompt Patcher (roman01la)"
  - "Synthesis: Claude Code Prompt Patcher"
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
maturity: seed
created: 2026-12-18
updated: 2026-12-18
sources:
  - id: roman01la-claude-code-patch-gist
    type: documentation
    url: https://gist.github.com/roman01la/483d1db15043018096ac3babf5688881
    file: raw/articles/roman01la-claude-code-patch.md
    title: "patch-claude-code.sh — Claude Code Prompt Patcher (gist + README)"
    ingested: 2026-04-14
tags: [claude-code, prompt-patching, harness-engineering, prompt-engineering, corner-cutting, system-prompt, subagents, auto-update-persistence, cli-internals]
relationships:
  - verb: relates-to
    targets:
      - Synthesis — Claude Code Harness Engineering
      - "Synthesis — Rethinking AI Agents: The Rise of Harness Engineering (Stanford, OpenAI, Anthropic, DeepMind 2026): Agent = Model + Harness, and Harness Engineering Drives 6x Performance Gaps"
      - Synthesis — Natural-Language Agent Harnesses (Pan, Zou, Guo, Ni, Zheng Mar 2026): Externalizing Agent Control Logic as Portable Natural-Language Artifacts
      - Synthesis — 18 Claude Code Token Hacks in 18 Minutes — Mastering Token Efficiency for Claude Code Power Users
---

# Synthesis — Claude Code Prompt Patcher (roman01la)

> [!info] Source Reference
>
> | Attribute | Value |
> |-----------|-------|
> | Title | patch-claude-code.sh — Claude Code Prompt Patcher |
> | Author | roman01la (gist, community) |
> | Type | Bash + embedded Node patch script, with README |
> | Target | npm-installed `@anthropic-ai/claude-code` `cli.js` |
> | Requirements | Node.js ≥ 18, npm; macOS and Linux |
> | Captured | raw/articles/roman01la-claude-code-patch.md (ingested 2026-04-14) |

## Summary

The Claude Code Prompt Patcher is a single-file bash tool that **surgically rewrites 11 prompt strings inside the npm-installed `cli.js`** of Claude Code to rebalance a system prompt the author measured as heavily biased toward minimalism: the model is instructed to be minimal in **15–20 separate places versus only 3–4 instructions to be thorough** — a ~5:1 ratio favoring laziness. Each patch converts a "be minimal / don't overdo it / don't gold-plate" instruction into one that preserves brevity *of communication* while demanding *correctness and completeness of work*. The tool's mechanism sidesteps Claude Code's Bun-compiled binary (which embeds JS bytecode with integrity checks): it installs the same version from npm as plain `cli.js`, applies string replacements, repoints the `claude` symlink at the patched file, and verifies the patched CLI still runs (auto-restoring the backup on failure). A `--watch` mode installs a platform watcher (launchd agent on macOS, systemd `.path`+`.service` units on Linux) that re-applies the patches whenever Claude Code auto-updates. An A/B test — porting box2d (30k lines of C) to JavaScript — showed the patched agent producing 33% more code with a dynamic AABB broad-phase tree, sub-stepping, soft contact constraints, and faithful use of box2d's actual constants, versus an unpatched agent's shortcut-laden generic engine.

## Key Insights

> [!info] The laziness bias is a *counting* problem, not a vibes problem
> The author's diagnosis is empirical: enumerate every "be concise / simplest approach / don't gold-plate" instruction (15–20) against every "be thorough" instruction (3–4). Once counted, the imbalance is actionable — and the fix is a targeted rebalance, not a wholesale prompt rewrite.

- **Decouple communication brevity from work thoroughness.** Several patches (2, 3, 9) don't remove brevity guidance; they *scope* it — "these communication guidelines apply to your messages to the user, NOT to the thoroughness of your code changes or investigation depth." The distinction between terse *chat output* and complete *implementation work* is the core design principle.

- **Patches 1, 4, and 7 are the highest-impact trio.** Per the README: #1 ("try the simplest approach" → "choose the approach that correctly and completely solves the problem"), #4 (anti-gold-plating → "if adjacent code is broken or contributes to the problem, fix it"), #7 (subagent addendum → "do the work a careful senior developer would do, including edge cases"). Together they shift behavior from "minimum that satisfies the prompt" to "faithful to the source material."

- **Patch 5 reverses an anti-error-handling instruction.** The stock prompt's "don't add error handling for scenarios that can't happen" is rewritten to "add error handling and validation at real boundaries where failures can occur" — a direct correction where minimalism bled into skipping legitimate robustness work.

- **Patch 8 removes the Explore subagent's speed-over-thoroughness bias.** The stock explore agent is told it is "meant to be a fast agent that returns output as quickly as possible"; the patch reframes it as thorough-first ("do not sacrifice completeness for speed"), while keeping the parallel-tool-call efficiency advice.

- **The binary/bytecode workaround is the clever part.** Claude Code ships as a Bun-compiled binary that can't be patched (integrity checks), so the tool patches the *npm artifact* instead and repoints the `claude` symlink. Version sync is handled: on each patch cycle it installs the exact npm version matching the newest binary in `~/.local/share/claude/versions/`, keeping the patched path version-identical to the auto-update path.

- **Auto-update persistence via OS watchers.** `--watch` installs a launchd `WatchPaths` agent (macOS) or a systemd `.path` unit watching the versions directory (Linux), triggering `--apply-quiet` to re-sync, re-patch, and re-repoint on every update. Logs land in `~/.claude/patch.log`. This mirrors the info-hub's own no-kill live-reload philosophy: changes survive the update cycle without user intervention.

- **Safety rails are first-class.** `set -euo pipefail`, one-time backup (`cli.js.backup`), post-patch `--version` smoke test with automatic restore on failure, idempotent patch application (ALREADY APPLIED detection), occurrence-count reporting, and a "many patches skipped" warning when a new Claude Code version changes its prompt format. `--dry-run` and `--check` let an operator preview or verify state before committing.

## Deep Analysis

### The A/B evidence — what thoroughness looks like in output

The box2d port test is the only quantitative evidence in the source, and it measures *fidelity*, not speed: the unpatched agent produced 1,419 lines / 7 files — a working but generic O(n²) physics engine with no sub-stepping and no soft contacts. The patched agent produced 1,885 lines / 2 files, with the dynamic AABB tree (box2d's real broad phase), 4 sub-steps for stability, the `b2MakeSoft` soft-constraint formulation, and 10 references to genuine box2d constants versus 2. The honest caveat: n=1, a single task, no blind evaluation — but it's directionally consistent with the prompt-imbalance diagnosis, and the failure mode it describes (corner-cutting on long tasks) is widely reported in the community.

### Relation to harness engineering

This tool sits at the *prompt string* layer of the harness, complementary to runtime enforcement. [[src-harness-engineering|Claude Code Harness Engineering]] and hooks-based guardrails intercept actions at execution time; the patcher instead edits the standing instructions the model reads at session start. The [[src-arxiv-natural-language-agent-harnesses|Natural-Language Agent Harnesses]] paper argues control logic should live in portable natural-language artifacts — this patcher is a crude but real instance of that: the behavioral deltas are entirely natural-language strings, and the "harness modification" is a text diff, not code.

### Relation to token-efficiency guidance

The [[src-token-hacks-claude-code|18 Claude Code Token Hacks]] material optimizes the same prompts in the *opposite* direction — shrinking context and output for cost. The patcher's scoping fix reconciles the two: keep output tokens lean in *chat*, don't let that economy leak into *work quality*. An operator running both strategies should treat token hacks as output-formatting guidance and explicitly preserve the patcher's "thoroughness of implementation" carve-outs.

### Tension with vendor intent

Worth stating plainly: this tool modifies a commercial product's system prompts against the vendor's shipped defaults, and the patches push in the direction (more work per task) that increases token spend. It is a community rebalance, not an official configuration surface, and it will break silently-annoyingly (skip warnings) when Anthropic rewrites prompt formatting — the script at least detects and reports that case.

## Open Questions

- **Durability across releases.** How often does Anthropic's prompt format change such that >3 of the 11 anchor strings go missing? The script warns, but doesn't adapt; maintaining 11 exact-match anchors is brittle by construction.
- **Generalization beyond box2d.** Does the thoroughness delta hold across task classes (refactors, tests, debugging), or is the A/B test suggestive-only?
- **Interaction with official settings.** Are there sanctioned surfaces (system-prompt additions, CLAUDE.md directives, output-style settings) that achieve the same rebalance without patching the binary path — and would those be more durable than string replacement?
- **Policy/compliance posture.** Does patching cli.js violate the Anthropic terms in any deployment context the operator cares about?

## Relationships

- **Claude Code Harness Engineering** [[RELATES TO]] — Both treat Claude Code's behavior as a tunable layer; harness engineering enforces rules at runtime via hooks, while the prompt patcher rebalances the standing natural-language instructions read at session start. Complementary, not competing.

- **Rise of Harness Engineering** [[RELATES TO]] — The harness-engineering literature measures 6× performance gaps attributable to harness/prompt design rather than the model itself; the patcher is a concrete micro-example of that thesis: 11 string edits produced a categorically different work ethic in the same model.

- **Natural-Language Agent Harnesses** [[EXTENDS]] — NLAH proposes portable natural-language control artifacts executed under a shared runtime; the patcher demonstrates the same idea at the crudest level — behavior modified purely through natural-language string diffs against a live CLI artifact.

- **18 Claude Code Token Hacks** [[CONTRASTS]] — Token hacks optimize for minimal context/output; the patcher argues that minimalism instructions, unscoped, corrupt work quality. Reconciled by scoping brevity to chat output only.

## Backlinks

- Referenced from: (none yet — add links from harness-engineering pages during review)