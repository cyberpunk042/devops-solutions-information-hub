---
title: "Synthesis — Context Mode — Context Window Protection via MCP Sandbox"
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-10
updated: 2026-12-10
sources:
  - id: mksglucontext-mode
    type: documentation
    url: https://github.com/mksglu/context-mode
    file: raw/articles/mksglucontext-mode.md
    description: "Context Mode is an MCP server that prevents context window overflow by sandboxing raw data, tracking session events in SQLite, and enabling code-driven analysis instead of data processing. It supports 11+ platforms including Claude Code, Gemini CLI, VS Code Copilot, Cursor, OpenCode, KiloCode, OpenClaw, Codex CLI, Antigravity, Kiro, Zed, and Pi Coding Agent."
    author: mksglu
    published: 2026-04-09
    ingested: 2026-12-10
tags:
  - context-mode
  - mcp
  - context-protection
  - session-continuity
  - sandbox
  - sqlite
  - bm25
  - openclaw
---

# Synthesis — Context Mode — Context Window Protection via MCP Sandbox

## Summary

**Context Mode** is an MCP server that solves the context window overflow problem through three complementary mechanisms: (1) **Context Saving** — sandbox tools keep raw data out of the context window (98% reduction; 315 KB → 5.4 KB); (2) **Session Continuity** — SQLite tracks events and indexes them with FTS5/BM25 search, allowing the agent to resume exactly where it left off after compaction; (3) **Think in Code** — the LLM programs analysis (write a script that counts functions) instead of processing data (read 50 files into context). Context Mode runs as a native gateway plugin on OpenClaw/Pi Agent, as a plugin on Claude Code, and via shell hooks on other platforms. It requires zero manual routing configuration on hook-capable platforms.

## Key Insights

**1. Sandbox-first architecture.**

Context Mode spawns isolated subprocesses for every `ctx_execute` call — raw data never leaves the sandbox. Eleven language runtimes are available (JavaScript, TypeScript, Python, Shell, Ruby, Go, Rust, PHP, Perl, R, Elixir). Bun auto-detection provides 3–5× faster JS/TS execution. Authenticated CLIs (`gh`, `aws`, `gcloud`, `kubectl`, `docker`) inherit environment variables without exposing them to the conversation.

**2. SQLite-backed event tracking.**

Every tool call, file edit, git operation, error, and user decision is captured via hooks and persisted in a per-project SQLite FTS5 database. When the context compacts (or the session resumes with `--continue`), the agent rebuilds its working state automatically — no re-prompting needed. Session completeness is highest on Claude Code, Gemini CLI, VS Code Copilot, and OpenClaw (all 5 hooks fire); Cursor and Kiro lack `sessionStart`, so restore after compaction is not available.

**3. Reciprocal Rank Fusion search.**

Search runs two parallel strategies and merges them with RRF: **Porter stemming** (FTS5 MATCH with porter tokenizer) and **Trigram substring** matching. Titles and headings are weighted **5×** in BM25 scoring. Proximity reranking boosts passages where query terms appear adjacent. Levenshtein fuzzy correction handles typos automatically. Smart Snippets extract windows around matches instead of truncating.

**4. Per-platform hook support.**

Hook-capable platforms (Claude Code, Gemini CLI, VS Code Copilot, Cursor, OpenCode, OpenClaw, Codex CLI) enforce routing programmatically via hooks and inject routing instructions at runtime — no manual file copy needed. Non-hook platforms (Zed, Kiro, Antigravity) require a one-time manual copy of an `AGENTS.md`/`GEMINI.md` routing file and achieve ~60% compliance.

**5. Session continuity coverage.**

| Platform | PreToolUse | PostToolUse | SessionStart | PreCompact | Full Continuity |
|----------|-----------|-------------|--------------|------------|-----------------|
| Claude Code | ✓ | ✓ | ✓ | ✓ | Full |
| Gemini CLI | ✓ | ✓ | ✓ | ✓ | Full |
| VS Code Copilot | ✓ | ✓ | ✓ | ✓ | Full |
| Cursor | ✓ | ✓ | ✗ | ✗ | Partial (restore unavailable) |
| OpenCode | Plugin | Plugin | ✗ | Plugin | Partial (restore unavailable) |
| KiloCode | Plugin | Plugin | ? | Plugin | Partial (depends on Kiro plugin) |
| OpenClaw | ✓ (gateway plugin) | ✓ | ✓ | ✓ | Full |
| Codex CLI | ✓ (hook scripts ready) | ✓ (hook scripts ready) | ✓ (hook scripts ready) | ✗ | Partial (dispatch pending) |
| Antigravity | ✗ | ✗ | ✗ | ✗ | None |
| Zed | ✗ | ✗ | ✗ | ✗ | None |
| Kiro | ✓ | ✓ | ✗ | ✗ | Partial (restore unavailable) |
| Pi Coding Agent | ✓ (extension) | ✓ | ✓ | ✓ | Full |

**6. Utility commands work everywhere.**

Inside any AI session, type `ctx stats`, `ctx doctor`, `ctx upgrade`, or `ctx purge` — the LLM calls the MCP tool automatically. From the terminal, run `context-mode doctor`, `context-mode upgrade`, or `bash scripts/ctx-debug.sh`. On Claude Code, slash commands (`/ctx-stats`, `/ctx-doctor`, etc.) are also available.

**7. Privacy-first design.**

Nothing leaves your machine — no telemetry, no cloud sync, no usage tracking, no account required. Your code, prompts, and session data remain local. The SQLite databases live in your home directory and are deleted when the session ends.

## Architecture

### Core Components

| Component | Technology | Purpose |
|-----------|-----------|---------|
| **MCP server** | Node.js + better-sqlite3 | 6 sandbox tools (`ctx_execute`, `ctx_batch_execute`, `ctx_execute_file`, `ctx_index`, `ctx_search`, `ctx_fetch_and_index`) |
| **SQLite FTS5** | SQLite with FTS5 virtual table | Index markdown chunks with BM25 ranking |
| **Hooks** | Platform-specific lifecycle events | PreToolUse (enforce routing), PostToolUse (capture events), SessionStart (restore state), PreCompact (snapshot), UserPromptSubmit (capture decisions) |
| **Extension** | OpenClaw gateway plugin | Native `api.on()` hooks for Pi Agent sessions |

### Deployment Modes

**Claude Code (plugin marketplace)**

```bash
/plugin marketplace add mksglu/context-mode
/plugin install context-mode@context-mode
```

Restart Claude Code or run `/reload-plugins`.

**Gemini CLI (one config file)**

```bash
npm install -g context-mode
```

Add MCP server + hooks to `~/.gemini/settings.json`.

**OpenClaw / Pi Agent (native gateway plugin)**

```bash
git clone https://github.com/mksglu/context-mode.git
cd context-mode
npm run install:openclaw -- /path/to/openclaw-state
```

The installer handles `npm install`, native rebuild, extension registration, and gateway restart via `SIGUSR1`.

**Antigravity / Zed (MCP-only, no hooks)**

Install via MCP config and manually copy `GEMINI.md`/`AGENTS.md` to the project root. No programmatic routing enforcement — ~60% compliance.

## Benchmarks

| Scenario | Raw | Context Mode | Saved |
|----------|-----|--------------|-------|
| Playwright snapshot | 56.2 KB | 299 B | 99% |
| GitHub Issues (20) | 58.9 KB | 1.1 KB | 98% |
| Access log (500 requests) | 45.1 KB | 155 B | 100% |
| Context7 React docs | 5.9 KB | 261 B | 96% |
| Analytics CSV (500 rows) | 85.5 KB | 222 B | 100% |
| Git log (153 commits) | 11.6 KB | 107 B | 99% |
| Test output (30 suites) | 6.0 KB | 337 B | 95% |
| Repo research (subagent) | 986 KB | 62 KB | 94% |

Over a full session: **315 KB of raw output becomes 5.4 KB**. Session time extends from ~30 minutes to ~3 hours.

## Try It

These prompts work out of the box:

**Deep repo research** — 5 calls, 62 KB context (raw: 986 KB, 94% saved)
```
Research https://github.com/modelcontextprotocol/servers — architecture, tech stack,
top contributors, open issues, and recent activity. Then run /context-mode:ctx-stats.
```

**Session continuity** — compaction recovery with full state
```
Start a multi-step task: "Create a REST API with Express — add routes, tests,
and error handling." After 20+ tool calls, type: ctx stats to see the session
event count. When context compacts, the model continues from your last prompt
with tasks, files, and decisions intact — no re-prompting needed.
```

## Security

Context Mode enforces your existing permission rules in the sandbox:

```json
{
  "permissions": {
    "deny": [
      "Bash(sudo *)",
      "Bash(rm -rf /*)",
      "Read(.env)",
      "Read(**/.env*)"
    ]
  }
}
```

Add to your project's `.claude/settings.json`. All platforms read security policies from Claude Code's settings format.

## Development

```bash
git clone https://github.com/mksglu/context-mode.git
cd context-mode && npm install && npm test
```

## License

Elastic License 2.0 (source-available). You can use, fork, modify, and distribute it. Two things you can't do: offer it as a hosted/managed service, or remove licensing notices.

## Relationships

- **SOURCES** [[openclaw-platform|OpenClaw Platform]] — Context Mode runs as a native gateway plugin on OpenClaw/Pi Agent
- **RELATES TO** [[mcp|Model Context Protocol]] — MCP server with 6 sandbox tools
- **RELATES TO** [[session-continuity|Session Continuity]] — SQLite event tracking + compaction recovery
- **RELATES TO** [[sandbox-isolation|Sandbox Isolation]] — Subprocess sandbox with no raw data leakage
- **RELATES TO** [[bm25-ranking|BM25 Ranking]] — Reciprocal Rank Fusion search with Porter stemming

## Key Takeaways

1. **Sandbox-first** — Raw data never enters context; only stdout/results do
2. **SQLite-backed continuity** — Every event tracked, indexed with FTS5/BM25
3. **Hook enforcement** — Programmatic routing on hook-capable platforms; manual files elsewhere
4. **Privacy-first** — Everything local; no telemetry or cloud sync
5. **Session recovery** — Resume exactly where you left off after compaction
6. **Code not data** — LLM writes scripts to analyze; doesn't process data into context
7. **Cross-platform** — Works on 12 platforms via hooks, plugins, or MCP-only mode

## Backlinks

[[src-2026-04-09-user-directive-systemic-shallow-ingestion|Synthesis — User Directive (2026-04-09): Systemic Shallow Ingestion — the Context-Mode Page Built from 60 of 1,057 Lines, and the Four-Part Systemic Fix]]
