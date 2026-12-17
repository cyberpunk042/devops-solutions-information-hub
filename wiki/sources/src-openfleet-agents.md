---
title: "Synthesis: OpenFleet — Universal Cross-Tool Agent Platform"
type: source-synthesis
domain: ecosystem
status: synthesized
confidence: high
created: 2026-12-10
updated: 2026-12-10
sources:
  - id: openfleet-agents-mdash-agentsmd
    type: documentation
    url: "https://github.com/openfleet/openfleet/blob/main/AGENTS.md"
tags:
  - openfleet
  - ai-agents
  - agent-platform
  - agent-orchestrator
  - mcp
  - irc
  - open-source
---

# Synthesis: OpenFleet — Universal Cross-Tool Agent Platform

## Summary

OpenFleet is an autonomous AI agent platform built as a Python orchestrator + TypeScript/Node gateway + Bash IaC + Markdown wiki + Mission Control. It manages 10 specialized AI agents through deterministic dispatch, an immune system with three lines of defense, tier-based trust progression, contribution gating, and standing orders. The platform operates in production and serves as the operational backbone for a 5-project ecosystem that includes the Research Wiki, OpenArms, AICP, DSPD, and NNRT. OpenFleet is designed to work with any AI tool (Claude Code, Codex, Copilot, Gemini, Cursor, Cline) via cross-tool context and standardized MCP tools, making it a meta-platform for orchestrating AI-assisted development workflows.

> [!info] Source Reference
> | Attribute | Value |
> |-----------|-------|
> | Source | openfleet/AGENTS.md |
> | Type | documentation (agent platform specification) |
> | Maintainer | OpenFleet project |
> | License | (not specified in source) |
> | Project home | `https://github.com/openfleet/openfleet` |
> | Ingested | 2026-04-18 |

## Key Insights

1. **10 specialized agents with distinct roles and capabilities** — The agent roster includes fleet-ops (board lead, reviews, ops), project-manager (sprint planning, Plane bridge), devsecops-expert (security, vuln scanning), architect (system design), software-engineer (implementation), qa-engineer (testing), devops (infra, CI/CD), technical-writer (docs), ux-designer (UI/UX), and accountability-generator (governance, compliance). Each agent has its own `SOUL.md` (identity) + `HEARTBEAT.md` (per-tick context), with heartbeats ranging from 30 minutes (fleet-ops) to 90 minutes (accountability-generator).

2. **13 MCP tools provide a standardized agent interface** — All agents share a consistent toolset prefixed with `fleet_`, including `fleet_read_context`, `fleet_task_accept`, `fleet_task_progress`, `fleet_commit`, `fleet_task_complete`, `fleet_alert`, `fleet_pause`, `fleet_escalate`, `fleet_notify_human`, `fleet_chat`, `fleet_task_create`, `fleet_approve`, and `fleet_agent_status`. This uniform interface enables deterministic dispatch and makes the platform resilient to tool-specific API changes.

3. **IaC-only operations with zero manual steps** — Setup is achieved via `./setup.sh`, and operations use `make` commands (status, gateway, mc-up, logs, sync). This eliminates drift and ensures reproducibility across deployments. The platform is explicitly designed for "IaC only — no manual commands after checkout" as a hard rule.

4. **Mission Control as the central hub** — The platform has two core services: Mission Control API (port 8000) for task dispatch, agents, and approvals; and the Open Gateway (ws://localhost:18789) for agent sessions, heartbeats, and Claude Code integration. All other components (LocalAI on port 8090, IRC server on port 6667, The Lounge on port 9000) connect to this center.

5. **IRC as the real-time coordination layer** — The platform uses IRC channels (`#fleet`, `#alerts`, `#reviews`, `#sprint`, `#agents`, `#security`, `#human`, `#builds`, `#memory`, `#plane`) for inter-agent communication and human notifications. The Lounge web client (`http://localhost:9000`) provides a web interface for fleet/fleet. This is a deliberate design choice for lightweight, standardized real-time messaging.

6. **7 methodology models with 6 stages each** — The platform enforces a structured methodology defined in `config/methodology.yaml` with 7 named models (feature-development, contribution, rework, research, documentation, review, hotfix) and 6 stages (conversation → analysis → investigation → reasoning → work → review). Model selection is conditional based on `task_type + contribution_type + labor_iteration + delivery_phase + priority + agent`.

7. **Wiki-as-knowledge-base with L1–L6 distillation layers** — OpenFleet uses a Markdown-based LLM wiki format for evolving knowledge, with layers: `wiki/sources/` (raw), `wiki/comparisons/`, `wiki/lessons/`, `wiki/patterns/`, `wiki/decisions/`, and `wiki/backlog/`. Every page must have YAML frontmatter with required fields (title, type, domain, status, confidence, created, updated, sources, tags). This matches the Research Wiki schema and enables cross-wiki compatibility.

8. **Second Brain connection to Research Wiki** — OpenFleet is connected to `../devops-solutions-research-wiki` as a separate shared knowledge system, not a runtime dependency. Essential commands for connection include `python3 tools/gateway orient`, `python3 tools/view spine`, `python3 tools/gateway compliance`, and `python3 tools/gateway contribute --type lesson|correction|remark`. The goal is to "ADOPT what fits OpenFleet's identity and EVOLVE our own brain, contributing learnings back."

9. **Hard rules enforce quality gates and prevent stage-skipping** — The platform enforces 6 universal rules: (1) Never skip stages (Document before Design before Scaffold), (2) Operator directives are sacrosanct (quote verbatim), (3) Run quality gates before marking done (`python3 tools/lint.py`), (4) Read files in full (`wc -l` first), (5) Verify depth (README ≠ understanding), (6) Major standards/config changes go through the PO.

10. **Agent Roster has explicit autonomy thresholds** — Each agent's `config/agent-autonomy.yaml` defines lifecycle thresholds for autonomous operation, while `config/standing-orders.yaml` defines per-role autonomous authority. The `config/synergy-matrix.yaml` defines contribution requirements per target role. This multi-layer config system enables fine-grained control over agent behavior.

## Deep Analysis

### Architecture

The platform is structured as a layered architecture with clear separation of concerns:

- **Orchestrator layer** (`fleet/` Python package, 71 modules) — core, infra, mcp, cli, templates, tests
- **Agent layer** (`agents/`) — 10 agent definitions plus `_template/` for new agents
- **Configuration layer** (`config/`) — methodology.yaml, fleet.yaml, agent-identities.yaml, and 8 more
- **Infrastructure layer** (`scripts/`) — 42 IaC scripts including `setup.sh` and `zero-to-fleet`
- **Brain layer** (`tools/`) — Gateway forwarders (gateway, view, lint, evolve) that delegate to the Research Wiki
- **Wiki layer** (`wiki/`) — Knowledge base with 3,815 .md pages
- **Documentation layer** (`docs/`) — Public-facing reference (ARCHITECTURE.md, INTEGRATION.md, milestones/, systems/)

### Operational Patterns

The platform supports several operational patterns:

- **Task lifecycle**: `fleet_task_create` → `fleet_task_accept` with plan → `fleet_task_progress` → `fleet_task_complete` (runs tests, creates PR, notifies IRC)
- **Error handling**: `fleet_pause` (report blocker) → `fleet_escalate` (human/senior agent) → `fleet_notify_human` (ntfy notification)
- **Review workflow**: `fleet_approve` → `fleet_commit` with conventional message → `fleet_alert` to relevant IRC channel
- **Fleet management**: `make gateway`, `make mc-up`, `make logs`, `fleet status`, `fleet budget set <mode>`

### Integration with Research Wiki

The connection to the Research Wiki is explicit but not runtime-critical:

- **Gateway forwarders**: `tools/gateway`, `tools/view`, `tools/lint`, `tools/evolve` delegate to `../devops-solutions-research-wiki/tools/*` with `--wiki-root` pointing at OpenFleet
- **Compliance check**: `python3 tools/gateway compliance` reports current tier (currently Tier 4/4 structural)
- **Contribution path**: `python3 tools/gateway contribute --type lesson|correction|remark ...` writes back to the Research Wiki

This pattern allows OpenFleet to adopt best practices from the Research Wiki while evolving its own identity and potentially contributing learnings back.

### Quality Tiers

The platform defines 5 quality tiers for evaluation: **Expert / Capable / Flagship-local / Lightweight / Direct**. These tiers are used to assess the quality of contributions and outputs across the platform.

## Operational scaffold notes for integration

These notes feed directly into integration-stage decisions for OpenFleet as a component:

- **Mission Control deployment** — The API (port 8000) and UI (port 3000) must be accessible to all agents. For a distributed deployment, consider a reverse proxy (nginx) in front to handle TLS termination and load balancing.

- **Gateway WebSocket setup** — The Open Gateway (ws://localhost:18789) is the primary channel for agent sessions. Ensure firewall rules allow inbound WebSocket connections on this port.

- **IRC channel management** — The platform expects 10 IRC channels to be available on localhost:6667. For production, consider using an external IRC server or a Docker container with persistent configuration.

- **LocalAI integration** — The platform expects LocalAI at http://localhost:8090 (AICP project). Ensure this service is running and configured with the appropriate models for the agent tasks.

- **IaC dependency chain** — `./setup.sh` must run as a single, deterministic script. Verify all dependencies (Python 3.11+, Docker, etc.) are present before invocation.

- **Quality gate automation** — Integrate `python3 tools/lint.py` (wiki) and `pytest fleet/tests/ -v` into CI/CD pipelines. The platform explicitly requires these before marking tasks as complete.

- **Conventional commits enforcement** — The platform uses `type(scope): description [task:id]` for commits. Consider adding a pre-commit hook to enforce this format.

- **Agent autonomy thresholds** — Review `config/agent-autonomy.yaml` and `config/standing-orders.yaml` to ensure autonomous authority aligns with operational requirements. Adjust thresholds based on trust tier.

## Open Questions

- Which specific models are configured for LocalAI? The platform uses LocalAI for routine inference and Claude for complex tasks (per AICP mission), but the exact model names are not specified in this source.

- How are agent sessions persisted across restarts? The platform uses heartbeats and IRC notifications, but the source does not specify session state management.

- What is the exact trust progression mechanism? The platform mentions "tier-based trust progression" but does not define the tiers or the progression rules.

- How are contribution gating rules enforced? The platform mentions "contribution gating" but does not detail the mechanisms (e.g., PR reviews, approvals, automated checks).

- What is the exact schema for the 13 MCP tools? The source lists the tool names but not their parameters, return types, or error codes.

## Relationships

[[src-openfleet-agents-mcp-tools|Synthesis: OpenFleet MCP Tools — 13 Standardized Agent Interface]]

[[src-openfleet-agents-methodology|Synthesis: OpenFleet Methodology — 7 Models, 6 Stages, Quality Tiers]]

[[src-openfleet-ecosystem|Synthesis: OpenFleet Ecosystem — 5 Projects, 10 Agents, Mission Control]]

## Backlinks
