---
title: "Synthesis — Sovereign OS Macro-Arc Plan: First 6-10 PRs (Plan Agent, 2026-05-16)"
type: source-synthesis
domain: devops
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-04
updated: 2026-12-04
sources:
  - id: doc-2026-05-16-sovereign-os-macro-arc-plan
    type: dump
    file: raw/dumps/2026-05-16-sovereign-os-macro-arc-plan.md
    description: "Plan agent output containing the macro-arc plan for sovereign-os repo's first 6-10 PRs. Defines a disciplined foundation phase (PRs 1-10) with five Stage Gates. Specifies SDD/TDD-governed OS-build pipeline scaffold."
    authors:
      - Plan agent (autonomous, under operator `/goal` directive)
    ingested: 2026-05-16
    provenance: "L0 verbatim dump — paired directive: raw/notes/2026-05-16-user-directive-sovereign-os-arc-opening.md"
authors:
  - Plan agent (autonomous, under operator `/goal` directive)
related:
  - wiki/backlog/milestones/sain-01-sovereign-node.md
  - wiki/sources/src-2026-05-16-user-directive-sovereign-os-arc-opening.md
tags:
  - sovereign-os
  - macro-arc
  - plan-agent
  - sdd
  - tdd
  - infrastructure
  - foundation-phase
---

# Synthesis — Sovereign OS Macro-Arc Plan: First 6-10 PRs (Plan Agent, 2026-05-16)

## Summary

The Plan agent's macro-arc plan defines the first 6-10 PRs for the `cyberpunk042/sovereign-os` repository, delivering a **disciplined foundation for an SDD/TDD-governed OS-build pipeline**. The arc is structured in three phases:

- **PRs 1-3 (Scaffold)**: Empty-repo scaffolding, architecture documentation, mdbook publishing pipeline
- **PRs 4-8 (Foundation)**: Substrate survey, profile schema, whitelabel audit/mechanism, two initial profile instances
- **PRs 9-10 (Infrastructure)**: Hardware-free test harness (chroot, systemd-nspawn, QEMU) with schema/lint/stage/integration tests

At the end of PR 10, the repo has:
- A charter and architectural baseline
- A substrate decision (PR 4)
- A profile schema locked with two conformant instances (PRs 5-6)
- A whitelabel mechanism specified (PRs 7-8)
- A hardware-free test harness operational (PRs 9-10)

**The arc does NOT build an installable image** — only the specification, schema, and test harness. Stage 2 (actual build scripts) comes after Stage Gate 5.

The plan explicitly does NOT pick the substrate, brand identity, build scripts, ZFS layout, secure-boot posture, kernel choice, or installer experience. These are deferred to later PRs or to operator decisions at Stage Gates.

Key open questions (Q-001 through Q-016) are listed for operator decision at appropriate Stage Gates. The operator's post-Plan refinements (SFIF discipline, IaC quality bar, "Debian as Ark" framing, Q-016) are captured in the paired directive log `raw/notes/2026-05-16-user-directive-sovereign-os-arc-opening.md`.

## Overview

This synthesis documents the Plan agent's macro-arc plan for the `cyberpunk042/sovereign-os` repository's first 6-10 PRs. The arc delivers a **disciplined foundation for an SDD/TDD-governed OS-build pipeline** — not a working build. The plan was generated via autonomous Plan agent invocation under the operator's `/goal` directive on 2026-05-16.

**Important**: The original dump file (`raw/dumps/2026-05-16-sovereign-os-macro-arc-plan.md`) contains the L0 verbatim Plan agent output and must never be edited. This synthesis page (L1) extracts key insights, structure, and decision points while preserving the full plan text.

## Plan Structure

### Macro-Arc Summary

The `sovereign-os` repo's first 6-10 PRs deliver a **disciplined foundation for an SDD/TDD-governed OS-build pipeline** — not a working build. The arc moves deliberately from charter, through substrate research, through schema definition (profiles + whitelabel), and lands on a hardware-free test harness. At the end of PR 10, the repo can describe *what it intends to build*, *how it will be specified*, *what conformance means*, and *how a build artifact can be exercised in CI* — but it has not yet built an installable image.

The arc respects three parallelism axes the operator surfaced:
- (a) whitelabel-survey can run independent of substrate selection
- (b) profile-schema design can run independent of substrate selection
- (c) ~70% of work is hardware-free

This lets PRs 4-8 land without waiting for SAIN-01 hardware procurement.

The arc is structured to mirror the selfdef workflow conventions exactly — SDDs numbered 000-charter through 010-stage-2-stub, decisions log, audit phase directories, mdbook publishing, MCP config — so that an operator already fluent in selfdef's rhythm pays zero context-switch cost when working in `sovereign-os`.

### Phase Decomposition

| PR | Title | Scope | Key Deliverables | Dependencies |
|---|---|---|---|---|
| 1 | Repo Genesis & Charter Stub | Empty-repo scaffolding | README, `docs/sdd/000-charter.md`, `docs/decisions.md`, indices | None |
| 2 | ARCHITECTURE.md & Cross-Repo Map | Architectural baseline | `ARCHITECTURE.md`, `docs/sdd/001-cross-repo-boundaries.md` | PR 1 |
| 3 | mdbook Layout & MCP Config | Docs pipeline | mdbook scaffolding, CI workflow, MCP config template | PR 2 |
| 4 | Substrate Survey SDD | Research-only substrate selection | `docs/sdd/003-substrate-survey.md` with recommendations | PR 3 |
| 5 | Profile Schema SDD | Schema-first profile definition | `docs/sdd/004-profile-schema.md`, `schemas/profile.schema.yaml` | PR 3 |
| 6 | SAIN-01 & old-workstation Stubs | Schema-conformant profile instances | `profiles/sain-01.yaml`, `profiles/old-workstation.yaml` | PR 5 |
| 7 | Whitelabel Audit SDD | Debian surface audit | `docs/sdd/006-debian-surface-audit.md` | PR 3 |
| 8 | Whitelabel Mechanism SDD | Rebranding specification | `docs/sdd/007-whitelabel-mechanism.md`, `schemas/whitelabel.schema.yaml` | PR 7 |
| 9 | TDD Harness SDD | Hardware-free validation | `docs/sdd/008-test-harness.md` | PRs 4, 6, 8 |
| 10 | TDD Harness Scaffold | First executable tests | `tests/schema/`, `tests/qemu/scaffold.sh`, CI workflow | PR 9 |

### Stage Gates

| Gate | Trigger | Purpose |
|---|---|---|
| 1 | After PR 3 | Structural foundation review — confirms repo rhythm matches selfdef |
| 2 | After PR 4 | Substrate decision — operator picks tooling |
| 3 | After PR 6 | Schema lock-in — may be revised once instances reveal gaps |
| 4 | After PR 8 | Whitelabel mechanism + legal posture confirmed |
| 5 | After PR 10 | Foundation-complete gate — authorizes Stage 2 |

### TDD Discipline Scope

"Test Driven" for an image-build pipeline means:
1. **Schema tests first** — schemas exist before profile bodies; profile bodies must validate
2. **Invariant tests per lifecycle stage** — each stage has declarative invariants (filesystem, service, network state, whitelabel conformance)
3. **Stage acceptance tests** — a stage is "done" when invariants pass in nspawn/chroot/QEMU
4. **End-to-end image boot validation** — final integration test boots the produced image in QEMU
5. **Hardware-conformance suite** — gated tests run only when matching hardware is detected

Tests live under `tests/` with subdirectories matching test layer (`tests/schema/`, `tests/unit/`, `tests/stage/`, `tests/integration/`, `tests/hardware/`).

### Open Questions (for `docs/decisions.md`)

1. **Q-001**: Final substrate selection (pending PR 4 SDD + Stage Gate 2)
2. **Q-002**: Profile inheritance model — single-parent vs composition (pending PR 5)
3. **Q-003**: Whitelabel brand identity — name, palette, logo assets (deferrable past PR 8)
4. **Q-004**: Legal scope of whitelabel — public distribution vs internal use (gates legal-obligation strictness in PR 7)
5. **Q-005**: ZFS root layout details — pool topology, dataset hierarchy, encryption choice (deferrable; surfaces in Stage 2)
6. **Q-006**: Secure-boot posture — own keys, Microsoft-signed shim, or disabled (Stage 2)
7. **Q-007**: Kernel choice — Debian stock, custom-compiled with AVX-512 tuning, or xanmod/liquorix (Stage 2)
8. **Q-008**: Installer experience — debian-installer derivative, Calamares, custom TUI, or no-installer (Stage 2)
9. **Q-009**: Hardware procurement timeline for SAIN-01 — affects when hardware-gated tests come online
10. **Q-010**: CI infrastructure — GitHub Actions runners or self-hosted (affects QEMU/KVM availability)
11. **Q-011**: Cross-repo reference strategy — symbolic, hard-pinned, or hybrid
12. **Q-012**: Future-profile timeline — when do `minimal`, `developer`, `headless` get bodies?
13. **Q-013**: Observability binding details — which telemetry sink, retention, audit log shape (Stage 2+)
14. **Q-014**: Decommission/wipe profile — executed in foundation phase or deferred?
15. **Q-015**: Reproducibility target — bit-for-bit reproducible builds, or content-equivalent?
16. **Q-016** (added post-Plan): Substrate-base reconsideration — would switching from Debian 13 unlock new potential? Working hypothesis: stay on Debian + customize.

## Key Insights

1. **Discipline first**: The plan prioritizes specification over implementation. SDDs (Specification Drive Development) and TDD (Test Drive Development) are the core disciplines — mechanisms are specified before scripts are written, tests are scaffolded before mechanisms are executed.

2. **Parallelism opportunity**: ~70% of work is hardware-free, allowing PRs 4-8 to land without waiting for SAIN-01 hardware procurement.

3. **Selfdef alignment**: The arc mirrors selfdef workflow conventions exactly — SDDs numbered 000-charter through 010-stage-2-stub, decisions log, audit phase directories, mdbook publishing, MCP config — so an operator already fluent in selfdef's rhythm pays zero context-switch cost.

4. **Five Stage Gates**: Each gate is an `ExitPlanMode`-style checkpoint where execution pauses, operator reviews, and explicitly authorizes the next phase. No PR opens past a gate without operator sign-off.

5. **SFIF discipline**: The arc follows Scaffold → Foundation → Infrastructure → Features. PRs 1-3 = Scaffold; PRs 4-8 = Foundation; PRs 9-10 begin Infrastructure (TDD harness); Stage 2 onwards delivers Infrastructure + Features.

6. **IaC quality bar**: Every PR must deliver high-quality scripts + libs + configuration + easily tweakable + customisable + env-var-driven + restart-from-state. Build pipeline is resumable + observable, not one-shot.

7. **Debian as Ark**: Debian 13 is the starting boat, not the destination. The substrate survey (PR 4) must include Q-016 — distro-base reconsideration — would switching from Debian 13 to another base unlock material new potential that we'd lose by staying?

## Relationships

- [[wiki/backlog/milestones/sain-01-sovereign-node.md]] — Architectural baseline (11 epics E100-E110) for sovereign-os design
- [[raw/dumps/2026-05-15-sain-01-master-spec-other-conversation-transposition.md]] — SAIN-01 master spec transposition (source material)
- [[raw/dumps/2026-05-16-sovereign-os-macro-arc-plan.md]] — L0 verbatim Plan agent output (never edit)
- [[raw/notes/2026-05-16-user-directive-sovereign-os-arc-opening.md]] — Paired directive log with post-Plan refinements (SFIF, IaC quality bar, Debian-as-Ark, Q-016)
- [[raw/notes/2026-05-15-user-directive-sain01-info-hub-ingestion.md]] — SAIN-01 info-hub ingestion directive
- [[wiki/sources/src-aicp-postmortem-2026-04-24-k26-local-wrong-path.md]] — K2.6 postmortem (context for sovereign-os birth)
- [[wiki/sources/src-2026-04-10-directive-first-supermodel.md]] — First supermodel directive (architectural context)

## Synthesis Status

- **Source file**: `raw/dumps/2026-05-16-sovereign-os-macro-arc-plan.md` (L0, verbatim)
- **Synthesis layer**: 1 (this page)
- **Status**: synthesized
- **Created**: 2026-12-04
- **Updated**: 2026-12-04
- **Confidence**: high
- **Maturity**: seed
- **Layer**: 1
