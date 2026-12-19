---
title: "Synthesis — Claude OS Repository Capture (brobertsaz/claude-os, v2.5): Full-Repo Documentation Corpus — Hybrid Indexing Design, Real-Time Learning, Knowledge Lifecycle, Agent-OS Integration, Session Management, and Skills Library"
aliases:
  - "Synthesis — Claude OS Repository Capture"
  - "Claude OS — brobertsaz GitHub Repo Documentation Synthesis"
type: source-synthesis
domain: tools-and-platforms
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-19
updated: 2026-12-19
sources:
  - id: brobertsazclaude-os-github-repo
    type: repository
    url: https://github.com/brobertsaz/claude-os
    file: raw/articles/brobertsazclaude-os.md
    title: "brobertsaz/claude-os — full repository capture (README + 28 embedded docs: CLAUDE.md template, API reference, hybrid-indexing design, real-time-learning guide, self-learning system, backup/restore, hooks, session guides, Kanban guide, skills guide, WHAT_IS_CLAUDE_OS, agent templates)"
    description: "Complete GitHub repo capture of Claude OS v2.5 (Feb 2026): persistent-memory + hybrid-indexing 'operating system' for Claude Code. Adds the v2.x feature set over the article-derived synthesis: cross-KB search, inline health checks during search, 4-field session state, leaner 128-line CLAUDE.md template, knowledge lifecycle engine (dedup/consolidate/archive/health), real-time learning via Redis pub/sub + RQ workers with 10 trigger patterns at 75-95% confidence, tree-sitter structural indexing with PageRank personalization and token-budget binary search for repo maps, selective semantic indexing (top 20% + docs + recently modified), Agent-OS 8-agent spec-driven integration with real-time Kanban sync, skills library (36+ community skills), React/Vite UI + FastAPI + SQLite/sqlite-vec architecture, and backup/restore tooling."
tags:
  - claude-os
  - agent-memory
  - hybrid-indexing
  - tree-sitter
  - pagerank
  - repo-map
  - sqlite
  - knowledge-lifecycle
  - real-time-learning
  - redis
  - agent-os
  - spec-driven-development
  - skills-library
  - session-management
  - claude-code
  - source-synthesis
relationships:
  - verb: DEEPENS
    targets:
      - "Synthesis — Claude OS (brobertsaz): Persistent Memory + Hybrid Indexing Operating System for Claude Code"
  - verb: RELATES TO
    targets:
      - "Synthesis — Cavemem: Cross-Agent Persistent Memory for AI Coding Assistants (Julius Brussee, MIT-Licensed, Compressed-at-Rest SQLite + FTS5 + Vector Index + MCP Progressive Disclosure)"
      - "Claude Code Accuracy Tips"
  - verb: COMPARES TO
    targets:
      - "Assistant Platforms and Frameworks — Frontier Comparison (Claude OS, Obsidian PM, Multica, OpenClaw Command Center)"
---

# Synthesis — Claude OS Repository Capture (brobertsaz/claude-os v2.5)

> [!info] Source Reference
>
> | Attribute | Value |
> |-----------|-------|
> | File | `raw/articles/brobertsazclaude-os.md` (12,518 lines) |
> | Source | https://github.com/brobertsaz/claude-os |
> | Ingested | 2026-05-15 |
> | Version | v2.5 (latest release February 2026) |
> | Contents | README + 28 embedded `# FILE:` docs (CLAUDE.md template, API_REFERENCE, HYBRID_INDEXING_DESIGN, REAL_TIME_LEARNING_GUIDE, SELF_LEARNING_SYSTEM, AUTH_SETUP, BACKUP_RESTORE, HOOK_SETUP, IDEAL_SESSION_WORKFLOW, MANDATORY_SESSIONS, PORTS, REALTIME_KANBAN, RECOMMENDED_SKILLS, SESSIONS, SESSION_START_PROTOCOL, SHARING, SKILLS, START_SCRIPTS, VISUAL_GUIDE, WHAT_IS_CLAUDE_OS, templates/README, 8 agent templates) |
> | Companion synthesis | `wiki/sources/tools-integration/src-claude-os-persistent-memory-brobertsaz.md` (article-derived, 2025-10-31 thebob.dev post) |

## Summary

This is the full-repository companion to the article-derived Claude OS synthesis. Where the existing synthesis covers the 2025-10-31 launch article, this capture documents the project as it stands at **v2.5 (Feb 2026)**: the complete README plus 28 embedded documentation files, including the design documents behind the hybrid indexing system, the real-time learning pipeline, the knowledge lifecycle engine, the Agent-OS spec-driven-development integration, session management, the skills library, backup/restore tooling, and the generated CLAUDE.md template. It confirms the article's core claims (two-phase tree-sitter + selective-embedding indexing, Redis pub/sub real-time learning, SQLite + sqlite-vec local-only storage) and adds the concrete implementation detail: PageRank personalization weights, token-budget binary search for repo maps, 10 named learning-trigger patterns with confidence bands, the 4-field session state, cross-KB search, inline health checks, and the ~6-second spec-watcher-to-Kanban latency.

## What's New in v2.x (the version delta over the article)

- **v2.5** — Cross-KB search (`mcp__code-forge__search_all_knowledge_bases` with optional `kb_filter` prefix, results merged by relevance with dedup and KB attribution; `POST /api/kb/search-all`), **inline health checks** (every KB search checks whether a health report ran in the last 24h; if stale, runs a quick check and appends `_health_warnings` to results; cached in `data/health_cache.json` so search never slows down or breaks), **simplified session management** (session state cut from a 50-field JSON blob to 4 fields: `last_task`, `last_branch`, `stopped_at`, `one_liner`), and a **leaner CLAUDE.md template** (351 → 128 lines; the 200-line mandatory 6-phase session protocol replaced by a 4-line "Session Tips" section — a notable walk-back of the v1.x ritual-heavy design).
- **v2.4** — Knowledge lifecycle engine (dedup, consolidate, archive, health).
- **v2.3** — Skills library, community skills, session insights.
- **v2.2** — Gum CLI support, safety features, lite model default.
- **v2.1** — Unified installer, OpenAI provider support.
- **v2.0** — Hybrid tree-sitter indexing, real-time Kanban board.

The version history itself is a lesson: the project iterated from ritualized mandatory-session protocols (v1.x) toward leaner, automatic context (v2.5) — converging on the same "targeted context beats a firehose" principle the CLAUDE.md template now states explicitly ("Don't load everything — load what's relevant to the task at hand").

## Hybrid Indexing — Design Detail

The `docs/HYBRID_INDEXING_DESIGN.md` embedded in the capture is explicitly "Author: Claude (for Claude!)" and credits **Aider's repomap.py** as inspiration. Key implementation specifics beyond the article:

- **Phase 1 (structural):** tree-sitter parse (no LLM calls) → extract symbols (classes/functions/methods/variables with signatures) → NetworkX MultiDiGraph dependency graph → PageRank importance scoring → token-budget-aware repo map. ~30 seconds for 10k files. SQLite cache keyed on `file_path:mtime:size`.
- **PageRank personalization weights:** files in chat context 50×, recently modified 10×, well-named identifiers (8+ chars) 10×, referenced identifiers 5×.
- **Token-budget binary search:** binary-search the ranked symbol list to fit 1024–4096 tokens, accepting a 15% error margin — the repo map always fits the prompt budget with the most important symbols first.
- **Phase 2 (semantic, selective):** embed only top-20%-by-PageRank files + all documentation (`*.md`, `*.txt`, `*.rst`) + files modified in the last 30 days + user-critical paths. Background RQ job; ~80% reduction in embedded chunks vs full embedding.
- **Query routing:** needle queries ("Where is X defined?") hit the structural index instantly; semantic queries ("How does auth work?") hit the embeddings index if present, else fall back to repo map + direct file reads and synthesis.

## Real-Time Learning — 10 Trigger Patterns

`docs/SELF_LEARNING_SYSTEM.md` and `docs/REAL_TIME_LEARNING_GUIDE.md` detail the always-on learning pipeline: conversation messages publish over **Redis pub/sub** (<1ms) to **RQ workers** on three queues (`claude-os:learning`, `claude-os:prompts`, `claude-os:ingest`) that scan for 10 trigger phrases with confidence scores (75–95%); only detections ≥75% prompt the user for confirmation; confirmed items ingest to the `project_profile` KB within ~5 seconds and also update `LEARNED_INSIGHTS.md` in the project root.

| Trigger | Example | Confidence |
|---|---|---|
| switching | "We're switching from Bootstrap to Tailwind" | 95% |
| decided_to_use | "We decided to use GraphQL" | 90% |
| no_longer | "We no longer use Jest" | 85% |
| now_using | "Now using PostgreSQL for…" | 85% |
| performance_issue | "This query is too slow" | 85% |
| architecture_change | "Refactoring services to use…" | 85% |
| implement_change | "Let's implement this change" | 80% |
| bug_fixed | "Fixed a bug in the auth flow" | 80% |
| edge_case | "Watch out for timezone issues" | 80% |
| rejected_idea | "Let's avoid MongoDB" | 75% |

The confirmation prompt is a deliberate human-in-the-loop guard against false learnings — worth noting as an early example of the "capture with consent" pattern now common in agent-memory systems.

## Knowledge Lifecycle Engine (v2.4)

As KBs grow they accumulate duplicates and stale content. The lifecycle engine (`/claude-os-lifecycle`, MCP tools `kb_lifecycle_*`, REST `/api/kb/{kb}/lifecycle/*`) provides:

- **Dedup** — cosine-similarity scan of embeddings (default threshold 0.85); clusters offered as merge / LLM-consolidate / skip.
- **Consolidate** — LLM merges related docs into one comprehensive document, preserving provenance metadata (`consolidated_from`).
- **Archive** — soft-archive stale docs (default: older than 90 days); excluded from search but restorable.
- **Health** — embedding coverage, age distribution, top-similar-pairs, recommendations, growth timeline. Inline (v2.5) these health checks run automatically during search when the cached report is >24h stale.

This mirrors, in tool form, the curation loop the info-hub pipeline itself runs (dedup/consolidate/archive before maturity promotion) — a useful cross-reference for knowledge-base hygiene patterns.

## Architecture, Services, and Operations

- **Five services:** React/Vite frontend (:5173), FastAPI API + MCP server (:8051), Redis (:6379, cache + pub/sub), Ollama (:11434, default `llama3.2:3b` lite or `llama3.1:8b` full; `nomic-embed-text` embeddings), RQ workers. Python 3.11/3.12 required (3.13+ unsupported); macOS and Linux; Windows "coming soon".
- **Storage:** single SQLite file (`data/claude-os.db`) + sqlite-vec for vectors. 100% local by design; `.claude-os/` project state is git-ignored.
- **Four auto-created KBs per project:** `{project}-project_memories` (decisions/patterns/solutions), `{project}-project_profile` (architecture/standards), `{project}-project_index` (codebase, updated by git hooks), `{project}-knowledge_docs` (ingested documentation) — plus `{project}-code_structure` from Phase-1 indexing.
- **Installer:** unified `setup-claude-os.sh` with `--demo` (see the UI, no changes) and `--dry-run` (preview) safety modes, Charm `gum` interactive UI, automatic config backups; legacy `install.sh`/`setup.sh` redirect to it. `uninstall.sh` removes symlinks/venv/config and optionally KB data, but not the repo dir, Ollama, or Redis.
- **Backup/restore:** timestamped local backups of DB + config + `.env` (with explicit secret-handling warnings — backups stay local, never committed); restore overwrites current data (warn + fresh-backup-first guidance); documented fresh-install test workflow for reproducing user-reported issues.
- **Performance claims (native Ollama, Apple Silicon M4 Pro):** ~40s per RAG query, 8–10GB memory (models + context) — the honest caveat that local-memory systems are RAM-hungry.

## Agent-OS Integration and Real-Time Kanban

Claude OS optionally integrates **Agent-OS** (Builder Methods / CasJam Media, MIT): 8 agents (`spec-initializer`, `spec-shaper`, `spec-writer`, `tasks-list-creator`, `implementer`, `implementation-verifier`, `spec-verifier`, `product-planner`) driving `/new-spec` → `/create-spec` (1–3 questions at a time) → `/implement-spec`. The capture embeds all 8 agent templates, including the spec-writer's two-step "analyze requirements → search memories for reusable code before writing" flow and the tasks-list-creator's phase/task-group structure with execution order and constraints.

The **spec watcher** (v2.0+) parses `agent-os/specs/**/tasks.md`, stores tasks in `specs`/`spec_tasks` SQLite tables (status, estimated vs actual minutes, dependencies, risk level), and syncs to a Kanban board with ~6-second end-to-end latency (2s file-watch debounce + 3s sync + 3s frontend poll). Status auto-derives from checkbox completion (`planning` → `in_progress` → `completed`); completed specs archive to keep the board focused. Agent-OS agents search memories before creating specs ("avoid reinventing") and save decisions during planning — the spec workflow and the memory system are deliberately coupled.

## Skills Library

Three skill tiers: **global** (`~/.claude/skills/` — `memory`, `initialize-project`), **project** (per-project `.claude/skills/`), **community** (36+ fetched from GitHub: 16 from `anthropics/skills` — pdf, xlsx, frontend-design, mcp-builder, doc-coauthoring; 20 from `obra/superpowers` — test-driven-development, systematic-debugging, code-review, git-worktrees, brainstorming). Managed via `/claude-os-skills` (list/templates/install/create/view/delete) or the web UI Skills tab. This is a concrete instance of the skills-distribution pattern (Anthropic-official + Superpowers as upstream catalogs) that the wiki's Claude Code Skills pages describe abstractly.

## Session Management

`/claude-os-session start|end|status|save|blocker|pattern` wraps the session lifecycle: START reads `claude-os-state.json`, shows the one-liner, searches memories; END writes a git-diff summary, offers to save, writes the 4-field state. The `IDEAL_SESSION_WORKFLOW` and `SESSION_START_PROTOCOL` guides document the aspiration (session start fully automatic: read config, git status, search memories, load standards, check Kanban, present summary) and the honest current gap (much of it still relies on CLAUDE.md instructions rather than hooks) — plus the fix: encode the startup protocol in CLAUDE.md and use session commands religiously.

## Key Insights

1. **The v2.5 leaner-template move is the headline signal.** Cutting the CLAUDE.md template from 351 to 128 lines and deleting the mandatory 6-phase session protocol shows the project converging on minimal ritual + maximal automation — memory and context loading happen in the background; the operator just talks.
2. **Hybrid indexing generalizes beyond Claude OS.** Tree-sitter structure + PageRank + token-budgeted repo maps (Aider's approach) + selective embedding is now a repeatable pattern for any agent that must onboard onto a large codebase cheaply. The personalization weights (chat-context 50×, recent 10×) are a practical recipe.
3. **Confirmation-gated automatic learning.** The 10-trigger, ≥75%-confidence, user-confirms design is a middle path between fully automatic memory (risk: junk) and fully manual "remember this" (risk: never used) — and the article reports the automatic path became the more valuable one.
4. **Knowledge-base decay is a first-class engineering problem.** Dedup/consolidate/archive/health as shipped tooling (not aspirational docs) validates the info-hub's own post-ingestion curation stance.
5. **Local-only is a hard stance.** All state in one SQLite file; no cloud dependency; secrets only in `.env` with explicit never-commit/never-upload warnings.

## Relationships

DEEPENS [[src-claude-os-persistent-memory-brobertsaz|Synthesis — Claude OS (brobertsaz): Persistent Memory + Hybrid Indexing Operating System for Claude Code]] — same project, repo-level capture; this page carries the v2.5 implementation detail the article could not.

RELATES TO [[src-cavemem-cross-agent-persistent-memory-julius-brussee|Synthesis — Cavemem: Cross-Agent Persistent Memory]] — another SQLite-backed agent-memory system; Cavemem targets cross-assistant memory sharing with compressed-at-rest storage, Claude OS targets per-project memory + codebase indexing inside Claude Code.

RELATES TO [[src-claude-code-accuracy-tips|Synthesis — Claude Code Accuracy Tips]] — the "targeted context beats a firehose" session-start principle matches the accuracy-tips source's context-hygiene guidance.

RELATES TO [[assistant-platforms-and-frameworks-frontier-comparison-claude-os-obsidian-pm-multica-openclaw-command-center-2026-05-09|Assistant Platforms and Frameworks — Frontier Comparison]] — Claude OS appears in the frontier comparison of assistant platforms.

SUPPORTS [[obsidian-knowledge-vault|Obsidian Knowledge Vault]] — the knowledge-lifecycle engine (dedup/consolidate/archive) is a tooling instance of the vault-hygiene practices the knowledge-vault page describes.