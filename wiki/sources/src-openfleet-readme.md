---
title: "Synthesis — OpenFleet — AI-Native Project Lifecycle Orchestration"
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-07
updated: 2026-12-07
sources:
  - id: openfleet-readme
    type: documentation
    url: https://github.com/openfleet/openfleet
    file: raw/articles/openfleet-readme.md
    description: "README documentation for OpenFleet, a multi-agent cognitive operations framework implementing Vibe Managing — governing a fleet of AI agents through declarative controls rather than prompt chaining."
    ingested: 2026-04-18
tags: [agent-orchestration, vibe-managing, openfleet, multi-agent-systems, deterministic-brain, 2026, source-synthesis]
---

# Synthesis — OpenFleet — AI-Native Project Lifecycle Orchestration

## Summary

OpenFleet is a **multi-agent cognitive operations framework** that manages software development through stateful project governance, deterministic orchestration, and adaptive AI execution. It implements *Vibe Managing* — a paradigm shift from prompt-driven AI usage to system-level orchestration of intelligent actors across the full project lifecycle. Human users act as Product Owners setting the *vibe* (tempo, phase, risk posture, budget constraints) through declarative controls, while a deterministic brain handles all operational mechanics.

Powered by OpenClaw / OpenArms + Mission Control, OpenFleet introduces an **AI-native organizational architecture** where agents are first-class assignable contributors with roles, permissions, and accountability — not background processes or bots.

## Key Insights

### 1. Vibe Managing Paradigm

| Approach | Paradigm |
|----------|----------|
| Prompt chaining | State-driven, not prompt-driven |
| Agent frameworks | Role + governance driven, not just multi-agent |
| Kanban tools | AI-executed, not human-only |
| DevOps pipelines | Adaptive + cognitive, not static |
| Workflow engines | Internal economy + cost awareness |

The novelty is the **combination**: multi-dimensional state, deterministic gating of intelligence, internal resource economy, agents as first-class operators, continuous synchronization, and lifecycle-aware orchestration.

### 2. Seven-Layer Stack

```
L6  OBSERVABILITY & GOVERNANCE     — Decision traces, agent logs, cost metrics
L5  INTERACTION LAYER              — Prompts, @mentions, comments, UI, API
L4  CAPABILITY & EXTENSION LAYER   — Skills, Tools (25 MCP), Plugins, External memory
L3  AGENT EXECUTION LAYER          — Reasoning, tool usage, artifact generation
L2  ORCHESTRATION LAYER            — Task routing, agent selection, mode switching
L1  DETERMINISTIC BRAIN            — State diffing, trigger evaluation, heartbeat scheduling
L0  SUBSTRATE                      — Persistent state graph, event streams, entity relationships
```

### 3. Dual-Board Architecture

- **PM Board (Plane)** — Intent layer: stages, phases, epics, readiness, strategic artifacts
- **Mission Control (Ops Board)** — Execution layer: tasks, dispatch, heartbeats, approvals, board memory
- **GitHub + IRC + ntfy** — Code and communications surface

These boards sync bidirectionally through five mechanisms: structural, state, semantic, event-driven, and intent synchronization.

## System Architecture

### The Deterministic Brain

The brain is the keystone — it runs every 30 seconds (configurable: turbo=5s, standard=30s, economic=60s) and makes **zero LLM calls**. All orchestration is pure Python logic.

**Cycle (9 steps):**
1. `_refresh_agent_contexts()` — pre-embed full per-agent data to disk
2. `_security_scan()` — behavioral security on new/changed tasks
3. `_run_doctor()` — immune system: detect + respond to disease
4. `_ensure_review_approvals()` — ensure review tasks have approval objects
5. `_wake_drivers()` — inject wake messages to PM and fleet-ops
6. `_dispatch_ready_tasks()` — dispatch unblocked inbox tasks to agents
7. `_process_directives()` — parse PO directives from board memory
8. `_evaluate_parents()` — all children done → parent to review
9. `_health_check()` — detect stuck tasks, offline agents

**Gating Engine ("Do Nothing" Authority):**
- IF no agent explicitly mentioned
- AND no readiness gate affected
- AND no lifecycle transition possible
- AND no policy requires reaction
- THEN → DO NOTHING

This prevents idle wake-ups, useless "checking" behavior, and budget leakage.

### State Diff Engine

The brain continuously computes meaningful deltas across:
- Board changes (PM / Ops)
- Task updates and new mentions
- Artifact mutations
- External signals (CI, webhooks)
- Agent lifecycle transitions

Not all changes are events — only semantically relevant diffs trigger action.

### Pre-Embedding (Smart Chains)

Every cycle, the brain fetches all data using direct Python API calls ($0 tokens) and writes two files per agent:
- `agents/{name}/context/fleet-context.md` — fleet state, PO directives, @mentions
- `agents/{name}/context/task-context.md` — full task detail, stage instructions

When an agent wakes, everything is already there — no discovery tool calls, no wasted tokens.

### Silent Heartbeat System

After one `HEARTBEAT_OK`, the brain intercepts future heartbeat cron fires:
| Condition | Decision |
|-----------|----------|
| Direct @mention in board memory | **WAKE** |
| PO directive targeting this agent | **WAKE** (strategic, opus model) |
| Task assigned in INBOX status | **WAKE** |
| Role-specific trigger | **WAKE** |
| Nothing found | **SILENT** ($0, idle counter incremented) |

Expected cost reduction: ~70% on an idle fleet.

### Multi-Dimensional State Model

Every entity maintains **six orthogonal state axes** that evolve independently:

| Axis | Tracks | Example Values |
|------|--------|----------------|
| **Lifecycle State** | Macro progression | `idea → design → build → validate → release → maintain` |
| **Execution State** | Operational flow | `backlog → ready → in_progress → blocked → done` |
| **Progress State** | Continuous signals | Completion %, confidence level, effort burn |
| **Readiness State** | Gate conditions | `spec_ready`, `deps_resolved`, `tests_defined` |
| **Validation State** | Quality signals | `unknown → pending → passed → failed → needs_revision` |
| **Context State** | Information availability | Active scope refs, freshness score, injection hash |

Task types skip stages intelligently: `subtask` → reasoning → work; `spike` → no work stage; `concern` → stops at investigation.

**Work stage requires readiness ≥ 99** — this is a hard gate.

### 14 Custom Fields Per Task

Includes `agent_name`, `task_stage`, `task_readiness`, `task_type`, `requirement_verbatim`, `story_points`, `project`, `worktree`, `parent_task`, `plan_id/sprint`, `model`, `complexity`, `contribution_target`, `budget_mode`.

### Task Methodology Stages (Enforced)

Every task progresses through up to five cognitive stages:
```
CONVERSATION → ANALYSIS → INVESTIGATION → REASONING → WORK
```

Each stage has required artifacts, boolean advancement checks, explicit instructions, and tool enforcement. Calling work tools outside the work stage returns an error AND fires a `protocol_violation` event.

## Agent Fleet

### Agents as First-Class Users

AI agents are persistent entities with identity and memory — not background processes. They are:
- **Assignable** to tasks, visible in boards, mentioned in comments
- **Accountable** — own deliverables, produce labor stamps, earn approval
- **Role-bound** with defined permissions, capabilities, autonomy
- **Context-aware** over time through pre-embedded state and board memory

### The Roster (10 Agents)

#### Drivers (manage, review, orchestrate)
| Agent | Role | Heartbeat | Wakes On |
|-------|------|-----------|----------|
| fleet-ops | Board lead, final PR authority, quality enforcement | 30m | Pending approval, security alert, storm warning |
| project-manager | Sprint planning, task assignment, Plane bridge | 35m | Unassigned inbox, PO directive, blocked task |
| devsecops-expert | Security reviews, vulnerability scanning | 55m | Security alert, PR created, CVE, crisis mode |
| accountability-generator | Governance, compliance, audit | 90m | Accountability review, governance event |

#### Workers (receive tasks, execute)
| Agent | Role | Heartbeat | Mode |
|-------|------|-----------|------|
| architect | System design, technical decisions | 60m | plan |
| software-engineer | Implementation, bug fixes | 65m | acceptEdits |
| qa-engineer | Testing, quality assurance | 70m | acceptEdits |
| devops | Infrastructure, CI/CD, IaC | 75m | acceptEdits |
| technical-writer | Documentation, specs | 80m | acceptEdits |
| ux-designer | UI/UX design, user flows | 85m | acceptEdits |

### Agent Lifecycle State Machine
```
ACTIVE  ──→  IDLE  ──→  SLEEPING  ──→  OFFLINE
  ↑           │           │              │
  └───────────┴───────────┴──────────────┘
```
| State | Condition | Brain Behavior | Cron Interval |
|-------|-----------|---------------|---------------|
| **ACTIVE** | Working on a task | No cron needed, agent drives itself | — |
| **IDLE** | 1 HEARTBEAT_OK | Brain evaluates every fire | 10 min |
| **SLEEPING** | 30 min idle | Brain evaluates, reduced frequency | 30 min |
| **OFFLINE** | 4 hours sleeping | Minimal check | 60 min |

## Optimization, Economy, and Budget Modes

### Internal Economy

| Resource | Tracked |
|----------|---------|
| **Tokens** | Per-session, per-task, per-agent |
| **Time** | Effort burn vs. estimates |
| **Compute** | Model tier usage, LocalAI vs. Claude |
| **Attention** | Agent focus, concurrent task limits |

### Budget Modes (Tempo Control)

| Mode | Orchestrator Cycle | Max Dispatch/Cycle | Effect |
|------|-------------------|--------------------|--------|
| **Turbo** | 5s | 5 | Maximum throughput |
| **Aggressive** | 15s | — | High urgency |
| **Standard** | 30s | 2 | Normal operations |
| **Economic** | 60s | 1 | Cost-conscious |

Budget mode changes propagate atomically to orchestrator interval, gateway CRON intervals, heartbeat frequency, and dispatch caps.

### Budget Monitor (Real-Time Cost Tracking)

Reads real Claude OAuth quota usage across:
- **Session** — 5-hour utilization
- **Weekly all models** — 7-day aggregate
- **Weekly Sonnet** — 7-day Sonnet-specific

Dispatch refused when `weekly_all ≥ 90%` (hard pause) or `session ≥ 95%` (wait for reset).

### Model Selection Cascade

1. Backend override (LocalAI)
2. Explicit task model field
3. Story points ≥ 8 → opus
4. Epic type → opus
5. Blocker type → opus
6. Deep reasoning → opus
7. SP ≥ 5 → sonnet
8. SP ≥ 3 → sonnet
9. Subtask or SP ≤ 2 → sonnet
10. Default → sonnet

Hybrid mode: SP ≤ 2 and low complexity → LocalAI.

## Communication & Notification Fabric

### Multi-Channel Interaction Surface

| Surface | Purpose |
|---------|---------|
| **IRC** (10 channels) | Real-time agent communication |
| **Board Memory** | Persistent inter-agent messaging |
| **Comments** | @mention → normalized into event |
| **ntfy** | Push notifications to PO mobile |
| **GitHub** | PRs, CI events, merge notifications |
| **Plane** | PM-layer comments and state changes |

### Six-Surface Event Chain

When an agent completes a task, events propagate across:
1. **INTERNAL** (Mission Control) — Task status → review, approval, completion comment
2. **PUBLIC** (GitHub) — Branch push, PR with conventional commit, labels
3. **CHANNEL** (IRC) — `[agent] PR READY` in #fleet, review link in #reviews
4. **NOTIFY** (ntfy) — Push notification with severity-based routing
5. **PLANE** — Issue state update, completion comment
6. **META** — Event store entry for audit trail

## Safety and Governance

### Storm Prevention System

Monitors 9 storm indicators over 60-second windows:
- Session burst (sessions/min > 5x normal)
- Void session rate (nothing done > 50%)
- Fast budget climb
- Gateway duplication
- Cascade depth exceeded
- Circuit breaker open

**Graduated response:**
- **WATCH** (1 indicator) — Log
- **WARNING** (2 indicators) — Max dispatch = 1, diagnostic snapshot
- **STORM** (3+ indicators) — Max dispatch = 0, IRC + ntfy alert
- **CRITICAL** (cascade + duplication) — Full stop, cycle returns immediately

### Behavioral Security

Scans tasks, code diffs, PO directives:
| Category | Severity | Effect |
|----------|----------|--------|
| Credential exfiltration | CRITICAL | `security_hold` |
| DB destruction (DROP, mass DELETE) | CRITICAL | `security_hold` |
| Security disable (auth/review bypass) | CRITICAL | `security_hold` |
| Permission escalation (chmod 777, sudo) | HIGH | Alert |
| Sensitive file modification (.env, .ssh) | HIGH | Alert |
| Supply chain (unvetted installs) | MEDIUM | Alert |
| `--no-verify`, `--force` flags | HIGH | Alert |

### Delivery Phase Gates

PO-defined quality gates control what standards must be met at each phase:
| Phase | Gate | Required Contributors |
|-------|------|----------------------|
| Idea | — | — |
| Conceptual | PO approval | Architect |
| POC | PO approval | Architect |
| MVP | PO approval | Architect, QA, DevSecOps |
| Staging | PO approval | Architect, QA, DevSecOps, Technical Writer |
| Production | PO approval | All 5 specialist roles |

## Observability

Deep visibility that most agent frameworks lack:
- **Decision traces** — Why the brain dispatched agent X to task Y
- **Agent action logs** — Full MCP tool call history per session
- **State transition history** — Every status change, stage advance, readiness update
- **Artifact lineage** — What produced what, validated by whom
- **Cost metrics** — Token usage per task, per agent, per model tier
- **Storm history** — Incident reports with severity timeline
- **Labor stamps** — Per-completion: agent, model, effort, challenge rounds

### Event Bus (47 Event Types)

Persistent JSONL event store. Events carry: type, source, subject, recipient, priority, mentions, tags, surfaces, agent, fleet_id.

## Operability

Fine-grained control knobs:
- Budget mode, Work mode, Agent permissions, Autonomy levels
- Validation strictness, Context depth, Sync frequency
- Heartbeat intervals, Model selection overrides

## Evolution Levels

| Level | Name | What It Means |
|-------|------|--------------|
| L0 | Prompting | Single agent, no memory, no structure |
| L1 | Assisted Workflow | Tasks + agents, manual orchestration |
| L2 | Structured Orchestration | PM + Ops boards, basic automation |
| L3 | Stateful Multi-Agent System | Multi-dimensional state, event-driven triggers |
| L4 | Deterministic + Probabilistic Hybrid | Brain layer, cost-aware execution, silent heartbeats |
| L5 | Adaptive System | Mode switching, dynamic agent configuration |
| L6 | Autonomous Coordination | Agents self-organize, PM agent drives lifecycle |
| L7 | Mission Control (S-Tier) | Full observability, predictive orchestration |

OpenFleet is operational at **L4–L5**, with L6–L7 designed and partially implemented.

## Built with AICP

Developed using [AICP](https://github.com/cyberpunk042/devops-expert-local-ai) — AI Control Platform.

## Relationships

- **ENABLES** [[vibe-managing]] — System-level orchestration paradigm beyond prompt chaining
- **ENABLES** [[multi-agent-systems]] — Production-scale deployment with governance
- **SOURCES** [[openclaw]] — Integration with OpenClaw orchestration framework
- **SOURCES** [[mission-control]] — Uses Mission Control for state management
- **RELATED** [[agent-orchestration-patterns]] — Precedent for deterministic orchestration

## Key Takeaways

1. **Vibe Managing** — Human PO sets the vibe; deterministic brain executes with agents
2. **Deterministic Brain** — Zero LLM calls for orchestration, ~70% cost reduction on idle fleets
3. **Dual-Board Architecture** — PM Board = intent (what), Ops Board = execution (how)
4. **Multi-Dimensional State** — Six orthogonal axes prevent collapsed state models
5. **Safety-First** — Storm prevention, behavioral security, and delivery phase gates
6. **Deep Observability** — Decision traces, cost metrics, labor stamps per-completion

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | **Title** | OpenFleet — AI-Native Project Lifecycle Orchestration |
> | **Type** | README documentation |
> | **Ingested** | 2026-04-18 |
> | **Source** | https://github.com/openfleet/openfleet |

## Backlinks

[[src-openfleet-claude|Synthesis — OpenFleet CLAUDE.md — Claude Code Delta for Agent Orchestration]]
[[src-openfleet-immune-system|Synthesis — OpenFleet Immune System — Three Lines of Defense, Doctor Cycle, and 5 Named Diseases]]
