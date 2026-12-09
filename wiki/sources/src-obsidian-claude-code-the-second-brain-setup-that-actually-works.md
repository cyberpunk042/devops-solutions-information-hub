---
title: "Synthesis — Obsidian + Claude Code: The Second Brain Setup That Actually Works"
aliases:
  - "Obsidian + Claude Code: The Second Brain Setup That Actually Works"
  - "Obsidian Second Brain Workflow"
  - "Claude Code Obsidian Integration"
type: source-synthesis
domain: knowledge-management
status: synthesized
confidence: high
created: "2026-12-09"
updated: "2026-12-09"
sources:
  - id: raw-transcript-obsidian-claude-second-brain
    type: transcript
    file: raw/transcripts/obsidian-claude-code-the-second-brain-setup-that-actually-works.txt
    description: "YouTube transcript demonstrating how to build a second brain using Obsidian and Claude Code with GitHub sync."
tags:
  - obsidian
  - claude-code
  - second-brain
  - knowledge-management
  - github-sync
  - obsidian-git-plugin
  - knowledge-workflow
---

# Synthesis — Obsidian + Claude Code: The Second Brain Setup That Actually Works

## Summary

This source-synthesis captures the transcript of a YouTube video demonstrating how to build a functional "second brain" using Obsidian and Claude Code (CLCO). The workflow centers on using Obsidian for local note management with GitHub as a free cloud sync and version control layer, while Claude Code acts as an AI assistant that can query and act upon notes via Obsidian CLI skills.

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | **Title** | Obsidian + Claude Code: The Second Brain Setup That Actually Works |
> | **Type** | YouTube transcript |
> | **URL** | https://www.youtube.com/watch?v=Y2rpFa43jTo |
> | **Ingested** | 2026-04-08 |
> | **Author** | Eric Tech (channel) |
> | **Key insight** | Obsidian + Claude Code + GitHub sync creates a scalable second-brain workflow |

## Key Insights

### 1. GitHub Repository Provides Free Cloud Sync and Version Control

- Obsidian vault files live in a locally cloned GitHub repository folder.
- Changes are automatically tracked via git and synced to GitHub for backup.
- The repository can be made private to keep personal notes secure.
- GitHub Desktop is recommended for users unfamiliar with the terminal.

### 2. Obsidian CLI Enables External Tool Integration

- The Obsidian CLI must be enabled in Settings → General → CLI.
- This allows Claude Code (or other tools) to interact with the Obsidian vault programmatically.
- CLI access is required for the Obsidian skill to function.

### 3. Auto-Commit Plugin Eliminates Manual Git Operations

- Install the **Git** plugin from Obsidian community plugins.
- Enable **Auto commit and sync after stopping file edits** (interval configurable, e.g., 1 minute).
- Enable **Pull on startup** to sync changes when switching devices.
- This creates a fully automated sync pipeline without manual git commands.

### 4. Obsidian Skills Extend Claude Code Capabilities

- The Obsidian skill provides CLI wrappers for Obsidian operations.
- Claude Code can query, create, and modify notes using natural language.
- Skills are installed via marketplace or MPX.

### 5. Practical Use Case: Automated Project Onboarding

The video demonstrates a skill called **onboard projects** that ingests external data and structures it within Obsidian:

- **Inputs**: Gmail labels, local files (PDFs, contracts), pasted text/screenshot.
- **Outputs**:
  - `project-name/overview.md` — project profile and scope
  - `project-name/conversation-log.md` — chronological conversation summary
  - `project-name/docs/` — static documents (NDAs, agreements)
  - `project-name/project-base.base` — dashboard table of all projects
- **Automation**: Uses Obsidian CLI skills (markdown, JSON canvas, etc.) to process and route data.

### 6. Claude Code Acts as an AI Brain Assistant

- Once the vault is structured, Claude Code can query it to produce:
  - Status updates for projects
  - Action item summaries
  - Draft email responses
- Claude Code + Obsidian creates an AI-powered personal knowledge management system.

## Relationships

- [[Obsidian]] — local note-taking application used as the vault
- [[Claude-Code]] — AI assistant that queries and acts upon notes
- [[GitHub-Sync]] — version control and cloud backup layer
- [[Knowledge-Management]] — broader domain of organizing personal knowledge
- [[Second-Brain]] — workflow pattern this synthesis formalizes
- [[Obsidian-Git-Plugin]] — auto-commit plugin enabling seamless sync
