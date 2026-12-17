---
title: "User Directive — 2026-05-16 — Sovereign OS Arc Opening + SFIF + IaC + Handoff Mandate"
aliases:
  - "2026-05-16 Sovereign OS Arc Opening"
  - "Sovereign OS Arc Opening Directive"
type: source-synthesis
domain: infrastructure
status: draft
confidence: high
created: 2026-12-13
updated: 2026-12-13
last_reviewed: 2026-12-13
sources:
  - id: raw-note-2026-05-16-user-directive-sovereign-os-arc-opening
    type: directive
    file: raw/notes/2026-05-16-user-directive-sovereign-os-arc-opening.md
    description: "Operator directive log — verbatim transcript of 2026-05-16 arc opening, framing answers, and handoff mandate."
  - id: raw-dump-2026-05-16-sovereign-os-macro-arc-plan
    type: directive
    file: raw/dumps/2026-05-16-sovereign-os-macro-arc-plan.md
    description: "Plan agent output — L0 baseline for the foundation phase."
tags: [sovereign-os, operator-directive, infrastructure, iac, debian, sdd, handoff, sfif, multi-repo-ecosystem]
---

# User Directive — 2026-05-16 — Sovereign OS Arc Opening + SFIF + IaC + Handoff Mandate

**Directive Date:** 2026-05-16  
**Source:** `raw/notes/2026-05-16-user-directive-sovereign-os-arc-opening.md`  
**Plan Agent Output:** `raw/dumps/2026-05-16-sovereign-os-macro-arc-plan.md`

---

## Summary

This directive opens a new multi-month engineering arc to build a complete OS-image generation + customization pipeline for the SAIN-01 AI workstation (and other profiles). The work lives in a new cross-repo arc: `cyberpunk042/sovereign-os`. The operator mandates:

- **Debian 13 as the starting boat** — we start from Debian (battle-tested, predictable) and customize heavily until we reach a distinct sovereign destination
- **SFIF + IaC discipline** — every PR must follow Scaffold/Foundation/Infrastructure/Features and deliver high-quality, tweakable, configurable IaC
- **Resumable multi-step builds** — builds must track progress locally and be restorable after crashes
- **Handoff mandate** — prepare all knowledge transfer so the next session can pick up cleanly without re-deriving the plan

The agent is instructed to prepare the handoff documentation in this session (info-hub side), while the operator creates the `sovereign-os` repo manually and expands MCP scope.

---

## Key Insights

### 1. New cross-repo arc: `cyberpunk042/sovereign-os`

- **Purpose:** OS-image generation + customization pipeline (scripts/configs/profiles/tests/lifecycle tools)
- **Relationship to other repos:**
  - `selfdef` — runs ON the OS
  - `root-ghostproxy` — runs ON the OS
  - `info-hub` — synthesizes knowledge (THIS repo)
- **Architectural baseline:** `wiki/backlog/milestones/sain-01-sovereign-node.md` + 11 epics
- **Repo visibility:** Public  
- **License:** AGPL-3.0-or-later (mirrors selfdef)

### 2. SFIF discipline applies universally

The 4-stage build lifecycle (per `raw/notes/2026-04-09-user-directive-raw-idea-flow-patterns-standards.md`):

1. **Scaffold** — core config, project structure, tech stack, AI files, READMEs
2. **Foundation** — modules, design system, spine structure, diagrams, architecture docs, single entry point
3. **Infrastructure** — common components, basic interface, development guidelines
4. **Features** — specialized product features built on the established base

For the sovereign-os arc: PRs 1-3 = Scaffold; PRs 4-8 = Foundation; PRs 9-10 = Infrastructure (TDD harness); subsequent arcs = Infrastructure + Features.

### 3. IaC quality bar is concrete

Every PR must deliver:
- **High-quality scripts and libs and configuration**
- **Easily tweakable + configurable + customisable** — env vars; pre-existing config detection; temp-file detection for restart-from-state
- **Resumable multi-step process** — local tracking of build progress, crash-resilient

### 4. "Debian as Ark" framing

Debian 13 is the **starting boat**, not the destination. The working hypothesis is to stay on Debian 13 + customize heavily. If alternatives (Fedora / openSUSE / Arch / Nix) unlock material potential, document the loss + the equivalent we'd build for ourselves.

### 5. Handoff is mandatory this session

Operator action: Create `cyberpunk042/sovereign-os` repo manually (GitHub UI or `gh repo create`) and expand MCP scope to include it.

Agent action: Prepare ALL handoff knowledge transfer in this session so the next session can pick up cleanly.

---

## Deep Analysis

### Architectural Context

This directive bridges:
- **Stage 2 (selfdef-on-SAIN-01)** — already implemented
- **New sovereign-os concern** — upstream of selfdef's Stage 2 work

The info-hub's role is to synthesize knowledge, document decisions, and prepare handoff. It does NOT implement the OS pipeline itself — that happens in the `sovereign-os` repo.

### Handoff Deliverables

The agent must create (in this session):
1. **Info-hub side:**
   - `wiki/sources/src-2026-05-16-user-directive-sovereign-os-arc-opening.md` (THIS PAGE)
   - `wiki/backlog/milestones/sovereign-os-arc-opening.md` — milestone page summarizing the arc
   - Any related concept/decision pages required to complete the handoff
2. **Selfdef side (operator's responsibility):**
   - `docs/sdd/011-sovereign-os-arc-opening.md` — SDD documenting the new fourth-repo arc
   - `docs/decisions.md D-026` — captures the new-repo decision + Plan adoption + operator's framing answers
   - `docs/handoff/2026-05-16-sovereign-os-arc-opening.md` — supersedes `2026-05-16-end-of-stage2-anchor.md`; comprehensive next-session cold-start signpost

### SFIF Mapping for sovereign-os

| Phase | PRs | Goal | deliverables |
|---|---|---|---|
| **Scaffold** | 1-3 | Repo skeleton, tooling, CI/CD, README, LICENSE | Project structure, build scripts, test harness |
| **Foundation** | 4-8 | Design system, architecture docs, single entry point | Module definitions, diagrams, API design |
| **Infrastructure** | 9-10 | Common components, basic interface, TDD harness | Shared libs, CLI, integration tests |
| **Features** | 11+ | OS profiles, customizations, lifecycle tools | Debian 13 builder, configuration profiles, post-install scripts |

### Quality Bar: Resumable Multi-Step Builds

Every operational pattern must be:
- **Declarative where possible** — no manual infrastructure
- **Resumable** — build that crashes at step 7 of 12 must be restorable from step 7
- **Observable** — progress visible at every stage
- **Operable** — easy to tweak/configure/customize via env vars or pre-existing config detection

---

## Relationships

- **DERIVED FROM:** `raw/notes/2026-04-09-user-directive-raw-idea-flow-patterns-standards.md` — the original SFIF directive
- **DERIVED FROM:** `wiki/backlog/milestones/sain-01-sovereign-node.md` — architectural baseline (11 epics)
- **FEEDS INTO:** `raw/dumps/2026-05-16-sovereign-os-macro-arc-plan.md` — Plan agent's L0 output (preserved verbatim)
- **ENABLES:** future `cyberpunk042/sovereign-os` repo — operator-side bootstrap pending
- **ENABLES:** future selfdef `docs/sdd/011-sovereign-os-arc-opening.md` — the selfdef-side bridge
- **ENABLES:** future selfdef `docs/handoff/2026-05-16-sovereign-os-arc-opening.md` — the next-session cold-start anchor
- **RELATES TO:** existing `cyberpunk042/selfdef` SDD-010 (Stage 2 — selfdef-on-SAIN-01); the new sovereign-os arc is architecturally upstream of selfdef's Stage 2 work

---

## Backlinks

[[SFDI + Infrastructure + Features Directive]]
[[SAIN-01 Sovereign Node Milestone]]
[[SDD-010 Stage 2 — selfdef-on-SAIN-01]]
[[2026-05-16 Sovereign OS Macro Arc Plan]]
