---
title: AI Agents — Domain Overview
aliases:
  - "AI Agents — Domain Overview"
type: domain-overview
domain: ai-agents
layer: spine
status: synthesized
confidence: high
maturity: growing
created: 2026-04-08
updated: 2026-12-26
sources:
  - id: ground-truth-probe-2026-12-26-ai-agents
    type: observation
    project: sovereign-os
    path: /etc/sovereign-os/active-runtime-profile
    description: "Read-only host probe 2026-12-26 on ai-workstation: ~/OpenFleet, ~/OpenArms, ~/AICP, ~/devops-control-plane absent; live serving plane is sovereign-os — gateway /v1/models :8081-:8085 live (pulse BitNet b1.58 i2_s GGUF, gpu-rerank bge-reranker-v2-m3); sovereign-pulse.service + sovereign-guardian-core active"
  - id: operator-directive-2026-12-21
    type: directive
    file: raw/notes/2026-12-21-operator-directive-info-hub-outdated-openarms-deprecated.md
    description: "Operator directive 2026-12-21 (verbatim, sacrosanct): 'it still talk about openarms but that is deprecated, an old idea no longer needed'"
tags: [domain-overview, ai-agents]
---

# AI Agents — Domain Overview

> [!warning] Ecosystem-membership refresh — 2026-12-26 (evolution-agent sweep)
> The body below (written 2026-04-13) presents the **Four-Project Ecosystem**
> as live context, with OpenFleet as the fleet-governance model. Ground-truth
> probe 2026-12-26 on ai-workstation: `~/OpenFleet`, `~/OpenArms`, `~/AICP`,
> `~/devops-control-plane` are all **absent**, and OpenArms is deprecated per
> operator directive 2026-12-21 (verbatim, sacrosanct): *"it still talk about
> openarms but that is deprecated, an old idea no longer needed"*. The
> ecosystem's live anchors are **sovereign-os + selfdef** (the operator's
> "two ultimate solutions"); the live serving plane is sovereign-os (gateway
> /v1/models :8081-:8085 verified live today; sovereign-pulse +
> sovereign-guardian-core active). The OpenFleet/OpenArms pages in this domain
> remain valid as **design records** — their patterns (7-layer orchestration,
> stage-gate enforcement, deterministic cycles) are executor-agnostic and still
> inform sovereign-os work — but they no longer describe machine state. The
> devops + knowledge-systems overviews carry the same 2026-12-26 banner; this
> overview lagged. Historical text below is retained verbatim (adding ≠
> discarding).

## Summary

The ai-agents domain covers the theory, patterns, and practice of building, operating, and orchestrating AI coding agents. With 15 concept pages, it is the largest and most developed domain in the wiki. Coverage spans Claude Code's runtime and extension system, multi-agent fleet design (OpenFleet), harness engineering guardrails, stage-gate methodology enforcement, spec-driven development, rework prevention, and knowledge linting. The domain underpins the entire ecosystem: Claude Code is the runtime, OpenFleet defines fleet governance, and harness engineering describes the control systems.

> [!info] Domain at a glance
>
> | Metric | Value |
> |--------|-------|
> | Concept pages | 15 |
> | Related model pages | [[model-claude-code|Model — Claude Code]], [[model-skills-commands-hooks|Model — Skills, Commands, and Hooks]], [[model-quality-failure-prevention|Model — Quality and Failure Prevention]] |
> | Decision pages | [[per-role-command-design-decisions|Decision — Per-Role Command Design Decisions]], [[hooks-design-decisions|Decision — Hooks Design Decisions]], [[extension-system-operational-decisions|Decision — Extension System Operational Decisions]] |
> | Related lessons | 8+ (CLI Beats MCP, Always Plan, Practice What You Document, Never Skip Stages, etc.) |

## State of Knowledge

**Authoritative coverage:**
- Claude Code runtime — tool-use loop, extension system (5-tier reference card), context management (budget thresholds, session lifecycle, compaction strategy). Multiple sources, heavily cross-referenced.
- OpenFleet — 7-layer architecture, deterministic orchestrator (12-step cycle), 10 specialized agents, multi-dimensional state, kb_sync.py, dual-board sync. Sourced from live project CLAUDE.md.
- Harness Engineering — 13 guardrail rules (R01-R13), 5-verb workflow, enforcement hierarchy (Level 0-4). Three independent sources.
- Stage-gate enforcement — comprehensive coverage of both OpenFleet (MCP blocking) and OpenArms (protocol + commits) approaches.

**Good coverage:**
- Claude Code Skills — architecture, complexity spectrum, context economics, three-loader taxonomy.
- Context Management — token budget reference card, session lifecycle phases, compaction strategy.
- Rework Prevention — compound cost model, 4-layer prevention strategy, diagnostic table.
- Spec-Driven Development — 10-framework convergence on spec-first workflow.
- Hooks Lifecycle — 26 events across 7 categories, PreToolUse enforcement, handler types.

**Thin coverage:**
- OpenClaw — concept page exists but doesn't cover gateway architecture in depth.
- LLM Knowledge Linting — concept-level, no implementation plan for this wiki's own lint pipeline extension.

## Maturity Map

| Maturity | Pages |
|----------|-------|
| **growing** (all 15) | Claude Code, Claude Code Skills, Context Management, Best Practices, Hooks Lifecycle, Per-Role Commands, Design.md Pattern, Agent Orchestration, Harness Engineering, Task Lifecycle Stage-Gating, Spec-Driven Development, Rework Prevention, LLM Knowledge Linting, OpenFleet, OpenClaw |

All pages assigned maturity. All styled with callout vocabulary. All have standard sections.

## Gaps

- **Agent evaluation frameworks** — no coverage of measuring agent quality, comparing configurations, or benchmarking harness rule effectiveness
- **Subagent coordination patterns** — mentioned in Claude Code and Harness Engineering but no dedicated synthesis of how subagents share state and merge results
- **Agent identity lifecycle** — SOUL.md, HEARTBEAT.md, earned trust only touched in OpenFleet
- **OpenClaw depth** — gateway architecture, session lifecycle, Mission Control integration deserve dedicated treatment

## Priorities

1. Resolve remaining open questions via cross-referencing (several already resolved in decision pages)
2. OpenClaw deep-dive — essential for understanding the fleet execution layer
3. Subagent coordination pattern — would connect to the Agent Orchestration Patterns hub

## Key Pages

Start with these in order:
1. [[agent-orchestration-patterns|Agent Orchestration Patterns]] — the structural patterns every agent system converges on
2. [[claude-code|Claude Code]] — the agent runtime powering the entire ecosystem
3. [[harness-engineering|Harness Engineering]] — how to build guardrails around autonomous agents
4. [[task-lifecycle-stage-gating|Task Lifecycle Stage-Gating]] — phase boundaries and enforcement mechanisms
5. [[claude-code-skills|Claude Code Skills]] — the primary extension mechanism

### How This Connects — Navigate From Here

> [!abstract] From This Page → Related Knowledge
>
> | Direction | Go To |
> |-----------|-------|
> | **Models covering this domain** | [[model-claude-code|Model — Claude Code]], [[model-skills-commands-hooks|Model — Skills, Commands, and Hooks]], [[model-quality-failure-prevention|Model — Quality and Failure Prevention]] |
> | **Standards for this page type** | [[domain-overview-page-standards|Domain Overview Page Standards]] |
> | **Super-model (all models)** | [[super-model|Super-Model]] |
> | **System map** | [[methodology-system-map|Methodology System Map]] |
> | **Learning path** | [[methodology-fundamentals|Learning Path — Methodology Fundamentals]] |

## Relationships

- FEEDS INTO: [[knowledge-systems-domain-overview|Knowledge Systems — Domain Overview]]
- FEEDS INTO: [[automation-domain-overview|Automation — Domain Overview]]
- ENABLES: [[tools-and-platforms-domain-overview|Tools And Platforms — Domain Overview]]
- RELATES TO: [[devops-domain-overview|Devops — Domain Overview]]
- BUILDS ON: [[ai-models-domain-overview|AI Models — Domain Overview]]
- PARALLELS: [[cross-domain-domain-overview|Cross-Domain — Domain Overview]]

## Backlinks

[[knowledge-systems-domain-overview|Knowledge Systems — Domain Overview]]
[[automation-domain-overview|Automation — Domain Overview]]
[[tools-and-platforms-domain-overview|Tools And Platforms — Domain Overview]]
[[devops-domain-overview|Devops — Domain Overview]]
[[ai-models-domain-overview|AI Models — Domain Overview]]
[[cross-domain-domain-overview|Cross-Domain — Domain Overview]]
[[src-tirth8205code-review-graph|code-review-graph — Token-efficient code review with Tree-sitter AST graphs and MCP integration for Claude Code, Cursor, and 12+ platforms]]
