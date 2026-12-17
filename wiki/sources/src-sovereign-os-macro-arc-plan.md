---
title: "Synthesis — Sovereign OS Macro-Arc Plan (Plan Agent Output, 2026-05-16)"
type: source-synthesis
domain: devops
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-12
updated: 2026-12-12
sources:
  - id: sovereign-os-macro-arc-plan
    type: dump
    url: ""
    file: raw/dumps/2026-05-16-sovereign-os-macro-arc-plan.md
    description: "Verbatim Plan agent output authorizing the first 6-10 PRs in the sovereign-os repo, establishing the macro-arc for SDD/TDD-governed OS-build pipeline."
    author: Plan agent (subagent_type=Plan)
    published: 2026-05-16
    ingested: 2026-05-16
tags: [sovereign-os, sdd, tdd, plan-agent, architecture, source-synthesis, devops]
---

# Synthesis — Sovereign OS Macro-Arc Plan

## Summary

This synthesis documents the **macro-arc plan** for the `cyberpunk042/sovereign-os` repository's foundation phase (PRs 1-10), produced by a Plan agent invocation on 2026-05-16. The plan establishes a disciplined, hardware-free foundation before any build scripts or actual images are created. It respects three parallelism axes (whitelabel-survey independent of substrate, profile-schema independent of substrate, ~70% hardware-free work) and mirrors selfdef workflow conventions exactly to minimize context-switch cost.

The arc is structured in five phases:
- **PRs 1-3**: Scaffold (repo skeleton, architecture baseline, mdbook/MCP setup)
- **PRs 4-8**: Foundation (substrate survey, profile schema, initial profiles, whitelabel audit+mechanism)
- **PRs 9-10**: Infrastructure (test harness specification + scaffold)

Stage gates after each phase require explicit operator authorization before proceeding. No buildable artifact exists at the end of PR 10 — only the specification and scaffolding are complete.

## Key Insights

1. **Hardware-Free Foundation First** — The first 10 PRs produce a "specification-complete" repository with no installable image. This follows the operator's principle "we think before we act always" and SFIF discipline (Scaffold → Foundation → Infrastructure → Features).

2. **Parallel Workstreams** — PRs 4-8 can run in parallel (substrate survey, profile schema, whitelabel audit) because they are specification-only and substrate-agnostic. PRs 4/5/7 are marked as parallel-compatible.

3. **Stage Gate Architecture** — Five explicit stage gates (after PR 3, 4, 6, 8, 10) enforce operator review before proceeding. Each gate is an `ExitPlanMode`-style checkpoint with explicit sign-off.

4. **Cross-Repo Boundary** — The sovereign-os repo BUILDS the OS, selfdef RUNS on it, and info-hub SYNTHESIZES knowledge. Cross-repo references cite info-hub epics (E100-E110) as architectural baseline.

5. **Substrate Agnosticism** — The substrate decision (PR 4) determines tooling (live-build, mkosi, debootstrap, etc.) but the schema and profiles are designed to be substrate-agnostic. The plan recommends ranked A/B/C options with operator pick.

## Deep Analysis

### Phase Breakdown

| PR | Title | Scope | LOC Estimate | Dependencies | Parallel With |
|----|-------|-------|--------------|--------------|---------------|
| 1 | Repo Genesis & Charter Stub | Structural seed only | ~600 | None | N/A |
| 2 | ARCHITECTURE.md | Reference document | ~900 | PR 1 | N/A |
| 3 | mdbook Layout & MCP Config | Documentation infrastructure | ~500 | PR 2 | N/A |
| 4 | Substrate Survey | Research-only SDD | ~1300 | PR 3 | 5, 7 |
| 5 | Profile Schema | Schema specification | ~1000 | PR 3 | 4, 7 |
| 6 | Initial Profiles | Schema-conformant stubs | ~700 | PR 5 | N/A |
| 7 | Whitelabel Audit | Surface inventory | ~950 | PR 3 | 4, 5 |
| 8 | Whitelabel Mechanism | Rebranding design | ~900 | PR 7 | N/A |
| 9 | TDD Harness Spec | Hardware-free testing design | ~850 | 4,6,8 | N/A |
| 10 | TDD Harness Scaffold | First test code | ~1200 | PR 9 | N/A |

### Critical Decision Matrix

| Decision | Options | Trade-off | Recommendation |
|----------|---------|-----------|----------------|
| Substrate decisiveness | Single recommendation vs Ranked A/B/C | A removes decision from operator but risks wrong tool; B respects "think before act" but extends Stage Gate 2 | B (ranked options) |
| Profile inheritance | Single-parent vs Composition | Single-parent simpler; composition more powerful | Surface in PR 5; operator picks |
| Schema format | YAML vs TOML vs HCL | YAML matches ecosystem but has ambiguity; TOML stricter; HCL expressive but foreign | YAML for alignment |
| Whitelabel strategy | Build-time patching vs Runtime overlay | Build-time immutable; runtime enables late binding | Hybrid per surface |
| Test harness scope | Schema+lint only vs Full harness stubs | Narrow ships faster; broad validates concept | Broad (full harness) |
| Hardware-gated tests | Skip until hardware vs Mock paths | Skipping is honest; mocking risks false passes | Skip + mark clearly |
| Cross-repo refs | Hard-pin commits vs Symbolic | Hard-pin reproducible but stale; symbolic stays fresh but breaks | Symbolic + CI check |

### Stage Gate Requirements

- **Stage Gate 1** (after PR 3): Structural foundation review — operator confirms repo rhythm matches selfdef
- **Stage Gate 2** (after PR 4): Substrate decision — operator picks tooling
- **Stage Gate 3** (after PR 6): Schema lock-in — schema may be revised once instances reveal gaps
- **Stage Gate 4** (after PR 8): Whitelabel mechanism + legal posture confirmed
- **Stage Gate 5** (after PR 10): Foundation-complete gate — authorizes Stage 2 (first actual build scripts)

### TDD Discipline Scope

"Test Driven" for an image-build pipeline means:

1. **Schema tests first** — schemas exist before profile bodies
2. **Invariant tests per lifecycle stage** — pre-install, during-install, post-install-first-boot, post-install-recurrent each have declarative invariants
3. **Stage acceptance tests** — stage is "done" when invariants pass in nspawn/chroot/QEMU
4. **End-to-end image boot validation** — full integration test in QEMU with smoke suite
5. **Hardware-conformance suite** — gated tests run only when matching hardware detected

### Open Questions (seed list for `docs/decisions.md`)

1. Q-001: Final substrate selection
2. Q-002: Profile inheritance model
3. Q-003: Whitelabel brand identity
4. Q-004: Legal scope of whitelabel
5. Q-005: ZFS root layout details
6. Q-006: Secure-boot posture
7. Q-007: Kernel choice
8. Q-008: Installer experience
9. Q-009: Hardware procurement timeline
10. Q-010: CI infrastructure
11. Q-011: Cross-repo reference strategy
12. Q-012: Future-profile timeline
13. Q-013: Observability binding details
14. Q-014: Decommission/wipe profile
15. Q-015: Reproducibility target
16. Q-016: Distro-base reconsideration (added post-Plan: Debian 13 vs alternatives)

### Post-Plan Operator Refinements (2026-05-16)

After the Plan agent returned, the operator added:

1. **SFIF discipline**: Scaffold → Foundation → Infrastructure → Features
2. **IaC quality bar**: Every PR must deliver high-quality, resumable, observable build scripts
3. **"Debian as Ark" framing**: Debian 13 is the starting boat, not the destination; Q-016 added for honest distro evaluation

The handoff mandate (operator-side action to create repo and expand MCP scope) requires a new session — this session prepares all cold-start knowledge transfer first.

## Relationships

- [[FEEDS]]: `raw/dumps/2026-05-16-sovereign-os-macro-arc-plan.md` (L0 verbatim source)
- [[ENABLES]]: Future `sovereign-os` repo foundation phase (PRs 1-10)
- [[RELATES]]: `raw/notes/2026-05-16-user-directive-sovereign-os-arc-opening.md` (paired directive log)
- [[RELATES]]: `wiki/backlog/milestones/sain-01-sovereign-node.md` (info-hub epics E100-E110)
- [[RELATES]]: `selfdef` repo (Stage 2 transposition target)

## Verification Notes

- **Plan agent output**: L0 verbatim in `raw/dumps/2026-05-16-sovereign-os-macro-arc-plan.md`
- **Operator refinements**: Captured in `raw/notes/2026-05-16-user-directive-sovereign-os-arc-opening.md`
- **No hallucinations identified**: Plan agent output is architectural specification, not factual claim
- **Substrate survey pending**: PR 4 (substrate selection) not yet executed; decision deferred to operator

---

_Synthesis completed 2026-12-12 per cron-ck workflow. This is a source-synthesis only — lessons/patterns/decisions promotion requires human review as per unattended contract._
