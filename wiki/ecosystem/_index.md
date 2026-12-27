---
title: "Ecosystem"
aliases:
  - "Ecosystem Index"
  - "Ecosystem — Index"
type: index
domain: cross-domain
status: active
confidence: high
created: 2026-04-13
updated: 2026-12-22
sources: []
tags: [ecosystem, projects, profiles, integration]
---

# Ecosystem

The second brain's understanding of each project in the ecosystem. These are NOT mirrors of project documentation — they are the brain's PROFILE of each project: identity, execution mode, artifact chain, lessons contributed, methodology adaptations, and integration status.

## Project Profiles

| Project | Type | Execution Mode | SDLC Profile | Key Contribution |
|---------|------|---------------|------------|-----------------|
| ~~[OpenArms](project_profiles/openarms/identity-profile.md)~~ **DEPRECATED 2026-12-21** | Agent platform (TS/Node) — retired, historical record only | — | — | Enforcement lessons (validated subset only) |
| [**selfdef**](project_profiles/selfdef/identity-profile.md) | Host security spine / IPS (Rust, 558 crates) — **ultimate solution #2** | Solo | Stage-gated (SDD + R-row catalog) | Intrusion detection, correlation, response, attestation; R10212 read-only boundary anchor |
| [OpenFleet](project_profiles/openfleet/identity-profile.md) | Fleet orchestrator (TS/Node) | Full System | Full | Immune system, tier progression, contribution gating |
| [AICP](project_profiles/aicp/identity-profile.md) | Backend platform (Python) | Solo | Simplified | Circuit breakers, 78 skills, backend routing |
| [devops-control-plane](project_profiles/devops-control-plane/identity-profile.md) | Infrastructure (TUI/CLI/Web) | Solo | Simplified | Vault security, immune system rules, tech auto-detection |
| [Research Wiki](project_profiles/research-wiki/identity-profile.md) | Knowledge system (Python/Wiki) | Solo | Default | Self-referential — IS the second brain |
| [root-modules](project_profiles/root-modules/identity-profile.md) *(renamed from root-ghostproxy 2026-07-19)* | OS-level system AI safety setup IaC (root-level) | Solo | Stage-gated (infrastructure) | OS-root agent safety + transparent L2 IPS bridge (Suricata + PolarProxy modules) |
| [sovereign-os](project_profiles/sovereign-os/identity-profile.md) | Operator runtime / cockpit / image-build (Rust, ~729 crates) — **ultimate solution #1** | Solo | Stage-gated (SDD chain) | Bootable images, operator cockpit, local inference plane |

> [!warning] Ecosystem membership change — 2026-12-21
> OpenArms is deprecated ("an old idea no longer needed" — operator directive
> 2026-12-21). The live ecosystem anchors on the operator's two ultimate
> solutions — **sovereign-os** + **selfdef** — plus the supporting projects
> (AICP, devops-control-plane, OpenFleet historical, research wiki = this hub).
> Both ultimate solutions now have full identity profiles:
> [[sovereign-os — Identity Profile]] and [[selfdef — Identity Profile]].
>
> [!note] root-ghostproxy → root-modules (renamed 2026-07-19)
> The profile above is the renamed project per operator directive (verbatim):
> *"root-ghostproxy has just been renamed into root-modules. lets update the repo
> as such. its at first and by default a root or home folder upgrader, evolver
> and secondly you can install supplementary modules like the ghostproxy combo."*
> "Ghostproxy" now names the network-inspection module combo, not the project.
> The old link target is dead; historical raw-note/epic filenames keep the old
> name (see `wiki/config/sister-projects.yaml` `root-modules` entry, which
> retains `root-ghostproxy` as a resolving alias).
>
> [!note] Ground-truth update — 2026-12-22 (GitHub API direct)
> The remote repo (owner **confirmed** public, `github.com/cyberpunk042/root-modules`,
> last push 2026-07-19) now carries AGENTS.md/CLAUDE.md, a full `wiki/` (backlog +
> log + methodology config), 18 hook scripts + tests, and the agent-brain layer —
> i.e. the profile's "pre-Infrastructure / not-yet-connected" state is historical.
> Details + evidence in [[root-modules — Identity Profile]] (dated banner, 2026-12-22).

## Cross-cutting indexes

| Page | Role |
|---|---|
| [Two ultimate solutions — canonical architecture index (selfdef + sovereign-os)](two-ultimate-solutions-canonical-index.md) | Operator-stated "two ultimate solutions" identification; cross-session scope-state continuity; stop-hook clarification anchor |

## What This Section Is For

- **The brain's perspective** — not project documentation, but distilled understanding
- **Identity profiles** — Goldilocks 7 dimensions for each project
- **Artifact chains** — what each project produces at each SDLC stage (their specific subset of 100+ possible artifacts)
- **Lessons fed back** — cross-references to lessons/patterns the brain learned from each project
- **Methodology adaptations** — how each project customizes the standard methodology
- **Integration status** — what tier they're at, what flows in, what flows out
