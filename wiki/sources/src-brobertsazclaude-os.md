---
title: "Claude OS — AI Memory System for Claude Code"
aliases:
  - "Claude OS — brobertsaz/claude-os"
  - "Claude OS — Give Your AI a Memory"
type: source-synthesis
domain: ecosystem-projects
subdomain: ai-agents
status: synthesized
confidence: high
maturity: seed
priority: P2
created: 2026-12-05
updated: 2026-12-05
last_reviewed: 2026-12-05
sources:
  - id: github-brobertsaz-claude-os
    type: documentation
    url: https://github.com/brobertsaz/claude-os
    file: raw/articles/brobertsazclaude-os.md
    description: "GitHub README — brobertsaz/claude-os v2.5, May 15 2026."
tags:
  - ai-agents
  - memory-system
  - claude-code
  - local-ai
  - ollama
  - mcp
  - ragsystem
  - persistent-context
---

# Claude OS — AI Memory System for Claude Code

**Repo:** https://github.com/brobertsaz/claude-os  
**License:** MIT  
**Python:** 3.11–3.12  
**Provider:** Ollama (local) or OpenAI (cloud)  
**Web UI:** http://localhost:5173  
**MCP Server:** http://localhost:8051  

---

## Summary

**Claude OS is Claude's persistent memory.** It solves the problem where AI assistants forget everything between sessions by:

- Saving insights, patterns, and decisions in natural language via the `remember this:` prompt
- Indexing codebases and documentation with hybrid (structural + semantic) two-phase indexing
- Enabling search across multiple knowledge bases
- Auto-loading context on session start

Result: Every session makes Claude smarter, and patterns compound over time.

---

## Key Insights

- **Persistent knowledge compound over time** — Decisions, patterns, and solutions saved across sessions make Claude progressively smarter
- **Natural language memory reduces cognitive load** — No commands to memorize; "remember this:" triggers automatic storage
- **Hybrid indexing enables immediate productivity** — 30-second structural index lets you code while semantic indexing runs in background
- **Cross-project learning accelerates development** — Patterns from Project A help in Project B
- **100% local architecture ensures privacy** — Knowledge never leaves your machine; 100% offline capable

---

## Core Features

| Feature | Description |
|---|---|
| **Natural Language Memory** | Just say "remember this" — no commands needed; saved to your knowledge base |
| **Session Insights** | Auto-extracts patterns from past conversations |
| **Lightning Indexing** | 10,000 files indexed in ~30 seconds (structural only; semantic optional background) |
| **Skills Library** | 36+ community skills (Anthropic Official + Superpowers), one-click install |
| **Cross-Project Learning** | Patterns from Project A help in Project B |
| **Knowledge Lifecycle** | Dedup, consolidate, archive, health reports |
| **One-Command Setup** | `./setup-claude-os.sh` and you're ready |

---

## Hybrid Indexing System (v2.0+)

### Problem with Traditional Indexing

- **Large projects (10,000+ files):** 3–5 hours to index (full embedding)
- Must complete before Claude can start working
- High resource usage, blocks productive coding

### Solution: Two-Phase Hybrid Indexing

**Phase 1: Structural Index (~30 seconds)**

- Parse files with tree-sitter (no LLM calls!)
- Extract symbols only (classes, functions, signatures)
- Build dependency graph and PageRank importance scoring
- Ready to code immediately!

**Phase 2: Semantic Index (optional, background)**

- Selective embedding (top 20% most important files)
- Full embedding for documentation
- Runs in background while you code

### Performance Comparison

| Feature | Before | After (Hybrid) |
|---|---|---|
| Large project (10k files) | 3–5 hours | **30 seconds** + 20 min optional |
| Files embedded | 100,000+ chunks | ~20,000 chunks (80% reduction) |
| Start coding | After full index | **Immediately!** |
| Resource usage | High Ollama load | Minimal CPU/memory |
| Query speed | Semantic search only | Instant structural + semantic |

---

## Architecture Overview

Claude OS is built on 5 core pillars:

1. **Real-Time Learning** — Automatically captures insights from conversations via Redis Pub/Sub
2. **Memory MCP** — Persistent memory system with instant recall using natural language
3. **Analyze-Project** — Intelligent codebase indexing with git hooks and tree-sitter
4. **Session Management** — Auto-resume sessions with full context preservation
5. **Semantic Search** — Vector-based code understanding and pattern recognition

**Data Flow:** `Git Commit → 3s indexing → SQLite → MCP → Claude → You`

---

## Installation & Setup

### Prerequisites

- macOS or Linux (Ubuntu, Debian, Fedora, RHEL, Arch)
- Python 3.11 or 3.12 (**NOT 3.13+** due to dependency constraints)
- Git (`git --version`)
- Optional: Node.js 16+, Ollama (local AI) or OpenAI API key

### Quick Installation

```bash
git clone https://github.com/brobertsaz/claude-os.git
cd claude-os
./setup-claude-os.sh          # Interactive installation
./setup-claude-os.sh --demo   # Try the UI without changes
./setup-claude-os.sh --dry-run # Preview what would happen
```

The installer:

1. Choose provider: Local (Ollama) or Cloud (OpenAI)
2. Choose model size: Lite (2GB) or Full (4.7GB)
3. Auto-installs Python, dependencies, MCP server, commands/skills

**What gets installed:**

- ✅ Python virtual environment
- ✅ All dependencies
- ✅ MCP server configuration (port 8051)
- ✅ Commands and skills symlinked to `~/.claude/`
- ✅ Ollama + models (if local provider selected)
- ✅ Redis for caching

### Starting Claude OS

```bash
./start.sh
```

Starts MCP server at `http://localhost:8051`

---

## Quick Start

Initialize any project in under 2 minutes:

1. `cd /path/to/your/project`
2. In Claude Code, run `/claude-os-init`

The command will:

- Ask questions interactively (project name, tech stack, database, etc.)
- Create 4 knowledge bases:
  - `{project}-project_memories` — Claude's memory
  - `{project}-project_profile` — Architecture & standards
  - `{project}-project_index` — Codebase index
  - `{project}-knowledge_docs` — Your documentation
- Ingest documentation and index codebase
- Generate `CLAUDE.md` auto-loaded every session

---

## Commands & Skills

### Available Commands

- `/claude-os-init` — Initialize new project
- `/claude-os-search [query]` — Search memories & docs
- `/claude-os-remember [content]` — Quick save to memories
- `/claude-os-save [title]` — Full-featured save with KB selection
- `/claude-os-list` — List all knowledge bases
- `/claude-os-session [action]` — Manage development sessions
- `/claude-os-triggers` — Manage trigger phrases
- `/claude-os-skills [action]` — Manage skills (list, install, create)
- `/claude-os-lifecycle [action]` — KB health, dedup, consolidate, archive

### Available Skills

**Global Skills (always available):**
- `initialize-project` — Analyze codebase and generate standards
- `memory` — Save and recall information (supports "remember this:", "save to memory", etc.)

**Community Skills (install via `/claude-os-skills`):**
- 36+ skills from Anthropic Official and Superpowers repos
- PDF/XLSX manipulation, frontend design, TDD, debugging, code review, and more

---

## Agent-OS Integration (Optional)

**Agent-OS** is a separate MIT-licensed project that adds spec-driven development workflows with 8 specialized agents:

- `spec-initializer`, `spec-shaper`, `spec-writer`, `tasks-list-creator`
- `implementer`, `implementation-verifier`, `spec-verifier`, `product-planner`

**When to use:**

- Structured feature planning with iterative requirements gathering
- Detailed specifications before coding
- Task breakdowns with clear implementation steps
- Verification workflows to ensure completeness

**Integration:** Claude OS agents search memories and save decisions to project_memories, building knowledge that improves over time.

---

## Real-Time Kanban Board (v2.5+)

When Agent-OS specs are created, Claude OS:

- Parses `tasks.md` and stores tasks in SQLite database
- Displays as Kanban board (auto-syncs within ~3 seconds)
- Tracks progress, time estimates, and dependencies
- Archives completed specs to keep board clean

**Total latency:** ~6 seconds from file save to board update

---

## Knowledge Lifecycle Engine

As knowledge bases grow, the engine keeps them healthy:

- **`/claude-os-lifecycle health [kb_name]`** — Health report with recommendations
- **`/claude-os-lifecycle dedup [kb_name]`** — Scan and merge duplicate documents
- **`/claude-os-lifecycle consolidate [kb_name]`** — LLM-powered document merging
- **`/claude-os-lifecycle archive [kb_name]`** — Find stale docs, archive/restore

---

## Performance

**Native Ollama Setup:**

- Response time: ~40 seconds per query
- GPU acceleration: Full Metal GPU on Apple Silicon
- Memory usage: 8–10GB (models + context)
- CPU usage: 12 cores (M4 Pro)

**Why it's fast:**

- Direct GPU acceleration (no virtualization)
- Efficient vector search in SQLite
- Optimized RAG engine with caching
- Single-file database with minimal overhead

---

## Project Structure

```
claude-os/
├── templates/              # Shared templates (commands, skills, agents)
├── cli/                   # CLI tools
├── app/                    # Backend (SQLite, RAG, lifecycle engine)
├── frontend/              # React/Vite UI (port 5173)
├── mcp_server/           # MCP Server (FastAPI, port 8051)
├── data/                 # SQLite database
├── logs/                 # Service logs
└── install.sh, start.sh  # Service management scripts
```

---

## Relationships

- RELATES TO: [[anthropic-claude-code-claude-code-documentation|Claude Code]]
- RELATES TO: [[mcp-server-design-patterns|MCP Server Design Patterns]]
- RELATES TO: [[local-ai-stack-guide-2026|Local AI Stack Guide 2026]] — Ollama + local inference tier
- RELATES TO: [[persistent-context-in-ai-agents|Persistent Context in AI Agents]] — memory patterns

---

## Backlinks

[[claude-code|Claude Code]]
[[MCP Server Design Patterns]]
[[Local AI Stack Guide 2026]]
[[Persistent Context in AI Agents]]
