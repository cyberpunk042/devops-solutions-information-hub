---
title: Context Mode MCP Server
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
created: 2026-04-09
updated: 2026-12-10
sources:
  - id: github-mksglu-context-mode
    url: https://github.com/mksglu/context-mode
    type: documentation
    accessed: 2026-04-09
tags:
  - mcp-server
  - context-optimization
  - tool-sandbox
  - session-continuity
---

# Context Mode MCP Server

This page synthesizes the [[wikilink:Context Mode MCP Server]] documentation from the raw source captured on 2026-04-09.

## Summary

**Context Mode** is an [[MCP server]] that solves the context window explosion problem in AI agent workflows by sandboxing raw data output and providing session continuity through event indexing and recovery. It operates at the MCP protocol layer—raw data stays in sandboxed subprocesses and never enters the conversation context window.

## Core Features

### Context Saving

- [[wikilink:Tool Sandbox]] - Each tool call spawns an isolated subprocess; only stdout enters context
- 98%+ reduction in context footprint (e.g., Playwright snapshot: 56 KB → 299 B)
- Eleven language runtimes supported: JavaScript, TypeScript, Python, Shell, Ruby, Go, Rust, PHP, Perl, R, Elixir
- Bun auto-detection for 3-5x faster JS/TS execution

### Session Continuity

- [[wikilink:Event Capture]] - Every file edit, git operation, task, error, and user decision tracked in SQLite
- [[wikilink:Compaction Recovery]] - Sessions survive context compaction via snapshot restoration
- [[wikilink:Session Guide]] - After compaction, model receives structured narrative with 15 categories

### Think in Code Paradigm

- LLM programs analysis instead of computing directly
- One script replaces ten tool calls, saving 100x context
- [[wikilink:BM25 Search]] - Query indexed content with semantic ranking

## Platform Support

Context Mode supports twelve platforms with varying hook capabilities:

| Platform | Session Continuity | Routing | Notes |
|---|:---:|:---:|---|
| Claude Code | Full | Hooks | Full hook support with slash commands |
| Gemini CLI | High | Hooks | Missing UserPromptSubmit for user decisions |
| VS Code Copilot | High | Hooks | Same as Gemini CLI |
| Cursor | Partial | Hooks + MDC | `sessionStart` rejected by validator |
| OpenCode | High | Plugin | SessionStart not yet available (issue #14808) |
| OpenClaw / Pi | High | Plugin | Native gateway plugin hooks |
| KiloCode | High | Plugin | Shares OpenCodeAdapter architecture |
| Codex CLI | MCP Active | Hooks pending | `codex_hooks` is Stage::UnderDevelopment |
| Antigravity | None | Manual | Requires `GEMINI.md` copy (~60% compliance) |
| Zed | None | Manual | Requires `AGENTS.md` copy (~60% compliance) |
| Kiro | Partial | Hooks + MDC | `agentSpawn` not yet implemented |
| Pi Coding Agent | High | Extension | Extension hooks for full lifecycle |

## Tools Provided

| Tool | Purpose | Context Saved |
|---|---|---|
| `ctx_batch_execute` | Run multiple commands + queries in one call | 986 KB → 62 KB |
| `ctx_execute` | Run code in 11 languages; only stdout in context | 56 KB → 299 B |
| `ctx_execute_file` | Process files in sandbox; raw content never leaves | 45 KB → 155 B |
| `ctx_index` | Chunk markdown into FTS5 with BM25 ranking | 60 KB → 40 B |
| `ctx_search` | Query indexed content with multiple queries | On-demand retrieval |
| `ctx_fetch_and_index` | Fetch URL, chunk, index; 24h TTL cache | 60 KB → 40 B |
| `ctx_stats` | Show context savings, call counts, statistics | — |
| `ctx_doctor` | Diagnose installation: runtimes, hooks, FTS5, versions | — |
| `ctx_upgrade` | Upgrade to latest from GitHub, rebuild, reconfigure | — |
| `ctx_purge` | Permanently delete all indexed content | — |

## Architecture

### Knowledge Base

- SQLite FTS5 (Full-Text Search 5) virtual table for indexed content
- **BM25 ranking** with Porter stemming and title weighting (5x)
- **Reciprocal Rank Fusion (RRF)** merges Porter stemming and trigram substring search
- **Proximity reranking** boosts passages where query terms appear close together
- **Fuzzy correction** via Levenshtein distance
- **Smart Snippets** intelligent extraction around query matches
- **TTL Cache** - Fresh content (<24h) returns cache hint; stale (>24h) re-fetches silently
- **14-day cleanup** removes content databases older than 14 days

### Session Continuity Flow

```
PreCompact fires
  → Read session events from SQLite
  → Build priority-tiered XML snapshot (≤2 KB)
  → Store snapshot in session_resume table

SessionStart fires (source: "compact")
  → Retrieve stored snapshot
  → Write structured events file → auto-indexed into FTS5
  → Build Session Guide with 15 categories
  → Inject <session_knowledge> directive into context
  → Model continues from last user prompt
```

### Security

- Enforces same permission rules as host platform
- [[wikilink:Permission Rules]] - Block `sudo`, `rm -rf /*`, `.env` reads, etc.
- Commands chained with `&&`, `;`, `|` split and checked separately
- deny always wins over allow; project-level rules override global

## Benchmarks

| Scenario | Raw | Context | Saved |
|---|---|---|---|
| Playwright snapshot | 56.2 KB | 299 B | 99% |
| GitHub Issues (20) | 58.9 KB | 1.1 KB | 98% |
| Access log (500 requests) | 45.1 KB | 155 B | 100% |
| Context7 React docs | 5.9 KB | 261 B | 96% |
| Analytics CSV (500 rows) | 85.5 KB | 222 B | 100% |
| Git log (153 commits) | 11.6 KB | 107 B | 99% |
| Test output (30 suites) | 6.0 KB | 337 B | 95% |
| Repo research (subagent) | 986 KB | 62 KB | 94% |

Over a full session: 315 KB of raw output becomes 5.4 KB. Session time extends from ~30 minutes to ~3 hours.

## Installation Patterns

### Hook-Capable Platforms (Claude Code, Gemini CLI, VS Code Copilot)

1. Install globally: `npm install -g context-mode`
2. Register MCP server in platform config
3. Configure hooks for PreToolUse, PostToolUse, PreCompact, SessionStart
4. Automatic routing via hooks; no file writes required

### Non-Hook Platforms (Zed, Antigravity, Kiro)

1. Install globally: `npm install -g context-mode`
2. Register MCP server in platform config
3. Copy routing instruction file manually (e.g., `GEMINI.md`, `AGENTS.md`, `KIRO.md`)
4. Auto-detected via MCP protocol handshake

### OpenClaw / Pi Agent

1. Clone repository: `git clone https://github.com/mksglu/context-mode.git`
2. Install: `npm run install:openclaw`
3. Gateway restart via SIGUSR1
4. Native gateway plugin hooks; no manual configuration

## Privacy

- **Nothing leaves the machine** - No telemetry, no cloud sync, no usage tracking
- SQLite databases live in home directory (`~/.context-mode/`)
- Local-only operation by design

## License

Elastic License 2.0 (ELv2) - source-available. You can use, fork, modify, distribute. Cannot offer as hosted/managed service or remove licensing notices.

## Key Insights

1. **Context Window Explosion** - Every MCP tool call dumps raw data into the context window. A Playwright snapshot costs 56 KB. After 30 minutes, 40% of context is gone. Context Mode reduces this by 98%+ via sandboxing.

2. **Sandbox Paradigm** - Raw data never enters context. Each `ctx_execute` call spawns an isolated subprocess. Only stdout enters the conversation. This is a mandatory shift from treating the LLM as a data processor to treating it as a code generator.

3. **Session Continuity via Event Indexing** - Context Mode indexes session events into SQLite FTS5 and retrieves only what's relevant via BM25 search. The model picks up exactly where you left off when the conversation compacts.

4. **Platform-Specific Hook Strategies** - Hook-capable platforms (Claude Code, Gemini CLI, VS Code Copilot) provide full session continuity. Non-hook platforms (Zed, Antigravity) rely on manual routing files with ~60% compliance. OpenClaw uses native gateway plugin hooks.

5. **BM25 with RRF and Proximity Reranking** - Search merges Porter stemming and trigram substring results via Reciprocal Rank Fusion. Proximity reranking boosts passages where query terms appear close together.

6. **Privacy by Architecture** - Context Mode operates at the MCP protocol layer with nothing leaving the machine. SQLite databases live locally in the home directory and die when the session ends.

## Relationships

| Page | Relationship | Rationale |
|---|---|---|
| [[wikilink:Tool Sandbox]] | Related | Context Mode's core mechanism for isolating raw data output |
| [[wikilink:Event Capture]] | Related | Structured session event tracking is fundamental to session continuity |
| [[wikilink:Compaction Recovery]] | Related | Session state restoration after context window compaction |
| [[wikilink:BM25 Search]] | Related | Probabilistic relevance ranking used in Context Mode's knowledge base |
| [[wikilink:MCP Servers]] | Related | Context Mode is a Model Context Protocol server implementation |
| [[wikilink:Session Guide]] | Related | Structured narrative provided to model after compaction |

## Related

- [[wikilink:Tool Sandbox]] - Isolated subprocess execution
- [[wikilink:Event Capture]] - Structured session event tracking
- [[wikilink:Compaction Recovery]] - Session state restoration
- [[wikilink:BM25 Search]] - Probabilistic relevance ranking
- [[wikilink:MCP Servers]] - Model Context Protocol ecosystem
