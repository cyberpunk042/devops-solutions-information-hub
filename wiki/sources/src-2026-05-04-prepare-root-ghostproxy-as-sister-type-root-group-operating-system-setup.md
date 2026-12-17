---
title: "Operator Directive — 2026-05-04 — Prepare root-ghostproxy as Sister Project"
type: source-synthesis
domain: operations
status: synthesized
confidence: high
maturity: seed
created: 2026-05-04
updated: 2026-12-14
sources:
  - id: 2026-05-04-root-ghostproxy-prep
    type: note
    url: "file://raw/notes/2026-05-04-prepare-root-ghostproxy-as-sister-type-root-group-operating-system-setup.md"
    ingested: 2026-05-04
tags:
  - directive
  - root-ghostproxy
  - sister-project
  - type-root
  - group-operating-system-setup
  - sfif
  - taxonomy-extension
---

# Synthesis: Operator Directive — 2026-05-04 — Prepare root-ghostproxy as Sister Project

## Summary

The operator directive (2026-05-04) calls for preparing the **root-ghostproxy** project to be installed as a sister project of type=`root` and group=`operating-system-setup`. The directive establishes two key taxonomy extensions:

1. **Type = `root`** — a NEW value of the existing Type dimension, for projects that SET UP operating-system or system-level configuration
2. **Group = `operating-system-setup`** — a NEW dimension for clustering projects by purpose-class (configuring/hardening/set up OS/system layers)

The directive explicitly scopes THIS session to WIKI PREPARATION ONLY. The operator states: *"YOU WILL NEED TO ACTUALLY LOOK AT THE /root at SOME POINT BUT WE ARE JUST NOT THERE YET"*. The actual root-ghostproxy build happens in a FUTURE session.

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | **Title** | Prepare root-ghostproxy as Sister Project |
> | **Date** | 2026-05-04 |
> | **Type** | Operator directive note |
> | **File** | `raw/notes/2026-05-04-prepare-root-ghostproxy-as-sister-type-root-group-operating-system-setup.md` |
> | **Ingested** | 2026-05-04 |

## Directive Breakdown

### 1. Project Classification: Type = `root` (NEW VALUE)

> *"WHy root ? since it could have been jfortin install too.. since its an operating system IaC project, even in a user such as jfortin it would remain a root-type project."*

**Definition.** Project of type `root` SETS UP operating-system or system-level configuration via Infrastructure-as-Code. The project's scope is the host OS / harness / shell environment, not application code.

**Scope-not-path.** Type is independent of install user. Same project running under `root` user (homedir `/root`) or `jfortin` user (homedir `/home/jfortin`) is still type=root because what it CONFIGURES is the OS, regardless of which user account runs it.

**Examples in the operator's vocabulary so far:** root-ghostproxy (claude-code + opencode security hardening + IPS modules suricata/polarproxy). Future siblings of the same type could include: container-runtime-setup, network-edge-setup, etc.

### 2. Project Classification: Group = `operating-system-setup` (NEW DIMENSION)

> *"we need to prepare to work on the new root project and make sure we can install to it as a sister project and as a project of type root and group operating-system-setup."*

**Definition.** A `group` clusters projects of the same purpose-class. Operating-system-setup group = projects whose purpose is to configure / harden / set up an operating system or its surrounding system layers (firewall, IPS, daemon scheduling, etc.).

**Distinct from `domain`.** Domain is technology axis (TypeScript, Python, Infrastructure, Knowledge). Group is purpose-class axis (operating-system-setup, ai-agent-platform, agent-orchestration, knowledge-curation, etc.). A project has one domain AND one group; they answer different questions.

### 3. Path Semantics for Root-Type Projects

> *"This repo is structured to be `git init`'d at `$HOME` itself."*

| Install user | Homedir | Repo path |
|---|---|---|
| `root` | `/root` | `/root` (this machine — ghostproxy) |
| `jfortin` | `/home/jfortin` | `/home/jfortin` (`.git` at `/home/jfortin/.git`) |
| any user | `~` | `~` (the homedir itself is the repo root) |

For `sister-projects.yaml`: `path: ~/` is the canonical form (Path.expanduser resolves at runtime per user). Root-type projects sit at `$HOME` directly, not at `$HOME/<projectname>`.

### 4. Two Work Streams for FUTURE Session

> *"we will need to build everything inside of it so that a future session in its context can work properly."*

The directive explicitly separates THIS session (wiki preparation) from the FUTURE session (actual root-ghostproxy build).

**Stream 1 — Second-brain integration (sister hookup)**

Outcome: `tools/setup.py --connect-project /root` (or wherever) succeeds and:

- writes a `research-wiki` MCP entry into root-ghostproxy's `.mcp.json`
- creates `tools/gateway.py` and `tools/view.py` forwarders inside root-ghostproxy
- adds the `## Second Brain Connection` block to root-ghostproxy's AGENTS.md

**Stream 2 — Pure SFIF project base**

Outcome: root-ghostproxy reaches SFIF Foundation cleanly and starts on Infrastructure. Per model-sfif-architecture:

- **Scaffold** (mostly there) — confirm direction, document tech stack, AI-config files
- **Foundation** (mostly there) — single entry point: `install.sh` works. Project is operable.
- **Infrastructure** (NOT there) — tooling, automation, deployment pipeline. Currently install.sh is the only tool.
- **Features** (NOT there) — the actual specialized OS-setup features beyond AI-safety hooks.

### 5. What THIS Session Must Do (Wiki-Side Only)

> *"NOT touching `/root` this session per standing operator directive."*

- [ ] Extend `wiki/config/sister-projects.yaml`: add `type` and `group` fields to schema; add `root-ghostproxy` entry
- [ ] Create `wiki/ecosystem/project_profiles/root-ghostproxy/identity-profile.md` (Goldilocks profile for root-ghostproxy)
- [ ] Extend `wiki/domains/cross-domain/methodology-framework/project-self-identification-protocol.md` with the Group dimension + root Type value
- [ ] Create epic for the future-session work: `wiki/backlog/epics/pre-milestone/root-ghostproxy-sfif-rollout-and-second-brain-integration-2026-05.md`
- [ ] (Optional) concept page for type=root and group=operating-system-setup

## Key Insights

### 1. Type vs Path are independent
The directive clarifies a common confusion: type=root describes what the project CONFIGURES (OS/system), not WHERE it lives (path). A root-type project can be installed under any user account.

### 2. Group vs Domain serve different purposes
Domain = technology axis (Python, TypeScript, Infrastructure). Group = purpose-class axis (operating-system-setup, ai-agent-platform). A project needs both classifications.

### 3. Wiki preparation is distinct from project building
The operator draws a hard line: THIS session does wiki work only. The actual root-ghostproxy build happens in a future session that opens Claude Code IN that repo.

### 4. SFIF as the build lifecycle framework
SFIF is explicitly confirmed as the framework for root-ghostproxy: Scaffold → Foundation → Infrastructure → Features. The directive references SFIF as part of the "Quality" category and the "project-lifecycle" model in methodology.yaml.

### 5. Sister-project protocol must support new taxonomy
The `sister-projects.yaml` schema needs extension to support `type` and `group` fields before root-ghostproxy can be registered.

## What Was Actually Produced vs What Was Asked

| Asked For | What Was Produced | Gap |
|-----------|------------------|-----|
| Extend sister-projects.yaml with type/group | Not done yet | Schema extension needed |
| Create root-ghostproxy identity profile | Not done yet | Project profile page needed |
| Extend methodology-framework with Group dimension | Not done yet | Taxonomy extension needed |
| Create epic for future-session work | Not done yet | Backlog entry needed |
| Touch /root this session | Explicitly NOT asked | Scope correctly limited |

## What Needs to Happen ( THIS Session)

1. **Extend `sister-projects.yaml` schema** to accept `type` (including new value `root`) and `group` (including new value `operating-system-setup`)
2. **Create `wiki/ecosystem/project_profiles/root-ghostproxy/identity-profile.md`** with Goldilocks identity fields
3. **Extend `wiki/domains/cross-domain/methodology-framework/project-self-identification-protocol.md`** with the new Group dimension and Type=root value
4. **Create epic** `wiki/backlog/epics/pre-milestone/root-ghostproxy-sfif-rollout-and-second-brain-integration-2026-05.md` for future-session work
5. **(Optional) Create concept pages** for type=root and group=operating-system-setup

## Relationships

| Related Page | Relationship |
|--------------|--------------|
| [[sister-projects]] | The sister project registry that needs extension |
| [[project-self-identification-protocol]] | The methodology framework that defines project classification |
| [[sfif-architecture]] | The build lifecycle framework for root-ghostproxy |
| [[goldilocks-identity]] | The identity protocol used for project profiles |

## See Also

- [[sister-projects]] — The sister project registry that needs extension
- [[project-self-identification-protocol]] — The methodology framework that defines project classification
- [[sfif-architecture]] — The build lifecycle framework for root-ghostproxy
- [[goldilocks-identity]] — The identity protocol used for project profiles

---

<!-- project: path:/home/jfortin/devops-solutions-information-hub -->
