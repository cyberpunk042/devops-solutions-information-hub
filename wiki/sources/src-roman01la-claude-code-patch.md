---
title: "Synthesis — Claude Code Prompt Patcher — Fixing Corner-Cutting Behavior"
type: source-synthesis
domain: ai-agents
layer: 1
status: synthesized
confidence: high
maturity: seed
created: 2026-12-11
updated: 2026-12-11
sources:
  - id: roman01la-claude-code-patch
    type: documentation
    url: https://gist.github.com/roman01la/483d1db15043018096ac3babf5688881
    file: raw/articles/roman01la-claude-code-patch.md
    description: "Bash script that patches Claude Code's npm-installed cli.js to rebalance system prompt instructions causing corner-cutting, minimalism bias, and speed-over-thoroughness. Includes 11 targeted patches and file-watcher support for macOS (launchd) and Linux (systemd)."
    author: roman01la
    published: 2026-04-14
    ingested: 2026-04-14
tags:
  - claude-code
  - prompt-patching
  - model-behavior
  - automation
  - system-prompt
  - shell-script
  - macos
  - linux
  - file-watcher
---

# Synthesis — Claude Code Prompt Patcher — Fixing Corner-Cutting Behavior

## Summary

Distills a bash script that patches Claude Code's npm-installed `cli.js` to rebalance system prompt instructions causing corner-cutting, minimalism bias, and speed-over-thoroughness. The model is instructed to be minimal in **15-20 separate places** vs only **3-4 instructions to be thorough** — a 5:1 ratio favoring laziness. This patch rebalances that with 11 targeted modifications. Includes file-watcher support (launchd on macOS, systemd on Linux) that monitors `~/.local/share/claude/versions/` for auto-updates and re-applies patches automatically.

> [!info] Source Reference
> | Attribute | Value |
> |-----------|-------|
> | Source | `gist.github.com/roman01la/483d1db15043018096ac3babf5688881` |
> | Type | Documentation + Bash script |
> | Author | roman01la |
> | Published | 2026-04-14 |
> | License | Unspecified |
> | Ingested | 2026-04-14 |

## Key Insights

> [!abstract] The 5:1 imbalance: minimalism bias vs thoroughness instructions
> Claude Code's default prompts contain **15-20 separate places** where it's instructed to be minimal, concise, or fast — and only **3-4 instructions** encouraging thoroughness. This creates a systemic bias toward corner-cutting and premature simplification. The patch rebalances by modifying 11 specific instructions to prioritize correctness and completeness over speed.

1. **Patch first, then watch**: The script installs the same version from npm (plain `cli.js`), applies string replacements to prompt text, then repoints the `claude` symlink. This works because the Bun-compiled binary cannot be patched directly.
2. **File-watcher avoids manual re-patching**: When Claude Code auto-updates, the watcher automatically updates the npm package to match and re-applies patches. macOS uses `launchd` agents; Linux uses `systemd` path units.
3. **A/B test proves impact**: Testing both unpatched and patched versions porting box2d (30k lines C, 56 files) to JavaScript showed the patched version did **33% more work** with actual box2d features (dynamic AABB tree, sub-stepping, soft contacts) vs unpatched's "inspired by" generic engine.

## Patches

| # | Target | Before | After |
|---|--------|--------|-------|
| 1 | Output efficiency | "Try the simplest approach first. Do not overdo it. Be extra concise." | "Choose the approach that correctly and completely solves the problem." |
| 2 | Brevity paragraph | "Lead with the answer, not the reasoning" | Adds: "these guidelines apply to messages, NOT to thoroughness of code changes" |
| 3 | One sentence rule | "If you can say it in one sentence, don't use three" | "does not apply to...the thoroughness of your implementation work" |
| 4 | Anti-gold-plating | "Don't add features, refactor, or improve beyond what was asked" | "if adjacent code is broken or contributes to the problem, fix it" |
| 5 | Error handling | "Don't add error handling for scenarios that can't happen" | "Add error handling at real boundaries where failures can occur" |
| 6 | Three lines rule | "Three similar lines is better than a premature abstraction" | "Use judgment. Extract when duplication causes real maintenance risk" |
| 7 | Subagent addendum (2x) | "don't gold-plate, but don't leave it half-done" | "Do the work a careful senior developer would do, including edge cases" |
| 8 | Explore agent | "meant to be a fast agent...as quickly as possible" | "Be thorough. Do not sacrifice completeness for speed" |
| 9 | Tone | "short and concise" | "clear and appropriately detailed for the complexity" |
| 10 | Subagent output | "code snippets only when load-bearing" | "code snippets when they provide useful context" |
| 11 | Scope matching | "Match the scope to what was requested" | Adds: "do address closely related issues when fixing them is clearly right" |

## Usage

### One-shot apply

```bash
./patch-claude-code.sh              # install npm package if needed, patch, repoint claude symlink
```

### With auto-repatch watcher

```bash
./patch-claude-code.sh --watch      # apply patches + install watcher (macOS launchd or Linux systemd)
```

The watcher monitors `~/.local/share/claude/versions/` for new binaries. On update, it:
1. Updates the npm package to match
2. Re-applies all prompt patches
3. Repoints the `claude` symlink

### Restore original

```bash
./patch-claude-code.sh --restore    # restore original cli.js, repoint to bun binary
```

### Check status / dry run

```bash
./patch-claude-code.sh --check      # check if patches are already applied
./patch-claude-code.sh --dry-run    # show what would be patched without modifying anything
```

## Platform notes

### macOS
- Uses `launchd` agent: `~/Library/LaunchAgents/com.user.claude-code-patcher.plist`
- Watches: `~/Library/LaunchAgents/com.user.claude-code-patcher.plist`
- Log: `~/.claude/patch.log`

### Linux
- Uses `systemd` units: `~/.config/systemd/user/claude-code-patcher.path` + `.service`
- Watches: `~/.local/share/claude/versions/`
- Log: `~/.claude/patch.log`

## A/B test results

Tested both unpatched and patched Claude Code porting box2d (30k lines C, 56 files) to JavaScript:

| | Unpatched | Patched |
|---|---|---|
| Lines of code | 1,419 | 1,885 (+33%) |
| Files | 7 | 2 |
| Broad phase | O(n^2) brute force | Dynamic AABB tree |
| Sub-stepping | No | Yes (4 sub-steps) |
| Soft contacts | No | Yes (`b2MakeSoft`) |
| box2d constants | 2 | 10 |
| Fidelity | Generic physics engine | Actual box2d port |

### Verdict

The unpatched version built a **"working physics engine"** but took shortcuts — brute force broad phase, no sub-stepping, no soft contacts. It's "physics engine inspired by box2d."

The patched version built something closer to an **"actual port of box2d"** — dynamic AABB tree, box2d's specific constants and formulas, sub-stepping for stability, soft contact constraints.

### Highest-impact patches

1. **#1** (simplest approach -> correct approach)
2. **#4** (don't add features -> fix related issues)
3. **#7** (don't gold-plate -> work like a senior developer)

Together they shifted the model from "build the minimum that satisfies the prompt" to "build something faithful to the source material."

## Relationships

- **ENABLES** [[claude-code|Claude Code — General Purpose Coding Agent]] — Prompt patch to rebalance minimalism bias
- **ENABLES** [[anthropic-effective-harnesses-long-running-agents]] — Improves agent output quality
- **SOURCES** [[openarms-lesson-methodology-model-right-sizing]] — Related methodology concerns about scope

## See also

- [[anthropic-effective-harnesses-long-running-agents]]
- [[openarms-lesson-methodology-model-right-sizing]]
- [[claude-code]]
- [[anthropic]]

---

<!-- project: path:/home/jfortin/devops-solutions-information-hub -->
