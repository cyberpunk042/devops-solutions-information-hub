---
title: devops-control-plane
aliases:
  - "devops-control-plane"
type: concept
layer: 2
maturity: growing
domain: devops
status: synthesized
confidence: authoritative
created: 2026-04-08
updated: 2026-12-25
authorship_note: "agent-authored; 2026-12-25 ecosystem-membership banner added by unattended evolution agent (historical text retained verbatim)"
sources:
  - id: note-operator-directive-2026-12-21-openarms-deprecated
    type: note
    file: raw/notes/2026-12-21-operator-directive-info-hub-outdated-openarms-deprecated.md
    title: Operator directive — hub outdated; OpenArms deprecated (verbatim)
    ingested: 2026-12-21
  - id: src-devops-control-plane-local
    type: documentation
    project: devops-control-plane
    path: README.md
    title: devops-control-plane — Local Project Documentation
    ingested: 2026-04-08
  - id: devops-control-plane-live-architecture
    type: observation
    project: devops-control-plane
    path: docs/ARCHITECTURE.md
    description: "Live architecture doc — classic layered/hexagonal: Interfaces (TUI/CLI/Web) → Core Domain (Pydantic models + services + engine + use-cases) → Policy (project.yml, stacks/*.yml) → Adapter Layer (shell/filesystem/vcs/containers). Strict inward-dependency discipline. Verified 2026-04-15."
  - id: devops-control-plane-live-design
    type: observation
    project: devops-control-plane
    path: docs/DESIGN.md
    description: "Live design doc — defines the product as meta-tool (not application). 6 pillars: Visibility, Integrations, Vaults, Stacks, Automation, Lifecycle. Verified 2026-04-15."
  - id: devops-control-plane-live-adapters
    type: observation
    project: devops-control-plane
    path: docs/ADAPTERS.md
    description: "Live ADAPTERS.md — pluggable Action → AdapterRegistry → Receipt pattern with circuit-breaker. 'Adapters never raise exceptions.' Canonical source for our Adapters-Never-Raise pattern page. Verified 2026-04-15."
tags: [devops, control-plane, project-management, tech-detection, vault, encryption, audit, multi-interface, adapters, infrastructure]
---

# devops-control-plane

> [!warning] Ecosystem-membership note — 2026-12-25 (evolution-agent sweep)
> The devops-control-plane itself and the ecosystem relationships described
> below (OpenFleet doctor.py, AICP, the four/five-project framing) are
> **historical record**, not live state. Per operator directive 2026-12-21
> (verbatim, sacrosanct —
> `raw/notes/2026-12-21-operator-directive-info-hub-outdated-openarms-deprecated.md`):
> *"it still talk about openarms but that is deprecated, an old idea no longer
> needed"*. Ground truth re-probed 2026-12-25: `~/devops-control-plane`,
> `~/OpenFleet`, `~/openfleet`, `~/OpenArms`, `~/openarms`, `~/AICP` all absent
> from ai-workstation. The live ecosystem anchors on the operator's two ultimate
> solutions — **sovereign-os** + **selfdef** (see
> [[four-project-ecosystem|Four-Project Ecosystem]] membership banner and
> [[reference-sovereign-os-current-model-profile-2026-12|Current Sovereign-OS
> Model Profile (2026-12)]]). The architectural knowledge on this page —
> layered/hexagonal layering, adapters-never-raise, dual AES-256-GCM vaults,
> append-only audit ledger, the 24 immune-system rules — remains valid and
> channel-agnostic knowledge; all project-specific text below is retained
> verbatim per adding≠discarding, to be read as architecture evidence, not
> current deployment state.

## Summary

The devops-control-plane is a unified solution management platform that provides one place to see, manage, and evolve any software project (mono-repo or single-stack). It replaces scattered scripts, manual environment setup, fragmented dashboards, and tool-specific knowledge with a single system that auto-detects technologies (20 stacks: Python, Node, Go, Rust, Docker, Terraform, K8s, etc.) and provides full visibility, management, and evolution tools. Three interfaces: interactive TUI (manage.sh), CLI (Click-based, Python), and web dashboard (Flask SPA). Features AES-256-GCM encrypted vaults (secrets + content), append-only audit ledger, 6 SSG page builders, and a pluggable adapter architecture. Its immune system rules (24 rules from 16 post-mortems) are codified in OpenFleet's doctor.py.

## Key Insights

> [!abstract] Layered architecture
> Interfaces (thin: manage.sh, CLI, Web) → Core Domain (pure: Models/Pydantic, Services, Engine, Use-Cases) → Policy (data: project.yml, stacks/*.yml) → Adapter Layer (pluggable: Shell, VCS, Containers) → Invariant Infrastructure (Reliability, Observability, Security, Persistence).

- **20 technology stack definitions**: Each with detection rules, integration guidance, and health checks. Python, Node, Go, Rust, Docker, Kubernetes, Terraform, and more. Auto-detection scans project directories and reports capabilities.

- **Dual vault system**: Secret/Variable Vault (AES-256-GCM, PBKDF2-SHA256, 100,000 KDF iterations, auto-lock) and Content Vault (per-file encryption). Vaults enable secure credential management without external services.

- **Append-only audit ledger**: Every operation writes to ledger.ndjson. Provides complete operation history, compliance trail, and debugging timeline. Data flow: Load config → Detect → Plan → Execute → Persist → Audit.

- **Three interfaces, same core**: TUI (manage.sh with interactive menus), CLI (Click-based for scripting), Web (Flask SPA at localhost:8000). All three use the same core services — the interface is a thin shell.

- **Pluggable adapter protocol**: Base adapter ABC with implementations for Shell, VCS (Git), Containers (Docker), Languages (Python, Node). Adapters can be swapped or mocked for testing without changing core logic.

- **29 service packages in core**: Vault, content encryption, pages (6 SSG builders), Git/GitHub, Kubernetes, Docker, Terraform, CI/CD, backup, security audit (L0/L1/L2 detection + scoring), changelog, secrets (with GitHub Secrets sync).

- **Origin of fleet immune system**: 24 rules derived from 16 post-mortems and agent death analysis. These rules are codified in OpenFleet's doctor.py (3-strike rule, task state anomaly detection, behavioral violations). The control-plane is where operational lessons became codified governance.

## Deep Analysis

### Relationship to the Ecosystem

The devops-control-plane occupies a foundational role:

1. **Operational DNA donor**: Its post-mortem-derived rules became OpenFleet's immune system (doctor.py). The 3-strike rule, behavioral security, and anomaly detection patterns originated from control-plane incident analysis.

2. **General-purpose vs specialized**: The control-plane manages ANY software project. OpenFleet, AICP, DSPD, and the research wiki are specific projects that could each be managed by the control-plane. But in practice, each project has its own management mechanisms — OpenFleet has the orchestrator, DSPD has Plane, the wiki has its own tools.

3. **Infrastructure management**: The control-plane's stack detection, Docker management, Kubernetes operations, and Terraform integration are infrastructure capabilities that the other projects use in various forms. OpenFleet's scripts/ echo the control-plane's IaC philosophy.

4. **Vault as shared service potential**: The encrypted vault could serve as the credential store for all ecosystem projects — API keys for NotebookLM, Claude, LocalAI, GitHub, Plane.

### Technology Stack

- Python 3.12 (requires >=3.11)
- Click (CLI), Flask + Jinja2 (Web), Pydantic v2 (validation)
- cryptography library (AES-256-GCM)
- pytest, ruff, mypy (testing + quality)
- GitHub Actions (CI)

## Open Questions

- How does the control-plane's project detection compare to OpenFleet's context assembly for understanding project state? (Requires: direct inspection of OpenFleet's navigator/context assembly code and devops-control-plane's detection engine side-by-side; the Four-Project Ecosystem page documents both exist but does not compare their mechanisms)

### Answered Open Questions

**Q: Should the control-plane become the infrastructure management layer for all ecosystem projects, or remain standalone?**

Cross-referencing `Four-Project Ecosystem` and `Infrastructure as Code Patterns`: the `Four-Project Ecosystem` page is explicit: "Each project has a single primary role: OpenFleet runs the agents. AICP routes inference cheaply. devops-control-plane manages projects and holds operational wisdom. The research wiki synthesizes knowledge. Overlap is minimal by design." The control-plane's role is "unified project management for any software project" — it is general-purpose by design, and the other projects already have their own management mechanisms (OpenFleet has the orchestrator, DSPD has Plane, the wiki has its own tools). The `Four-Project Ecosystem` page further documents the integration map shows the control-plane as a peer node, not a parent layer: its primary export to the ecosystem is the 24 immune system rules → OpenFleet doctor.py and the vault as a potential shared credential store. The `Infrastructure as Code Patterns` page confirms the ecosystem's IaC philosophy: "if a human performs a step manually, that step should be encoded in a file and automated" — but this principle applies within each project, not through a centralized management platform. The answer from cross-referenced wiki knowledge: the control-plane should remain a general-purpose standalone tool, not become a mandatory management layer for all projects. Its value to the ecosystem is as an operational DNA donor (rules → doctor.py) and an optional credential vault, not as a management dependency.

**Q: Can the vault system be exposed as an MCP server for centralized credential management?**

Cross-referencing `Four-Project Ecosystem` and `Immune System Rules`: the `Four-Project Ecosystem` page documents the vault as "Potential centralized credential store for all ecosystem projects — API keys for NotebookLM, Claude, LocalAI, GitHub, Plane" and notes this is "not yet implemented." The page's own Answered Open Questions section establishes: "the vault's technical characteristics make it a suitable centralized store, but the integration requires that all five projects be updated to read credentials via the control-plane's vault API rather than `.env` files — a non-trivial migration." The `Immune System Rules` page notes that AICP's guardrails include path protection against `.env` and `*.key` files, confirming credentials are currently per-project in `.env` files. Exposing the vault as an MCP server is technically feasible: the vault already exposes a Python API (used by the CLI and web interfaces), and the MCP pattern (as documented in the wiki's own 15-tool MCP server) wraps existing functionality as named tools. The specific MCP tools would map to vault operations: `vault_get_secret`, `vault_set_secret`, `vault_list`, `vault_unlock`. The blocker is not technical but operational: the vault requires a master password (PBKDF2-SHA256, 100,000 KDF iterations, auto-lock), and an MCP server exposing vault operations would need a secure unlock mechanism for automated access — a non-trivial security design decision not yet addressed in any existing wiki page.

### How This Connects — Navigate From Here

> [!abstract] From This Page → Related Knowledge
>
> | Direction | Go To |
> |-----------|-------|
> | **What principle applies?** | [[right-process-for-right-context-the-goldilocks-imperative|Principle — Right Process for Right Context — The Goldilocks Imperative]] |
> | **What is my identity?** | [[project-self-identification-protocol|Project Self-Identification Protocol — The Goldilocks Framework]] |
> | **System map** | [[methodology-system-map|Methodology System Map]] |

## Relationships

- ENABLES: [[openfleet|OpenFleet]]
- RELATES TO: [[aicp|AICP]]
- RELATES TO: [[plane|Plane]]
- RELATES TO: [[claude-code|Claude Code]]
- RELATES TO: [[wiki-ingestion-pipeline|Wiki Ingestion Pipeline]]

## Backlinks

[[openfleet|OpenFleet]]
[[aicp|AICP]]
[[plane|Plane]]
[[claude-code|Claude Code]]
[[wiki-ingestion-pipeline|Wiki Ingestion Pipeline]]
[[polling-vs-event-driven-change-detection|Decision — Polling vs Event-Driven Change Detection]]
[[E002-ecosystem-integration|Ecosystem Integration Interfaces]]
[[four-project-ecosystem|Four-Project Ecosystem]]
[[immune-system-rules|Immune System Rules]]
[[infrastructure-as-code-patterns|Infrastructure as Code Patterns]]
[[openarms|OpenArms]]
[[src-devops-control-plane-readme|Synthesis — devops-control-plane README: Solution Control Plane — Three Interfaces, One Platform]]
[[src-devops-control-plane-architecture|Synthesis — devops-control-plane docs/ARCHITECTURE.md: Layer Model, Three-Layer Touch Rule, Receipt Adapters, and Invariant Infrastructure]]
[[wsl2-development-patterns|WSL2 Development Patterns]]
[[identity-profile|devops-control-plane — Identity Profile]]
