---
title: "Synthesis — AICP CLI — AI Control Platform Command-Line Interface (devops-expert-local-ai README)"
aliases:
  - "Synthesis — AICP CLI"
  - "Synthesis — AICP Command-Line Interface"
  - "AICP CLI Reference"
type: source-synthesis
domain: devops
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-06
updated: 2026-12-06
last_reviewed: 2026-12-06
sources:
  - id: devops-expert-local-ai-readme
    type: documentation
    url: "file:///home/jfortin/devops-expert-local-ai/README.md"
    file: raw/articles/devops-expert-local-ai-readme.md
    title: "devops-expert-local-ai — README.md"
    ingested: 2026-04-24
    authors: "Developer (AICP project)"
tags: [aicp, cli, localai, claude-code, backend-routing, think-mode, edit-mode, act-mode, local-first, privacy, guardrails, metrics, sqlite, agent-daemon, openclaw]
---

# Synthesis — AICP CLI — AI Control Platform Command-Line Interface

## Summary

The `devops-expert-local-ai` README documents **AICP**, a personal AI control platform that orchestrates local (LocalAI) and cloud (Claude Code) backends under the user's control. The CLI (`aicp`) provides a unified interface across three permission modes (think/edit/act), three routing strategies (local/claude/auto), and full session management. Key capabilities:

- **Backend routing**: `local` (LocalAI, fast/private), `claude` (Claude Code, stronger reasoning), `auto` (smart routing by complexity)
- **Permission modes**: `think` (read-only), `edit` (file writes to allowed paths), `act` (run commands)
- **Session management**: persistent sessions (`--session myfeature`), REPL (`-i`), continue previous (`-c`)
- **Observability**: history/replay (`--history`, `--replay`), metrics (`--stats`, SQLite DB), dashboard (`--dashboard`)
- **Guardrails**: secret leak detection (AWS keys, JWTs, PATs), forbidden path blocking (`.env`, `*.key`, `.ssh/`), VRAM-aware setup
- **Developer tooling**: test/lint/type-check targets, benchmark, SQLite metrics queries

**Mission relevance**: AICP is the operator's **control plane** for AI inference - it routes requests to the right backend based on complexity, privacy needs, and cost. The CLI is the human-facing entry point for this system. For OpenClaw, AICP validates the [[infrastructure-over-instructions-for-process-enforcement|Principle 1 — Infrastructure Over Instructions]]: the CLI enforces guardrails via CLI flags and environment variables, not just prose instructions.

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |---|---|
> | **Title** | devops-expert-local-ai — README.md |
> | **Type** | Project documentation (README) |
> | **URL** | `file:///home/jfortin/devops-expert-local-ai/README.md` |
> | **Ingested** | 2026-04-24 |
> | **Project** | devops-expert-local-ai (AICP control platform) |
> | **Main binary** | `aicp` (CLI) |

## Key Insights

> [!success] **Three-layer backend routing — speed vs. reasoning trade-off.**
>
> | Backend | Speed | Privacy | Mode Enforcement |
> |---|---|---|---|
> | **local** (LocalAI) | Fast | 100% local | Advisory (system prompt) |
> | **claude** (Claude Code) | Slower | Cloud | Hard (CLI flags) |
> | **auto** | — | — | Routes by prompt complexity |
>
> This is the canonical implementation of the [[model-local-ai|Model — Local AI]] strategy: fast private inference for simple tasks, cloud reasoning for complex work. The `auto` mode implements [[infrastructure-over-instructions-for-process-enforcement|Principle 1]]: the routing logic is infrastructure (based on prompt complexity), not a human decision.

> [!success] **Three permission modes — least-privilege enforcement.**
>
> | Mode | Can Read | Can Edit Files | Can Run Commands |
> |---|---|---|---|---|
> | **think** | ✓ | — | — |
> | **edit** | ✓ | ✓ (allowed paths only) | — |
> | **act** | ✓ | ✓ | ✓ |
>
> This implements **least privilege at the CLI layer**: even if the AI wants to act, it can only do what the mode allows. The `guardrails.allowed_paths` whitelist extends this to path-level enforcement. For OpenClaw, this validates [[structured-context-governs-agent-behavior-more-than-content|Principle 2]]: the mode flag is structured context that governs what the agent can do.

> [!success] **Session persistence enables long-running agent workflows.**
>
> - **`--session myfeature`**: persist conversation across multiple calls
> - **`-i`**: interactive REPL with streaming (LocalAI)
> - **`-c`**: continue last session
> - **`-r my-session`**: resume by name/ID
>
> This is essential for **agent workflows** where context needs to persist across multiple interactions. The session history is stored in `~/.aicp/history` and can be exported/replayed via `--history` and `--replay`.

> [!success] **SQLite metrics DB enables operational visibility.**
>
> ```bash
> export AICP_DB_FILE=~/.aicp/metrics.db
> sqlite3 ~/.aicp/metrics.db "SELECT backend, COUNT(*), AVG(duration_seconds) FROM tasks GROUP BY backend;"
> sqlite3 ~/.aicp/metrics.db "SELECT DATE(timestamp) AS day, SUM(total_tokens) FROM tasks GROUP BY day;"
> ```
>
> The metrics DB is rebuilt from JSONL event logs via `make db-rebuild`. This is the **operational feedback loop**: the CLI records every task, and the metrics DB enables analysis of backend performance, token usage, and session patterns.

> [!success] **Guardrails at the CLI layer — enforcement, not just warnings.**
>
> - **Think mode**: response scanner warns if local model outputs shell commands or file writes
> - **Edit/Act mode**: blocked on forbidden paths (`.env`, `*.key`, `*secret*`, `.ssh/`) and optional whitelist
> - **Secret-leak detection**: all responses scanned for AWS keys, JWTs, private key blocks, GitHub PATs, bearer tokens
> - **VRAM-aware setup**: `make setup` auto-selects the largest model that fits your GPU
>
> This validates [[infrastructure-over-instructions-for-process-enforcement|Principle 1]]: guardrails are enforced via CLI logic, not just "remember to..." instructions.

> [!success] **Agent daemon enables background orchestration.**
>
> ```bash
> make agent-up          # start aicp-agent on port 9100 (PID-tracked)
> make agent-down        # stop
> make install-service   # install as systemd user service (auto-start on login)
> make uninstall-service # remove service
> ```
>
> The agent daemon listens on port 9100 and can be invoked by other tools via HTTP. This enables **orchestration**: other systems can submit tasks to AICP without going through the CLI.

## Deep Analysis

### Connection to AICP Session Handoff

The [[src-aicp-session-2026-04-24-handoff|AICP Session Handoff: 2026-04-24]] documents the **compute-side execution**: Kimi K2.6 inference setup, local inference via llama.cpp, cloud spend analysis. This README documents the **CLI interface** to that infrastructure. Together, they form a complete picture:
- Handoff: "What infrastructure was built?"
- README: "How do you interact with it?"

### Connection to OpenClaw's Agent Skills

OpenClaw's agent skills (per the [[openclaw-agent-skills|OpenClaw Agent Skills]]) need a control plane to route requests to the right backend. AICP provides that control plane:
- **Local inference** → OpenClaw can use LocalAI via AICP's `local` backend
- **Cloud reasoning** → OpenClaw can use Claude Code via AICP's `claude` backend
- **Auto-routing** → OpenClaw can let AICP decide based on complexity

The AICP CLI is the **orchestration layer** for OpenClaw's agent system.

### Connection to Infrastructure-Over-Instructions Principle

AICP implements [[infrastructure-over-instructions-for-process-enforcement|Principle 1 — Infrastructure Over Instructions]] at multiple layers:

| Layer | Infrastructure | Not Instructions |
|---|---|---|
| **Backend routing** | `aicp "prompt" -b auto` | "Decide which backend to use" |
| **Mode enforcement** | `aicp "prompt" -m think` | "Don't write files" |
| **Path blocking** | `guardrails.allowed_paths` | "Don't write to .env" |
| **Secret detection** | Response scanner | "Don't leak secrets" |
| **Session persistence** | `--session myfeature` | "Remember context" |

The CLI is pure infrastructure: it enforces rules via flags and configuration, not human memory.

### Composition with MCP

The README doesn't mention MCP (Model Context Protocol) explicitly, but the agent daemon (`make agent-up` on port 9100) can be configured as an MCP server. The AICP CLI can be extended to support MCP tool calling via:
1. Add MCP server configuration to the agent daemon
2. Extend the CLI to forward MCP tool calls to the backend
3. Implement MCP protocol compliance in the response parser

For OpenClaw, AICP is a candidate **MCP client** for routing tool calls to the right backend.

## Open Questions

> [!question] What's the default timeout for `aicp "prompt"` calls?
> The README shows examples but doesn't specify timeouts. For long-running reasoning tasks (e.g., Kimi K2.6 on CPU), the timeout might need to be >600s. Operator-decision for `aicp` configuration.

> [!question] How does AICP handle tool calling from the backends?
> The README documents CLI flags and modes but doesn't mention tool calling. Does AICP forward tool calls to backends? Does it parse tool outputs? This is critical for agent workflows.

> [!question] Can AICP's guardrails be extended for custom patterns?
> The README lists secret leak detection for AWS keys, JWTs, PATs, etc. Can custom patterns be added? This matters for OpenClaw's proprietary patterns.

> [!question] What's the performance profile for multi-GPU setup (`make local-up-multi`)?
> The README mentions multi-GPU support but doesn't document throughput or latency improvements. This matters for choosing between local and cloud backends.

## Relationships

- BUILDS ON: [[src-aicp-session-2026-04-24-handoff|AICP Session Handoff: 2026-04-24]] — CLI is the user-facing interface to the infrastructure built in that session
- BUILDS ON: [[openclaw-agent-skills|OpenClaw Agent Skills]] — AICP provides the control plane for routing agent skill requests to the right backend
- BUILDS ON: [[infrastructure-over-instructions-for-process-enforcement|Principle 1 — Infrastructure Over Instructions]] — AICP enforces guardrails via CLI flags, not human memory
- BUILDS ON: [[structured-context-governs-agent-behavior-more-than-content|Principle 2 — Structured Context Governs Agent Behavior]] — Permission modes and backend routing are structured context that govern agent behavior
- BUILDS ON: [[model-local-ai|Model — Local AI]] — AICP's `local` backend routes to LocalAI for private inference
- RELATES TO: [[mcp-client-integration-guide|MCP Client Integration Guide]] — AICP's agent daemon can be configured as an MCP server

## Backlinks

[[AICP Session Handoff: 2026-04-24]]
[[OpenClaw Agent Skills]]
[[infrastructure-over-instructions-for-process-enforcement|Principle 1 — Infrastructure Over Instructions]]
[[structured-context-governs-agent-behavior-more-than-content|Principle 2 — Structured Context Governs Agent Behavior]]
[[Model — Local AI]]
[[MCP Client Integration Guide]]
