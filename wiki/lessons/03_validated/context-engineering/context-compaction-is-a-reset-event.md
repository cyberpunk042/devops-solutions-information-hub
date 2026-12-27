---
title: Context Compaction Is a Reset Event
aliases:
  - "Context Compaction Is a Reset Event"
type: lesson
domain: ai-agents
layer: 4
status: synthesized
confidence: high
maturity: growing
derived_from:
  - "Infrastructure Enforcement Proves Instructions Fail"
  - "Agent Failure Taxonomy — Seven Classes of Behavioral Failure"
created: 2026-04-12
updated: 2026-12-27
last_reviewed: 2026-12-27
sources:
  - id: note-hub-evolve-compaction-reset-probe-2026-12-27
    type: note
    file: wiki/log/2026-12-27-context-compaction-reset-event-carrier-probe.md
    title: Hub-evolve 2026-12-27 carrier probe — OpenArms evidence retired; sovereign-os re-inject template uninstalled; OpenClaw safeguard compaction live
    ingested: 2026-12-27
  - id: openarms-compaction
    type: observation
    file: raw/articles/openarms-agent-behavior-failures.md
    description: OpenArms v10 — post-compact hook rebuilds task state; without it, all corrections lost
  - id: openarms-v10-learnings
    type: observation
    file: raw/articles/openarms-methodology-v10-v11.md
    description: "OpenArms CLAUDE.md learning: 'After compaction, re-read ALL memories first — all old illnesses return'"
tags: [context-compaction, reset, agent-behavior, enforcement, memory-loss, openarms]
---

# Context Compaction Is a Reset Event

> [!note] 2026-12-27 ground-truth update (hub-evolve, evidence log
> [[2026-12-27-context-compaction-reset-event-carrier-probe|carrier probe]])
>
> **Mechanism thesis HOLDS; the evidence base has rotated.** All April text
> below is retained verbatim, with these dated corrections:
>
> 1. **OpenArms evidence is retired history.** The `post-compact.sh` /
>    `build-reinstruction.cjs` carrier belongs to a project operator-deprecated
>    2026-12-21 (repo absent, GitHub 404 re-verified 2026-12-27). Every
>    OpenArms-sourced figure and anecdote describes April 2026, not live state.
> 2. **The re-inject mechanism re-instantiated upstream — but is UNINSTALLED
>    here.** sovereign-os ships
>    `scripts/claude-code-env/templates/post-compact-reorient.sh`: a PostCompact
>    hook emitting a `systemMessage` that re-injects standing directives and
>    points at canonical files — the lesson's exact
>    "ephemeral corrections → persistent state" conversion, with the thesis
>    stated in the template header ("behavioral state lost during context
>    compaction is restored rather than silently dropped"). On ai-workstation
>    `~/.claude/settings.json` hooks is `{}` and the script is absent — the
>    same uninstalled-carrier pattern as the 2026-12-27 sibling probes.
> 3. **The live serving runtime defends differently.** OpenClaw runs
>    `compaction.mode: safeguard` with `keepRecentTokens: 8000` (recent turns
>    preserved verbatim rather than re-injected after summarization); its hook
>    surface (`compaction-notifier` notices, `session-memory` snapshots) offers
>    no state re-injection, and none is configured on this host. Continuity is
>    carried by on-disk state (SQLite transcripts, memory files) — the
>    lesson's "files on disk survive" row, with the reset itself deliberately
>    softened.
> 4. **The PRUNE-and-regrow alternative has a live echo.**
>    `sovereign-hibernation` (E0453) sheds session context but saves a
>    `HibernationRecord` with explicit "context references to restore" and a
>    wake condition; `sovereign-pressure-reactions` gates "delay replay
>    compaction" under IO pressure — compaction as a resource event, matching
>    the page's "session pressure monitoring" row.
>
> Net: three distinct ecosystem implementations of this lesson now exist
> (re-inject template, keep-recent safeguard, hibernate-with-restore-refs);
> the April OpenArms instance is one retired member of the set.

## Summary

When an LLM agent's context is compacted (summarized to reduce token count), all behavioral corrections accumulated during the session are lost. The agent reverts to base behavior — the same failures that were corrected earlier reappear immediately. Context compaction is not a "trim" — it is a RESET. Any enforcement that depends on accumulated context (corrections, lessons, task state) must be rebuilt after compaction via infrastructure, not re-learned.

## Context

> [!warning] When does this lesson apply?
>
> - Your agent runs long sessions (60+ minutes, 300+ tool calls)
> - Your agent has been corrected during the session and improved
> - Context pressure triggers automatic compaction
> - You rely on in-session corrections to maintain quality

## Insight

> [!tip] What Survives Compaction vs What Dies
>
> | Survives | Dies |
> |----------|------|
> | CLAUDE.md (loaded fresh) | In-session corrections |
> | Hook configurations | Behavioral adjustments from feedback |
> | Files on disk | Mental model of "what I learned the 2026-04-12 session" |
> | Memories (.claude/memory) | Accumulated context about task progress |
> | Infrastructure enforcement | Soft compliance improvements |
>
> **The mechanism:** Compaction summarizes the conversation into a shorter representation. Corrections like "don't use find, use Glob" or "you missed the strict checker — always run pnpm tsgo" exist as conversation turns. After compaction, those turns become a brief summary. The SPECIFICITY that made the correction effective is lost.

OpenArms solved this with a `post-compact.sh` hook (29 lines) that calls `build-reinstruction.cjs` to read the FULL task state from `.openarms/` files and re-inject it as additional context. The hook fires automatically after every compaction event. Without it, the agent loses: current stage, task requirements, prior stage artifacts, model config, and all accumulated corrections.

OpenFleet solves it differently — the immune system's PRUNE response kills the session entirely and regrows fresh. No attempt to preserve context across compaction. Clean restart with full state from orchestrator files.

## Evidence

> [!bug]- OpenArms: "All Old Illnesses Return" After Compaction
>
> CLAUDE.md learning (v10): "After compaction, re-read ALL memories first — all old illnesses return after context compaction."
>
> The agent was corrected 3 times on the same issue. Each correction worked for the remainder of that context window. After compaction, the correction was gone and the agent repeated the exact same mistake. The correction existed only as a conversation turn, not as infrastructure.

> [!success] Post-Compact Hook as Infrastructure Solution
>
> OpenArms `post-compact.sh` (29 lines):
> 1. Checks `.openarms/methodology-enforced` flag
> 2. Calls `build-reinstruction.cjs` which reads ALL state files from `.openarms/`
> 3. Returns the full task state as `additionalContext` in the hook response
>
> State rebuilt from files: current-stage, current-task-id, stage-files.log, required-stages.json, stages-completed.json, current-model-config.json.
>
> This converts ephemeral corrections into persistent state — the hook doesn't need to know WHAT was corrected, it rebuilds the ENTIRE context from authoritative files.

> [!success] OpenFleet: PRUNE as Clean Restart
>
> When the immune system detects 3+ corrections on the same issue, it doesn't try to preserve context. It PRUNEs: kills the session, regrows fresh. All in-session memory is lost — but the orchestrator's files contain the authoritative state.
>
> This is a more aggressive solution. The tradeoff: work in progress may be lost. The benefit: no accumulated state corruption.

## Applicability

> [!abstract] Compaction Defense Strategies
>
> | Strategy | Mechanism | When to Use |
> |----------|-----------|-------------|
> | **Post-compact hook** | Rebuild context from files after every compaction | Solo agent, long sessions, corrections are frequent |
> | **Persistent state files** | Task state on disk, not in context only | Any agent that runs more than 30 minutes |
> | **PRUNE and regrow** | Kill session on repeated failures, start fresh | Fleet with orchestrator that tracks state externally |
> | **Session pressure monitoring** | Detect high context usage, proactively compact or restart | Harness-managed agents with budget awareness |

> [!warning] Self-Check — Am I Vulnerable to Compaction Reset?
>
> 1. Does my agent store task state ONLY in conversation context, or also in files?
> 2. Do I have a post-compact hook that rebuilds state?
> 3. If the agent has been corrected 3 times the 2026-04-12 session, will those corrections survive compaction?
> 4. What is my compaction threshold, and do I know when it fires?

### How This Connects — Navigate From Here

> [!abstract] From This Lesson → Related Knowledge
>
> | Direction | Go To |
> |-----------|-------|
> | **What other behavioral failures exist?** | [[agent-failure-taxonomy-seven-classes-of-behavioral-failure|Agent Failure Taxonomy — Seven Classes of Behavioral Failure]] — compaction is one of 7 failure dimensions |
> | **How does OpenFleet handle compaction?** | [[three-lines-of-defense-immune-system-for-agent-quality|Three Lines of Defense — Immune System for Agent Quality]] — PRUNE kills session, regrows fresh (no context preservation) |
> | **How does OpenArms handle compaction?** | [[src-openarms-v10-enforcement|Synthesis — OpenArms v10 — Infrastructure Enforcement and Agent Behavior]] — post-compact hook (29 lines) rebuilds from files |
> | **Where do corrections go if not in context?** | Memory vs Wiki distinction: project knowledge → wiki (shared, versioned). Session continuity → Claude Code memory (ephemeral). Default to wiki. |
> | **How does structured context help?** | [[structured-context-is-proto-programming-for-ai-agents|Structured Context Is Proto-Programming for AI Agents]] — consistent structure survives compaction better than prose |
> | **What is the right enforcement level?** | [[project-self-identification-protocol|Project Self-Identification Protocol — The Goldilocks Framework]] — harness v2+ includes post-compact hooks |

## Relationships

- DERIVED FROM: [[infrastructure-enforcement-proves-instructions-fail|Infrastructure Enforcement Proves Instructions Fail]]
- DERIVED FROM: [[agent-failure-taxonomy-seven-classes-of-behavioral-failure|Agent Failure Taxonomy — Seven Classes of Behavioral Failure]]
- EVIDENCED BY: [[2026-12-27-context-compaction-reset-event-carrier-probe|Ground-truth probe 2026-12-27 — compaction-reset carrier verification]]
- RELATES TO: [[three-lines-of-defense-immune-system-for-agent-quality|Three Lines of Defense — Immune System for Agent Quality]]
- RELATES TO: [[enforcement-hook-patterns|Enforcement Hook Patterns]]
- FEEDS INTO: [[model-claude-code|Model — Claude Code]]

## Backlinks

[[infrastructure-enforcement-proves-instructions-fail|Infrastructure Enforcement Proves Instructions Fail]]
[[agent-failure-taxonomy-seven-classes-of-behavioral-failure|Agent Failure Taxonomy — Seven Classes of Behavioral Failure]]
[[Ground-truth probe 2026-12-27 — compaction-reset carrier verification]]
[[three-lines-of-defense-immune-system-for-agent-quality|Three Lines of Defense — Immune System for Agent Quality]]
[[enforcement-hook-patterns|Enforcement Hook Patterns]]
[[model-claude-code|Model — Claude Code]]
[[harness-owned-loop-deterministic-agent-execution|Harness-Owned Loop — Deterministic Agent Execution]]
[[model-context-engineering|Model — Context Engineering]]
[[infrastructure-over-instructions-for-process-enforcement|Principle — Infrastructure Over Instructions for Process Enforcement]]
[[structured-context-governs-agent-behavior-more-than-content|Principle — Structured Context Governs Agent Behavior More Than Content]]
[[src-aidlc-aws-driven-development-lifecycle|Synthesis — AWS AI-DLC: AI-Driven Development Lifecycle (Methodology, Not a Tool)]]
[[src-openarms-v10-enforcement|Synthesis — OpenArms v10 — Infrastructure Enforcement and Agent Behavior]]
