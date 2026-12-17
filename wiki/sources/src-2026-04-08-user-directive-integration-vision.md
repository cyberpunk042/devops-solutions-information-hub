---
title: User Directive — 2026-04-08 — Integration Vision & Service Architecture
type: source-synthesis
domain: methodology
status: synthesized
confidence: high
created: 2026-04-08
updated: 2026-12-11
sources:
  - id: 2026-04-08-user-directive-integration-vision
    type: note
    file: raw/notes/2026-04-08-user-directive-integration-vision.md
tags:
  - integration-vision
  - mcp-servers
  - service-architecture
  - obsidian
  - notebooklm
  - operator-directive
---

> [!abstract] Summary
> This operator directive from 2026-04-08 establishes the **Integration Vision & Service Architecture** — the requirement to expose wiki operations, NotebookLM operations, and Obsidian operations as MCP tools so that Claude Code can use the wiki natively in any conversation. The directive mandates that the entrypoint for this project evolve from CLI tools to services, with bidirectional sync between NotebookLM, Obsidian, and the wiki.

> [!info] Reference Card
> - **Directive Date:** 2026-04-08
> - **Type:** Service Architecture & MCP Integration
> - **Scope:** devops-solutions-research-wiki + Obsidian + NotebookLM
> - **Core Goal:** MCP servers for Wiki/NotebookLM/Obsidian operations, accessible via Claude Code
> - **Entrypoint Evolution:** CLI tools → services with bidirectional sync
> - **Quality Gate:** System must resume mission naturally without manual "where did we leave off?" intervention

## Summary

The directive establishes two complementary requirements:

### 1. MCP Servers as New Entrypoints

The directive requires exposing operations as MCP tools so Claude Code can use the wiki natively:

- **Wiki operations as MCP tools:** ingest, query, lint, export, stats
- **NotebookLM operations as MCP tools:** push, query, create notebook
- **Obsidian operations as MCP tools:** sync, detect changes, manage vault

These MCPs allow Claude Code to use the wiki natively in any conversation.

### 2. Service Architecture Evolution

The directive states the entrypoint will evolve and there will probably be a service or two. Key considerations:

- **WSL ↔ Windows rsync** — bidirectional sync between development environments
- **Change detection** — detect when the user adds a note in NotebookLM or Obsidian
- **Service orchestration** — manage and follow orchestrations

The directive emphasizes: *"everything I talked about that are in the notes we will need to address."*

## Key Insights

> [!tip] MCP as native interface
> MCP servers are the preferred interface for agent-to-wiki communication. Claude Code should access the wiki via MCP tools, not via CLI scripts.

> [!tip] Bidirectional sync is required
> The system must detect changes in external tools (NotebookLM, Obsidian) and propagate them to the wiki, and vice versa. Unidirectional sync is insufficient.

> [!warning] Quality gate: self-resuming system
> If human judgment is needed to restart the system ("where did we leave off?"), the system is incomplete. The wiki must be complete enough that any new session can resume the mission naturally.

## Deep Analysis

### 1. MCP Servers — The Agent-Wiki Interface

The directive envisions MCP servers as the primary interface between Claude Code and the wiki. Each domain has a set of required tools:

- **Wiki operations:** ingest (add raw material), query (search), lint (validate), export (to other systems), stats (metrics)
- **NotebookLM operations:** push (sync to wiki), query (search within NotebookLM), create notebook (scaffold a new notebook)
- **Obsidian operations:** sync (bidirectional), detect changes (watch vault), manage vault (organize notes)

Each MCP server must expose a stable, well-documented interface that Claude Code can use in any conversation.

### 2. Service Architecture — From CLI to Services

The directive explicitly states the entrypoint will evolve. The current CLI tools (e.g., `wiki-cli`, `notebooklm-cli`) will be replaced by services:

- **Service boundaries:** One or two services to manage the integration
- **WSL ↔ Windows rsync:** Bidirectional sync between development environments
- **Change detection:** Real-time detection of user activity in NotebookLM/Obsidian

The directive states: *"there will probably be a service or even two considering the optional wsl <-> windows rsync I talked about which we also need to do."*

### 3. Orchestrations and Follows

The directive emphasizes managing and following orchestrations:

- **Trigger orchestrations:** When a note is added in NotebookLM, trigger the ingestion pipeline
- **Manage orchestrations:** Coordinate multiple services (Wiki, NotebookLM, Obsidian)
- **Follow orchestrations:** Monitor execution, report status, retry on failure

### 4. Quality Gate: Self-Resuming System

The directive states: *"you will be able to sync and detect when I added a note on notebook or did something else and similar thing via obsidian. You will focus on the reasoning and making the right connection and generating the right questions and conclusions and establishing and following the high standards."*

This implies a quality gate: the system must be complete enough that any new session can resume the mission naturally, without manual intervention.

## Implementation Requirements

### 1. MCP Server Implementation

Each MCP server must expose:

- **Ingestion endpoint:** Accept raw material (URLs, notes, files)
- **Query endpoint:** Search across the wiki
- **Lint endpoint:** Validate pages against standards
- **Export endpoint:** Export to other systems (Obsidian, NotebookLM, etc.)
- **Stats endpoint:** Metrics (page count, last sync, etc.)

### 2. Service Architecture

Two services may be required:

- **Wiki integration service:** Manages bidirectional sync with Obsidian/NotebookLM
- **Orchestration service:** Manages triggers, follows, and status reporting

Each service must:

- Detect changes in external tools
- Propagate changes to the wiki
- Report status to operators

### 3. Bidirectional Sync

The system must support:

- **Obsidian → Wiki:** Detect changes, ingest, and update wiki pages
- **Wiki → Obsidian:** Export syntheses, update Obsidian vault
- **NotebookLM → Wiki:** Detect additions, trigger ingestion
- **Wiki → NotebookLM:** Export syntheses, create notebooks

### 4. Orchestration

The system must support:

- **Triggers:** Run pipelines when notes are added
- **Follows:** Monitor pipeline execution
- **Status reporting:** Report completion, errors, retries

## Relationships

- **BUILDS ON:** [[src-2026-04-08-user-directive-ecosystem-connections]] — this directive specifies the architecture; that directive names the tools
- **BUILDS ON:** [[src-2026-04-08-user-directive-every-interface]] — this directive specifies MCP interfaces; that directive specifies CLI/slash/API interfaces
- **ENABLES:** [[src-2026-04-08-user-directive-integration-vision]] — MCP servers enable native agent integration
- **RELATES TO:** [[src-2026-04-08-user-directive-continuous-evolution-loop]] — services enable the continuous loop
- **RELATES TO:** [[src-2026-04-08-user-directive-learning-framework]] — learning framework provides scaffolding for MCP servers
- **SUPERSEDES:** none — this directive establishes the service architecture requirement
- **COMPLEMENTS:** [[src-2026-04-08-user-directive-ingestion-queue]] — ingestion queue is the input to MCP servers

---

*Page synthesized from `raw/notes/2026-04-08-user-directive-integration-vision.md` on 2026-12-11. Source provenance and original verbatim text preserved.*
