---
title: "Synthesis — OpenFleet Core Project Docs: README, AGENTS.md, and docs/architecture.md — Vibe Managing Paradigm, Gateway-First Design, and Fleet Evolution"
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
maturity: seed
created: 2026-12-18
updated: 2026-12-18
sources:
  - id: openfleet-readme
    type: documentation
    file: raw/articles/openfleet-readme.md
    description: "OpenFleet README.md (970 lines) — the public face of the project: Vibe Managing paradigm definition, 7-layer stack (L0 substrate → L6 observability), dual-board Plane↔Mission Control architecture, deterministic brain 9-step cycle, silent heartbeats, budget modes, model selection cascade, storm prevention, 25 stage-gated MCP tools, evolution levels L0–L7."
  - id: openfleet-agents
    type: documentation
    file: raw/articles/openfleet-agents.md
    description: "OpenFleet AGENTS.md (230 lines) — universal cross-tool context for any AI tool (Claude Code, Codex, Copilot, Gemini, Cursor, Cline): 6 hard rules, 10-agent runtime roster with heartbeats and modes, 13 fleet_* MCP tools, 5-project ecosystem, 5-layer documentation model, 7 methodology models × 6 stages, config file map, second-brain connection."
  - id: openfleet-docs-architecture
    type: documentation
    file: raw/articles/openfleet-docs-architecture.md
    description: "OpenFleet docs/architecture.md (221 lines) — the gateway-first design document: 'mission-control is the center, we are a gateway' principle, decision table, Mission Control inventory of what NOT to rebuild, the four things OCF builds (gateway, agent definitions, custom skills, docker-compose), agent roster plan (6 core + accountability-generator), agent collaboration chains."
tags:
  - openfleet
  - vibe-managing
  - multi-agent
  - deterministic-brain
  - mission-control
  - gateway
  - source-synthesis
relationships:
  - verb: ELABORATES
    targets:
      - OpenFleet
  - verb: DESCRIBES
    targets:
      - Four-Project Ecosystem
  - verb: CONFIRMS
    targets:
      - Deterministic Shell, LLM Core
  - verb: RELATES TO
    targets:
      - Task Lifecycle Stage-Gating
      - Infrastructure as Code Patterns
      - MCP Integration Architecture
      - Model — Ecosystem Architecture
  - verb: FEEDS INTO
    targets:
      - Agent Orchestration Patterns
---

# Synthesis — OpenFleet Core Project Docs — README, AGENTS.md, docs/architecture.md

## Summary

The three core OpenFleet project documents (README.md, AGENTS.md, docs/architecture.md — all ingested 2026-04-18) trace the project's identity from a **gateway-first integration design** ("Mission Control is the center; we don't rebuild it, we feed it and dance with it") to a full **AI-native organizational architecture** implementing *Vibe Managing* — the paradigm shift from directing a single AI through prompts to governing a fleet of AI agents through declarative systems. The README defines the paradigm (Vibe Coding vs Vibe Managing), the 7-layer stack with the deterministic zero-LLM brain as the keystone, a 10-agent roster treated as first-class assignable contributors, budget/tempo modes with a real-time cost economy, storm prevention born from a 15-bug token-drain incident, and an L0–L7 evolution maturity spectrum (OpenFleet operational at L4–L5). AGENTS.md codifies universal hard rules for any AI tool working on the repo and the runtime fleet contract. docs/architecture.md preserves the original design decisions — notably the explicit inventory of Mission Control components NOT to rebuild and the agent collaboration chains through the task system.

> [!info] Source Reference
>
> | Attribute | Value |
> |-----------|-------|
> | Sources | OpenFleet README.md (970 lines), AGENTS.md (230 lines), docs/architecture.md (221 lines) |
> | Type | Ecosystem project documentation (self-authored, ingested 2026-04-18) |
> | Related synthesis | [[src-openfleet-fleet-architecture\|OpenFleet Fleet Architecture — Immune System, Dispatch, and Tiers]] (covers the systems docs + YAML configs, not these three) |
> | Key claim | The novelty is the combination: state-driven + governance-driven + AI-executed + cost-aware + lifecycle-aware — most systems have one or two of these |

## Key Insights

1. **The gateway-first principle (docs/architecture.md).** The founding design decision: openclaw-mission-control is the central operations surface (UI, API, task management, agent lifecycle, approvals, activity log), and OpenFleet's code plugs into it as a *gateway* — receiving work, executing through Claude Code CLI or LocalAI, reporting results back. The doc enumerates Mission Control's existing components (agent model, task system, gateway dispatch, approvals, skills marketplace, activity log, Redis/RQ queue, orgs, webhooks) with an explicit "**We don't rebuild any of this**" verdict. What OCF builds: the OCF Gateway service (Python), per-agent definitions (agent.yaml + context/ + CLAUDE.md), custom skills (add-subagent, define-mission, execute-mission), and the docker-compose that brings up MC alongside the gateway.

2. **Vibe Managing defined (README).** *Vibe Coding* is directing a single AI through prompts; *Vibe Managing* is governing a fleet of AI agents through systems. The Product Owner does not write prompts — they set the fleet's vibe (tempo, phase, risk posture, budget constraints) through declarative controls on structured boards. A deterministic brain handles all operational mechanics; agents act only when meaningful work exists. The README's differentiation table: state-driven (not prompt-driven), role+governance-driven (not just multi-agent), AI-executed (not human-only kanban), adaptive+cognitive (not static DevOps pipelines), with an internal economy and cost awareness (not a plain workflow engine).

3. **Seven-layer stack with the brain as keystone.** L0 substrate (persistent state graph, event streams) → L1 deterministic brain (zero LLM, pure Python: state diffing, trigger evaluation, heartbeat scheduling, budget gating, conflict detection, idle suppression) → L2 orchestration (routing, agent selection, context shaping) → L3 agent execution (probabilistic, LLM-powered) → L4 capability & extension (skills, 25 MCP tools, plugins, external memory) → L5 interaction (prompts, @mentions, UI, API) → L6 observability & governance (decision traces, cost metrics, policy enforcement). The brain answers "**Should anything happen at all?**" — if no, nothing happens, no tokens spent.

4. **Gating engine with explicit "Do Nothing" authority.** For each detected event: if no agent is mentioned, no readiness gate is affected, no lifecycle transition is possible, and no policy requires reaction → DO NOTHING. The README calls this "where most agent systems fail" — the gate prevents idle wake-ups, useless checking behavior, and budget leakage.

5. **Pre-embedding / smart chains ($0 context assembly).** Every cycle the brain fetches all data via direct Python API calls (zero tokens) and writes two files per agent (`fleet-context.md`, `task-context.md`). Agents wake with everything pre-assembled — no discovery tool calls, no wasted tokens asking "what should I do?". Philosophy: "Why call 5 tools when you can call one chain that does it all?"

6. **Silent heartbeat system.** After one successful heartbeat (HEARTBEAT_OK), the brain intercepts all future heartbeat cron fires for that agent and evaluates them deterministically ($0): direct @mention → WAKE; PO directive → WAKE (opus); INBOX task → WAKE; role trigger → WAKE; nothing found → SILENT (idle counter incremented). Expected cost reduction ~70% on an idle fleet. Agent lifecycle state machine: ACTIVE → IDLE (10m cron) → SLEEPING (30m idle, 30m cron) → OFFLINE (4h, 60m cron), tracked by `consecutive_heartbeat_ok` and content-hash-aware `last_heartbeat_data_hash`.

7. **Internal economy and budget modes.** Resources tracked: tokens (per session/task/agent), time (effort burn vs estimates), compute (model tier, LocalAI vs Claude), attention (concurrency limits). The PO controls tempo with one atomic setting: turbo (5s cycle, max dispatch 5), aggressive (15s), standard (30s, dispatch 2), economic (60s, dispatch 1) — propagating to orchestrator interval, gateway CRON intervals, heartbeat frequency, and dispatch caps. A budget monitor reads real Claude OAuth quota across three windows (session 5h, weekly all-models, weekly Sonnet): dispatch refused at weekly ≥90% or session ≥95%; fast-climb detection (+5% in 10 min); alert cascade at 50/70/80/90% fired exactly once each.

8. **Priority-based model selection cascade.** 10 ranked steps per task: backend override (LocalAI skips all below) → explicit model field → story points ≥8 → opus/high → epic type → opus/max → blocker → opus/high → deep-reasoning agents on complex tasks → opus → SP ≥5 sonnet/high → SP ≥3 sonnet/medium → subtask or SP ≤2 sonnet/low → default sonnet/medium. Hybrid mode: SP ≤2 + low complexity → LocalAI.

9. **Storm prevention from a real incident.** Born from an incident where 15 bugs combined caused runaway token drain. 9 storm indicators confirmed over a 60-second window (session burst >5× normal, void session rate >50%, fast budget climb, gateway duplication, cascade depth, circuit breaker open). Graduated response: WATCH (1 indicator, log) → WARNING (2, dispatch max 1 + diagnostic snapshot) → STORM (3+, dispatch 0 + IRC/ntfy alert) → CRITICAL (cascade + duplication, full stop, cycle returns immediately). Circuit breakers per agent and backend with exponential backoff 30s→480s max. Incidents produce `IncidentReport` objects (peak severity, duration, void rate, cost, prevention recommendations) posted to board memory.

10. **Behavioral security scans everything — including the PO's own directives.** Categories: credential exfiltration, DB destruction (DROP/mass DELETE), security disable → CRITICAL, `security_hold` blocks the approval pipeline; permission escalation, sensitive-file modification, `--no-verify`/`--force` → HIGH alert; unvetted installs → MEDIUM. PO directives are scanned but *not blocked* — flagged "confirm intent before proceeding" because human intent is respected.

11. **Multi-axis state, enforced methodology stages.** Six orthogonal state axes per entity (lifecycle, execution, progress, readiness, validation, context) — "most systems collapse them; this system does not." Task stages CONVERSATION → ANALYSIS → INVESTIGATION → REASONING → WORK each have required artifacts, boolean advancement checks, MUST/MUST NOT/CAN instructions injected into context, and tool enforcement at the API boundary (work-only tools blocked outside the work stage, firing a `protocol_violation` event). Task types skip stages intelligently (subtask → reasoning→work; spike has no work stage; concern stops at investigation). Readiness is a sparse enumeration (10/30/50/80/99 by stage) with work stage requiring ≥99 as a hard gate; 14 custom fields per task carry the state.

12. **Dual-board synchronization.** Plane (PM board = intent: stages, phases, epics, readiness, strategic artifacts; primary users PO + project-manager agent) ↔ Mission Control (Ops board = execution: tasks, dispatch, heartbeats, approvals, board memory; primary users all fleet agents), synchronized through 5 mechanisms: structural (PM→Ops: epics spawn task graphs), state (Ops→PM: progress propagates up), semantic (bidirectional: artifact outcomes influence readiness), event-driven (bidirectional), and intent (PM→Ops: goal changes reshape plans). GitHub + IRC + ntfy form the code+comms surface beneath.

13. **Six-surface event chain on task completion.** Completing a task propagates to: INTERNAL (Mission Control status/review/approval + labor stamp), PUBLIC (GitHub branch push, PR with conventional commit body), CHANNEL (IRC `[agent] PR READY` in #fleet, link in #reviews), NOTIFY (ntfy push to PO with severity routing), PLANE (issue state update), META (event store audit entry). 47 event types in a persistent JSONL event store with 7 sources; per-agent filtered feeds. Any channel is replaceable — the system normalizes all messages (IRC, Slack, Discord, email, webhooks) into events for the brain.

14. **Evolution levels L0–L7 as a maturity spectrum.** L0 prompting → L1 assisted workflow → L2 structured orchestration → L3 stateful multi-agent system → L4 deterministic+probabilistic hybrid → L5 adaptive system → L6 autonomous coordination → L7 Mission Control (S-tier: full observability, economic optimization at scale, multi-project coordination, predictive orchestration, self-healing). The README states OpenFleet is **operational at L4–L5**, with L6–L7 designed and partially implemented.

15. **AGENTS.md universal hard rules (6).** (1) Never skip stages — "Continue" advances within the current stage, never ahead. (2) Operator directives are sacrosanct — quoted verbatim, stored in `wiki/log/` with `note_type: directive`. (3) Run quality gates before marking done (`python3 tools/lint.py`, gateway health). (4) Read files in full — `wc -l` first, offset reads >200 lines, never synthesize from the first chunk. (5) Verify depth — if a source DESCRIBES a thing, read a real INSTANCE of it; README ≠ understanding. (6) Major standards/config changes go through the PO — propose-approve-execute.

16. **Delivery phase gates require named-role contributions.** Idea (no gate) → Conceptual/POC (PO approval + architect) → MVP (+ QA, DevSecOps) → Staging (+ technical writer) → Production (all 5 specialist roles including accountability-generator). "No shortcuts."

## Deep Analysis

### Three documents, one evolution arc

Read together, the three docs capture OpenFleet's design evolution in one snapshot. docs/architecture.md is the *integration* mindset: the ecosystem asset (Mission Control) is treated as inviolable and central; OCF's job is a thin, disciplined gateway. AGENTS.md is the *operating* mindset: universal rules any AI tool must follow, a fixed runtime contract (roster, heartbeats, modes, tool list), and a config map. The README is the *paradigm* mindset: it steps back and names what the system is — an AI-native organizational architecture, not a workflow tool. The tension between docs is productive: the gateway doc's "we don't rebuild what mission-control already does" survives intact in the README's stack (L5/L6 surfaces are MC's; the brain is OCF's).

### Version drift worth noting

The docs disagree in ways that mark their vintage: AGENTS.md lists **13** `fleet_*` MCP tools while the README lists **25** (the README adds 7 Plane-integration tools, 3 context/artifact tools, and `fleet_heartbeat_context`); AGENTS.md describes a **2,246-line orchestrator** and the README describes `orchestrator.py` at **1,378 lines / 9 steps**, while the wiki's OpenFleet concept page documents a **12-step** cycle. The ecosystem count also drifts: AGENTS.md and the README list **5 projects** (Fleet, Research Wiki, OpenArms, AICP, DSPD, plus NNRT in AGENTS.md's table = 6 rows), while the wiki concept page says four-project. These are not contradictions so much as successive revisions of the same system; the later README is the most complete and cost-aware account.

### The economic layer is the real novelty

Most multi-agent frameworks are LLM-first: the model decides what to do. OpenFleet is orchestration-first — a deterministic control plane evaluates state, decides whether action is needed, selects agents, shapes context, enforces policies, and *then* invokes the LLM only when justified. Combined with the silent-heartbeat interception, the pre-embedding smart chains, the budget monitor reading real OAuth quotas, and the model-selection cascade, the system treats tokens as a managed resource with accounting, gating, and escalation — closer to an OS scheduler with a billing department than to a chat loop. This is consistent with the ecosystem's [[deterministic-shell-llm-core|Deterministic Shell, LLM Core]] principle, and the README generalizes it into named deterministic policies: "do nothing if value < cost", "defer until more context", "escalate only if needed".

### Governance is enforced, not documented

Three enforcement mechanisms stand out. First, stage gating at the MCP API boundary — calling a work tool outside the work stage returns an error AND fires a protocol_violation event ("enforcement at the API boundary, not documentation"). Second, behavioral security scanning that covers even PO directives (flagged, never silently blocked — human intent respected). Third, delivery phase gates that make Production approval impossible without contributions from five named specialist roles. Together these implement the immune-system and contribution-gating systems described in [[src-openfleet-fleet-architecture|the fleet-architecture synthesis]] from the *inside* of the project's own docs.

## Open Questions

- The README claims L7 (Mission Control S-tier: predictive orchestration, self-healing workflows) as designed; no page yet documents what the first concrete L6→L7 step would be. (Requires: future OpenFleet milestone docs or empirical evidence.)

## Relationships

- ELABORATES: [[openfleet|OpenFleet]]
- DESCRIBES: [[four-project-ecosystem|Four-Project Ecosystem]]
- CONFIRMS: [[deterministic-shell-llm-core|Deterministic Shell, LLM Core]]
- RELATES TO: [[task-lifecycle-stage-gating|Task Lifecycle Stage-Gating]]
- RELATES TO: [[infrastructure-as-code-patterns|Infrastructure as Code Patterns]]
- RELATES TO: [[mcp-integration-architecture|MCP Integration Architecture]]
- RELATES TO: [[model-ecosystem|Model — Ecosystem Architecture]]
- FEEDS INTO: [[agent-orchestration-patterns|Agent Orchestration Patterns]]

## Backlinks

[[openfleet|OpenFleet]]
[[four-project-ecosystem|Four-Project Ecosystem]]
[[deterministic-shell-llm-core|Deterministic Shell, LLM Core]]
[[task-lifecycle-stage-gating|Task Lifecycle Stage-Gating]]
[[infrastructure-as-code-patterns|Infrastructure as Code Patterns]]
[[mcp-integration-architecture|MCP Integration Architecture]]
[[model-ecosystem|Model — Ecosystem Architecture]]
[[agent-orchestration-patterns|Agent Orchestration Patterns]]
