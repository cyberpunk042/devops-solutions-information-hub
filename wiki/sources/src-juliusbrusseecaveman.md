---
title: "JuliusBrussee/caveman — AI agent output compression skill (caveman)"
type: source-synthesis
domain: tools-and-platforms
status: synthesized
confidence: high
created: 2026-12-09
updated: 2026-12-09
sources:
  - id: juliusbrussee-caveman-2026-04-30
    type: documentation
    url: https://github.com/JuliusBrussee/caveman
    file: raw/articles/juliusbrusseecaveman.md
    description: "GitHub repository (ingested 2026-04-30) — README, skills, hooks, benchmarks, evals for the caveman AI agent skill that compresses output tokens ~75% by speaking in caveman style."
tags:
  - ai-agent-skill
  - token-compression
  - cli-tool
  - anthropic-claude
  - codex
  - gemini
  - cursor
  - windsurf
  - cline
  - github-copilot
---

# JuliusBrussee/caveman

> [!info] Source Reference
>
> | Attribute | Value |
> |-----------|-------|
> | **GitHub** | [[https://github.com/JuliusBrussee/caveman]] |
> | **License** | MIT |
> | **Ingested** | 2026-04-30 |
> | **Type** | Documentation |

## Summary

**caveman** is an AI coding agent skill/plugin that compresses agent output by ~75% tokens by speaking in “caveman style” (terse, fragment-heavy, no filler) while preserving technical accuracy. The tool ships as a Claude Code plugin, Codex plugin, Gemini CLI extension, and agent rule files for Cursor, Windsurf, Cline, Copilot, and 40+ others via `npx skills`.

**Core idea**: agent speak like caveman. All technical substance stay. Only fluff die.

**Result**: ~65–75% fewer output tokens. Same technical accuracy. Faster responses. Lower API cost.

> [!note] Benchmarks (real Claude API, reproduced)
>
> | Task | Normal (tokens) | Caveman (tokens) | Saved |
> |------|----------------:|----------------:|------:|
> | Explain React re-render bug | 1180 | 159 | 87% |
> | Fix auth middleware token expiry | 704 | 121 | 83% |
> | Set up PostgreSQL connection pool | 2347 | 380 | 84% |
> | Explain git rebase vs merge | 702 | 292 | 58% |
> | Refactor callback to async/await | 387 | 301 | 22% |
> | Architecture: microservices vs monolith | 446 | 310 | 30% |
> | Review PR for security issues | 678 | 398 | 41% |
> | Docker multi-stage build | 1042 | 290 | 72% |
> | Debug PostgreSQL race condition | 1200 | 232 | 81% |
> | Implement React error boundary | 3454 | 456 | 87% |
> | **Average** | **1214** | **294** | **65%** |
>
> *Range: 22%–87% savings across prompts.*
>
> **Important**: Caveman only affects output tokens — thinking/reasoning tokens untouched.

## Key Insights

### 1. Intensity levels — from lite to Wenyan

| Level | What change |
|-------|------------|
| **Lite** | Drop filler/hedging. Keep articles + full sentences. |
| **Full** | Drop articles, fragments OK, short synonyms. Default. |
| **Ultra** | Abbreviate (DB/auth/config/req/res/fn/impl), strip conjunctions, arrows for causality, one word when one word enough. |
| **Wenyan-Lite** | Semi-classical Chinese. Drop filler/hedging but keep grammar. |
| **Wenyan-Full** | Full 文言文. 80–90% character reduction. |
| **Wenyan-Ultra** | Extreme. Ancient scholar on a budget. |

Trigger: `/caveman lite|full|ultra|wenyan|wenyan-lite|wenyan-ultra`. Stop: "stop caveman" / "normal mode".

### 2. Four skills in one package

| Skill | Trigger | What it do |
|-------|---------|-----------|
| **caveman** | `/caveman` or "talk like caveman" | Compress agent prose output. |
| **caveman-commit** | `/caveman-commit` | Conventional Commits commit messages. ≤50 char subject. |
| **caveman-review** | `/caveman-review` | One-line PR comments: `L42: 🔴 bug: user null. Add guard.` |
| **caveman-compress** | `/caveman:compress <filepath>` | Compress memory files (.md, .txt) to caveman prose (~46% input token saving). |

### 3. Installation per agent

| Agent | Command |
|-------|---------|
| Claude Code | `claude plugin marketplace add JuliusBrussee/caveman && claude plugin install caveman@caveman` |
| Codex | Clone repo → `/plugins` → Search "Caveman" → Install |
| Gemini CLI | `gemini extensions install https://github.com/JuliusBrussee/caveman` |
| Cursor | `npx skills add JuliusBrussee/caveman -a cursor` |
| Windsurf | `npx skills add JuliusBrussee/caveman -a windsurf` |
| Cline | `npx skills add JuliusBrussee/caveman -a cline` |
| Copilot | `npx skills add JuliusBrussee/caveman -a github-copilot` |
| Any other (40+) | `npx skills add JuliusBrussee/caveman` |

Auto-activation:
- Claude Code: SessionStart hook injects system context.
- Codex: `.codex/hooks.json` + `.codex/config.toml`.
- Gemini CLI: `GEMINI.md` context file.
- Cursor/Windsurf/Cline/Copilot: always-on rule files.

Agents without hooks require `/caveman` per session.

### 4. Evals harness — honest delta = skill vs generic terse

`evals/` has three-arm harness (not skill vs baseline — skill vs generic terse):

- `__baseline__` — no system prompt.
- `__terse__` — `Answer concisely.`
- `<skill>` — `Answer concisely.\n\n{SKILL.md}`

Honest delta = **skill vs terse**, not skill vs baseline. Baseline conflates skill with generic terseness — that cheating.

Run evals:
```bash
uv run python evals/llm_run.py
uv run --with tiktoken python evals/measure.py
```

### 5. Paper reference

Brevity Constraints Reverse Performance Hierarchies in Language Models (arXiv:2604.00025) found constraining large models to brief responses improved accuracy by 26 percentage points on certain benchmarks and reversed performance hierarchies.

## Relationships

- **ENABLER** [[src-241215204-longbench-v2-towards-deeper-understanding-and-reasoning-on-realistic-l|LongBench v2]] — both address long-context token efficiency.
- **SYNTHESIZES** [[src-agents-that-remember-introducing-agent-memory|Agents that Remember]] — similar compression philosophy for memory.
- **ENABLED BY** [[src-abhi1693openclaw-mission-control|OpenClaw Mission Control]] — integration surface.

---

*Synthesis created 2026-12-09 by operator’s research-agent cron run.*
