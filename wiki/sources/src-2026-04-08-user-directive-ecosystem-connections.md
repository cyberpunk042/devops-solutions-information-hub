---
title: User Directive — 2026-04-08 — Ecosystem Connections & Automation Vision
type: source-synthesis
domain: methodology
status: synthesized
confidence: high
created: 2026-04-08
updated: 2026-12-07
sources:
  - id: 2026-04-08-user-directive-ecosystem-connections
    type: note
    file: raw/notes/2026-04-08-user-directive-ecosystem-connections.md
tags:
  - ecosystem-integration
  - automation-vision
  - operator-directive
  - multi-project
---

> [!abstract] Summary
> This operator directive from 2026-04-08 establishes the **Ecosystem Connections & Automation Vision** — the foundational requirement that the devops-solutions-research-wiki must integrate with the operator's actual toolchain (Claude Code, LocalAI, OpenClaw, OpenArms, Mission Control, LightRAG, Plane, openfleet) and provide automated pipelines for research, ingestion, and orchestration. The directive explicitly rejects building a siloed wiki and mandates bidirectional integration with every tool the operator uses.

> [!info] Reference Card
> - **Directive Date:** 2026-04-08
> - **Type:** Ecosystem Integration Vision
> - **Scope:** devops-solutions-research-wiki + all sister projects
> - **Core Goal:** Wiki must integrate with operator's actual toolchain, not replace it
> - **Pipeline Goal:** Automate research → ingestion → processing → synthesis → orchestration
> - **Anti-Pattern:** Siloed wiki (useless if it doesn't talk to the tools the operator already uses)

## Summary

The directive establishes two complementary requirements:

### 1. Ecosystem Documentation — Document the Actual Toolchain

The wiki must document the user's **actual** toolchain, not a theoretical ideal:
- **Claude Code** — features, commands, hooks, plugins, MCP integration
- **LocalAI** — backends, models, routing, RAG, inference stack
- **OpenClaw + OpenArms + Mission Control** — agent framework ecosystem
- **LightRAG** — graph database, entity extraction, query modes
- **Plane** — project management, task tracking
- **openfleet** — 10-agent workforce orchestration
- Each tool deserves its own set of wiki pages documenting how it fits into the operator's actual workflow

Sources: local project files (`../openfleet/`, `../devops-expert-local-ai/`, etc.) + online documentation

### 2. Pipeline Automation — Automate the Full Research-to-Orchestration Flow

The system must support automated pipelines for:
- **Research lists** — submit URLs, topics, local paths to process
- **Multiple pipelines** — support sequencing, chaining, grouping, tree operations
- **Offload repetitive tasks** — encapsulate operations, always move toward targets
- **Progressive offloading** — move mechanical work from human to system

## Deep Analysis

### 1. Ecosystem Integration Is Non-Negotiable

The directive states: *"lets make connections with things we use too"* — this is not optional. The wiki must:
- **Document** how each tool fits into the operator's workflow
- **Integrate** via CLI, MCP, API, or file export so sister projects can consume wiki knowledge
- **Reflect** the operator's actual stack (Claude Code, LocalAI, LightRAG, Plane, etc.)

A wiki that exists in isolation is useless. The value is in the connections.

### 2. Pipeline Types Required

The directive enumerates several pipeline capabilities:
- **Sequencing** — run steps A → B → C in order
- **Chaining** — output of A feeds input of B, etc.
- **Grouping** — batch operations across multiple sources
- **Tree operations** — parallel branches that merge into synthesis

Example pipeline:
```
[research list] → [ingest URLs] → [cross-reference] → [synthesis] → [sync to Obsidian]
```

### 3. Multi-Project Workflows

The directive names several sister projects that must integrate:
- **openfleet** — consume wiki knowledge for agent orchestration
- **devops-control-plane** — consume wiki knowledge for routing decisions
- **AICP** — consume wiki knowledge for backend selection
- **OpenArms** — consume wiki knowledge for harness engineering

Each project should have a per-project export profile (see `wiki/config/export-profiles.yaml`) so it can consume knowledge via its preferred interface.

### 4. Automation Target

The directive explicitly states:
> *"we need to automate what can be automated and group them and make sequence / chain and group call / trees operations in order to always move toward the targets and offload as much as possible the repeatitive task or even enhance or encapsulate one."*

This is the **automation target**: move repetitive, mechanical work from human to system. The system should:
- Detect when the operator adds a note in NotebookLM → ingest automatically
- Detect when the operator edits in Obsidian → process changes automatically
- Run distillation chain automatically when new syntheses land
- Rebuild relationships graph automatically when pages change

## Key Insights

> [!tip] Integration over isolation
> A wiki that doesn't integrate with the operator's actual toolchain is a documentation exercise, not a system. The value is in the connections.

> [!tip] Pipeline-first mindset
> Every operation should be designed as a pipeline step that can be sequenced, chained, grouped, or run in parallel. This enables automation.

> [!warning] Anti-pattern: siloed wiki
> If the operator must manually copy/paste wiki content into Obsidian/NotebookLM/Plane, the system is broken. Integration is automatic or it's not.

## Implementation Requirements

### 1. Ecosystem Documentation

The wiki must have pages documenting:
- How each tool fits into the workflow (Claude Code, LocalAI, LightRAG, Plane, etc.)
- How wiki knowledge flows INTO each tool (export profiles)
- How each tool feeds INTO the wiki (ingestion endpoints)

### 2. Pipeline Infrastructure

The `tools/pipeline.py` must support:
- Pipeline definition (YAML or Python DSL)
- Pipeline execution (CLI, skill, MCP tool)
- Pipeline status tracking
- Pipeline retry on failure

### 3. Export Profiles

Per-project export profiles (`wiki/config/export-profiles.yaml`) must exist for:
- **openfleet** — markdown format, agent-ready synthesis
- **devops-control-plane** — YAML, routing rules
- **AICP** — YAML, backend/model configs
- **OpenArms** — YAML, harness specs
- **Obsidian** — markdown, vault-ready
- **NotebookLM** — markdown, notebook-ready

### 4. Bidirectional Sync

Services must detect changes in external tools:
- Obsidian vault changes → trigger wiki sync
- NotebookLM additions → trigger ingestion
- Plane task updates → trigger wiki status sync

## Relationships

- **BUILDS ON:** [[src-2026-04-08-user-directive-integration-vision]] — this directive is the high-level vision; that directive specifies the architecture (services, MCP, bidirectional sync)
- **BUILDS ON:** [[src-2026-04-08-user-directive-every-interface]] — this directive names the tools; that directive specifies the interface requirements (CLI, MCP, slash command)
- **ENABLES:** [[src-openfleet-docs-architecture]] — openfleet can consume wiki knowledge via export profiles
- **ENABLES:** [[src-devops-control-plane-docs-architecture]] — devops-control-plane can consume wiki knowledge via export profiles
- **RELATES TO:** [[src-openarms-readme]] — OpenArms harnesses can use wiki knowledge for strategy selection
- **RELATES TO:** [[src-aicp-cli-ai-control-platform-command-line-interface]] — AICP CLI consumes wiki knowledge for routing decisions
- **SUPERSEDES:** none — this directive establishes the ecosystem integration requirement
- **COMPLEMENTS:** [[src-2026-04-08-user-directive-learning-framework]] — learning framework provides the scaffolding for pipeline automation

---

*Page synthesized from `raw/notes/2026-04-08-user-directive-ecosystem-connections.md` on 2026-12-07. Source provenance and original verbatim text preserved.*
