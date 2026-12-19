---
title: "Synthesis — AICP CLAUDE.md (devops-expert-local-ai): Layer-2 Claude-Code Delta Context, Gateway-Parseable Identity Profile, Post-Anthropic Mission, 9 Config Profiles, 64-Tool MCP Surface"
type: source-synthesis
domain: ai-infrastructure
status: synthesized
confidence: high
maturity: seed
created: 2026-12-19
updated: 2026-12-19
sources:
  - id: aicp-claude-md-devops-expert-local-ai
    type: documentation
    project: aicp
    path: CLAUDE.md
    file: raw/articles/devops-expert-local-ai-claude.md
    description: "CLAUDE.md from the devops-expert-local-ai (AICP) project — a 2026-04-24 capture of the Claude-Code-specific Layer-2 delta context file plus the gateway-parseable Identity Profile: fleet-ecosystem table (AICP/Fleet/DSPD/NNRT), post-Anthropic 5-day strategic shift (Kimi K2.6 via OpenRouter as primary cloud tier, Claude demoted to hard-gated last resort), LocalAI operational assessment (9 models, 19GB dual-GPU, 4-tier routing), reliability Stage-4 components, intelligent-infrastructure Stage-5 components adopted from Claude Code architecture, 9 configuration profiles with load order and activation precedence, Docker/Knowledge-Base/observability setup, AICP↔Fleet connection, and the Second Brain Connection block."
tags:
  - aicp
  - devops-expert-local-ai
  - claude-md
  - layer-2-context
  - identity-profile
  - localai
  - kimi-k2-6
  - post-anthropic
  - config-profiles
  - mcp-server
  - agent-configuration
  - source-synthesis
relationships:
  - verb: implements
    targets:
      - Three-Layer Agent Context Architecture
  - verb: relates-to
    targets:
      - Synthesis — AICP AGENTS.md (devops-expert-local-ai): Universal Cross-Tool Agent Context Layer, Stage Gates, 9 Methodology Chains, Second-Brain Connection
      - Execution Mode Is a Consumer Property, Not a Project Property
      - AICP
---

# Synthesis — AICP CLAUDE.md: Layer-2 Claude-Code Delta Context and Gateway-Parseable Identity Profile

> [!info] Source Reference
>
> | Attribute | Value |
> |-----------|-------|
> | File | `CLAUDE.md` from `~/devops-expert-local-ai` (AICP) |
> | Captured | 2026-04-24 (raw/articles/devops-expert-local-ai-claude.md, 289 lines) |
> | Project | AICP — backend AI platform (Python 3.11+), phase=production |
> | Layer role | Layer-2 (tool-specific delta) over the Layer-1 AGENTS.md universal context |
> | Sibling captures | `devops-expert-local-ai-agents.md` (AGENTS.md, synthesized), `devops-expert-local-ai-readme.md` (README.md) |

## Summary

This raw capture is the **Layer-2 Claude-Code-specific context file** of AICP (`devops-expert-local-ai`), the AI Control Platform project in the operator's four-project fleet ecosystem (AICP / Fleet / DSPD / NNRT). It explicitly defers to AGENTS.md as the universal Layer-1 read-first document ("Read AGENTS.md first") and adds two things on top: the **Claude Code-specific delta** and the **gateway-parseable Identity Profile**. As a synthesis artifact it completes the three-file context set of the project — AGENTS.md (universal), CLAUDE.md (Claude delta + identity), README.md (human/user surface) — all captured on the same day (2026-04-24).

The file is a dense, production-grade record of a personal AI-inference control platform mid-migration: it declares AICP's identity dimensions (type=product, domain=backend-ai-platform-python, second-brain connected at Tier 4/4 STRUCTURAL, phase=production with Stage 3 hardware unlocked 2026-04-17), states the **post-Anthropic mission** ("Post-Anthropic self-autonomous AI stack by 2026-04-27") with its 5-day tier-shift table (Kimi K2.6 via OpenRouter becomes primary cloud agentic tier at ~$0.80/$3.50 per M tokens, Anthropic demoted to hard-gated last-resort fallback, router grows from 4 to 7 tiers, hardware ceiling extends from 19GB VRAM to 64GB RAM + RAID 0 NVMe), and documents the operational LocalAI stack in detail. It is simultaneously an honest ledger of known debt: the MCP tool count is flagged as "64 tools — audit pending" with a pointer to a drift lesson, and the consumer-property doctrine is cited to explain what the context file deliberately does NOT declare.

## Key Insights

### 1. Three-layer context, operationalized with an explicit split of responsibilities

The file opens by enforcing a reading order: AGENTS.md first (universal cross-tool context — hard rules, stage gates, methodology models, quality gates), then CLAUDE.md as the Claude-specific layer plus the machine-parseable Identity Profile. This is the [Three-Layer Agent Context Architecture](../../../patterns/01_drafts/three-layer-agent-context-architecture.md) pattern in production: Layer-1 universal, Layer-2 tool delta, Layer-3 conditionally-loaded skills (78 in `.claude/skills/`, described as "conditional, just-in-time").

### 2. The Identity Profile as a gateway-parseable contract

The Identity Profile table declares five dimensions with evidence columns: Type (product — CLI + 4-tier router + MCP server + guardrails + 9 profiles), Domain (backend-ai-platform-python — 61 modules, 94 test files / 1,758 tests, LocalAI v4.1.3 on Docker with GPU via WSL2), Second-brain (connected — forwarder at `tools/gateway.py`, compliance Tier 4/4 STRUCTURAL, verifiable via `python3 -m tools.gateway compliance`), Phase (production, Stage 2 routing operational, Stage 3 hardware unlocked 2026-04-17), and Scale (medium). Critically, the file then states which properties are deliberately **absent**: consumer/task properties (execution mode, SDLC profile, methodology model, current stage) are NOT declared in the context file, per the consumer-property doctrine — a direct application of [[Execution Mode Is a Consumer Property, Not a Project Property]].

### 3. The post-Anthropic mission is stated as a tier-shift table, not prose

The 5-day strategic shift (2026-04-22 → 2026-04-27) is captured as a before/after table: primary cloud agentic goes from Claude Opus 4.7 to Kimi K2.6 (OpenRouter); Anthropic's role goes from default escalation target to hard-gated last resort; local frontier adds K2.6 Q2 via KTransformers (340GB GGUF on NVMe swap); router tiers go 4 → 7; hardware ceiling adds 64GB RAM + RAID 0 NVMe. Two verbatim operator directives anchor it ("I dont want to have to deal with Anthropic and Claude and Opus in the future......"). AICP owns brain epic E011 (Routing Integration — 5 modules, 15-20 tasks). The original five-stage LocalAI-independence arc is preserved as the long arc, with stages 1-2 done, stage 3 hardware unlocked, stage 4 partial, stage 5 subsumed by the milestone. Note: the sibling [[Synthesis — AICP Postmortem 2026-04-24: Local K2.6 Failed Twice on the Wrong Path]] documents how the local-K2.6 branch of this mission went wrong (wrong weight format for the hardware); this CLAUDE.md capture is the mission statement as authored on 2026-04-24, before the postmortem correction.

### 4. LocalAI operational assessment: a concrete model/VRAM/routing ledger

The file records the running stack precisely: 9+ model configs (qwen3-8b as main reasoning at 6GB+ VRAM, qwen3-8b-fast for no-thinking structured tasks, qwen3-4b for fleet lightweight, qwen3-30b-a3b MoE and gemma4-26b-a4b as dual-GPU-only, gemma4-e2b multimodal at 53 tok/s, plus legacy and specialized CPU models). Key measured facts: cold start 10-80s per swap, warm inference 1-1.2s for 7B/3B, single-active backend under an 8GB constraint (19GB with the dual-GPU upgrade), LRU eviction at MAX_ACTIVE_BACKENDS=3, watchdog auto-recovery (15m idle / 10m busy). The 4-tier routing table maps operation classes to backends (heartbeat intercepted at 0 tokens; fleet ops and simple Q&A to local; code with thinking to local qwen3-8b; medium complexity to free OpenRouter; complex/architecture/security to Claude opus — "Cannot compromise"), with per-profile configurable failover chains, escalation threshold (default score < 0.25), and complexity thresholds ([0.3, 0.6]).

### 5. Stage-4 reliability and Stage-5 "intelligent infrastructure" as adopted patterns

Reliability components are enumerated with file paths: circuit breaker (per-backend CLOSED → OPEN → HALF_OPEN state machine, millisecond failover), startup warmup, deep health endpoint, dead-letter queue (JSONL at `~/.aicp/dlq/`, retry via `aicp --retry-dlq`), persistent Prometheus-style JSON metrics surviving restarts, health reports with trend deltas and optional ntfy, and a `reliable` profile bundling them (breaker threshold=2, DLQ retries=5, reports every 4h). Stage 5 explicitly names Claude Code's production architecture as the source of adapted patterns: event emitter, fail-closed tool safety metadata (is_read_only / is_destructive / is_concurrent_safe), task lifecycle tracking, embedding-based memory relevance, surgical microcompaction (tool results replaced with markers), skill model override via frontmatter, auto-memory extraction, and away-summary on shutdown.

### 6. Honest debt ledgering inside the context file

Two self-flagged inconsistencies are recorded in-place rather than papered over: (1) the MCP server surface is "64 tools — audit pending", with the drift history (claimed 11, actually 64, discovered 2026-04-19) pointed to a dedicated lesson, plus a note that per the second brain's `cli-tools-beat-mcp-for-token-efficiency` lesson the surface needs an audit to separate justified external-bridge MCP tools from operational ones that should be CLI+Skills; (2) the full 64-tool inventory is enumerated by category (inference, KB, stores, models, audio, tokenization, embeddings, operational, fleet, advanced) inside the context file itself — an unusual level of surface transparency that makes the drift detectable by readers.

### 7. Nine configuration profiles as a coordination bundle

Profiles (default, fast, offline, thorough, code-review, fleet-light, reliable, dual-gpu, benchmark) are named bundles coordinating backends + router + RAG + budget + cache + timeouts + Docker via a single switch. The load order (`config/default.yaml` → profile → `~/.aicp/config.yaml` → `<project>/.aicp/config.yaml` → `--config`) and activation precedence (CLI flag > env var > make .env) are both specified; profiles support `extends:` with deep merge and circular detection, covered by 49 profile tests. The `benchmark` profile (temp=0, seed=42, local only) is a notable deterministic-evaluation pattern.

### 8. Fleet and second-brain wiring

The AICP↔Fleet section enumerates the seven modules AICP provides to the fleet (RAG, KB, stores, router, skills, circuit breaker, DLQ) and notes 18 skills referenced by the fleet's `config/agent-tooling.yaml`. The Second Brain Connection block (marked with machine-parseable `<!-- SECOND-BRAIN-CONNECTION -->` sentinels) restates the doctrine: the second brain is NOT a runtime dependency; projects ADOPT what fits their identity and evolve their own brain, tracked via four adoption tiers with `tools.gateway orient` as the fresh-session first step and `tools.gateway contribute` for pushing learnings back.

## Relationships

- IMPLEMENTS [[Three-Layer Agent Context Architecture]] — CLAUDE.md is the canonical Layer-2 (tool-delta) instance alongside the AGENTS.md Layer-1 synthesis.
- RELATES-TO [[Synthesis — AICP AGENTS.md (devops-expert-local-ai): Universal Cross-Tool Agent Context Layer, Stage Gates, 9 Methodology Chains, Second-Brain Connection]] — sibling Layer-1 capture; the two files divide universal vs Claude-specific responsibilities explicitly.
- RELATES-TO [[Execution Mode Is a Consumer Property, Not a Project Property]] — the Identity Profile's "NOT declared here" section is a direct application of this doctrine.
- RELATES-TO [[Synthesis — AICP Postmortem 2026-04-24: Local K2.6 Failed Twice on the Wrong Path]] — the mission this file declares is the mission the postmortem later corrects on the local-K2.6 branch.
- RELATES-TO [[AICP]] (domain page) — the platform this context file describes.