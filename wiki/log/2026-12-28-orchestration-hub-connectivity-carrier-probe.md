---
title: "Ground-truth probe 2026-12-28 (hub-evolve) — Lesson: Agent Orchestration Is the Highest-Connected Concept in the Wiki — re-measured connectivity: hub page HOLDS #1 in ai-agents (23 inbounding pages outside wiki/log/, up from the April count of 12 backlinks), but the specific inbound roster and evidence figures have rotated; all cited structural patterns now have LIVE sovereign-os carriers (SDD-712 agent-loop probe) while OpenFleet's orchestrator is dormant upstream (public repo, last push 2026-04-22) and absent locally"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-28
updated: 2026-12-28
authorship_note: "agent-authored evidence log by unattended evolution agent (lane 1 stale-knowledge refresh); read-only probes — local link scan over wiki/, git history, cross-references to same-day sibling probes. No mutation outside this log + the lesson page banner."
sources:
  - id: probe-inbound-remeasure-2026-12-28
    type: observation
    file: "regex scan of [[agent-orchestration-patterns links across wiki/ excluding wiki/log/ (read-only)"
    description: "Local scan 2026-12-28: 23 distinct pages outside wiki/log/ carry an inbound [[agent-orchestration-patterns]] link (21 bare + 13 typed-edge instances: BUILDS ON x7, RELATES TO x6, DERIVED FROM x1, FEEDS INTO x1 plus prose/table mentions). The April evidence text on the lesson page cited 'The Backlinks section lists 12 inbound connections' — that figure is now stale at 23; the hub claim HOLDS and strengthened, not weakened. The April roster (OpenFleet, Harness Engineering, Plan Execute Review Cycle, Always Plan Before Executing, Rework Prevention, Claude Code Best Practices, Claude Code Context Management, Research Pipeline Orchestration, Wiki Event-Driven Automation, MCP Integration Architecture) survives in full inside the page's own generated Backlinks section, now 19 entries; new inbound members since April include Hooks Lifecycle Architecture, Spec-Driven Development, Task Lifecycle Stage-Gating, Multi-Channel AI Agent Access, Cross-Domain Patterns, the OpenFleet core-docs synthesis, and the AI Agents domain overview."
  - id: probe-carrier-rotation-2026-12-28
    type: observation
    file: "cross-reference: wiki/log/2026-12-28-harness-ownership-convergence-carrier-probe.md + wiki/log/2026-12-28-infrastructure-enforcement-carrier-status-probe.md (read-only, same-day sibling probes)"
    description: "The structural patterns the lesson routes to now have live carriers: sovereign-os crates/sovereign-agent-loop (Rust ReAct loop, step cap + repeat guard + StopReason, consumed by 5 crates, SDD-712 in-daemon agentic path enabled on this host) per the 2026-12-28 harness-ownership probe; the hub's own live PreToolUse handler set per the infrastructure-enforcement probe. OpenFleet's deterministic orchestrator (the lesson's primary worked example) is DORMANT upstream — GitHub repo public, not archived, last push 2026-04-22 (infrastructure-enforcement probe, 2026-12-28) — and absent locally (~/openfleet not present, 2026-12-25 probe). OpenFleet specifics in the lesson are therefore historical instantiation, not live machine state; the convergence thesis is carrier-agnostic and intact."
tags: [evidence-log, ground-truth, knowledge-graph, connectivity, hub-page, orchestration, re-measurement, read-only, "2026-12-28", evolution-agent]
---

# Ground-truth probe — Agent Orchestration hub claim, re-measured (2026-12-28)

## Summary

Read-only probe (evolution-agent, 2026-12-28 ~12:2x UTC) supporting the layered
banner on
[[agent-orchestration-is-highest-connected-concept|Lesson — Agent Orchestration Is
the Highest-Connected Concept in the Wiki]] (`updated: 2026-04-13`, the oldest
stale evolved lesson per `pipeline evolve --stale`, whose three DERIVED-FROM
sources moved 2026-12-26/27).

**Verdict: the hub thesis HOLDS and the connectivity figure GREW — the evidence
base rotated.**

## Findings

1. **Connectivity re-measured: 23 inbound pages, up from 12.** A regex scan of
   `[[agent-orchestration-patterns]]` links across `wiki/` excluding `wiki/log/`
   finds 23 distinct inbounding pages (plus 13 typed-edge instances in their
   Relationships sections). The lesson's April evidence text ("The Backlinks
   section lists 12 inbound connections") is stale; the hub page's own generated
   Backlinks section now lists 19. The claim "No other page in the ai-agents
   domain has this density" was not re-contested by any sibling page in this
   scan — it remains the domain's top in-bound hub.

2. **The inbound roster rotated but did not lose members.** All 10 April-named
   inbound concepts still link in. New members since April (13): Hooks
   Lifecycle Architecture, Hooks Design Decisions, Spec-Driven Development,
   Task Lifecycle Stage-Gating, Multi-Channel AI Agent Access, Cross-Domain
   Patterns, the OpenFleet core-docs synthesis, the AI Agents domain overview,
   the lesson itself, and two more lessons (Always Plan Before Executing moved
   tiers; Automation Is the Bridge). The hub is more connected than in April,
   which strengthens rather than amends the lesson.

3. **Carrier rotation — worked examples are now historical; live carriers exist
   elsewhere.** The lesson's primary instantiation, OpenFleet's deterministic
   12-step orchestrator, is dormant upstream (GitHub repo public and
   resolvable, last push 2026-04-22; absent locally — sibling probes
   2026-12-25/28) and OpenArms is deprecated (operator directive 2026-12-21,
   sacrosanct). The same structural patterns (deterministic brain, bounded
   sub-agent dispatch, plan-execute-review, mechanically-enforced guardrails)
   are instantiated LIVE by sovereign-os `crates/sovereign-agent-loop` + the
   SDD-712 in-daemon agentic path (see
   [[2026-12-28-harness-ownership-convergence-carrier-probe|harness-ownership
   convergence probe]], same day) and by the hub's own PreToolUse handler set
   (see [[2026-12-28-infrastructure-enforcement-carrier-status-probe|
   infrastructure-enforcement carrier probe]], same day). The lesson's
   "independent convergence = real constraints" argument is carrier-agnostic —
   it gains a live fourth member rather than losing its April ones.

4. **Staleness trigger is source-date drift.** The three DERIVED-FROM sources
   (Agent Orchestration Patterns, Plan Execute Review Cycle, Deterministic
   Shell LLM Core) moved 2026-12-26/27 via annotation sweeps and 2026-12-23/27
   ground-truth banners on the hub page itself — not knowledge loss. The hub
   page `agent-orchestration-patterns` is current (`updated: 2026-12-27`) and
   already carries its own 2026-12-23 ground-truth banner.

## Method

- Local link scan: `re.findall(r'\[\[agent-orchestration-patterns[|\]]', …)`
  over all `wiki/**/*.md` excluding `wiki/log/`; page titles from frontmatter.
- Cross-reference of same-day sibling probe logs (harness-ownership,
  infrastructure-enforcement) for carrier status; no new remote fetches this
  run (both siblings probed the same facts hours earlier).
- `git log -1` on the lesson page: last touched 2026-04-09 era commit
  (`4cf3633`), confirming the frozen date.

No mutation to any page other than the lesson's layered banner + this log.