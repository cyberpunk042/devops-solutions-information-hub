---
title: "Synthesis: mksglu/context-mode — MCP Server for Context Window Optimization"
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
maturity: seed
created: 2026-04-09
updated: 2026-12-03
sources:
  - id: mksglu-context-mode
    type: documentation
    url: "https://github.com/mksglu/context-mode"
tags:
  - mcp
  - context-management
  - sandbox
  - session-continuity
  - context-optimization
  - tool-routing
  - fts5
  - bm25
  - openclaw
layer: 1
---

# Synthesis: mksglu/context-mode — MCP Server for Context Window Optimization

## Summary

Context Mode is an MCP (Model Context Protocol) server that solves the three core dimensions of context window overflow: (1) **context saving** via sandboxed tool execution that prevents raw data from entering the conversation context, (2) **session continuity** via SQLite-backed event capture and FTS5/BM25 search so agents resume exactly where they left off after compaction, and (3) **think-in-code** paradigm where the LLM writes scripts to compute results rather than processing data in context. It supports 12 AI platforms with varying degrees of hook integration — full session continuity on Claude Code, Gemini CLI, VS Code Copilot, OpenClaw, and Pi Agent; partial on Cursor, OpenCode, KiloCode, and Codex CLI; none on Antigravity, Kiro, and Zed (routing via manual instruction files only). For OpenClaw gateway Pi Agent sessions, it runs as a native plugin with full lifecycle hook support via `api.on()` and `api.registerHook()`.

> [!info] Source Reference
> | Attribute | Value |
> |-----------|-------|
> | Source | mksglu/context-mode GitHub repository |
> | Type | documentation (README + 12 platform adapters + benchmark data) |
> | Maintainer | mksglu |
> | License | ELv2 (Elastic License 2.0) |
> | Project home | https://github.com/mksglu/context-mode |
> | Package | npm context-mode |
> | Ingested | 2026-04-09 |

## Key Insights

> [!abstract] Three orthogonal solutions to context window overflow
> 1. **Sandboxed execution** — raw data stays in subprocess, only stdout enters context.
> 2. **SQLite-backed continuity** — events captured, compacted, retrieved via FTS5+BM25.
> 3. **Think-in-code paradigm** — agent writes scripts to compute, not process.

1. **Context-mode is an MCP server, not a CLI filter.** It operates at the MCP protocol layer: every `ctx_execute`, `ctx_execute_file`, or `ctx_batch_execute` call spawns an isolated subprocess, captures its stdout, and *only* that stdout enters the conversation context. Raw data (log files, API responses, snapshots, CSVs) never leaks into context. This is fundamentally different from output post-processing — it intercepts at the source.

2. **Sandboxed execution reduces context by 94–100% across common patterns.** Benchmarks show:
   - Playwright snapshot: 56.2 KB → 299 B (99% saved)
   - 20 GitHub issues: 58.9 KB → 1.1 KB (98%)
   - 500-request access log: 45.1 KB → 155 B (100%)
   - 7.5 MB JSON API: 7.5 MB → 0.9 KB (99%)
   - Repo research (subagent): 986 KB → 62 KB (94%)
   - Full session: 315 KB raw → 5.4 KB context.

3. **Session continuity is built on SQLite FTS5 with BM25 ranking.** Every meaningful event (file edits, git ops, errors, user decisions, tasks) is captured via hooks and stored in a per-project SQLite database. When the conversation compacts (or resumes with `--continue`), the model reconstructs working state by retrieving priority-tiered snapshots (≤2 KB XML) and injecting a **Session Guide** with 15 categories (Last Request, Tasks, Files Modified, Unresolved Errors, Git, Project Rules, MCP Tools Used, etc.). This is not simple message history — it's structured event indexing.

4. **FTS5+BM25 search uses Porter stemming, trigram substring, RRF merging, proximity reranking, and fuzzy correction.** Querying indexed content returns smart snippets (windows around matches) rather than truncation. Multi-term queries get proximity boosting. Typos are corrected via Levenshtein distance before re-search. Title/heading weights are 5× in BM25 scoring for precise navigation.

5. **Platform hook support splits into three tiers.**
   - **Tier 1 (full session continuity)**: Claude Code, Gemini CLI, VS Code Copilot, OpenClaw, Pi Agent — all hooks fire (PreToolUse, PostToolUse, PreCompact, SessionStart, UserPromptSubmit where applicable).
   - **Tier 2 (partial)**: Cursor, OpenCode, KiloCode, Codex CLI — capture tool events via hooks but SessionStart (compaction restore) is not yet implemented by the platform.
   - **Tier 3 (no hooks, instruction files only)**: Antigravity, Kiro, Zed — routing enforced via manually copied `.md` files (~60% compliance). Auto-detected via MCP handshake (`clientInfo.name`).

6. **OpenClaw gateway runs context-mode as a native plugin with full lifecycle hooks.** Unlike other platforms that use shell-based MCP server hooks, OpenClaw registers 8 hooks via `api.on()` (lifecycle) and `api.registerHook()` (commands). The plugin intercepts Read/Write/Edit/Bash tools, captures session events, builds compaction snapshots, and restores state after compaction/resume — no separate MCP server, no shell invocation overhead. Minimum gateway version: >2026.1.29 (fixes `api.on()` lifecycle hook handling).

7. **Security enforcement extends your existing permission model to the sandbox.** Context Mode respects the same deny/allow rules you configure for Claude Code settings (`~/.claude/settings.json` or project `.claude/settings.json`). Commands chained with `&&`, `;`, or `|` are split and each part checked separately; `deny` always wins over `allow`; project-level rules override global. Example: if `Bash(sudo *)` is blocked, `ctx_execute` cannot run `sudo apt update`.

8. **Utility commands (`ctx stats`, `ctx doctor`, `ctx upgrade`, `ctx purge`) work everywhere.** Inside any AI session, type the command; the model calls the MCP tool automatically. From terminal: `context-mode doctor`, `context-mode upgrade`. The debug script (`bash scripts/ctx-debug.sh`) produces a single pasteable markdown report with OS info, runtime versions, better-sqlite3 status, adapter detection, config files (redacted), hook validation, FTS5/SQLite test, executor test, process check, session databases, and environment variables.

> [!warning] Without hooks, one unrouted tool can wipe out all savings
> Routing instruction files (`CLAUDE.md`, `GEMINI.md`, `copilot-instructions.md`, etc.) are *only* guidance for the model — they cannot block dangerous commands. Without hooks enabled, one unrouted `curl` or Playwright snapshot dumps 56 KB into context, wiping out an entire session's worth of savings. Always enable hooks where supported.

## Deep Analysis

### Sandbox Execution Pattern

Context Mode's core innovation is treating the LLM as a *code generator* rather than a *data processor*. Instead of reading 50 files into context to count functions, the agent writes a Node.js/Python/Shell script that performs the counting and `console.log()`s only the result. One script replaces ten tool calls and saves 100× context.

**Execution modes:**
- `ctx_execute` — runs a single snippet in an isolated subprocess; only stdout enters context.
- `ctx_execute_file` — processes a file in sandbox; raw content never leaves; returns structured result.
- `ctx_batch_execute` — runs multiple commands or searches multiple queries in ONE call (reduces overhead).

**Language support:** 11 runtimes (JavaScript, TypeScript, Python, Shell, Ruby, Go, Rust, PHP, Perl, R, Elixir). Bun auto-detection for 3–5× faster JS/TS execution.

**Authenticated CLI passthrough:** `gh`, `aws`, `gcloud`, `kubectl`, `docker` inherit environment variables and config paths without exposing them to the conversation — secrets stay out of context.

**Intent-driven filtering:** When output exceeds 5 KB and an `intent` parameter is provided, Context Mode switches from raw stdout to indexing + search: the full output is indexed into FTS5, queried for sections matching the intent, and only relevant matches returned. Vocabulary of searchable terms enables follow-up queries without re-execution.

### Session Continuity Architecture

Context Mode's session continuity requires four hooks working together:

| Hook | Role | Claude Code | Gemini CLI | VS Code Copilot | Cursor | OpenCode | KiloCode | OpenClaw | Codex CLI | Antigravity | Kiro | Zed | Pi |
|------|------|:-----------:|:----------:|:---------------:|:------:|:--------:|:--------:|:--------:|:---------:|:-----------:|:----:|:---:|:--:|
| PreToolUse | Enforces sandbox routing before tool execution | ✓ | – | – | ✓ | – | – | – | ✓ | – | ✓ | – | ✓ (tool_call) |
| PostToolUse | Captures events after each tool call | ✓ | ✓ | ✓ | ✓ | Plugin | Plugin | Plugin | ✓ | – | ✓ | – | ✓ (tool_result) |
| UserPromptSubmit | Captures user decisions and corrections | ✓ | – | – | – | – | – | – | – | – | – | – | – |
| PreCompact | Builds snapshot before compaction | ✓ | ✓ | ✓ | – | Plugin | Plugin | Plugin | – | – | – | – | ✓ (session_before_compact) |
| SessionStart | Restores state after compaction or resume | ✓ | ✓ | ✓ | – | – | – | Plugin | ✓ | – | – | – | ✓ (session_start) |

**Event capture tiers:**
- **Critical (P1)**: Files (read/edit/write/glob/grep), Tasks (create/update/complete), Rules (CLAUDE.md/GEMINI.md/AGENTS.md paths), User Prompts (every message for last-prompt restore).
- **High (P2)**: Git (checkout/commit/merge/rebase/stash/push/pull/diff/status), Decisions (user corrections/preferences), Errors (tool failures, non-zero exit codes), Environment (cwd changes, venv/nvm/conda/package installs).
- **Normal (P3)**: MCP Tools (all `mcp__*` calls), Subagents (agent invocations), Skills (slash commands), Role (behavioral directives), Intent (session mode classification), Data (large pasted data >1 KB).

**Snapshot structure:** When `PreCompact` fires, Context Mode reads all session events from SQLite, builds a priority-tiered XML snapshot (≤2 KB), and stores it in `session_resume` table. When `SessionStart` fires (source: "compact"), it retrieves the snapshot, writes structured events to file, auto-indexes into FTS5, builds the 15-category Session Guide, and injects `<session_knowledge>` directive into context.

**Progressive throttling for search:**
- Calls 1–3: Normal results (2 per query)
- Calls 4–8: Reduced results (1 per query) + warning
- Calls 9+: Blocked — redirects to `ctx_batch_execute`

**TTL cache:** Indexed URLs persist for 24 hours; repeated fetches skip network entirely. 14-day cleanup removes databases and sources older than 14 days on startup.

### Platform-Specific Install Patterns

**Claude Code:**
```bash
/plugin marketplace add mksglu/context-mode
/plugin install context-mode@context-mode
```
Automatic hook registration via SessionStart hook; routing via runtime instructions (no file written to project). Slash commands: `/context-mode:ctx-stats`, `/context-mode:ctx-doctor`, `/context-mode:ctx-upgrade`, `/context-mode:ctx-purge`.

**OpenClaw (native gateway plugin):**
```bash
git clone https://github.com/mksglu/context-mode.git
cd context-mode && npm run install:openclaw
```
Uses `$OPENCLAW_STATE_DIR` (default: `/openclaw`). Handles `npm install`, build, native `better-sqlite3` rebuild, extension registration in `runtime.json`, and gateway restart via SIGUSR1. Minimum version: >2026.1.29 (fixes `api.on()` lifecycle hooks).

**Cursor:**
Requires manual routing file copy because SessionStart hook is rejected by Cursor's validator:
```bash
cp node_modules/context-mode/configs/cursor/context-mode.mdc .cursor/rules/context-mode.mdc
```
Hooks (`preToolUse`, `postToolUse`, `stop`) enforce routing programmatically; `.mdc` file provides routing instructions for model awareness.

**Antigravity, Kiro, Zed:**
No hook support — routing enforced solely via manually copied `.md` files (~60% compliance). Auto-detected via MCP protocol handshake (`clientInfo.name`). No session continuity possible.

### Security Enforcement

Context Mode does not introduce new permissions — it extends your existing model to the sandbox. Security rules live in Claude Code's settings format (read by all platforms) at `~/.claude/settings.json` or project `.claude/settings.json`:

```json
{
  "permissions": {
    "deny": [
      "Bash(sudo *)",
      "Bash(rm -rf /*)",
      "Read(.env)",
      "Read(**/.env*)"
    ],
    "allow": [
      "Bash(git:*)",
      "Bash(npm:*)"
    ]
  }
}
```

Pattern: `Tool(what to match)` where `*` means "anything". Commands chained with `&&`, `;`, or `|` are split and each part checked separately. `deny` always wins over `allow`. More specific (project-level) rules override global ones.

### Utility Commands

| Command | Description |
|---------|-------------|
| `ctx stats` | Context savings — per-tool breakdown, tokens consumed, savings ratio. |
| `ctx doctor` | Diagnostics — runtimes, hooks, FTS5, plugin registration, versions. |
| `ctx upgrade` | Pull latest, rebuild, migrate cache, fix hooks. |
| `ctx purge` | Permanently delete all indexed content from the knowledge base. |

From terminal (no AI session required):
```bash
context-mode doctor
context-mode upgrade
bash scripts/ctx-debug.sh  # full diagnostic report for bug reports
```

## Open Questions

- Does OpenClaw gateway <2026.1.29 support the fallback DB snapshot reconstruction when compaction hooks fail? The docs mention "falls back to DB snapshot reconstruction" but this is not explicit in the OpenClaw adapter docs.
- Is the `ctx_stats` output structured enough to be parsed programmatically for CI/CD dashboards? The docs show markdown output; JSON would be useful for automation.
- How does Context Mode handle concurrent sessions on the same project? SQLite database lock contention? The per-project `~/.context-mode/content/` structure implies isolation but session-level locking is not documented.
- What is the exact TTL behavior for `ctx_fetch_and_index`? "24h TTL cache — repeat calls skip network" — does this reset on each access, or is it a hard deadline from initial fetch?

## Relationships

- RELATES TO: [[src-claude-agent-sdk-and-managed-agents|Synthesis — Claude Agent SDK and Managed Agents]] — context-mode is the MCP server pattern for sandboxed tool execution that Claude Code's agent SDK hooks into
- RELATES TO: [[src-pydantic-ai-typed-agent-framework|Synthesis — Pydantic AI: Typed Agent Framework]] — both are infrastructure patterns for harness engineering; context-mode solves context overflow, Pydantic AI solves typed tool interfaces
- RELATES TO: [[src-vercel-opensrc-toolkit|Synthesis — Vercel Opensrc Toolkit]] — shared focus on open-source MCP ecosystem and platform integration patterns
- RELATES TO: [[root-ghostproxy-m004-sessions-and-context-window|OpenClaw context-mode integration]] — context-mode as native gateway plugin for root-ghostproxy Pi Agent sessions

## Backlinks

[[src-claude-agent-sdk-and-managed-agents|Synthesis — Claude Agent SDK and Managed Agents]]
[[src-pydantic-ai-typed-agent-framework|Synthesis — Pydantic AI: Typed Agent Framework]]
[[Synthesis — Vercel Opensrc Toolkit]]
[[OpenClaw context-mode integration]]
