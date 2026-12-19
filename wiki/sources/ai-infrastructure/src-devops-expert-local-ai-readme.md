---
title: "Synthesis — AICP README.md (devops-expert-local-ai): User-Facing Surface of the AI Control Platform — One-Command Setup, CLI Reference, Permission Modes, Guardrails, SQLite Metrics"
type: source-synthesis
domain: ai-infrastructure
status: synthesized
confidence: high
maturity: seed
created: 2026-12-19
updated: 2026-12-19
sources:
  - id: aicp-readme-md-devops-expert-local-ai
    type: documentation
    project: aicp
    path: README.md
    file: raw/articles/devops-expert-local-ai-readme.md
    description: "README.md from the devops-expert-local-ai (AICP) project — a 2026-04-24 capture of the human/user-facing entry document of the AI Control Platform: one-command VRAM-aware setup, GPU (NVIDIA Container Toolkit) acceleration path, full CLI reference (modes, backends, streaming, sessions, REPL, history/replay, dashboard, control plane, router debug, approval workflow, pipeline, model management, skills, project management), think/edit/act permission-mode matrix, backend comparison (local/claude/auto), environment variables, shell aliases, LocalAI make targets, development targets, agent daemon + systemd service, guardrails (forbidden paths, secret-leak detection), SQLite metrics, and the five operating principles."
tags:
  - aicp
  - devops-expert-local-ai
  - readme
  - cli-reference
  - permission-modes
  - guardrails
  - localai
  - vram-aware-setup
  - sqlite-metrics
  - operator-surface
  - source-synthesis
relationships:
  - verb: relates-to
    targets:
      - Synthesis — AICP CLAUDE.md (devops-expert-local-ai): Layer-2 Claude-Code Delta Context, Gateway-Parseable Identity Profile, Post-Anthropic Mission, 9 Config Profiles, 64-Tool MCP Surface
      - Synthesis — AICP AGENTS.md (devops-expert-local-ai): Universal Cross-Tool Agent Context Layer, Stage Gates, 9 Methodology Chains, Second-Brain Connection
      - AICP
---

# Synthesis — AICP README.md: The User-Facing Surface of the AI Control Platform

> [!info] Source Reference
>
> | Attribute | Value |
> |-----------|-------|
> | File | `README.md` from `~/devops-expert-local-ai` (AICP) |
> | Captured | 2026-04-24 (raw/articles/devops-expert-local-ai-readme.md, 248 lines) |
> | Project | AICP — backend AI platform (Python 3.11+), phase=production |
> | Layer role | Human/user-facing entry document (complements the AGENTS.md/CLAUDE.md agent-context layers) |
> | Sibling captures | `devops-expert-local-ai-agents.md` (AGENTS.md), `devops-expert-local-ai-claude.md` (CLAUDE.md) |

## Summary

This raw capture is the **README.md** of AICP (`devops-expert-local-ai`), the human-facing entry document of the operator's personal AI Control Platform, captured 2026-04-24 alongside the project's two agent-context files. Where AGENTS.md and CLAUDE.md address AI tools reading the project, the README addresses the operator: it opens with the platform's one-line contract — "You → AICP → (LocalAI | Claude Code) → Your Project" and the slogan "orchestrates local and cloud AI backends under your control — not theirs" — then walks through one-command setup, the full CLI surface, the permission-mode model, guardrails, and observability.

Read as a synthesis source, the README is notable for three things: (1) it makes the **VRAM-aware onboarding path** explicit (auto-select the largest model that fits the GPU; a separate one-time NVIDIA Container Toolkit step when GPU passthrough fails), (2) it documents the **think/edit/act permission-mode matrix** and the enforcement asymmetry between backends (advisory system-prompt enforcement on local models vs hard CLI-flag enforcement on Claude Code), and (3) it exposes the **guardrail and secret-leak-detection layer** as user-visible features rather than internals — forbidden paths (`.env`, `*.key`, `*secret*`, `.ssh/`), optional allowed-paths whitelist, and response scanning for AWS keys, JWTs, private-key blocks, GitHub PATs, and bearer tokens.

## Key Insights

### 1. One-command setup with a VRAM-tiered fallback ladder

`make setup` is the single entry point (venv, deps, model download, LocalAI build), and it auto-selects the model by available VRAM (6GB+ default). Degraded paths are first-class commands, not manual instructions: `make setup-low-vram` (phi3-mini, 3GB VRAM), `make setup-claude-only` (Python + Claude Code, no LocalAI at all), `make setup-force` (re-run everything), and `make check-prereqs` (verify Python/Docker/GPU before setup). The GPU acceleration path is separated out as a one-time sudo step (`make install-nvidia-toolkit` → `make setup-force` → `make check`) for when passthrough fails — a clean division between the unprivileged happy path and the one privileged intervention.

### 2. The CLI reference doubles as the permission-mode and backend matrix

The CLI section is organized around two orthogonal axes. **Modes**: think (read/analyze/plan only), edit (file changes in allowed paths), act (run commands — highest power). **Backends**: local (LocalAI — fast, 100% local), claude (Claude Code — slower, cloud, stronger reasoning), auto (route by prompt complexity). The backend table records an important enforcement asymmetry: mode enforcement on the local backend is **advisory** (system prompt only — a local model can be talked into emitting shell commands), while on Claude Code it is **hard** (CLI flags). The response scanner in think mode is the compensating control: it warns when a local model outputs shell commands or file writes. This is the concrete implementation of the "user is in control, not the AI" principle.

Beyond the axes, the CLI covers the operational surface: streaming (SSE for local), conversation sessions that persist history across single-shot calls, an interactive REPL, Claude Code session continuation/resume (`-c`, `-r`), task history with replay (`--history`, `--replay <ID>`), per-backend metrics (`--stats`), a live TUI dashboard, a project control plane, router debugging (`--router-debug` shows WHY a backend was chosen), an approval workflow (plan first, execute on approval — the human-in-the-loop gate for act-mode), multi-step pipelines from YAML, model management (list/info/benchmark, `--auto-config` GPU-aware optimiser), skills (list/run/create), and project registration/targeting.

### 3. Guardrails as user-visible product surface

The README's guardrail section states the safety model plainly: think mode is read-only with a response scanner; edit/act modes are blocked on forbidden paths (`.env`, `*.key`, `*secret*`, `.ssh/`) plus an optional `guardrails.allowed_paths` whitelist; ALL responses are scanned for secret-leak patterns (AWS keys, JWTs, private-key blocks, GitHub PATs, bearer tokens); and setup is VRAM-aware. Publishing this in the README (rather than burying it in code docs) means the operator onboarding surface and the safety surface are the same document.

### 4. Observability: JSONL events + queryable SQLite metrics

Two persistence layers are documented: `AICP_LOG_FILE` (append-only JSONL event log per task) and `AICP_DB_FILE` (SQLite metrics DB). The README includes worked sqlite3 queries — per-backend count/average-duration aggregation and per-day token sums — making cost/latency analysis a two-line exercise instead of a dashboard dependency. `make db-rebuild` imports existing history JSON into the DB, so the metrics layer can be backfilled.

### 5. Daemon and service integration

The agent daemon (`make agent-up`, port 9100, PID-tracked) and its systemd user-service install (`make install-service`, auto-start on login) show the platform's path from interactive CLI to always-on background service — the fleet-facing deployment shape described in the CLAUDE.md capture's AICP↔Fleet section.

### 6. The five principles close the document

The README ends with the same five principles the CLAUDE.md capture records (you are in control; backends are tools not masters; local-first cloud-when-needed; keep it simple and usable; add complexity only when it earns its place) — confirming the operating principles are stated once for humans (README) and once for agents (context files), verbatim-aligned.

## Relationships

- RELATES-TO [[Synthesis — AICP CLAUDE.md (devops-expert-local-ai): Layer-2 Claude-Code Delta Context, Gateway-Parseable Identity Profile, Post-Anthropic Mission, 9 Config Profiles, 64-Tool MCP Surface]] — the agent-facing counterpart; profiles, routing tiers, and the fleet connection are documented there, the operator surface here.
- RELATES-TO [[Synthesis — AICP AGENTS.md (devops-expert-local-ai): Universal Cross-Tool Agent Context Layer, Stage Gates, 9 Methodology Chains, Second-Brain Connection]] — Layer-1 universal agent context; the three captures together form the project's complete documentation set (human / universal-agent / tool-specific-agent).
- RELATES-TO [[AICP]] (domain page) — the platform this README describes.