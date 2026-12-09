---
title: "AICP — AI Control Platform (CLAUDE.md)"
type: source-synthesis
domain: ai-infrastructure
status: synthesized
confidence: high
maturity: seed
created: 2026-12-06
updated: 2026-12-06
sources:
  - id: devops-expert-local-ai-claude
    type: documentation
    url: "file://raw/articles/devops-expert-local-ai-claude.md"
    ingested: 2026-04-24
tags:
  - aicp
  - local-ai
  - claude-code
  - routing
  - guardrails
---

# Synthesis: AICP — AI Control Platform (CLAUDE.md)

## Summary

AICP is a personal AI control platform that orchestrates local and cloud AI backends (LocalAI, Claude Code) through a unified controller, keeping the user always in control. It implements a 4-tier (now 7-tier) routing strategy with circuit breakers, dead-letter queues, and intelligent infrastructural guardrails. The system evolved from a LocalAI-independence mission to a Post-Anthropic self-autonomous stack targeting Kimi K2.6 as the primary cloud and local frontier tier.

The key takeaway for practitioners: a robust AI control platform requires runtime guardrails (enforced at execution time), not just prompt-based guidance, and must support progressive offload to reduce reliance on expensive cloud inference.

> [!info] Source Reference
> | Attribute | Value |
> |-----------|-------|
> | Source | CLAUDE.md — AI Control Platform (AICP) |
> | Type | documentation |
> | Date | 2026-04-24 |
> | Author | cyberpunk042 |
> | Project | devops-expert-local-ai |
> | Repo | https://github.com/cyberpunk042/devops-expert-local-ai |

## Key Insights

- **4-tier → 7-tier router**: Original 4-tier (local → fleet → openrouter → claude) expanded to 7-tier by adding K2.6-OpenRouter and K2.6-local, demoting Claude to a hard-gated fallback only.
- **Post-Anthropic pivot (2026-04-22)**: Operator directive to eliminate Anthropic and Claude dependency as a primary route; Kimi K2.6 (Moonshot, MIT-licensed, 1T/32B-active MoE, ~6-7× cheaper than Opus) became the primary cloud and local frontier tier.
- **Hardware upgrade (2026-04-17)**: Dual-GPU unlocked (RTX 2080 8GB + RTX 2080 Ti 11GB = 19GB VRAM), enabling dual-gpu profile with Qwen3-30B-A3B MoE and Gemma 4 26B-A4B MoE models.
- **Runtime guardrails, not prompts**: Think/Edit/Act permission modes and path-level enforcement (no writes in Think mode, restricted paths in Edit mode, allowlisted commands in Act mode) are enforced at execution time, not by hoping the model follows instructions.
- **Reliability stack**: Circuit breakers (CLOSED → OPEN → HALF_OPEN), startup warmup, deep health (`GET /health`), dead-letter queue (failed tasks → `~/.aicp/dlq/` JSONL), persistent Prometheus metrics, and health reports (optional ntfy alerts).
- **Second-brain connection**: AICP is connected to the research wiki (`~/devops-solutions-research-wiki`) as a second brain for cross-project knowledge sharing; currently **Tier 4/4 STRUCTURAL** compliance.
- **MCP tool drift**: Server claims 11 tools, but audit found **64 tools registered** — categories: inference (chat, vision, transcribe, speak, imagine, embed, multimodal), KB (kb_search, kb_ingest, kb_stats, kb_augment), stores, models, audio, tokenization, embeddings, operational, fleet. Per the "cli-tools-beat-mcp-for-token-efficiency" lesson, external-bridge tools should be CLI+Skills, not MCP.

## Deep Analysis

### Routing Strategy

| Operation | Backend | Model | Why |
|-----------|---------|-------|-----|
| Heartbeat (no work) | intercepted | — | Template, 0 tokens |
| Fleet ops (status, chat) | local | gemma4-e2b | 53 tok/s, multimodal |
| Simple Q&A / format / translate | local | qwen3-8b-fast | No thinking, fewer tokens |
| Code (implement, debug) | local | qwen3-8b | Thinking enabled |
| Medium complexity | openrouter | qwen3-8b:free | Free cloud fallback |
| Complex / architecture / security | claude | opus | Cannot compromise |

Profiles are named bundles (default, fast, offline, thorough, code-review, fleet-light, reliable, dual-gpu, benchmark) and support `extends:` deep merge with circular detection.

### LocalAI Assessment

LocalAI runs on Docker with GPU acceleration (OpenAI-compatible API on `localhost:8090`). Key models:
- **qwen3-8b** (4.9GB, 6GB+ VRAM): Main reasoning — thinking mode, tool calling
- **qwen3-4b** (3.3GB, 4GB+ VRAM): Fleet lightweight
- **qwen3-30b-a3b** (17GB, 18GB+ VRAM): MoE — dual GPU only (now runnable)
- **gemma4-e2b** (3.1GB, 4GB+ VRAM): Multimodal (text+image+audio), 53 tok/s

Cold start: 10–80s per swap (model size dependent); warm inference: 1–1.2s for 7B/3B.

### Infrastructure Target (Fleet ecosystem)

```
Machine 1: Fleet Alpha    Machine 2: Fleet Bravo
├── LocalAI Cluster 1     ├── LocalAI Cluster 2
├── OpenClaw + MC         ├── OpenClaw + MC
├── Fleet Daemons         ├── Fleet Daemons
└── 10 Agents (alpha-*)   └── 10 Agents (bravo-*)

Shared: Plane, GitHub, ntfy
LocalAI peering: Cluster 1 ↔ Cluster 2 (load balance, failover) — pending
```

### Key Principles

1. User is in control, not the AI.
2. Backends are tools, not masters.
3. Local-first, cloud when needed.
4. Keep v1 simple and usable.
5. Add complexity only when it earns its place.

### Guardrails Implementation

- `aicp/guardrails/` — checks, paths, response modules enforce:
  - Think mode → no writes allowed
  - Edit mode → only allowed files/paths
  - Act mode → controlled command allowlist
  - Secret and forbidden path protection always

### Reliability Components

| Component | File | Purpose |
|-----------|------|---------|
| Circuit breaker | `aicp/core/circuit_breaker.py` | Per-backend state machine (CLOSED → OPEN → HALF_OPEN); failover in milliseconds |
| Startup warmup | `aicp/agent/server.py` | Pre-loads models from `warmup.models` before accepting traffic |
| Deep health | `GET /health` | Returns `{status: ok|degraded|warming, backends: {...}}` |
| Dead-letter queue | `aicp/core/dlq.py` | Failed tasks → `~/.aicp/dlq/` JSONL; retry via `aicp --retry-dlq` |
| Persistent metrics | `aicp/core/prometheus.py` | JSON snapshots; counters survive restarts |
| Health reports | `aicp/core/health_report.py` | Trend deltas; `aicp --health-report`; optional ntfy |
| Reliability profile | `make profile-use PROFILE=reliable` | Aggressive breaker (threshold=2), auto-warmup, DLQ retries=5, reports every 4h |

### Intelligent Infrastructure (Stage 5)

Patterns adopted from Claude Code’s production architecture, adapted for local-first, fleet-oriented design:
- Event emitter (`aicp/core/events.py`) — thread-safe fire-and-forget bus
- Tool safety metadata (`aicp/core/tools.py`) — fail-closed flags: `is_read_only`, `is_destructive`, `is_concurrent_safe`
- Task lifecycle (`aicp/core/tasks.py`) — pending → running → completed/failed/killed
- Memory relevance (`aicp/core/memory_relevance.py`) — embedding-based selection via nomic-embed
- Microcompaction (`aicp/core/compaction.py`) — surgical pruning, replaces tool results with markers
- Skill model override (`aicp/core/skills.py`) — Skills specify `model:` in frontmatter; `allowed-tools`, `context: fork`, `paths`
- Auto-memory extraction (`aicp/core/memory_extract.py`) — heuristic extraction of learnable facts from task history
- Away summary (`aicp/agent/server.py`) — 1–3 sentence summary on shutdown; loaded on restart

## Open Questions

- Has hybrid search been empirically benchmarked against pure wiki navigation at the 200–500 page transition zone? (Requires: empirical testing or external research; the wiki only documents the theoretical boundary at ~200 pages)
- How does the 5-verb harness workflow (if adopted) interact with the wiki’s own 5-stage methodology? Are they isomorphic or complementary?
- What is the empirical cost/benefit of MCP (64 tools) vs CLI+Skills for token efficiency and hallucination rates in fleet-scale agent operations?

## Relationships

| Related Page | Relationship |
|--------------|--------------|
| [[local-ai]] | LocalAI is the default local backend; this page documents AICP’s integration with LocalAI |
| [[claude-code]] | Claude Code is the escalation backend for complex reasoning; AICP routes based on complexity and threshold scores |
| [[routing-strategy]] | AICP implements a 7-tier router with configurable profiles and failover chains |
| [[guardrails-patterns]] | AICP enforces permission modes and path restrictions at execution time, not via prompts |
| [[mcp-vs-cli-tools]] | Audit found 64 MCP tools registered (vs. claimed 11); per the CLI+Skills efficiency lesson, external-bridge tools should be CLI+Skills |
| [[kimi-k2-6]] | Kimi K2.6 (Moonshot) became the primary cloud and local frontier tier after the 2026-04-22 Post-Anthropic pivot |
| [[ai-control-platforms]] | AICP is one of four projects in the fleet ecosystem; see also AICP profile page |

## See Also

- [[local-ai]] — LocalAI integration and model inventory
- [[claude-code]] — Claude Code as escalation backend
- [[routing-strategy]] — 7-tier router configuration
- [[guardrails-patterns]] — Permission enforcement at runtime
- [[mcp-vs-cli-tools]] — Tool surface audit and best practices
- [[kimi-k2-6]] — Post-Anthropic pivot details
- [[ai-control-platforms]] — Fleet ecosystem project profiles

---

<!-- project: path:/home/jfortin/.openclaw/workspace -->
