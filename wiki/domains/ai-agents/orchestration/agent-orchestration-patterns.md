---
title: Agent Orchestration Patterns
aliases:
  - "Agent Orchestration Patterns"
type: concept
layer: 2
maturity: growing
domain: ai-agents
status: synthesized
confidence: high
created: 2026-04-08
updated: 2026-12-27
sources:
  - id: src-openfleet-local
    type: documentation
    project: openfleet
    path: CLAUDE.md
    title: OpenFleet — Local Project Documentation
    ingested: 2026-04-08
  - id: src-harness-engineering-article
    type: article
    url: https://levelup.gitconnected.com/building-claude-code-with-harness-engineering-d2e8c0da85f0
    title: Building Claude Code with Harness Engineering
    ingested: 2026-04-08
  - id: note-ground-truth-refresh-2026-12-23
    type: observation
    project: sovereign-os
    path: profiles/orchestration/ + /etc/sovereign-os/active-runtime-profile + gateway /v1/models :8081-:8085
    title: Live ground-truth probe 2026-12-23 — sovereign-os orchestration profiles, active profile, gateway tiers
    ingested: 2026-12-23
  - id: src-philschmid-subagent-patterns-2026-05
    type: article
    url: https://www.philschmid.de/subagent-patterns-2026
    file: wiki/sources/tools-integration/src-philschmid-four-subagents-patterns-2026-inline-fanout-pool-teams.md
    title: Phil Schmid — Four Subagents Patterns in 2026 (Inline Tool · Fan-Out · Agent Pool · Teams)
    ingested: 2026-05-08
  - id: src-claude-managed-agents-dreaming-outcomes-2026-05
    type: article
    url: https://9to5mac.com/2026/05/07/anthropic-updates-claude-managed-agents-with-three-new-features/
    file: wiki/sources/tools-integration/src-claude-managed-agents-dreaming-outcomes-multiagent-2026-05.md
    title: Claude Managed Agents Update 2026-05-07 — Dreaming, Outcomes, Multiagent Orchestration
    ingested: 2026-05-15
  - id: src-cloudflare-agent-memory-2026-04
    type: article
    url: https://blog.cloudflare.com/introducing-agent-memory/
    file: wiki/sources/src-agents-that-remember-introducing-agent-memory.md
    title: Cloudflare Agent Memory — managed persistent-memory service (ingest/remember/recall/list/forget; 5-channel RRF retrieval)
    ingested: 2026-05-06
tags: [orchestration, ai-agents, multi-agent, deterministic-brain, sub-agent, delegation, plan-execute-review, fleet-management, harness-engineering, openfleet, subagent-patterns, agent-memory]
---

# Agent Orchestration Patterns

> [!warning] Ground-truth refresh — 2026-12-23
> This page was frozen at 2026-04-10 and describes OpenFleet's fleet as if live.
> Ground truth re-verified 2026-12-23: **OpenFleet is NOT present on this box**
> (see [[openfleet|OpenFleet]] membership banner 2026-12-21/22). The live
> orchestration substrate on SAIN-01 is **sovereign-os**: 30 declarative
> orchestration profiles under `~/sovereign-os/profiles/orchestration/`,
> active runtime profile `qwen4-nvfp4-dual-candidate`
> (`/etc/sovereign-os/active-runtime-profile`), gateway tiers serving by ROLE
> (:8081 pulse/bitnet-1.58, :8082 gpu-logic/Qwen4-GGUF, :8083 gpu-oracle/
> Qwen4-NVFP4 vLLM 512K ctx, :8084/:8085 embed+rerank) probed live 2026-12-23.
> The structural patterns on this page (deterministic brain, bounded sub-agent
> dispatch, plan-execute-review, mechanically-enforced guardrails) remain valid
> and are now instantiated by sovereign-os's profile/gateway layer rather than
> OpenFleet's 12-step cycle. All content below is retained verbatim as the
> historical record (adding ≠ discarding); OpenFleet specifics (10-agent fleet,
> 30-second cycle, two-board sync) describe the historical OpenFleet design,
> not current machine state.

## Summary

Agent orchestration is the practice of coordinating multiple AI agents or execution phases through a structured control layer that separates deliberation, dispatch, and validation. Across OpenFleet's deterministic 12-step cycle, Harness Engineering's 5-verb workflow, and Claude Code's superpowers brainstorm-plan-execute-verify loop, the same structural patterns recur independently: a deterministic brain surrounds the LLM with logic it cannot corrupt, sub-agents receive bounded scoped tasks rather than unbounded requests, and a mandatory review gate prevents unreviewed outputs from propagating downstream. The convergence of these independent designs on the same structural pattern is strong evidence that these patterns are responses to real constraints, not stylistic choices.

## Key Insights

> [!warning] Deterministic brain, not LLM orchestrator
> The most reliable architectures keep LLM inference out of the control loop. OpenFleet's orchestrator runs zero LLM calls on its 12-step cycle — pure Python handles routing, gating, dispatch, and anomaly detection. The LLM executes only within bounded task slots, surrounded by deterministic logic. This makes orchestration auditable, cheap, and consistent.

> [!abstract] Sub-agent delegation principles
>
> | Principle | What It Prevents |
> |-----------|-----------------|
> | Explicit scope boundaries (input, output, restrictions) | Local optimization at global expense |
> | Fresh context per task (not shared state) | Context accumulation degrading quality |
> | Bounded parallelism (max 2/cycle in OpenFleet) | Runaway parallel execution |
> | Output validation before integration | Unverified sub-agent output entering main stream |

**Plan-Execute-Review is load-bearing.** No durable system survives without separating intent (plan), action (execute), and confirmation (review). The enforcement mechanism — how mechanically the review gate blocks promotion — differentiates stable systems from those that accumulate silent failures.

**Named phases enable named guardrails.** Harness Engineering's Setup → Plan → Work → Review → Release forces reasoning about current phase. Named phases → named rules: block commits on missing review, flag out-of-scope writes, prevent bypassing Release.

**Heterarchical roles, not flat LLM calls.** Specialized roles (fleet-ops, architect, qa-engineer) produce better outputs with traceable accountability. The orchestrator routes to the right role rather than asking one model to do everything.

## Deep Analysis

### The Deterministic Brain Pattern

The defining architectural move in OpenFleet's orchestration is the separation between the orchestrator (deterministic Python, zero LLM) and the agent execution layer (LLM-powered). The orchestrator handles everything that must be consistent and auditable: state transitions, budget gating, security scanning, anomaly detection, dispatch throttling. The LLM handles only the work that requires language understanding or reasoning — and only within a bounded task slot.

This separation has three consequences:

1. **Predictability**: The orchestrator's behavior is identical on every run. No hallucinated routing decisions, no inconsistent state transitions, no probability-based gating.
2. **Cost efficiency**: Every control decision made by a deterministic rule rather than an LLM call saves inference cost. OpenFleet's orchestrator runs every 30 seconds and makes dozens of decisions per cycle without spending a single inference token.
3. **Security**: A deterministic security scan (behavioral security on new/changed tasks) cannot be social-engineered via a crafted task description. An LLM-based security layer can be prompted around.

### Sub-Agent Dispatch Model

Effective sub-agent dispatch in the superpowers architecture and OpenFleet follows the same structure:

1. **Define the task boundary explicitly**: what the sub-agent receives (context, files, constraints), what it produces (output format, destination), and what it must not do (scope restriction).
2. **Initialize fresh context**: do not pass the full conversation history. Pass only what is required for the delegated task.
3. **Collect output, validate, integrate**: the parent agent receives the sub-agent's output and validates it before incorporating it into the main work stream. Sub-agent output is not trusted without validation.
4. **Bounded parallelism**: dispatch multiple sub-agents for independent tasks, but cap concurrency. OpenFleet caps at 2 dispatches per 30-second cycle to prevent runaway parallel execution.

### The 12-Step Orchestrator Cycle (OpenFleet)

Each 30-second cycle separates into three logical phases:

**Assessment (plan phase, steps 1-6):**
1. Storm monitor evaluation — detect system-level stress conditions
2. Gateway duplication check — prevent duplicate session spawning
3. Fleet mode gate — evaluate operating mode (turbo/standard/economic)
4. Refresh agent contexts — pre-embed per-agent data to disk
5. Security scan — behavioral security on new/changed tasks
6. Doctor run — 3-strike rule, anomaly detection, immune system

**Execution (execute phase, steps 9-10):**
9. Dispatch ready tasks (max 2/cycle, unblocked inbox tasks)
10. Process directives (PO directives from board memory)

**Validation (review phase, steps 7, 11-12):**
7. Ensure review approvals — gate that must be cleared before parent advance
11. Evaluate parents — children-complete triggers parent move to review, not to complete
12. Health check — detect stuck tasks, offline agents

Steps 8 ("Wake drivers — alert fleet-ops and PM about pending work") bridges execution and review, ensuring human or agent attention on items that need it.

### Harness Engineering's Runtime Guardrails

Harness Engineering's 13 TypeScript guardrail rules (R01-R13) enforce the orchestration cycle at execution time through hooks rather than documentation:

- **Denial rules**: block operations that skip phases (force-push to main, --no-verify commits, direct writes bypassing review)
- **Query rules**: surface out-of-scope writes that indicate execution has drifted from the plan
- **Security rules**: prevent operations that would make review meaningless (unreviewed production deploys)
- **Post-execution checks**: catch assertion tampering that would falsify the review record

The key insight is that guardrails must be mechanically enforced at the execution layer, not declared in documentation. An agent that can bypass a guardrail by not reading the documentation is not guarded.

### Nested Orchestration

Orchestration cycles can be nested: an outer sprint cycle (weekly) governs a mid-level task cycle (per-task), which governs an inner execution cycle (per-action). OpenFleet's two-board architecture (Plane for project-level planning/review, Mission Control for task-level execution/dispatch) is an explicit nested instantiation.

Effective nesting requires clear promotion semantics: inner cycle outputs become inputs to the outer cycle's review gate. The wiki's ingestion pipeline nests similarly: individual page creation (inner: extract → write → validate) feeds into the full post-chain (outer: validate → manifest → lint → index).

### The 2026 Subagent Pattern Quartet (added 2026-12-27)

Phil Schmid's 2026-05-05 catalogue ([Four Subagents Patterns Synthesis](../../../sources/tools-integration/src-philschmid-four-subagents-patterns-2026-inline-fanout-pool-teams.md)) gives this page's bounded sub-agent dispatch model a practitioner vocabulary ordered by main-agent control over subagent lifecycle: **(1) Inline Tool** (`call_agent`; any tool-capable model), **(2) Fan-Out** (`spawn_agent` + `wait_agent`; model must reason about when-to-wait or gains nothing over P1), **(3) Agent Pool** (long-lived stateful specialists addressed by ID), **(4) Teams** (cross-agent messaging; frontier-class model required for EVERY agent). The quartet sharpens the page's own dispatch rules: "bounded parallelism" maps to P2/P3, "fresh context per task" is structural in all four, and the ladder's model-tier gate (P1 → any tool-capable; P4 → frontier for every agent) quantifies the capability cost Schmid's source documents. Anthropic's Managed Agents multiagent orchestration (2026-05-07; [Dreaming/Outcomes/Multiagent Synthesis](../../../sources/tools-integration/src-claude-managed-agents-dreaming-outcomes-multiagent-2026-05.md)) is the hosted instance of the same ladder — a lead agent delegating to specialists with their own models/prompts/tools on a shared filesystem — and adds two adjacent primitives this page did not yet carry: **Outcomes** (rubric evaluation by a separate grader in its own context window, which is the mechanical-enforcement idea applied to agent *evaluation* rather than tool calls) and **Dreaming** (scheduled between-session memory curation, the consolidation phase of the memory-lifecycle pattern). On the memory axis, Cloudflare's **Agent Memory** ([synthesis](../../../sources/src-agents-that-remember-introducing-agent-memory.md)) shows the retrieval-based alternative to raw-filesystem agent memory: a constrained API (ingest/remember/recall/list/forget) with 5-channel RRF retrieval — the managed-service instantiation of "the primary agent should never write storage strategy." All three sources predate this page's 2026-12-23 refresh but were not linked from it; the gap is closed here (adding ≠ discarding — all prior content retained verbatim).

## Open Questions

- At what fleet size does a deterministic orchestrator require distributed coordination (e.g., task locks, partition-aware dispatch)? (Requires: external research on distributed orchestration; the OpenFleet page documents the current 10-agent ceiling and notes "20, 50" as open scale questions without documented answers in existing wiki pages)
- How do orchestration patterns change when agents can modify their own dispatch criteria (self-scheduling)? (Requires: external research on self-scheduling agent architectures; not covered in existing wiki pages)

### Answered Open Questions

**Q: Can the 5-verb harness workflow be extended to multi-agent handoffs where Work is divided across specialized agents?**

Cross-referencing the `OpenFleet` and `Rework Prevention` pages: yes, and OpenFleet is the concrete instantiation. The `OpenFleet` page documents 10 specialized agent roles (fleet-ops, architect, qa-engineer, software-engineer, etc.) each receiving bounded scoped tasks dispatched by the deterministic orchestrator. The `Rework Prevention` page documents the "Prevention Strategy Layer 1" insight: "Identify all files/systems that will be modified and confirm scope is correct" — the pre-condition for multi-agent Work division is explicit scope assignment per agent. The 5-verb harness workflow maps to multi-agent handoffs as: Setup (done once by orchestrator), Plan (orchestrator + planner agent divide work into scoped sub-tasks), Work (each specialized agent executes its scoped task), Review (each agent's output reviewed before the next agent receives it as input), Release (orchestrator validates all agent outputs meet the global spec). The `Agent Orchestration Patterns` page's own "Sub-Agent Dispatch Model" section describes this explicitly: "define the task boundary, initialize fresh context, collect output, validate, integrate" as the four steps before passing output to the next agent. The key constraint: sub-agents must receive fresh context focused on their single task, not the accumulated work of prior agents — OpenFleet's pre-embed step (step 4 in the orchestrator cycle) implements this at fleet scale.

**Q: What is the minimal orchestration overhead for a 2-agent system where the full 12-step cycle is overkill?**

Cross-referencing the `Harness Engineering` and `Plan Execute Review Cycle` pages: the `Harness Engineering` page documents a 5-level hierarchy, and the minimal viable orchestration level for a 2-agent system is Level 2 (workflow orchestration via skills/pipeline.py) — not Level 4 (deterministic orchestration). The `Plan Execute Review Cycle` page's "When Not To" section directly addresses this: "in high-frequency, low-stakes loops, mandatory human review at each cycle is counterproductive. OpenFleet's solution is automated review (deterministic checks), not skipped review." For a 2-agent system, the minimal harness is: (1) explicit scope boundary per agent (what each agent receives and must not touch), (2) fresh context initialization per task, (3) one hard gate — the post-chain's validate step (exit code 1 blocks completion). The `Harness Engineering` page's Level 2 implementation is this project's own pipeline chains: `python3 -m tools.pipeline chain ingest` sequences extract → write → post-chain without the full 12-step cycle. The three-element minimal harness (scope boundary + fresh context + one hard gate) provides the load-bearing structure of Plan→Execute→Review without the OpenFleet overhead designed for 10 agents and 30-second cycles.

### How This Connects — Navigate From Here

> [!abstract] From This Page → Related Knowledge
>
> | Direction | Go To |
> |-----------|-------|
> | **What principle applies?** | [[right-process-for-right-context-the-goldilocks-imperative|Principle — Right Process for Right Context — The Goldilocks Imperative]] |
> | **What is my identity?** | [[project-self-identification-protocol|Project Self-Identification Protocol — The Goldilocks Framework]] |
> | **System map** | [[methodology-system-map|Methodology System Map]] |

## Relationships

- IMPLEMENTS: [[openfleet|OpenFleet]]
- IMPLEMENTS: [[harness-engineering|Harness Engineering]]
- BUILDS ON: [[plan-execute-review-cycle|Plan Execute Review Cycle]]
- ENABLES: [[always-plan-before-executing|Always Plan Before Executing]]
- ENABLES: [[rework-prevention|Rework Prevention]]
- RELATES TO: [[claude-code-best-practices|Claude Code Best Practices]]
- RELATES TO: [[claude-code-context-management|Claude Code Context Management]]
- RELATES TO: [[research-pipeline-orchestration|Research Pipeline Orchestration]]
- FEEDS INTO: [[wiki-event-driven-automation|Wiki Event-Driven Automation]]
- RELATES TO: [[mcp-integration-architecture|MCP Integration Architecture]]
- RELATES TO: [[src-philschmid-four-subagents-patterns-2026-inline-fanout-pool-teams|Phil Schmid — Four Subagents Patterns 2026]] — practitioner ladder (Inline Tool → Fan-Out → Agent Pool → Teams) quantifying the model-tier cost of this page's sub-agent dispatch model
- RELATES TO: [[src-claude-managed-agents-dreaming-outcomes-multiagent-2026-05|Claude Managed Agents — Dreaming, Outcomes, Multiagent Orchestration]] — hosted instance of the same delegation ladder plus rubric-grader evaluation and between-session memory curation
- RELATES TO: [[src-agents-that-remember-introducing-agent-memory|Cloudflare Agent Memory]] — constrained-API retrieval-based memory; the managed-service form of "the primary agent should never write storage strategy"

## Backlinks

[[openfleet|OpenFleet]]
[[harness-engineering|Harness Engineering]]
[[plan-execute-review-cycle|Plan Execute Review Cycle]]
[[always-plan-before-executing|Always Plan Before Executing]]
[[rework-prevention|Rework Prevention]]
[[claude-code-best-practices|Claude Code Best Practices]]
[[claude-code-context-management|Claude Code Context Management]]
[[research-pipeline-orchestration|Research Pipeline Orchestration]]
[[wiki-event-driven-automation|Wiki Event-Driven Automation]]
[[mcp-integration-architecture|MCP Integration Architecture]]
[[Phil Schmid — Four Subagents Patterns 2026]]
[[Claude Managed Agents — Dreaming, Outcomes, Multiagent Orchestration]]
[[Cloudflare Agent Memory]]
[[cross-domain-patterns|Cross-Domain Patterns]]
[[hooks-design-decisions|Decision — Hooks Design Decisions]]
[[deterministic-shell-llm-core|Deterministic Shell, LLM Core]]
[[hooks-lifecycle-architecture|Hooks Lifecycle Architecture]]
[[if-you-can-verify-you-converge|If You Can Verify, You Converge]]
[[agent-orchestration-is-highest-connected-concept|Lesson — Agent Orchestration Is the Highest-Connected Concept in the Wiki]]
[[automation-is-bridge-between-knowledge-and-action|Lesson — Automation Is the Bridge Between Knowledge and Action]]
[[multi-channel-ai-agent-access|Multi-Channel AI Agent Access]]
[[spec-driven-development|Spec-Driven Development]]
[[src-effective-harnesses-for-long-running-agents-anthropic|Synthesis — Effective harnesses for long-running agents — Anthropic Engineering]]
[[src-openfleet-core-project-docs|Synthesis — OpenFleet Core Project Docs: README, AGENTS.md, and docs/architecture.md — Vibe Managing Paradigm, Gateway-First Design, and Fleet Evolution]]
[[task-lifecycle-stage-gating|Task Lifecycle Stage-Gating]]
