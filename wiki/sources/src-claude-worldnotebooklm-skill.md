---
title: "Synthesis — notebooklm-skill — NotebookLM Research to Claude Content Pipeline"
aliases:
  - "Synthesis — notebooklm-skill"
  - "notebooklm-skill"
  - "NotebookLM Skill"
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
maturity: seed
created: 2026-12-05
updated: 2026-12-05
sources:
  - id: claude-worldnotebooklm-skill
    type: documentation
    url: https://github.com/claude-world/notebooklm-skill
    author: claude-world
    date: 2026-04-08
    file: raw/articles/claude-worldnotebooklm-skill.md
    description: "notebooklm-skill bridges NotebookLM's research capabilities with Claude's content generation, creating a full pipeline from trending topic discovery → deep research → AI content creation → multi-platform publishing. Built on notebooklm-py v0.3.4 with no OAuth required."
tags:
  - notebooklm
  - claude-code
  - research-pipeline
  - content-generation
  - mcp-server
  - github-claude-world
  - 2026
  - 2026-04-08
---

# Synthesis — notebooklm-skill: NotebookLM Research to Claude Content Pipeline

## Summary

notebooklm-skill is a tool that bridges NotebookLM's research capabilities with Claude's content generation, creating an end-to-end pipeline: **trending topic discovery → NotebookLM deep research → AI content creation → multi-platform publishing**. The tool works as both a Claude Code Skill and a standalone MCP Server. Built on [notebooklm-py](https://pypi.org/project/notebooklm-py/) v0.3.4, it requires no OAuth setup — browser-based Google login is one-time only. Users feed URLs, PDFs, or trending topics; the tool creates a NotebookLM notebook, runs deep research queries, and hands structured findings to Claude for polished output in any format: articles, social posts, newsletters, podcasts, or any platform. The pipeline supports 9 artifact types (audio, video, slides, report, quiz, flashcards, mind map, infographic, data table) and integrates with optional tools like trend-pulse and threads-viral-agent for automated topic discovery and publishing.

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | **Title** | notebooklm-skill |
> | **Source** | claude-world/notebooklm-skill on GitHub |
> | **Ingested** | 2026-04-08 |
> | **Type** | Documentation (README) |
> | **Author** | claude-world |
> | **License** | MIT |
> | **Python dependency** | notebooklm-py v0.3.4 |
> | **Setup** | Browser-based Google login (one-time), no API keys |
> | **Interfaces** | CLI (11 commands), MCP Server (13 tools), Claude Code Skill |
> | **Artifact types** | 9 (audio, video, slides, report, quiz, flashcards, mind map, infographic, data table) |

## Key Insights

### 1. Four-Phase Pipeline Architecture

```
Sources (URLs, PDFs) → NotebookLM → Claude → Artifacts & Platforms
```

| Phase | Description | Tools |
|-------|-------------|-------|
| **Phase 1** | Collect sources (URLs, PDFs, YouTube, RSS, trending topics) | `create`, `add-source` |
| **Phase 2** | NotebookLM deep research | `ask`, `summarize`, `research`, `generate` |
| **Phase 3** | Claude content generation | `notebooklm-pipeline` workflows |
| **Phase 4** | Multi-platform publishing | `threads-viral-agent`, `trend-pulse` |

### 2. Two Usage Modes: Claude Code Skill and MCP Server

| Mode | Best For | Setup | Invocation |
|------|----------|-------|------------|
| **Claude Code Skill** | Claude Code users | Copy `SKILL.md` to `.claude/skills/` | Claude auto-detects when relevant |
| **MCP Server** | Any MCP-compatible client (Cursor, Gemini CLI) | Add to `.mcp.json` | Tools appear in client tool list |

**Requirements**: Both modes require Python 3.10+ and notebooklm-py installation.

### 3. Eleven CLI Commands

| Command | Description |
|---------|-------------|
| `create` | Create a notebook with URL/text sources |
| `list` | List all notebooks |
| `delete` | Delete a notebook |
| `add-source` | Add source (URL, text, file) to existing notebook |
| `ask` | Ask a research question (returns answer + citations) |
| `summarize` | Get notebook summary |
| `generate` | Generate an artifact (9 types, excludes infographic download) |
| `download` | Download a generated artifact |
| `research` | Run deep web research |
| `podcast` | Shortcut for `generate --type audio` (auto-downloads) |
| `qa` | Shortcut for `generate --type quiz` |

### 4. Thirteen MCP Tools

| Tool | Description |
|------|-------------|
| `nlm_create_notebook` | Create notebook with sources |
| `nlm_list` | List all notebooks |
| `nlm_delete` | Delete a notebook |
| `nlm_add_source` | Add source to existing notebook |
| `nlm_ask` | Ask question (returns answer + citations) |
| `nlm_summarize` | Get notebook summary |
| `nlm_generate` | Generate artifact (9 types, excludes infographic download) |
| `nlm_download` | Download generated artifact |
| `nlm_list_sources` | List sources in notebook |
| `nlm_list_artifacts` | List generated artifacts |
| `nlm_research` | Deep web research |
| `nlm_research_pipeline` | Full research pipeline |
| `nlm_trend_research` | Trend → research pipeline |

### 5. Nine Artifact Types

| Artifact | Format | Description |
|----------|--------|-------------|
| **Audio** | M4A | AI-generated podcast discussion |
| **Video** | MP4 | Video summary with visuals |
| **Slides** | PDF / PPTX | Presentation deck |
| **Report** | Markdown | Comprehensive written report |
| **Quiz** | JSON / Markdown / HTML | Multiple-choice assessment |
| **Flashcards** | JSON / Markdown / HTML | Study flashcard deck |
| **Mind map** | JSON | Visual concept map |
| **Infographic** | PNG | Visual data summary (no download) |
| **Data table** | CSV | Structured data extraction |

**Note**: Most artifacts support `--lang` option (e.g., `--lang zh-TW`). Infographic and data table have download limitations.

### 6. Pipeline Workflows (5)

| Workflow | Input | Output | Steps |
|----------|-------|--------|-------|
| `research-to-article` | URLs, text | Article draft JSON | Create notebook → 5 research questions → article draft |
| `research-to-social` | URLs, text | Social post draft | Create notebook → summarize → platform-specific post |
| `trend-to-content` | Geo, count | Content per trend | Fetch trends → create notebooks → research → draft |
| `batch-digest` | RSS URL | Newsletter digest | Fetch RSS → create notebook → digest + Q&A |
| `generate-all` | URLs, text | Audio, video, PDF, etc. | Create notebook → generate all artifacts → download |

### 7. Authentication: Browser-Based Google Login (One-Time)

**Process**:
1. Run `uvx notebooklm login` (or `python3 -m notebooklm login`)
2. Opens Chromium browser, user logs into Google
3. Session saved to `~/.notebooklm/storage_state.json`
4. Subsequent commands read saved session, pure HTTP calls

**Session lifetime**: Weeks. Re-run `login` if authentication errors occur. Clear with `rm -rf ~/.notebooklm`.

## Deep Analysis

### Installation Methods (4)

| Method | Command | Best For |
|--------|---------|----------|
| **uvx** | `uvx notebooklm-skill --help` | Zero install, portable |
| **pip from PyPI** | `pip install notebooklm-skill` | System-wide |
| **Install from source** | `git clone && pip install .` | Development |
| **One-line** | `./install.sh` | Quick setup with Playwright |

### Integration Architecture

```
notebooklm-skill
├── scripts/              CLI tools (notebooklm-py direct)
├── mcp_server/           MCP protocol server
├── SKILL.md              Claude Code skill definition
└── Integrations:
    ├── trend-pulse       Real-time trending topic discovery (7 sources)
    └── threads-viral-agent Auto-publish research-backed social posts
```

### Why This Tool Is Unique

The core value proposition is **end-to-end automation**:
- **NotebookLM** handles research (source ingestion, question answering, insights extraction)
- **Claude** handles content generation (drafting, polishing, formatting)
- **notebooklm-skill** orchestrates both and produces platform-ready artifacts

This is distinct from:
- Manual NotebookLM → copy-paste to Claude (tedious)
- Claude-only research (no deep source analysis)
- Standalone MCP servers (no content generation)

### Pathology: Infographic No Download

The `generate --type infographic` produces an image but **cannot be downloaded**. This is a limitation of NotebookLM's API — the infographic is generated but the download endpoint doesn't return the image file.

## Relationships

- **DERIVES FROM** [[claude-code]] — notebooklm-skill integrates with Claude Code as a Skill
- **DERIVES FROM** [[notebooklm]] — Built on notebooklm-py v0.3.4, depends on NotebookLM API
- **RELATES TO** [[mcp-server]] — Provides MCP-compatible server with 13 tools
- **RELATES TO** [[trend-pulse]] — Optional integration for automated trending topic discovery
- **RELATES TO** [[threads-viral-agent]] — Optional integration for auto-publishing research-backed social posts
- **ENABLES** [[content-generation-pipeline]] — Provides a complete research-to-content pipeline

## Backlinks

[[claude-code]]
[[notebooklm]]
[[mcp-server]]
[[trend-pulse]]
[[threads-viral-agent]]
[[content-generation-pipeline]]

## Source Notes

**Confidence: high** for:
- Architecture and functionality (4 phases, 9 artifacts, 11 CLI commands, 13 MCP tools)
- Installation methods (4 approaches with clear commands)
- Authentication process (browser-based, one-time login, session storage)

**Medium confidence** for forward-looking claims (e.g., "will enable new workflows") — these are author interpretations, not empirically proven facts.

**Context matters**: The tool is specifically designed for **research-to-content workflows** using NotebookLM + Claude. A 9-artifact capability set reflects proficiency on this specific task class, not overall AI generation capability.

The README is comprehensive, with clear installation instructions, usage examples, and architecture diagrams. The pipeline is well-documented with concrete command examples for each workflow.
