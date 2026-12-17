---
title: "Sovereign OS Macro-Arc Plan (2026-05-16)"
type: source-synthesis
domain: cross-domain
status: synthesized
confidence: high
maturity: seed
created: 2026-12-12
updated: 2026-12-12
sources:
  - id: 2026-05-16-sovereign-os-macro-arc-plan
    type: dump
    url: null
tags:
  - sovereign-os
  - arc-plan
  - macro-arc
---

# Sovereign OS Macro-Arc Plan (2026-05-16)

## Summary

This dump contains the **verbatim output** of a Plan-agent invocation from 2026-05-16 that produced a macro-arc plan for the first 6–10 PRs in the `cyberpunk042/sovereign-os` repository. The plan is structured as a disciplined foundation for an SDD/TDD-governed OS-build pipeline, not a working build. It spans PR 1 (repo genesis) through PR 10 (TDD harness scaffold with first passing tests), culminating in a hardware-free validation harness. The arc is intentionally delayed—no buildable artifact is delivered—until the charter, substrate selection, profile schema, whitelabel mechanism, and test harness are all specified and validated. This reflects the operator’s "we think before we act always" principle.

> [!info] Source Reference
> | Attribute | Value |
> |-----------|-------|
> | Source    | Sovereign OS Macro-Arc Plan (Plan Agent Output, 2026-05-16) |
> | Type      | dump (L0 verbatim) |
> | Ingested  | 2026-05-16 |
> | Status    | Pending execution — no code implemented as of this synthesis |

## Key Insights

1. **Ten-PR arc structure**: PRs 1–3 establish structural foundation (repo skeleton, architecture reference, documentation pipeline); PRs 4–8 conduct research and schema definition (substrate survey, profile schema, whitelabel audit & mechanism); PRs 9–10 deliver hardware-free test harness. Each PR has explicit deliverables, LOC estimates, and dependencies.

2. **Stage Gate checkpoints**: Five gates (after PRs 3, 4, 6, 8, and 10) require explicit operator review and authorization before proceeding. Gate 5 (post-PR 10) is labeled "foundation-complete gate" and authorizes Stage 2 (actual build scripts).

3. **SFIF methodology alignment**: The plan deliberately mirrors selfdef's workflow rhythm: Scaffold → Foundation → Infrastructure → Features. PRs 1–3 = Scaffold; PRs 4–8 = Foundation; PRs 9–10 = Infrastructure (TDD harness). This ensures zero context-switch cost for operators fluent in selfdef.

4. **Hardware-free first**: All ten PRs can be completed without procuring SAIN-01 hardware. PR 9–10 test harness uses chroot, systemd-nspawn, and QEMU system emulation for full lifecycle validation before hardware arrives.

5. **Schema-first, not code-first**: Every major decision (substrate, profile shape, whitelabel mechanism) is locked via SDD and schema YAML before any build script or profile body exists. This enforces "spec before implementation" discipline.

6. **Cross-repo references are explicit**: The plan explicitly references info-hub epics (E100–E110) and selfdef workflow templates without duplication. Cross-repo coordination is handled via symbolic references, not copies.

7. **Legal-compliance binding**: The whitelabel mechanism PR (PR 8) must enforce "must-not-touch" surfaces identified in PR 7 (Debian surface audit), including trademark and DFSG obligations, at validation time.

## Deep Analysis

### PR Sequence Rationale

| PR | Focus | Key Deliverable | Stage |
|----|-------|----------------|-------|
| 1 | Repo skeleton | `README.md`, `docs/sdd/000-charter.md`, `docs/decisions.md` | Scaffold |
| 2 | Architecture baseline | `ARCHITECTURE.md`, `docs/sdd/001-cross-repo-boundaries.md` | Scaffold |
| 3 | Documentation pipeline | `book.toml`, `.github/workflows/mdbook-publish.yml`, `.mcp/config.template.json` | Scaffold |
| 4 | Substrate survey | `docs/sdd/003-substrate-survey.md` (1200+ LOC research) | Foundation |
| 5 | Profile schema | `docs/sdd/004-profile-schema.md`, `schemas/profile.schema.yaml` | Foundation |
| 6 | Initial profile instances | `profiles/sain-01.yaml`, `profiles/old-workstation.yaml` | Foundation |
| 7 | Debian surface audit | `docs/sdd/006-debian-surface-audit.md` (900+ LOC inventory) | Foundation |
| 8 | Whitelabel mechanism | `docs/sdd/007-whitelabel-mechanism.md`, `schemas/whitelabel.schema.yaml` | Foundation |
| 9 | Test harness spec | `docs/sdd/008-test-harness.md` (800+ LOC) | Infrastructure |
| 10 | Harness scaffold + tests | `tests/schema/`, `tests/qemu/scaffold.sh`, CI workflow | Infrastructure |

### Substrate Survey Criteria (PR 4)

The plan specifies a comprehensive criteria matrix for substrate selection:
- Debian-13 native support
- Declarative vs imperative
- Profile/variant pluralism
- Whitelabel surface accessibility
- Reproducibility
- CI testability without hardware
- ZFS-root support
- Secure-boot support
- Community + longevity
- Operator-familiarity cost
- Lifecycle-tool surface (post-install management)
- Evolvability (swap cost in 2 years)

### Profile Schema Dimensions (PR 5)

The schema must cover:
- **Identity**: name, id, version, parent (inheritance graph), status
- **Hardware target**: CPU arch/feature, GPU model/count/role, memory, storage layout, network
- **Kernel config**: flavor, required/blacklisted modules, cmdline params, microcode
- **Package sets**: layered — base, role-specific, profile-specific, deny lists
- **Activation hooks**: pre-install, during-install, post-install-first-boot, post-install-recurrent
- **Lifecycle metadata**: maintainer, evolution policy, supported substrate version range
- **Whitelabel binding**: which whitelabel profile applies
- **Observability binding**: telemetry tier, log retention, audit hooks

### Test Harness Layers (PR 9–10)

The hardware-free harness supports:
1. **Schema/lint tests** — pure CI, no virtualization
2. **Unit tests** — isolated scripts (mocked filesystem, apt, dpkg)
3. **Stage acceptance tests** — per-lifecycle-stage in nspawn/chroot
4. **Integration tests** — full image booted in QEMU with smoke tests
5. **Hardware-conformance tests** — gated, only when matching hardware present

### Critical Decisions Surface

Before each phase, the operator must explicitly approve:
- **PR 1**: Repo visibility, license, default branch
- **PR 2**: ARCHITECTURE.md reference vs duplication policy
- **PR 4**: Excluded substrates, prior research to incorporate
- **PR 5**: Inheritance model (single-parent vs composition), schema format (YAML/TOML/HCL)
- **PR 6**: SAIN-01 hardware spec finality
- **PR 7**: Legal scope (public distribution vs internal use)
- **PR 8**: Brand identity commitment
- **PR 9**: CI-runner constraints (QEMU/KVM availability)
- **PR 10**: Any CI-runner constraints

## Open Questions

1. **Q-001**: Final substrate selection (pending PR 4 SDD + Stage Gate 2).
2. **Q-002**: Profile inheritance model — single-parent vs composition (pending PR 5).
3. **Q-003**: Whitelabel brand identity — name, palette, logo assets (deferrable past PR 8).
4. **Q-004**: Legal scope of whitelabel — public distribution vs internal use (gates legal-obligation strictness in PR 7).
5. **Q-005**: ZFS root layout details — pool topology, dataset hierarchy, encryption choice (deferrable; surfaces in Stage 2).
6. **Q-006**: Secure-boot posture — own keys, Microsoft-signed shim, or disabled (Stage 2).
7. **Q-007**: Kernel choice — Debian stock, custom-compiled with AVX-512 tuning, or xanmod/liquorix (Stage 2).
8. **Q-008**: Installer experience — debian-installer derivative, Calamares, custom TUI, or no-installer (Stage 2, but substrate decision constrains).
9. **Q-009**: Hardware procurement timeline for SAIN-01 — affects when hardware-gated tests come online.
10. **Q-010**: CI infrastructure — GitHub Actions runners or self-hosted (affects QEMU/KVM availability).
11. **Q-011**: How the three repos cross-reference at commit-pin level — symbolic, hard-pinned, or hybrid.
12. **Q-012**: Future-profile timeline — when do `minimal`, `developer`, `headless` get bodies?
13. **Q-013**: Observability binding details — which telemetry sink, what retention, what audit log shape (Stage 2+).
14. **Q-014**: Decommission/wipe profile — does the schema's decommission hook get exercised in foundation phase or deferred?
15. **Q-015**: Reproducibility target — bit-for-bit reproducible builds, or content-equivalent? (Substrate-dependent.)

## Relationships

