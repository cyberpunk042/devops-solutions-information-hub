---
title: "Synthesis — code-review-graph — Token-Efficient Code Review via Structural Graphs"
aliases:
  - "code-review-graph"
type: source-synthesis
domain: ai-agents
subdomain: tooling
status: synthesized
confidence: high
maturity: seed
priority: P3
created: 2026-12-09
updated: 2026-12-09
last_reviewed: 2026-12-09
sources:
  - id: tirth8205-code-review-graph
    type: documentation
    url: https://github.com/tirth8205/code-review-graph
    file: raw/articles/tirth8205code-review-graph.md
    description: "Documentation for code-review-graph, a structural-graph-based tool that provides token-efficient context for AI code reviews via MCP tools and prompts."
    author: tirth8205
    published: 2026-04-14
    ingested: 2026-04-14
tags:
  - code-review
  - ai-agents
  - mcp
  - tree-sitter
  - incremental-analysis
  - token-efficiency
  - blast-radius
  - monorepo-support
  - 19-languages
---

# Synthesis — code-review-graph — Token-Efficient Code Review via Structural Graphs

Source: https://github.com/tirth8205/code-review-graph

---

## Summary

`code-review-graph` is an open-source tool that builds a persistent, incrementally-updated structural map of a codebase using Tree-sitter parsing and SQLite storage. It exposes this graph via Model Context Protocol (MCP) tools and prompts, enabling AI coding assistants to read only the minimal set of files affected by a change (blast-radius analysis). The tool reduces average tokens for code reviews by 8.2x across six real repositories and supports 19 languages plus Jupyter notebooks.

---

## Core Goal

Replace naive full-codebase scans with targeted, structural context. AI tools typically re-read the entire repository on every task, causing unnecessary token waste and context dilution. `code-review-graph` builds a dependency and call-graph once, then answers queries like "which files are affected by this change?" or "show me all callers of this function" with sub-millisecond lookups.

---

## Key Insights

**1. Structural graph replaces full file reads.**

Instead of reading entire source files, the graph stores nodes (functions, classes, imports) and edges (calls, inheritance, tests), then queries blast-radius and dependency chains. For a 500-file project, the graph builds in ~10 seconds and updates incrementally in <2 seconds.

**2. MCP-first architecture for seamless integration.**

24 MCP tools expose graph queries, impact analysis, and workflow templates (`review_changes`, `architecture_map`, `debug_issue`, `onboard_developer`, `pre_merge_check`). The `install` command auto-detects supported platforms (Claude Code, Cursor, Zed, Codeium, Kiro, and more) and writes MCP config plus instruction injection.

**3. Monorepo scalability via filtering and capping.**

In large monorepos (e.g., Next.js with 27,700+ files), the graph funnels review context down to ~15 files, achieving a 49x token reduction. Features like `.code-review-graphignore`, git-tracked-file filtering, and configurable limits prevent unbounded memory use.

---

## Features Overview

| Feature | Details |
|---------|---------|
| **Incremental updates** | Re-parses only changed files; 2,900-file projects re-index in <2 seconds |
| **19 languages + notebooks** | Python, JS/TS, Vue, Go, Rust, Java, Scala, C#, Ruby, Kotlin, Swift, PHP, Solidity, C/C++, Dart, R, Perl, Lua, Jupyter/Databricks (.ipynb) |
| **Blast-radius analysis** | Traces callers, dependents, and tests; 100% recall, 0.54 average F1 across 6 repos |
| **Semantic search** | Optional vector embeddings (sentence-transformers, Google Gemini, MiniMax) |
| **Interactive visualization** | D3.js force-directed graph with edge-type toggles and search |
| **Local storage** | SQLite in `.code-review-graph/`; no external database |
| **Multi-repo registry** | Register multiple repos and cross-search them |
| **Refactoring tools** | Rename preview, dead code detection, suggestions |
| **Wiki generation** | Auto-generate markdown wiki from community structure |

---

## Benchmarks (6 real repos, 13 commits)

| Metric | Result |
|--------|--------|
| **Token efficiency** | 8.2x average reduction (naive vs graph); fastapi 8.1x, flask 9.1x, nextjs 8.0x |
| **Impact recall** | 100% — never misses an actually impacted file |
| **Build time (500 files)** | ~10 seconds initial; <2 seconds incremental |
| **Search latency** | <2 ms for 100k+ node graphs |
| **MRR (search quality)** | 0.35 — keyword search finds right result in top-4 for most queries |

---

## CLI Reference

```bash
code-review-graph install          # Auto-detect and configure all platforms
code-review-graph install --platform <name>  # Target a specific platform
code-review-graph build            # Parse entire codebase
code-review-graph update           # Incremental update (changed files only)
code-review-graph status           # Graph statistics
code-review-graph watch            # Auto-update on file changes
code-review-graph visualize        # Generate interactive HTML graph
code-review-graph wiki             # Generate markdown wiki from communities
code-review-graph detect-changes   # Risk-scored change impact analysis
code-review-graph register <path>  # Register repo in multi-repo registry
code-review-graph eval             # Run evaluation benchmarks
```

---

## MCP Tools (24 total)

| Tool | Description |
|------|-------------|
| `build_or_update_graph_tool` | Build or incrementally update the graph |
| `get_impact_radius_tool` | Blast radius of changed files |
| `get_review_context_tool` | Token-optimised review context with structural summary |
| `query_graph_tool` | Callers, callees, tests, imports, inheritance queries |
| `semantic_search_nodes_tool` | Search code entities by name or meaning |
| `embed_graph_tool` | Compute vector embeddings for semantic search |
| `list_graph_stats_tool` | Graph size and health |
| `get_docs_section_tool` | Retrieve documentation sections |
| `find_large_functions_tool` | Find functions/classes exceeding line-count threshold |
| `list_flows_tool` | List execution flows sorted by criticality |
| `get_flow_tool` | Get details of a single execution flow |
| `get_affected_flows_tool` | Find flows affected by changed files |
| `list_communities_tool` | List detected code communities |
| `get_community_tool` | Get details of a single community |
| `get_architecture_overview_tool` | Architecture overview from community structure |
| `detect_changes_tool` | Risk-scored change impact analysis for code review |
| `refactor_tool` | Rename preview, dead code detection, suggestions |
| `apply_refactor_tool` | Apply a previously previewed refactoring |
| `generate_wiki_tool` | Generate markdown wiki from communities |
| `get_wiki_page_tool` | Retrieve a specific wiki page |
| `list_repos_tool` | List registered repositories |
| `cross_repo_search_tool` | Search across all registered repositories |

---

## Configuration & Extensibility

- **Ignore patterns**: Create `.code-review-graphignore` to exclude paths from indexing
- **Optional dependencies**: `[embeddings]`, `[google-embeddings]`, `[communities]`, `[eval]`, `[wiki]`, `[all]`
- **Environment variables**: `CRG_DATA_DIR`, `CRG_REPO_ROOT`, `CRG_ACCEPT_CLOUD_EMBEDDINGS`

---

## Limitations & Trade-offs

- **Small single-file changes**: Graph metadata overhead can exceed raw file size for trivial edits (express repo showed <1x reduction).
- **Search quality**: Keyword search MRR is 0.35; ranking needs improvement.
- **Flow detection recall**: ~33% — reliably detects entry points in Python repos, needs work on JavaScript/Go.

---

## Ecosystem & Platform Support

Auto-detects and configures: Codex, Claude Code, Cursor, Windsurf, Zed, Continue, OpenCode, Antigravity, Kiro, Qwen Code.

---

## Licence

MIT. See [LICENSE](https://github.com/tirth8205/code-review-graph/blob/main/LICENSE).

---

## Relationships

[[code-review-graph]]
[[MCP]]
[[AI-Agents]]
[[Tree-Sitter]]
[[Token-Efficiency]]
[[Code-Review]]
[[Incremental-Analysis]]
[[ai-agents]]
[[tooling]]
[[open-source]]
