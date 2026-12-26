---
title: "selfdef — Identity Profile"
aliases:
  - "selfdef — Identity Profile"
  - "Selfdef IPS Daemon"
type: reference
domain: cross-domain
status: synthesized
confidence: high
maturity: seed
created: 2026-12-21
updated: 2026-12-21
sources:
  - id: two-ultimate-solutions
    type: wiki
    file: wiki/ecosystem/two-ultimate-solutions-canonical-index.md
    title: "Two ultimate solutions — canonical architecture index (selfdef + sovereign-os)"
  - id: selfdef-repo-live
    type: observation
    project: selfdef
    path: ~/selfdef
    description: "Live ground-truth read 2026-12-21: README (M1–M16 + AI-machine track shipped; Phase 1 architecture audit closeout complete), ARCHITECTURE.md (layered daemon + modules + integrations), backlog/INDEX.md (48 milestones · 11,520 R-rows), backlog/SHIPPED.md (prod-delivery tracker), 558 workspace crates, 188 module dirs, docs/sdd 000–083, AGPL-3.0-or-later, Rust edition 2024 / rust-version 1.88."
  - id: operator-directive-info-hub-outdated
    type: directive
    file: raw/notes/2026-12-21-operator-directive-info-hub-outdated-openarms-deprecated.md
    title: "Operator directive 2026-12-21 — hub outdated; refresh against latest reality"
tags: [ecosystem, project-profile, selfdef, identity, goldilocks, ips, two-ultimate-solutions, tetragon, security]
---

# selfdef — Identity Profile

## Summary

The second brain's understanding of selfdef as an ecosystem member and one of
the operator's **two ultimate solutions** (with sovereign-os). Selfdef is the
local-host **security spine**: a Linux self-defense service (Debian 13+, Ubuntu
24.04+) providing multi-layered intrusion detection, correlation, response, and
deception — kernel (Tetragon + custom eBPF), system (auditd, journald), and
network (Suricata) collectors feed a time-windowed correlator; a responder
applies lockdown/snapshot/notify actions; everything is auditable and
cryptographically attested. Repo: `cyberpunk042/selfdef` (Rust workspace,
**558 crates**, AGPL-3.0-or-later, edition 2024). Per the canonical index,
selfdef and sovereign-os **combine but stay independent**: sovereign-os runs
selfdefd as a system service and consumes its mirror artifacts read-only;
selfdef ships standalone for any host. **R10212 read-only doctrine** governs the
boundary — IPS state mutation lives in selfdef only; per the operator
(verbatim): *"if I talk about an IPS feature its obviously not in Sovereign-OS.
Respect the projects."*

## Identity (Goldilocks)

> [!info] selfdef Identity Profile
>
> | Dimension | Layer | Value | Evidence |
> |-----------|-------|-------|----------|
> | **Type** | Stable | product (host security / IPS platform) | selfdefd daemon + selfdefctl + modules + integration crates |
> | **Domain** | Stable | IPS / threat-detection / authority-chain (Rust monorepo, 558 crates) | repo layout; ARCHITECTURE.md layered view |
> | **Phase** | State | shipped-catalog + progressive implementation | README: "All milestones M1–M16 plus the AI-machine track shipped"; Phase 1 architecture audit closeout complete (docs/review/99-findings-ledger.md); backlog/SHIPPED.md tracks per-milestone prod delivery |
> | **Scale** | State | large (558 crates · 48 milestones · 11,520 R-rows · 188 module dirs · SDD 000–083) | backlog/INDEX.md catalog totals; `ls crates | wc -l` 2026-12-21 |
> | Execution Mode | Consumer/Task (default) | solo | human + agent; operator-directed milestone arcs |
> | SDLC Profile | Consumer/Task (default) | stage-gated (SDD chain + R-row catalog) | docs/sdd/000-charter → 083; backlog/milestones/MS001–MS048 with 240 R-rows each |
> | PM Level | Consumer/Task (default) | L1 | backlog/INDEX.md + SHIPPED.md auto-maintained trackers; operator standing constraint governs done-ness |
> | Trust Tier | Consumer/Task (default) | operator-supervised | "You cannot mark something done if it hasn't reached Prod" (operator, verbatim, quoted in backlog/SHIPPED.md) |

## Live state (ground truth read 2026-12-21)

- **Shipped scope:** all milestones M1–M16 plus the AI-machine track shipped;
  Phase 1 architecture audit closeout complete — every Phase-1 blocker,
  important, and SDD-debt finding is closed or carries a tracked shipped
  follow-up (README). Nine modules ship in the catalog; six audit-shipped
  opt-in security features (rule signing, TracingPolicy signing, eventstream
  integrity, API token hot-rotation, k8s RBAC posture check, vpn-bridge
  multi-instance honesty) ship behind operator-controlled toggles.
- **AI-machine track:** the `agent-guard` module enforces host-level invariants
  on AI agents running in Docker/Podman/containerd (no `/etc/` writes, no shell
  exec inside containers, allowlisted egress, GPU device-node allowlist,
  optional pod-label scoping for k8s) — this is the IPS-side counterpart to
  sovereign-os's agent sandboxing.
- **Architecture (ARCHITECTURE.md):** control plane (selfdefctl · PWA dashboard ·
  Prometheus) → selfdef-daemon (collectors → bus → correlator → responder, with
  store + notifier + actions) → operator-activatable modules (phase pre/main/post
  apply ordering) → integration crates (pure adapters, no host mutation —
  "an integration crate can be removed from the build without breaking the host").
- **Catalog discipline:** 48 milestones × 240 R-rows = 11,520 R-rows
  (backlog/INDEX.md, auto-generated, no invention). SHIPPED.md is the orthogonal
  delivery-state view under the operator's standing constraint: *"You cannot mark
  something done if it hasn't reached Prod."*
- **Cross-repo typed mirrors (MS007):** 8/8 saturated mirror crates
  (auth-tier, bashrc-install, history-sink, dashboard-manifest, surface-manifest,
  ux-checklist, audit-manifest, doc-manifest) — the read-only consumption
  surface sovereign-os renders in the cockpit.
- **Explicit non-goal:** offensive action against attackers. Active deception
  (honeytokens, honey services) is in scope; hacking back is not, ever (README).

## What selfdef contributes to the ecosystem

- The security spine for the whole stack: host intrusion detection, correlation,
  response, and attestation that sovereign-os and the AI-agent runtime sit on.
- The R10212 boundary anchor: IPS mutation authority stays in selfdef; every
  other consumer (sovereign-os cockpit, this hub) is read-only against it.
- Module catalog as shared substrate knowledge: tetragon/suricata/polarproxy/
  bridge-l2/vpn-bridge modules overlap conceptually with root-modules' planned
  IPS modules and sovereign-os perimeter features — selfdef owns the enforced
  versions.

## Relationships

- PART OF [[two-ultimate-solutions-canonical-index|Two ultimate solutions — canonical index]] (with sovereign-os).
- CONSUMED-BY sovereign-os (read-only mirrors + selfdefd as a system service) — see [[sovereign-os — Identity Profile]].
- BOUNDARY-DEFINED BY [[stage-gate-methodology|Stage-Gate Methodology]]-adjacent authority doctrine: R10212 read-only rule + "Respect the projects" operator directive.
- RELATES TO authority-partition concepts: [[concept-authority-partition-permission-modes-and-active-state|AI Authority-Partition Patterns]] — selfdef's capability tokens / authority levels (MS035, MS039) are the host-layer counterpart of Think/Edit/Act tiers.

## Deprecated context

OpenArms is deprecated as of 2026-12-21 (see [[_index|Ecosystem]] banner); selfdef's
profile is unaffected — it was never an OpenArms-side project.

> [!note] Provenance
> Profile drafted 2026-12-21 by the evolution agent from live repo reads
> (`~/selfdef` README/ARCHITECTURE/backlog/docs) + the canonical two-ultimate-
> solutions index. Maturity promotion stays with human review per hub doctrine.

## Backlinks

[[ecosystem-feedback-loop-wiki-as-source-of-truth|Ecosystem Feedback Loop — Wiki as Source of Truth]]
