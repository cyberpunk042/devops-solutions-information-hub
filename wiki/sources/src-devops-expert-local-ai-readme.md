---
title: "devops-expert-local-ai README — AICP Personal AI Control Platform"
type: source-synthesis
domain: devops
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-07
updated: 2026-12-07
sources:
  - id: devops-expert-local-ai-readme
    type: documentation
    url: /home/jfortin/devops-expert-local-ai/README.md
    file: raw/articles/devops-expert-local-ai-readme.md
    author: operator
    published: 2026-04-24
    ingested: 2026-04-24
tags:
  - devops-expert-local-ai
  - aicp
  - devops-platform
  - local-ai
  - cli-tool
  - local-first
---

# devops-expert-local-ai README — AICP Personal AI Control Platform

## Summary

AICP (AI Control Platform) is a personal AI control workspace that orchestrates local and cloud AI backends under user control. It provides a unified CLI that routes to LocalAI (for local inference) or Claude Code (for stronger reasoning), with modes for think (read-only), edit (file changes), and act (run commands). The platform supports GPU acceleration, conversation sessions, task replay, metrics, and a dashboard TUI.

> [!info] Source Reference
> | Attribute | Value |
> |-----------|-------|
> | Source | devops-expert-local-ai — README.md |
> | Type | documentation |
> | URL | /home/jfortin/devops-expert-local-ai/README.md |
> | Date | Published 2026-04-24, Ingested 2026-04-24 |
> | Key claim | AICP gives users control over AI backends: local-first, cloud when needed |

## Key Insights

### 1. Architecture and Quick Start

AICP follows a simple pipeline: `You → AICP → (LocalAI | Claude Code) → Your Project`. Setup is single-command:
- `make setup` — auto-selects model by VRAM (6 GB+ default, 3 GB for low-vram variant)
- `make check` — validates all components
- GPU passthrough via `make install-nvidia-toolkit` (one-time setup)

### 2. CLI Modes and Backends

| Mode | Read | Edit Files | Run Commands |
|------|------|------------|--------------|
| **think** | ✓ | — | — |
| **edit** | ✓ | ✓ (allowed paths only) | — |
| **act** | ✓ | ✓ | ✓ |

| Backend | Speed | Privacy | Mode Enforcement |
|---------|-------|---------|-----------------|
| **local** (LocalAI) | Fast | 100% local | Advisory (system prompt) |
| **claude** (Claude Code) | Slower | Cloud | Hard (CLI flags) |
| **auto** | — | — | Routes by prompt complexity |

Defaults: `aicp "prompt"` uses `think` mode + `local` backend. Override with `-m` and `-b`.

### 3. Conversation and Session Support

- `--session myfeature "prompt"` — persists context; list/delete with `--session-list` / `--session-delete`
- `-i` — interactive REPL (LocalAI, streaming)
- `-c` / `-c "continue"` — continue last session; `-r my-session` resume by name
- `--replay <ID>` — replay past tasks

### 4. System Health and Observability

- `--check` — config + backend + GPU health
- `--dashboard` — live TUI (Ctrl+C to exit)
- `--control` / `--control myproject` — project overview
- `--router-debug "prompt"` — see routing decision table
- `--history` / `--history 5` — last N tasks

### 5. Metrics and SQLite Storage

```bash
export AICP_DB_FILE=~/.aicp/metrics.db
make db-rebuild  # import existing history

# Example queries
sqlite3 ~/.aicp/metrics.db "SELECT backend, COUNT(*), AVG(duration_seconds) FROM tasks GROUP BY backend;"
sqlite3 ~/.aicp/metrics.db "SELECT DATE(timestamp) AS day, SUM(total_tokens) FROM tasks GROUP BY day;"
```

### 6. Environment Variables

```bash
export AICP_DEFAULT_MODE=think
export AICP_DEFAULT_BACKEND=local
export AICP_PROJECT_PATH=/my/project
export AICP_HOME=~/.aicp
export AICP_HISTORY_DIR=~/.aicp/history
export AICP_LOG_FILE=~/.aicp/events.jsonl
export AICP_DB_FILE=~/.aicp/metrics.db
```

### 7. Shell Aliases

```bash
alias think='aicp -m think -b local'
alias ask='aicp -m think -b claude'
alias edit='aicp -m edit -b claude'
alias act='aicp -m act -b claude'
alias chat='aicp -i'
alias thinkauto='aicp -m think -b auto'
```

### 8. Guardrails

- **Think mode**: read-only; response scanner warns if local model outputs shell/file writes
- **Edit/Act mode**: blocked on forbidden paths (`.env`, `*.key`, `*secret*`, `.ssh/`) and optional whitelist
- **Secret-leak detection**: scans all responses for AWS keys, JWTs, private key blocks, GitHub PATs, bearer tokens
- **VRAM-aware setup**: `make setup` auto-selects largest model that fits GPU

### 9. LocalAI Management

```bash
make local-up          # start LocalAI container
make local-down        # stop
make local-status      # container + API status
make local-logs        # tail logs
make local-up-multi    # multi-GPU (docker-compose.multi-gpu.yaml)

make model-list-remote # curated catalog (7 models)
make model-download MODEL=f.gguf URL=...
```

### 10. Development and Testing

```bash
make test              # unit tests (fast)
make test-all          # all tests including integration
make lint              # ruff check
make format            # ruff format
make type-check        # mypy
make benchmark         # model latency
```

### 11. Agent Daemon

```bash
make agent-up          # start aicp-agent on port 9100 (PID-tracked)
make agent-down        # stop
make install-service   # systemd user service (auto-start on login)
make uninstall-service # remove service
```

### 12. Principles

1. You are in control, not the AI
2. Backends are tools, not masters
3. Local-first, cloud when needed
4. Keep it simple and usable
5. Add complexity only when it earns its place

## Relationships

- [[AICP]] — the backend AI platform that implements this context
- [[devops-expert-local-ai-agents]] — AGENTS.md cross-tool agent context
- [[devops-expert-local-ai-claude]] — CLAUDE.md tool-specific override

---

*Source synthesized from `raw/articles/devops-expert-local-ai-readme.md` (248 lines). Ingested 2026-04-24.*
