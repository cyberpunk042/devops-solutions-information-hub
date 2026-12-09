---
title: "Synthesis — notebooklm-py — Official Documentation"
type: source-synthesis
domain: tools-and-platforms
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-05
updated: 2026-12-05
sources:
  - id: notebooklm-py-official-docs
    type: article
    url: https://github.com/teng-lin/notebooklm-py
    file: raw/articles/notebooklm-py-official-docs.md
    description: "Unofficial Python API and agentic skill for Google NotebookLM providing programmatic access to NotebookLM features via Python, CLI, and AI agents like Claude Code, Codex, and OpenClaw."
    author: teng-lin
    published: 2026-04-08
    ingested: 2026-04-08
tags: [notebooklm, google, python-api, agent-skill, ai-agents, tools-and-platforms, 2026, source-synthesis]
---

# Synthesis — notebooklm-py — Official Documentation

## Summary

**notebooklm-py** is an unofficial Python API and agentic skill for Google NotebookLM that provides full programmatic access to NotebookLM's features—including capabilities not exposed in the web UI—via Python, CLI, and AI agents like Claude Code, Codex, and OpenClaw. The package enables automated notebook management, source ingestion, chat interactions, artifact generation (audio, video, quizzes, flashcards, slide decks, infographics, mind maps), and structured downloads. It integrates with agent ecosystems through skill installation to `~/.claude/skills/notebooklm` and `~/.agents/skills/notebooklm`.

## Key Insights

1. **Comprehensive CLI for ad-hoc tasks** — The `notebooklm` CLI provides full control over NotebookLM operations including authentication, profile management, notebook CRUD, source ingestion (URLs, text, files, web research), chat queries, artifact generation (audio, video, quiz, flashcard, slide deck, infographic, mind map, data table, report), downloads, and utilities like language listing and agent/skill management.

2. **Clean async Python API for automation** — The `NotebookLMClient` provides structured namespaces: `notebooks` (CRUD), `sources` (add/list/delete), `chat` (ask/history), `artifacts` (generate/download with format options), `research` (fast/deep research with polling), `notes` (CRUD), and `sharing` (permissions). This enables programmatic automation in agent workflows.

3. **Web UI gaps closed by API** — The Python API provides capabilities absent from the web UI: batch artifact downloads, structured export formats (JSON/Markdown/HTML for quizzes/flashcards, PPTX for slides, CSV for data tables, PNG for infographics, PDF for reports), individual slide revision with natural language, report template customization, chat-to-note saving, programmatic sharing, and web research with auto-import.

4. **Agent ecosystem integration** — The package installs as a skill to both `~/.claude/skills/notebooklm` and `~/.agents/skills/notebooklm`, making it compatible with Claude Code, Codex, and OpenClaw. Skill distribution via `npx skills add teng-lin/notebooklm-py` enables open ecosystem adoption.

5. **Multi-profile support for complex workflows** — Profile management (`create`, `switch`, `storage_state.json`) enables multiple Google accounts and CI/CD with `NOTEBOOKLM_AUTH_JSON` environment variable support for headless operation.

6. **Async operation handling** — The `--wait` global flag and async wait methods (`source wait <id>`, `wait_for_completion()`) enable synchronous workflows despite asynchronous backend processing. This ensures reliable orchestration in agent chains.

7. **Context-aware global flags** — Flags like `-n/--notebook <id>` and `-p/--profile <name>` allow targeting specific notebooks and profiles without interactive prompts, essential for agent automation where context must be explicit.

8. **MIT licensing and active development** — Under active development (655 commits, v0.3.4 as of March 2026) with 9.5k stars, indicating community adoption and maintenance. MIT license permits modification and integration into proprietary workflows.

## Key Features

### CLI Interface

The package provides a comprehensive CLI for interacting with NotebookLM:

**Authentication & Profile:**
- `notebooklm login` — Google OAuth via browser
- `notebooklm login --browser msedge` — Edge SSO support
- `notebooklm auth check [--test]` — Diagnostic auth check
- `notebooklm profile create <name>, profile switch <name>` — Multi-profile support

**Notebooks:**
- `notebooklm list, create "<title>", use <id>, delete <id>, rename <id> "<title>"`
- `notebooklm metadata --json` — Export metadata as JSON

**Sources:**
- `notebooklm source add <url|path|text>` — Add content from various inputs
- `notebooklm source list, source wait <id> [--timeout], source delete <id>, source fulltext <id>`
- `notebooklm source add-research "<query>"` — Web research with auto-import

**Chat:**
- `notebooklm ask "<question>" [--json] [-s <source_id>] [--save-as-note]`

**Generation (Artifacts):**
- Audio: `notebooklm generate audio [--wait]` (4 formats, 3 lengths, 50+ languages)
- Video: `notebooklm generate video [--style <style>] [--wait]` (3 formats, 9 styles)
- Cinematic video: `notebooklm generate cinematic-video "<instructions>" [--wait]`
- Quiz: `notebooklm generate quiz [--difficulty <level>] [--wait]`
- Flashcards: `notebooklm generate flashcards [--quantity <n>] [--wait]`
- Slide deck: `notebooklm generate slide-deck [--wait]`
- Infographic: `notebooklm generate infographic [--orientation <o>] [--wait]`
- Mind map: `notebooklm generate mind-map [--wait]`
- Data table: `notebooklm generate data-table "<description>" [--wait]`
- Report: `notebooklm generate report [--wait]`

**Downloads:**
- All artifact types downloadable with format options (JSON, Markdown, HTML, PDF, PPTX, PNG, CSV)

**Utilities:**
- `notebooklm language list` — 50+ supported languages
- `notebooklm agent show codex|claude` — Agent integration info
- `notebooklm skill install, skill status` — Skill management

### Python API

The package exposes a clean async Python API:

**Client:**
- `NotebookLMClient` — Main async client
- `NotebookLMClient.from_storage()` — Initialize from local credentials

**Namespaces:**
- `client.notebooks` — Create, list, get, rename, delete notebooks
- `client.sources` — `add_url`, `add_text`, `add_file`, `list`, `delete`
- `client.chat` — `ask`, `get_history`
- `client.artifacts` — `generate_*`, `download_*`, `wait_for_completion`
- `client.research` — `start_fast_research`, `start_deep_research`, `poll_status`
- `client.notes` — Create, list, delete notes
- `client.sharing` — Manage permissions and links

### Features Beyond Web UI

The Python API provides capabilities not available in the web UI:

- Batch artifact downloads
- Structured quiz/flashcard export (JSON, Markdown, HTML)
- Mind map JSON extraction
- Data table CSV export
- Slide deck PPTX format
- Individual slide revision with natural language
- Report template customization
- Save chat to notebook notes
- Programmatic sharing
- Web research with auto-import

### Agent Integration

- `notebooklm skill install` — Installs to `~/.claude/skills/notebooklm` and `~/.agents/skills/notebooklm`
- `npx skills add teng-lin/notebooklm-py` — Via open skills ecosystem
- Compatible with Claude Code, Codex, OpenClaw

## Requirements

- Python 3.10+
- Tested on macOS, Linux, Windows
- Browser required for initial authentication

## Installation

```bash
pip install notebooklm-py
pip install "notebooklm-py[browser]"
playwright install chromium
```

## Authentication

- `notebooklm login` — Opens browser for Google OAuth
- `notebooklm login --browser msedge` — Edge for SSO orgs
- `notebooklm auth check --test` — Diagnose auth issues
- Credentials stored at `~/.notebooklm/profiles/default/storage_state.json`
- Environment variable: `NOTEBOOKLM_AUTH_JSON` for CI/CD

## Global Flags

- `-n/--notebook <id>` — Target notebook
- `-p/--profile <name>` — Profile name
- `--storage <path>` — Custom storage path
- `--retry` — Retry on failure
- `--wait` — Wait for async operations

## Stats (as of 2026-04)

- 9.5k GitHub stars
- 1.2k forks
- 655 commits
- MIT licensed
- v0.3.4 latest (March 2026)

## Relationships

- **ENABLES** [[google-notebooklm|Google NotebookLM]] — Programmatic access to NotebookLM via Python API and CLI
- **ENABLES** [[ai-agent-automation|AI Agent Automation]] — Agent skill installation enables automated notebook workflows in agent ecosystems
- **SOURCES** [[tools-and-platforms]] — Key tool for NotebookLM integration
- **RELATED** [[claude-code|Claude Code]] — Supported agent platform for skill integration
- **RELATED** [[openclaw|OpenClaw]] — Supported agent platform for skill integration

## Implementation Guidance

Users should:

1. Install dependencies and authenticate with `notebooklm login`
2. Configure profile(s) for multi-account scenarios
3. Use the Python API for programmatic automation or CLI for ad-hoc tasks
4. Leverage structured export formats (JSON, Markdown, HTML, PPTX, CSV) for integration into other workflows
5. Use web research with auto-import for research-driven note creation
6. Organize knowledge bases by project with dedicated notebooks

## References

- Original repository: https://github.com/teng-lin/notebooklm-py
- Author: teng-lin
- License: MIT
