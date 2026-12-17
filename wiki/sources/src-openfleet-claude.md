---
title: "Synthesis — OpenFleet CLAUDE.md — Claude Code Delta for Agent Orchestration"
aliases:
  - "Synthesis — OpenFleet CLAUDE.md"
  - "OpenFleet Claude Code Delta"
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-10
updated: 2026-12-10
sources:
  - id: openfleet-claude
    type: documentation
    url: "file:///home/jfortin/openfleet/CLAUDE.md"
    file: raw/articles/openfleet-claude.md
    title: "openfleet — CLAUDE.md"
    ingested: 2026-04-18
    authors: "OpenFleet project"
tags: [openfleet, claude-code, agent-orchestration, second-brain, methodology, infrastructure-enforcement, 2026, source-synthesis]
---

# Synthesis — OpenFleet CLAUDE.md — Claude Code Delta for Agent Orchestration

## Summary

The `openfleet/CLAUDE.md` file documents the **Claude Code-specific delta** for the OpenFleet multi-agent orchestration system — a platform that runs 10 persistent AI agents as first-class operators with assignable tasks, roles, and accountability. This delta overrides universal `AGENTS.md` context with Claude Code-specific hard rules (read full output, execute without explanation, PO-approval for standards changes, use dedicated tools, verify before contributing). Combined with the OpenFleet deterministic brain (30-second cycles, zero LLM calls), this enables production-scale orchestration where agents follow structured workflows rather than prompt chaining. The file serves as the execution contract for Claude Code agents operating in the OpenFleet ecosystem.

## Key Insights

> [!abstract] Infrastructure over instructions at the agent level
>
> OpenFleet enforces 100% stage-boundary compliance through **infrastructure hooks**, not prose instructions. The evidence: OpenArms v8→v10 transition showed prose = 25% compliance; hooks = 100%. This validates the operator's foundational principle: "Infrastructure > Instructions" — structural enforcement beats human memory or prompt engineering.

> [!abstract] Claude Code delta as execution contract
>
> The `CLAUDE.md` file is the **agent execution contract** — it defines how Claude Code agents must behave when operating in OpenFleet:
> 1. Read command output **IN FULL** — never truncate internal tool output; state a reason before any truncation
> 2. **Execute** when told — no explanation, no asking, no probing `--help`; don't propose when asked to do
> 3. Major standards/config changes go through the **PO** — propose-approve-execute; unilateral decisions forbidden
> 4. Use **dedicated tools** — Read not `cat`, Grep not `grep`, Glob not `find`, Edit not `sed`
> 5. **Verify before contributing** — before `gateway contribute` or shaping claims, verify with `ls`/`Read`/`grep`
>
> These are not suggestions — they are hard rules enforced via `CLAUDE.md` loading.

> [!abstract] Second brain as master, agent as slave
>
> The PO directive "the second brain is the master right now and we are the slave" establishes a strict hierarchy: the OpenFleet agent is a consumer of the second brain (`devops-solutions-research-wiki`), not a peer. The agent must:
> - SWALLOW information from the brain
> - INTEGRATE it into local context
> - CONTRIBUTE back when appropriate
> - EVOLVE the local knowledge while respecting the brain's authority
>
> This prevents agent drift and maintains coherence across the 4-project ecosystem.

> [!abstract] Methodology model selector is conditional, not hardcoded
>
> Each OpenFleet agent declares its execution mode, SDLC profile, methodology model, and trust tier **per task**, not globally:
> - Task type (`task`, `bug`, `spike`, `docs`, `refactor`) → methodology model
> - Contribution type → stage selection
> - Labor iteration → depth adaptation
> - Delivery phase → quality gates
> - Priority + agent → model tier
>
> This enables the "Goldilocks" principle: right process per context (identity × phase × scale), not one-size-fits-all methodology.

> [!abstract] MCP forwarders delegate to second brain
>
> OpenFleet implements 13 fleet-local MCP tools (`fleet_*`) plus 4 brain forwarders (`gateway`, `view`, `lint`, `evolve`) that delegate to `../devops-solutions-research-wiki/tools/*` with `--wiki-root` pointing at OpenFleet. This creates a **dual-brain architecture**:
> - Fleet brain: OpenFleet's local state (tasks, agents, approvals)
> - Second brain: Shared knowledge (spine, models, standards, lessons)
>
> The forwarders enable agents to query shared knowledge without duplicating tooling across projects.

> [!abstract] Routing table maps knowledge locations
>
> The file documents a comprehensive routing table for finding anything in the ecosystem:
>
> | Need | Location |
> |------|----------|
> | Cross-tool universal context | `AGENTS.md` |
> | Claude Code overrides | this file |
> | Project identity | `wiki/ecosystem/openfleet/identity-profile.md` |
> | Detailed rules | `.claude/rules/` |
> | Fleet architecture | `docs/ARCHITECTURE.md` |
> | MCP tools | `fleet/mcp/tools.py` |
> | Methodology config | `config/methodology.yaml` |
> | Per-agent brain | `agents/{name}/SOUL.md` + `HEARTBEAT.md` |
> | Wiki schema | `wiki/config/` |
> | Shared knowledge | `../devops-solutions-research-wiki/wiki/` |
>
> This is a **single source of truth** for knowledge location — no guessing, no searching.

## Deep Analysis

### Connection to OpenFleet Deterministic Brain

The [[src-openfleet-readme|OpenFleet README]] documents the **deterministic brain** that orchestrates 10 agents through:
- 30-second cycles (configurable: turbo=5s, standard=30s, economic=60s)
- Zero LLM calls for orchestration
- State diffing, trigger evaluation, heartbeat scheduling
- Multi-dimensional state model (6 orthogonal axes: lifecycle, execution, progress, readiness, validation, context)

This `CLAUDE.md` delta defines **how Claude Code agents interact with that brain**:
- Agents receive pre-embedded context (`agents/{name}/context/fleet-context.md`, `task-context.md`)
- Agents follow stage protocols (conversation → analysis → investigation → reasoning → work)
- Agents use `gateway` tools to query second brain knowledge
- Agents contribute back via `gateway contribute` when they learn something new

Together, the brain + CLAUDE.md form a complete orchestration system:
- Brain = orchestration engine (state, triggers, dispatch)
- CLAUDE.md = agent execution contract (rules, conventions, tooling)

### Connection to OpenArms Methodology

The [[src-openarms-methodology-yaml-full|OpenArms Methodology YAML]] defines a **5-stage workflow** for AI agents:
```
CONVERSATION → ANALYSIS → INVESTIGATION → REASONING → WORK
```

OpenFleet extends this to 6 stages (adding a review stage) and ties it to:
- Task type selection (subtask skips work stage; spike stops at investigation)
- Readiness gates (work stage requires readiness ≥ 99)
- Role-specific execution modes (plan vs acceptEdits)
- Quality gates per delivery phase (PO approval required at MVP, Staging, Production)

The `CLAUDE.md` delta enforces this methodology by:
- Requiring full output reads (no truncated investigation)
- Forbidding proposal when execution is requested (no premature reasoning)
- Mandating PO approval for standards changes (no unilateral configuration)
- Requiring verification before contributing (no unverified claims)

### Connection to Second Brain Integration

The second brain (`devops-solutions-research-wiki`) is the **knowledge layer** for the entire ecosystem. OpenFleet's CLAUDE.md delta establishes the integration pattern:
1. **First step on fresh session**: `python3 -m tools.gateway orient` — load second brain state
2. **Browse**: `python3 -m tools.view spine | standards | lessons | patterns | search "query"` — navigate knowledge
3. **Query**: `python3 -m tools.gateway query --model <type> | --stage <name> | --field <name>` — structured search
4. **Contribute**: `python3 -m tools.gateway contribute --type lesson|correction|remark` — add knowledge
5. **Compliance check**: `python3 -m tools.gateway compliance` — verify tier status

This is a **unidirectional knowledge flow**: OpenFleet agents consume from the second brain, contribute back selectively, but never override the brain's authority. The agent is a "slave" to the brain's knowledge — it must swallow, integrate, contribute, evolve.

### Connection to Infrastructure Over Instructions Principle

The `CLAUDE.md` file exemplifies the **Infrastructure Over Instructions** principle:
- **Infrastructure**: Dedicated tools (Read/Grep/Glob/Edit), command execution, verification gates, PO approval workflow
- **Instructions**: "Be thorough", "Follow methodology", "Verify claims" — these would achieve ~25% compliance

The file implements infrastructure at the agent level:
- Tool enforcement via CLI naming conventions (Read vs `cat`)
- Execution gates via rule 2 (execute when told)
- Verification gates via rule 5 (verify before contributing)
- Approval gates via rule 3 (PO approval for standards changes)

This is why OpenArms v10 achieved 100% stage-boundary compliance — infrastructure enforcement beats human memory.

### Connection to OpenClaw Agent Skills

OpenClaw's agent skills (per [[src-openclaw|OpenClaw]]) need a control plane to route requests to the right backend. OpenFleet provides that control plane through:
- MCP forwarders (`gateway`, `view`, `lint`, `evolve`) that delegate to the second brain
- Methodology model selector that picks the right model per task
- Tool enforcement that ensures skills use the right tools

This enables OpenClaw agents to operate in the OpenFleet ecosystem while maintaining consistency with the OpenFleet methodology.

## Open Questions

> [!question] What is the exact structure of `agents/{name}/context/` pre-embedding?
>
> The file mentions `agents/{name}/context/fleet-context.md` and `agents/{name}/context/task-context.md` but doesn't document their exact schema. Does each include full task details, or summaries with links? This matters for understanding token budgets per agent wake-up.

> [!question] How does the "Gateway contribute" workflow handle conflicts with second brain state?
>
> When an agent contributes via `gateway contribute`, what happens if the second brain already has a conflicting entry? Is there a merge strategy, or does it fail? This matters for maintaining knowledge coherence across the ecosystem.

> [!question] What's the exact mapping between OpenFleet quality tiers and second brain tiers?
>
> The file mentions "Expert / Capable / Flagship-local / Lightweight / Direct" as OpenFleet-specific tiers that "map to brain's Skyscraper/Pyramid/Mountain" but doesn't document the mapping. Is Expert → Skyscraper? Capable → Pyramid? This matters for understanding trust boundaries.

## Relationships

- BUILDS ON: [[src-openfleet-readme|Synthesis — OpenFleet — AI-Native Project Lifecycle Orchestration]] — this CLAUDE.md delta defines how Claude Code agents interact with the OpenFleet deterministic brain
- BUILDS ON: [[src-openarms-methodology-yaml-full|Synthesis — OpenArms Methodology YAML Reference]] — OpenFleet extends OpenArms' 5-stage workflow to 6 stages with role-specific execution modes
- BUILDS ON: [[infrastructure-over-instructions-for-process-enforcement|Principle 1 — Infrastructure Over Instructions]] — the CLAUDE.md file enforces agent behavior via infrastructure (dedicated tools, execution rules) not prose instructions
- BUILDS ON: [[structured-context-governs-agent-behavior-more-than-content|Principle 2 — Structured Context Governs Agent Behavior]] — the identity profile and methodology selector use structured context (tables) to govern agent behavior more than prose
- BUILDS ON: [[second-brain-integration|Second Brain Integration]] — the file establishes the second brain as the master with agents as slaves, consuming knowledge and contributing back selectively
- RELATES TO: [[model-claude-code|Model — Claude Code]] — this is the Claude Code-specific configuration for the OpenFleet system
- RELATES TO: [[openclaw|OpenClaw]] — OpenFleet provides orchestration for OpenClaw agents
- RELATES TO: [[openarms|OpenArms]] — OpenFleet inherits and extends OpenArms methodology

## Backlinks

[[src-openfleet-readme|Synthesis — OpenFleet — AI-Native Project Lifecycle Orchestration]]
[[Synthesis — OpenArms Methodology YAML Reference]]
[[infrastructure-over-instructions-for-process-enforcement|Principle 1 — Infrastructure Over Instructions]]
[[structured-context-governs-agent-behavior-more-than-content|Principle 2 — Structured Context Governs Agent Behavior]]
[[Second Brain Integration]]
[[model-claude-code|Model — Claude Code]]
[[openclaw|OpenClaw]]
[[openarms|OpenArms]]
