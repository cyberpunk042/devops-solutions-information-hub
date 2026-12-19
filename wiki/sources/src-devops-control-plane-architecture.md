---
title: "Synthesis — devops-control-plane docs/ARCHITECTURE.md: Layer Model, Three-Layer Touch Rule, Receipt Adapters, and Invariant Infrastructure"
aliases:
  - "Synthesis — devops-control-plane ARCHITECTURE"
  - "devops-control-plane architecture doc"
type: source-synthesis
domain: devops
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-19
updated: 2026-12-19
sources:
  - id: devops-control-plane-docs-architecture
    type: file
    file: raw/articles/devops-control-plane-docs-architecture.md
    project: devops-control-plane
    path: docs/ARCHITECTURE.md
    title: "devops-control-plane — docs/ARCHITECTURE.md"
    ingested: 2026-04-08
tags:
  - devops-control-plane
  - architecture
  - layered-architecture
  - hexagonal-architecture
  - adapters
  - receipts
  - circuit-breaker
  - retry-queue
  - vault
  - audit-ledger
  - pydantic
  - flask
  - web-admin
  - ecosystem
relationships:
  - verb: DERIVED FROM
    targets:
      - "[[devops-control-plane|devops-control-plane]]"
  - verb: RELATES TO
    targets:
      - "[[adapters-never-raise-failure-as-data-at-integration-boundaries|Adapters Never Raise — Failure As Data at Integration Boundaries]]"
      - "[[immune-system-rules|Immune System Rules]]"
      - "[[four-project-ecosystem|Four-Project Ecosystem]]"
      - "[[src-devops-control-plane-readme|Synthesis — devops-control-plane README: Solution Control Plane — Three Interfaces, One Platform]]"
---

# Synthesis — devops-control-plane docs/ARCHITECTURE.md: Layer Model, Three-Layer Touch Rule, Receipt Adapters, and Invariant Infrastructure

## Summary

The `docs/ARCHITECTURE.md` capture of `devops-control-plane` (ingested 2026-04-08, 320
lines) is the platform's internal structural contract: how the system is layered, how
data flows through it, where every file lives, and which invariants the
infrastructure guarantees. It documents a classic layered/hexagonal design in five
tiers — **Interfaces** (thin: `manage.sh` TUI, Click CLI at `src/main.py`, Flask SPA
at `src/ui/web/`), **Core Domain** (pure: Pydantic models, 29 service packages, the
engine runner, and use-cases), **Policy** (data: `project.yml`, `stacks/*.yml`, with a
future `automations/*.yml`), the **Adapter Layer** (pluggable: shell, mock, vcs and
containers stubs, language adapters), and **Invariant Infrastructure** (reliability,
observability, security, persistence) — governed by an explicit **Three-Layer Touch
Rule**: a single feature should touch at most two layers; touching three or more means
the design is wrong and must be refactored. The engine cycle is fixed —
**load → detect → plan → execute → persist → audit** — and every operation writes to
the append-only audit ledger (`.state/audit.ndjson`) regardless of success or failure.
Adapters translate domain intent into side effects with three key properties:
**Receipts, not exceptions** (`execute()` always returns a Receipt), **mock mode**
(`AdapterRegistry(mock_mode=True)` swaps all adapters), and **capability reporting**.
The doc quantifies the security layer (AES-256-GCM vault with PBKDF2-SHA256, 100,000
KDF iterations — 600,000 for portable exports — 3-pass secure delete, auto-lock
re-encryption, passphrase rate limiting, channel-independent access), the reliability
layer (per-adapter circuit breaker CLOSED → OPEN → HALF_OPEN, persistent retry queue
with exponential backoff), and the web admin (Flask SPA with 31 blueprint route
packages and 9 tabs, each following a partial-HTML + script-subdirectory pattern with
no business logic in the frontend). It closes with the full technology stack (Python
3.12, Click, Flask + Jinja2, Pydantic v2, `cryptography`, Ruff, mypy, pytest, GitHub
Actions) and a directory map down to individual service and CLI packages.

> [!info] Source Reference
> | Attribute | Value |
> |-----------|-------|
> | Source | `raw/articles/devops-control-plane-docs-architecture.md` (ingested 2026-04-08) |
> | Project | devops-control-plane (github.com/cyberpunk042/devops-control-plane) |
> | Raw length | 320 lines |
> | Layers documented | 5 (Interfaces → Core Domain → Policy → Adapters → Invariant Infrastructure) |
> | Scale claims | 29 core service packages · 19 CLI domain packages · 31 web route packages · 20 stack definitions · 40+ test files |
> | Sibling capture | README synthesis: `src-devops-control-plane-readme.md` |

## Key Insights

1. **The Three-Layer Touch Rule is the doc's sharpest contribution — an architectural
   lint, stated as prose.** "A single feature should touch at most two of these layers.
   If it touches three or more, the design is wrong — refactor." This converts the
   usual hand-wavy "keep layers separated" advice into a checkable rule with a named
   failure response. It is the kind of constraint the hub's own methodology work would
   classify as infrastructure-enforced rather than documentation-enforced.
2. **The engine cycle is invariant and audited end to end.** Every run follows
   load → detect → plan → execute → persist → audit, triggered identically by CLI,
   web, or TUI, and "every operation writes to the audit ledger regardless of success
   or failure." Failure paths get the same ledger treatment as success paths — the
   audit trail is not a logging afterthought but the system's memory.
3. **Adapters return Receipts, never exceptions.** `execute()` always returns a
   Receipt (success/failure/skip + output); the registry can swap every adapter for a
   universal mock (`AdapterRegistry(mock_mode=True)`); adapters declare capabilities.
   This is the canonical instance of the pattern the wiki generalized into
   [[adapters-never-raise-failure-as-data-at-integration-boundaries|Adapters Never
   Raise]] — failure modeled as data at the integration boundary.
4. **The layer stack ends in *Invariant* Infrastructure, not just infrastructure.**
   Reliability (circuit breaker, retry queue), observability (health, metrics,
   structured log), security (vault, AES-256-GCM), and persistence (state file, audit
   log) are grouped as guarantees that hold across every feature, not as features
   themselves. The vault's security parameters are fully specified: PBKDF2-SHA256 with
   100,000 KDF iterations (600,000 for portable exports), 3-pass random-overwrite
   secure delete, timer-based auto-lock re-encryption, failed-passphrase rate
   limiting, and equal access from CLI, TUI, and web ("channel-independent").
5. **Frontend discipline: structure without logic.** The web admin is a Flask SPA of
   9 tabs; each tab pairs an HTML partial with a JS script subdirectory, and "no
   business logic in the frontend — all actions call API endpoints." The 31 Flask
   blueprint packages mirror the 19 CLI domain packages and the 29 core service
   packages — one domain vocabulary repeated at every layer.
6. **State is disposable; the ledger is not.** `.state/` (current.json + audit.ndjson)
   is explicitly "generated state (disposable)" while the append-only audit ledger is
   the durable record — a deliberate split between recoverable working state and
   immutable history.

> [!tip] Key insight
> The architecture doc is the platform's *constraint sheet*: it doesn't just describe
> where code lives, it fixes the rules (touch ≤2 layers, engine cycle order, receipts
> not exceptions, audit-on-every-operation, no frontend logic). The README synthesis
> covers what the platform offers; this doc covers what the platform forbids.

## Deep Analysis

### The five-layer model, tier by tier

The doc's layer diagram, expanded with the directory map it also provides:

| Layer | Contents (as documented) | Purity contract |
|-------|--------------------------|-----------------|
| **Interfaces (thin)** | `manage.sh` TUI · `src/main.py` Click CLI · `src/ui/web/` Flask SPA | Thin shells; no domain logic |
| **Core Domain (pure)** | Pydantic models (Project, Module, Stack, Action, Receipt, ProjectState, Template) · 29 service packages · engine runner · use-cases (config_check, detect, run, status) | "Pure domain logic — no shell, no IO" |
| **Policy (data)** | `project.yml` · `stacks/*.yml` (20 stacks) · future `automations/*.yml` | Declarative data, not code |
| **Adapter Layer** | base ABC · registry + mock swap · shell (command, filesystem) · vcs (Git) · containers (Docker, stub) · languages (Python, Node) | Side effects confined here |
| **Invariant Infrastructure** | reliability (circuit breaker, retry queue) · observability (health, metrics, structured log) · security (vault, AES-256-GCM) · persistence (state file, audit ledger) | Guarantees that hold for every feature |

The purity contracts are the operative content: the core is pure (no shell, no IO),
side effects live only in adapters, and the invariants wrap everything. A feature that
needs to cross from core into a side effect must do so through an adapter call that
returns a Receipt — which is simultaneously the testability story (mock mode), the
reliability story (per-adapter circuit breaker), and the audit story (every adapter
result lands in the ledger).

### Data flow and the audit guarantee

The documented flow is `project.yml + stacks/ + .state/` → Engine (detect/plan/execute,
triggered by CLI, Web, or manage.sh) → Adapters (side effects) and State (next
snapshot) → Receipts (results) and Audit (`ledger.ndjson`). Two properties matter:
the trigger is interface-agnostic (all three interfaces drive the same engine — the
architecture-level counterpart of the README's "one core, three interfaces" claim),
and the audit write is unconditional. The [[immune-system-rules|Immune System Rules]]
concept page traces the operational lineage from this project's incident analysis into
OpenFleet's doctor.py; the audit ledger documented here is the substrate that made
those post-mortems possible — 16 of them, per the concept page.

### Quantified security and reliability parameters

The doc is unusually specific where vague architecture docs usually aren't:

- **Vault**: AES-256-GCM; PBKDF2-SHA256 key derivation at 100,000 iterations (600,000
  for portable exports); 3-pass random-overwrite secure delete before unlink;
  timer-based auto-lock re-encryption after inactivity; rate limiting on failed
  passphrase attempts; identical access from CLI, TUI, and web.
- **Reliability**: circuit breaker as an explicit CLOSED → OPEN → HALF_OPEN state
  machine *per adapter* (not per system); retry queue that is persistent with
  exponential backoff and max retries.
- **Observability**: health checks, metrics, structured logging as first-class core
  packages rather than bolt-ons.

These are the same vault parameters quoted by the README synthesis and the
[[devops-control-plane|devops-control-plane]] concept page, confirming the three
captures describe one consistent system rather than drifting docs.

### Scale of the domain-package mirroring

The directory map counts the platform's domain vocabulary at three layers: 29 core
service packages (artifacts, audit, backup, changelog, chat, ci, content, devops, dns,
docker, docs_svc, env, generators, git, k8s, ledger, metrics, packages_svc, pages,
pages_builders, quality, secrets, security, terraform, testing, tool_install, trace,
vault, wizard), 19 CLI domain packages, and 31 web blueprint route packages. The sets
are not identical — the web layer is broader (smart_folders, assistant, integrations)
— but the shared domain names (vault, secrets, audit, k8s, docker, terraform, pages,
backup, content) show one decomposition enforced across interfaces, which is what
makes the "every capability everywhere" README claim structurally true rather than
aspirational.

### Relationship to sibling captures

This doc completes the trio of devops-control-plane captures in the hub: the README
synthesis ([[src-devops-control-plane-readme|source page]]) covers the capability
tour, this page covers the structural contract, and the companion
`raw/articles/devops-control-plane-claude.md` capture (73 lines, synthesized as
[[src-devops-control-plane-claude|source page]]) covers the agent-governance layer — its 21 mandatory-reading rules,
workflow routing, and never-write-to-/tmp file-output rule are the governance
ancestor of the [[immune-system-rules|immune-system]] lineage. The concept page
[[devops-control-plane]] already ingests this doc as a live observation
(`devops-control-plane-live-architecture`, verified 2026-04-15); this synthesis is
the faithful source-level page for the raw capture itself.

Within the [[four-project-ecosystem|Four-Project Ecosystem]], the architecture doc is
the evidence for the control-plane's role as the ecosystem's structural reference:
its Receipt-adapter pattern and invariant-infrastructure grouping are the two designs
most directly reused elsewhere (AICP's circuit breaker per backend, OpenFleet's
doctor.py deterministic checks).

## Open Questions

> [!question] automations/*.yml — planned or abandoned?
> The Policy layer lists "(future: automations/*.yml)" as the only non-existent piece
> of the documented structure. Was the automation-policy layer ever built, and if so
> did it end up violating the Three-Layer Touch Rule by pulling automation logic into
> the Policy tier? (Requires: re-reading the current devops-control-plane repo.)

> [!question] Do the vcs/containers adapters still stub?
> The doc marks vcs and containers adapters as stubs while the README lists Git and
> GitHub as first-class integrations. Which is current? (Requires: fresh capture of
> `src/adapters/` in the live repo.)

## Relationships

- DERIVED FROM: [[devops-control-plane|devops-control-plane]] — the concept page
  already cites this doc as a live-architecture observation; this page is the
  faithful source-level synthesis of the raw capture
- RELATES TO: [[adapters-never-raise-failure-as-data-at-integration-boundaries|Adapters Never Raise — Failure As Data at Integration Boundaries]] — the Receipt-returning, mock-swappable adapter layer documented here is the canonical instance of that pattern
- RELATES TO: [[immune-system-rules|Immune System Rules]] — the unconditional audit ledger documented here is the substrate from which the project's 16 post-mortems (and the 24 immune rules) were derived
- RELATES TO: [[four-project-ecosystem|Four-Project Ecosystem]] — the adapter and circuit-breaker patterns documented here are the control-plane's main structural exports to the ecosystem
- RELATES TO: [[src-devops-control-plane-readme|Synthesis — devops-control-plane README]] — README covers capability surface; this doc covers the structural contract beneath it

## Backlinks

[[devops-control-plane|devops-control-plane]]
[[adapters-never-raise-failure-as-data-at-integration-boundaries|Adapters Never Raise — Failure As Data at Integration Boundaries]]
[[immune-system-rules|Immune System Rules]]
[[four-project-ecosystem|Four-Project Ecosystem]]
[[src-devops-control-plane-readme|Synthesis — devops-control-plane README]]
