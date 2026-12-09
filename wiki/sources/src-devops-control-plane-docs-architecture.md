---
title: "Synthesis — DevOps Control Plane — Architecture Overview"
type: source-synthesis
domain: devops
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-05
updated: 2026-12-05
sources:
  - id: devops-control-plane-docs-architecture
    type: documentation
    url: "https://github.com/cyberpunk042/devops-control-plane"
    file: raw/articles/devops-control-plane-docs-architecture.md
    description: "DevOps Control Plane ARCHITECTURE.md — five-layer model (Interfaces, Core Domain, Policy, Adapters, Invariant Infrastructure), data flow cycle (load→detect→plan→execute→persist→audit), directory layout (src/core, src/adapters, src/ui/web), Pydantic models, adapter pattern, AES-256-GCM vault, Flask SPA with 9 tabs, Python 3.12 stack."
    author: ""
    published: 2026-04-08
    ingested: 2026-04-08
tags:
  - devops-control-plane
  - architecture
  - software-engineering
  - python
  - flask
  - pydantic
  - aes-256-gcm
  - adapter-pattern
  - cli
  - web-admin
---

# Synthesis — DevOps Control Plane — Architecture Overview

## Summary

DevOps Control Plane is a unified orchestrator for heterogeneous devops toolchains (shell, Docker, Kubernetes, Terraform, Git, DNS, etc.). Its architecture emphasizes domain purity, adapter-based extensibility, and invariant infrastructure (security, observability, persistence). Key characteristics:

- **Five-layer model**: Interfaces (thin), Core Domain (pure), Policy (data), Adapters (pluggable), Invariant Infrastructure (security, observability, persistence)
- **Three-Layer Touch Rule**: A single feature should touch at most two layers; if it touches three or more, the design is wrong and must be refactored
- **Engine cycle**: load → detect → plan → execute → persist → audit (audit ledger always written)
- **Adapter pattern**: Receipts, not exceptions; mock mode; capability reporting
- **AES-256-GCM vault**: PBKDF2-SHA256 (100,000 KDF iterations), secure delete, auto-lock, rate limiting
- **Flask SPA web admin**: 9 tabs with Jinja2 partials + JS subdirectories, no business logic in frontend

> [!info] Source Reference
> | Attribute | Value |
> |-----------|-------|
> | Source | DevOps Control Plane ARCHITECTURE.md |
> | URL | `https://github.com/cyberpunk042/devops-control-plane` |
> | Type | Official documentation |
> | Date | Ingested 2026-04-08 |
> | Key claim | Domain-pure orchestrator with adapter-based extensibility and invariant infrastructure |

## Key Insights

**1. Layer Model enforces architectural discipline.**

The system is partitioned into five conceptual layers: Interfaces (CLI/TUI/Web), Core Domain (pure), Policy (YAML), Adapters (pluggable), Invariant Infrastructure. The Three-Layer Touch Rule forces clean abstractions.

**2. Engine cycle ensures auditability and state consistency.**

Every operation follows: load → detect → plan → execute → persist → audit. The audit ledger (`ledger.ndjson`) is append-only and always written, regardless of success or failure.

**3. Adapters translate domain intent into side effects.**

Key properties: Receipts (not exceptions), mock mode (`AdapterRegistry(mock_mode=True)`), capability reporting. This enables testability and runtime adapter swapping.

**4. Web Admin is a Flask-based SPA with 9 tabs.**

Each tab has a Jinja2 partial (HTML structure) + a JavaScript subdirectory (logic). All business logic resides server-side; the frontend only orchestrates UI and calls API endpoints.

**5. Invariant Infrastructure is decoupled from domain logic.**

- Reliability: Circuit breaker (CLOSED→OPEN→HALF_OPEN), retry queue (persistent, exponential backoff)
- Security: AES-256-GCM, PBKDF2-SHA256 (100,000 iterations), secure delete (3-pass), auto-lock, rate limiting
- Observability: Structured logging, health checks, metrics
- Persistence: State file (`.state/current.json`), audit ledger (`.state/audit.ndjson`)

## Directory Layout

```
devops-control-plane/
├── manage.sh                         # TUI entrypoint
├── project.yml                       # Project identity + module declarations
├── pyproject.toml                    # Python package config
├── Makefile                          # Dev shortcuts
│
├── src/
│   ├── main.py                       # CLI entrypoint (Click)
│   │
│   ├── core/                         # Pure domain logic — no shell, no IO
│   │   ├── models/                   # Pydantic data models
│   │   │   ├── project.py, module.py, stack.py, action.py, receipt.py, state.py, template.py
│   │   ├── config/                   # YAML loaders
│   │   │   └── loader.py
│   │   ├── services/                 # Business logic (29 domain packages)
│   │   │   ├── artifacts/, audit/, backup/, changelog/, chat/, ci/, content/
│   │   │   ├── devops/, dns/, docker/, docs_svc/, env/, generators/, git/
│   │   │   ├── k8s/, ledger/, metrics/, packages_svc/, pages/, pages_builders/
│   │   │   ├── quality/, secrets/, security/, terraform/, testing/, tool_install/
│   │   │   ├── trace/, vault/, wizard/, detection.py
│   │   ├── engine/                   # Execution loop (runner.py)
│   │   ├── use_cases/                # High-level entry points (config_check, detect, run, status)
│   │   ├── reliability/              # Circuit breaker, retry queue
│   │   ├── observability/            # Health checks, metrics
│   │   ├── persistence/              # State file, audit ledger
│   │   └── security/                 # Vault passphrase management
│   │
│   ├── adapters/                     # Tool bindings (pluggable)
│   │   ├── base.py, registry.py, mock.py
│   │   ├── shell/, vcs/, containers/, languages/
│   │
│   └── ui/
│       ├── cli/                      # Click CLI commands (19 domain packages)
│       │   ├── audit/, backup/, ci/, content/, dns/, docker/, docs/, git/, infra/, k8s/
│       │   ├── metrics/, packages/, pages/, quality/, secrets/, security/, terraform/, testing/, vault/
│       └── web/                      # Flask web admin (31 blueprint packages)
│           ├── server.py, helpers.py
│           ├── routes/               # 31 Flask blueprint packages (api, vault, secrets, content, chat, audit, etc.)
│           ├── static/css/admin.css  # Dark-mode CSS
│           └── templates/            # Jinja2 templates
│               ├── dashboard.html    # Master SPA template
│               ├── partials/         # HTML structure (9 tab partials)
│               └── scripts/          # JS logic (11 subdirectories)
│
├── stacks/                           # Technology definitions (20 stacks)
│   ├── python/, node/, docker-compose/, ...
├── .state/                           # Generated state (current.json, audit.ndjson)
├── tests/                            # pytest suite (40+ test files)
├── docs/                             # Documentation
└── .pages/                           # Pages build workspace (gitignored)
```

## Core Components

### Models (Pydantic v2)

| Model | Purpose |
|-------|---------|
| `Project` | Name, description, repository, modules, environments |
| `Module` | Name, path, domain, stack |
| `Stack` | Name, detection rules, capabilities |
| `Action` | Capability + adapter + module (what to do) |
| `Receipt` | Result of an action (success/failure/skip + output) |
| `ProjectState` | Root aggregate: detected modules, versions, last operation |

### Adapters (`src/adapters/`)

Key properties:
- **Receipts, not exceptions** — `execute()` always returns a Receipt
- **Mock mode** — `AdapterRegistry(mock_mode=True)` swaps all adapters to mocks
- **Capability reporting** — adapters declare what they can do

### Web Admin (Flask SPA)

A single-page app with **9 tabs**, each with a Jinja2 partial (HTML) + a JavaScript subdirectory (logic):

| Tab | Partial | Script Directory |
|-----|---------|-----------------|
| 📊 Dashboard | `_tab_dashboard.html` | `scripts/_dashboard.html` |
| 🧙 Setup | `_tab_wizard.html` | `scripts/wizard/` |
| 🔐 Secrets | `_tab_secrets.html` | `scripts/secrets/` |
| ⚡ Commands | `_tab_commands.html` | `scripts/_commands.html` |
| 📁 Content | `_tab_content.html` | `scripts/content/` (17 files) |
| 🔌 Integrations | `_tab_integrations.html` | `scripts/integrations/` |
| 🛠 DevOps | `_tab_devops.html` | `scripts/devops/` |
| 🔍 Audit | `_tab_audit.html` | `scripts/audit/` |
| 🐛 Debugging | `_tab_debugging.html` | `scripts/_debugging.html` |

### Reliability (`src/core/reliability/`)
- Circuit breaker (CLOSED → OPEN → HALF_OPEN) per adapter
- Retry queue (persistent, exponential backoff, max retries)

### Security (`src/core/services/vault/`)
- **AES-256-GCM** encryption with **PBKDF2-SHA256** key derivation
- **100,000 KDF iterations** (600,000 for portable exports)
- Secure delete (3-pass random overwrite)
- Auto-lock (timer-based re-encryption after inactivity)
- Rate limiting on failed passphrase attempts

### Observability
- Structured logging
- Health checks + metrics endpoints

### Persistence
- State file (`.state/current.json`) — disposable snapshot
- Audit ledger (`.state/audit.ndjson`) — append-only operation log

## Technology Stack

| Component | Technology |
|-----------|-----------|
| Language | Python 3.12 |
| CLI | Click |
| Web | Flask + Jinja2 |
| Models | Pydantic v2 |
| Encryption | `cryptography` (AES-256-GCM) |
| Lint | Ruff |
| Type check | mypy |
| Tests | pytest |
| CI | GitHub Actions |

## See Also

- [[devops-control-plane-docs-design|Design.md]]
- [[devops-control-plane-docs-adapters|Adapters.md]]
- [[devops-control-plane-docs-stacks|Stacks.md]]
- [[devops-control-plane-docs-web-admin|Web Admin.md]]
- [[devops-control-plane-docs-pages|Pages.md]]
- [[devops-control-plane-docs-vault|Vault.md]]

## Relationships

- **PROVIDES** [[devops-control-plane|DevOps Control Plane]] — Unified orchestrator for heterogeneous devops toolchains
- **RELATES TO** [[structured-prompt-driven-development-spdd|Synthesis — Structured-Prompt-Driven Development (SPDD)]] — Engineering method for governed AI-assisted delivery
- **RELATES TO** [[devops-expert-local-ai-agents|Synthesis — DevOps Expert — Local AI Agents]] — Agent pattern for devops orchestration
- **RELATES TO** [[devops-expert-local-ai-claude|Synthesis — DevOps Expert — Local AI Claude]] — Claude-focused devops guidance
- **RELATES TO** [[devops-expert-local-ai-readme|Synthesis — DevOps Expert — Local AI Readme]] — Overview of devops expert local AI system

## Backlinks

[[devops-control-plane|DevOps Control Plane]]
[[structured-prompt-driven-development-spdd|Synthesis — Structured-Prompt-Driven Development (SPDD)]]
[[devops-expert-local-ai-agents|Synthesis — DevOps Expert — Local AI Agents]]
[[devops-expert-local-ai-claude|Synthesis — DevOps Expert — Local AI Claude]]
[[devops-expert-local-ai-readme|Synthesis — DevOps Expert — Local AI Readme]]
