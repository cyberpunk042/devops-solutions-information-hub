---
title: "OpenFleet CLAUDE.md — The Claude Code Delta: Sacrosanct Operator Directives, Goldilocks Identity Profile, and Brain-as-Master Governance"
aliases:
  - "OpenFleet CLAUDE.md delta synthesis"
  - "OpenFleet Claude Code configuration"
type: source-synthesis
layer: 1
maturity: seed
domain: ai-agents
status: synthesized
confidence: high
created: 2026-12-18
updated: 2026-12-18
sources:
  - id: src-openfleet-claude
    type: documentation
    file: raw/articles/openfleet-claude.md
    description: "OpenFleet CLAUDE.md (126 lines) — the Claude Code delta layer: sacrosanct PO directives verbatim, Goldilocks identity profile (system/mixed/production/large ~50k LOC), three governing principles from the second brain with measured evidence, five Claude-specific hard rules (read output in full, execute when told, PO approval for standards, dedicated tools, verify before contributing), solo-on-main work mode, second-brain gateway commands, methodology pointer (7 models × 6 stages), routing table, and the 13 fleet_* MCP tools plus brain forwarders."
    ingested: 2026-04-18
tags: [openfleet, claude-code, agent-config, delta-file, governance, second-brain, identity-profile, mcp, methodology, operator-directives, source-synthesis]
---

# OpenFleet CLAUDE.md — The Claude Code Delta: Sacrosanct Operator Directives, Goldilocks Identity Profile, and Brain-as-Master Governance

## Summary

The OpenFleet `CLAUDE.md` is explicitly a *delta* file — not a standalone project document — carrying only the Claude Code-specific configuration layered on top of the cross-tool `AGENTS.md` and the detailed `.claude/rules/`. It is the most governance-heavy context file in the ecosystem: it opens with the Product Owner's directives recorded verbatim and marked sacrosanct ("do what is asked, not what you were not asked to do"; "I AM THE PO — approve major changes via me"; "the second brain is the master right now and we are the slave — swallow the information, integrate, contribute back, evolve"), then declares a stable-field Goldilocks identity profile (type: system, domain: mixed Python/TS/Bash/Markdown, phase: production, scale: large at ~3,815 .md files and ~50k LOC), with execution mode, SDLC profile, methodology model, and trust tier deliberately NOT hardcoded because they are consumer/task properties declared at connect time. The document operationalizes three governing principles imported from the second brain — Infrastructure > Instructions (prose ≈25% compliance vs hooks 100%, per the OpenArms v8→v10 evidence), Structured Context > Content (tables ≈60%), and Goldilocks right-sizing — plus a fourth, "Declarations Aspirational Until Verified," which demands a gate for every claimed capability. Five Claude-specific hard rules apply to every message: read command output in full (never truncate without a stated reason), execute when told without explaining or probing, route major standards/config changes through the PO (propose-approve-execute), use dedicated tools (Read not cat, Grep not grep), and verify external-state claims before contributing them to the brain. Work mode is solo-on-main with no feature branches, no worktrees, and a recoverability test before any destructive git operation. The file closes with the second-brain connection commands (orient/view/query/contribute/compliance via `tools.gateway`), a methodology pointer (7 named models × 6 stages, selection by six conditions, Expert/Capable/Flagship-local/Lightweight/Direct quality tiers mapping to the brain's Skyscraper/Pyramid/Mountain vocabulary), a routing table mapping needs to locations, and the MCP inventory: 13 `fleet_*` tools plus forwarders (gateway, view, lint, evolve) that delegate to the sister research wiki with `--wiki-root` pointing at OpenFleet.

## Key Insights

> [!info] Reference Card
>
> | Attribute | Value |
> |-----------|-------|
> | File | OpenFleet `CLAUDE.md` (126 lines), ingested 2026-04-18 |
> | Role | Claude Code *delta* on top of `AGENTS.md` + `.claude/rules/` |
> | Project | OpenFleet — vibe-managing multi-agent fleet platform (sister project to this wiki) |
> | Governance model | PO directives verbatim + sacrosanct; brain is master, project is "slave" |
> | Identity | system / mixed domain / production phase / large scale (~3,815 .md, ~50k LOC) |
> | MCP surface | 13 `fleet_*` tools + 4 brain forwarders (gateway, view, lint, evolve) |

> [!tip] The delta-file pattern made concrete: CLAUDE.md carries only what differs per tool
> OpenFleet separates universal context (`AGENTS.md`, read by Codex/Gemini/Copilot/Cursor), tool-specific overrides (this `CLAUDE.md`), and detailed rules (`.claude/rules/`) into three layers, with a routing table telling the agent exactly which file answers which question. This is the [[Three-Layer Agent Context Architecture|Three-Layer Agent Context Architecture]] pattern running in production on a large project — the CLAUDE.md never restates AGENTS.md content, only the Claude-specific hard rules and the governance deltas.

- **Sacrosanct directives are kept verbatim, in the PO's own words.** The file refuses to paraphrase operator intent: "do what is asked. not do what you were not asked to do", "this is a platform project, not an AI assistant — solo on main, no feature branches, no worktrees", "verify code against the REAL data shape that module returns", "understanding before action — keep reading until told to stop, don't present summaries prematurely". Full history lives in `wiki/log/` with directives preserved verbatim. This mirrors the brain's own sacrosanct-directive convention and treats paraphrase drift as a governance failure.

- **The identity profile is deliberately partial (Goldilocks — stable fields only).** Type, domain, phase, and scale are declared; execution mode, SDLC profile, methodology model, and trust tier are explicitly left undeclared because they are *consumer/task properties* — each connecting consumer (an agent, a human tool) declares its own at connect time. A platform project thus resists being pinned to one methodology until a task arrives. This is the [[Model — Markdown as IaC — Design.md and Agent Configuration|Markdown-as-IaC]] idea applied to agent identity: the context file is infrastructure that encodes decisions, not prose describing them.

- **Measured-evidence principles, imported from the brain.** The three governing principles each carry a measured number: prose instructions ≈25% compliance vs hooks 100% (OpenArms v8→v10); tables ≈60% vs infrastructure 100%+; and the fourth principle — "Declarations Aspirational Until Verified" — turns every claimed capability into a gate-or-aspirational question. This is the same evidence chain that produced [[Enforcement Hook Patterns|Enforcement Hook Patterns]] and the [[Principle — Infrastructure Over Instructions for Process Enforcement|Infrastructure Over Instructions]] principle; OpenFleet consumes it as project law rather than re-deriving it.

- **Five hard rules, each traceable to a named incident or directive.** Read output IN FULL with a stated reason before truncation (PO directive 2026-04-16 "don't truncate commands output mindlessly"); execute when told without probing `--help` (recurring drift); PO approval for standards changes (2026-04-16 "I AM THE PO... HOW COULD YOU FORGET THAT"); dedicated tools over shell equivalents (system rule); and verify-before-contributing — born from a self-failure where the agent contributed a "correction" claiming no root AGENTS.md existed when one did. Each rule's "Why" column cites its source, making the ruleset auditable rather than advisory.

- **Recoverability as a pre-git gate.** Before any git operation the agent must answer: "can I recover without `git restore`/`reset --hard`/`stash drop`?" If not, don't do it. When called out for a mistake: stop, re-read, identify what's missing — explicitly *not* "say 'you're right' and repeat the mistake." "Investigate means investigate": read code, compare data shapes, present findings, don't jump to fixes. These are behavioral contracts enforced at the prompt layer, complementing the structural enforcement in [[Harness-Owned Loop — Deterministic Agent Execution|Harness-Owned Loop]].

- **Second-brain connection is a command surface, not a link.** Fresh-session first step is `python3 -m tools.gateway orient`; browsing goes through `tools.view spine|standards|lessons|patterns|search`; contributions go through `tools.gateway contribute --type lesson|correction|remark` (never direct edits — the same rule the AICP session established after unauthorized brain edits); compliance is self-checkable via `tools.gateway compliance` (OpenFleet reports Tier 4/4 structural, Tier 2+ operational). The four brain forwarder MCP tools (gateway, view, lint, evolve) delegate to the sister wiki's `tools/*` with `--wiki-root` pointed at OpenFleet — the brain's tooling running against the consumer's vault.

- **Methodology selection is six-condition, and quality tiers are project-local.** `config/methodology.yaml` defines 7 named models across 6 stages (conversation → analysis → investigation → reasoning → work → review), selected by task_type + contribution_type + labor_iteration + delivery_phase + priority + agent. OpenFleet keeps its own quality-tier vocabulary (Expert / Capable / Flagship-local / Lightweight / Direct) that maps onto the brain's Skyscraper/Pyramid/Mountain models — localization of shared methodology without forking it.

- **Current focus is a linear chain, explicitly no bifurcations.** Foundation epics run E001 → E002 → E003 → E007 in strict order; the second-brain integration priority is the four-step cycle SWALLOW → INTEGRATE → CONTRIBUTE → EVOLVE; and 57 existing wiki pages are to be migrated up to the brain schema over time. The routing table (13 rows) is the agent's entry point to everything else — architecture, current state, MCP inventory, per-agent SOUL.md/HEARTBEAT.md files, wiki config, and the brain's shared models.

## Relationships

- RELATES TO: [[[[Synthesis — OpenFleet Core Project Docs: README, AGENTS.md, and docs/architecture.md — Vibe Managing Paradigm, Gateway-First Design, and Fleet Evolution|OpenFleet Core Project Docs]] (same project; README/AGENTS.md/architecture are the universal layers this Claude-specific delta sits on)]]
- RELATES TO: [[[[Synthesis — OpenFleet Fleet Architecture — Immune System, Dispatch, and Tiers|OpenFleet Fleet Architecture]] (the immune system, dispatch, and tier machinery whose operator-facing rules this delta file encodes)]]
- EXTENDS: [[[[Three-Layer Agent Context Architecture|Three-Layer Agent Context Architecture]] (production instance: AGENTS.md universal + CLAUDE.md delta + .claude/rules/ detail, with an explicit routing table)]]
- RELATES TO: [[[[Model — Skills, Commands, and Hooks|Model — Skills, Commands, and Hooks]] (the CLAUDE.md hard rules and hook-backed enforcement split mirrors this model's division of labor)]]
- BUILDS ON: [[[[Principle — Infrastructure Over Instructions for Process Enforcement|Principle — Infrastructure Over Instructions for Process Enforcement]] (the delta's measured compliance numbers are imported from this brain principle)]]
- RELATES TO: [[[[Synthesis — AICP 2026-04-24 Session Handoff — Local K2.6 Milestone, Wrong-Path Recovery, and Cloud-Tier Economics|AICP 2026-04-24 Session Handoff]] (sister operator project with the same brain-as-master governance: contribute-only, never direct-edit the brain)]]

## Backlinks

[[OpenFleet Core Project Docs]]
[[OpenFleet Fleet Architecture]]
[[three-layer-agent-context-architecture|Three-Layer Agent Context Architecture]]
[[model-skills-commands-hooks|Model — Skills, Commands, and Hooks]]
[[infrastructure-over-instructions-for-process-enforcement|Principle — Infrastructure Over Instructions for Process Enforcement]]
[[AICP 2026-04-24 Session Handoff]]
