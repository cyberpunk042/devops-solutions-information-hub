---
title: "Synthesis — devops-control-plane README: Solution Control Plane — Three Interfaces, One Platform"
aliases:
  - "Synthesis — devops-control-plane README"
type: source-synthesis
domain: devops
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-18
updated: 2026-12-18
sources:
  - id: devops-control-plane-readme
    type: file
    file: raw/articles/devops-control-plane-readme.md
    project: devops-control-plane
    path: README.md
    title: "devops-control-plane — README.md"
    ingested: 2026-04-08
tags:
  - devops-control-plane
  - control-plane
  - cli
  - web-dashboard
  - tui
  - vault
  - encryption
  - adapter-protocol
  - stack-detection
  - audit-trail
  - documentation-sites
  - backups
  - ecosystem
relationships:
  - verb: DERIVED FROM
    targets:
      - "[[devops-control-plane|devops-control-plane]]"
  - verb: RELATES TO
    targets:
      - "[[adapters-never-raise-failure-as-data-at-integration-boundaries|Adapters Never Raise — Failure As Data at Integration Boundaries]]"
      - "[[four-project-ecosystem|Four-Project Ecosystem]]"
---

# Synthesis — devops-control-plane README: Solution Control Plane — Three Interfaces, One Platform

## Summary

The README of `devops-control-plane` (github.com/cyberpunk042/devops-control-plane, MIT)
defines the platform as a **solution management platform**: point it at any project —
mono-repo or single-stack — and get full visibility, management, and evolution tooling
through a unified core exposed by **three interfaces**: the `./manage.sh` interactive
terminal menu, a Python CLI (`python -m src.main`), and a Flask web dashboard at
`localhost:8000`. It positions the platform as a replacement for "scattered scripts,
manual environment setup, fragmented dashboards, and tool-specific knowledge." The
capability surface spans project visibility and observability (technology detection across
20 stack definitions, unified health status, append-only audit trail), first-class
integrations (Git, GitHub, Docker, Kubernetes, CI/CD via a pluggable adapter protocol),
two separate vault systems (an AES-256-GCM secret/variable vault with auto-lock and GitHub
Secrets sync, plus a per-file content vault with binary envelope encryption), project and
environment lifecycle management (create/switch/compare `.env` configurations, backup/
restore/export/archive, documentation sites via 6 SSG builders, content management with
media optimization), solution evolution and augmentation (stack detection with detection
rules, integration guidance, gap analysis), a guided setup wizard, built-in debugging, and
multi-module/multi-stack mono-repo handling. The README also enumerates the full CLI
command surface (Core, Vault, Content, Pages, Git, Backup, Secrets groups with global
`--verbose/--quiet/--config/--json` flags), a documentation map (QUICKSTART, ARCHITECTURE,
DESIGN, WEB_ADMIN, PAGES, VAULT, CONTENT, STACKS, ADAPTERS, DEVELOPMENT), and development
commands (`make check`, `make test`).

> [!info] Source Reference
> | Attribute | Value |
> |-----------|-------|
> | Source | `raw/articles/devops-control-plane-readme.md` (ingested 2026-04-08) |
> | Project | devops-control-plane (github.com/cyberpunk042/devops-control-plane) |
> | License | MIT |
> | Stack | Python 3.12, Click CLI, Flask + Jinja2, Pydantic v2, `cryptography` |
> | Interfaces | `manage.sh` TUI · CLI · Flask web dashboard (port 8000) |
> | Raw length | 180 lines |

## Key Insights

1. **One core, three interfaces — every capability everywhere.** The README's central
   architectural claim is that "every capability is accessible from all three interfaces —
   they all drive the same core," each interface optimized for a different usage mode:
   TUI for daily guided operations, CLI for scripting/automation/CI, web dashboard for
   visual management and the setup wizard. This is the user-facing counterpart to the
   layered architecture described in `docs/ARCHITECTURE.md`.
2. **Two vaults for two distinct concerns.** The platform deliberately separates
   **Secret/Variable Vault** (AES-256-GCM encrypted `.env` files, environment-specific
   configs, key management, GitHub Secrets sync, auto-lock on inactivity) from **Content
   Vault** (per-file encryption for sensitive media and documents, binary envelope format,
   inline content preview). Conflating config secrets with file/media encryption is the
   failure mode this split avoids.
3. **Observability is ledger-based.** Every operation is written to an append-only audit
   trail regardless of success or failure — the platform's visibility story is built on
   the same audit-ledger mechanism the architecture layer implements in
   `.state/audit.ndjson`.
4. **Extensibility is an adapter protocol, not hardcoded integrations.** Docker and
   Kubernetes are listed as "adapter ready" rather than fully integrated, and the README
   advertises a "pluggable adapter protocol for adding any tool" — the same Receipt-returning
   adapter layer that the wiki generalized into the Adapters-Never-Raise pattern.
5. **The README is the capability map; the docs are the contracts.** The documentation
   table (10 docs covering quickstart, architecture, design philosophy, web admin, pages,
   vault, content, stacks, adapters, development) marks the README as the onboarding
   surface while deeper contracts live in `docs/` — mirroring the hub's own
   summary-then-deep-dive structure.
6. **Onboarding is a first-class feature.** The setup wizard "reduces onboarding from hours
   to minutes," and the Quick Start is three commands (`detect`, `status`, `web`) after an
   editable install (`pip install -e ".[dev]"`) — technology detection is the entry point
   to every other capability.

> [!tip] Key insight
> The platform's thesis is consolidation: a single platform that "understands your project"
> replaces scattered scripts and tool-specific knowledge. Detection is the wedge — the
> platform first scans what you have (20 technology definitions with detection rules), then
> offers integration guidance and evolution paths based on that inventory.

## Deep Analysis

The README is organized as a product capability tour that maps cleanly onto the platform's
internal layering (documented in the sister source
`raw/articles/devops-control-plane-docs-architecture.md` and the concept page
[[devops-control-plane]]):

- **Visibility & observability** (detection, status, audit) → core domain use-cases
  (`detect`, `status`, `health`) plus the ledger service.
- **Integrations** (Git, GitHub, Docker, K8s, CI/CD, extensible protocol) → the adapter
  layer; the README explicitly flags Docker/Kubernetes as "adapter ready," i.e. the
  protocol exists before every binding does.
- **Vaults** (secret + content) → core services `vault/` and `content/`, with the security
  invariants (AES-256-GCM, auto-lock) that the architecture doc quantifies.
- **Evolution & augmentation** (stack detection, integration guidance, analysis) → the
  `stacks/` policy definitions and detection service.
- **Three interfaces** → `manage.sh` (TUI), `src/main.py` (Click CLI), `src/ui/web/`
  (Flask SPA on port 8000).

The CLI command table is notable for its breadth: seven command groups (Core, Vault,
Content, Pages, Git, Backup, Secrets) with roughly 50 subcommands, all sharing global flags
(`--verbose`, `--quiet`, `--config <path>`, `--json`) — the `--json` flag is what makes the
CLI scriptable for CI, fulfilling the "scripting, automation, CI" row of the interface
table. The Pages group (build/deploy/list/status/clean) fronts the 6 SSG builders
(Docusaurus, MkDocs, Hugo, Sphinx, Raw, Custom), making documentation-site management a
built-in platform capability rather than an external concern.

For multi-module mono-repos, the README commits to per-module detection, tracking, and
management — every module gets its own lifecycle handling within one solution definition.
This is the property that distinguishes the control plane from single-stack tooling and
connects it to the operator's [[four-project-ecosystem]] topology, where the platform must
reason about several projects and stacks at once.

Two honest limitations the README itself conveys: several integrations are adapter-ready
stubs rather than finished products, and the platform is young (the doc set was still
being written as of the 2026-04-08 capture). The value proposition is architectural —
unified core, pluggable edges — rather than feature-complete per-integration depth.

## Open Questions

> [!question] Capability depth vs. breadth
> Which adapters (Docker, Kubernetes, CI/CD) have progressed from "adapter ready" to fully
> integrated in the live project? (Requires: re-reading the current devops-control-plane
> repo or a fresh capture.)

## Relationships

- DERIVED FROM: [[devops-control-plane|devops-control-plane]] — the concept page
  synthesizes this README together with the architecture and CLAUDE.md captures; this page
  is the faithful source-level synthesis of the README itself
- RELATES TO: [[adapters-never-raise-failure-as-data-at-integration-boundaries|Adapters Never Raise — Failure As Data at Integration Boundaries]] — the README's "pluggable adapter protocol" and "adapter ready" integrations are the user-facing description of the Receipt-returning adapter layer that pattern generalizes
- RELATES TO: [[four-project-ecosystem|Four-Project Ecosystem]] — devops-control-plane is one of the four projects in the operator's ecosystem, and its multi-module/multi-stack positioning serves the fleet

## Backlinks

[[devops-control-plane|devops-control-plane]]
[[adapters-never-raise-failure-as-data-at-integration-boundaries|Adapters Never Raise — Failure As Data at Integration Boundaries]]
[[four-project-ecosystem|Four-Project Ecosystem]]
