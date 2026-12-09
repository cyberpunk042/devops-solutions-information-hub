---
title: "code-review-graph — Token-efficient code review with Tree-sitter AST graphs and MCP integration for Claude Code, Cursor, and 12+ platforms"
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-07
updated: 2026-12-07
sources:
  - id: tirth8205code-review-graph
    type: documentation
    url: https://github.com/tirth8205/code-review-graph
    file: raw/articles/tirth8205code-review-graph.md
    description: "GitHub repository README (v2.3.1, 2026-04-11), CHANGELOG, CLAUDE.md, and 17 key files — documentation for the code-review-graph tool: Tree-sitter AST graph builder, MCP tools, blast-radius analysis, incremental updates, and integration for 12+ AI coding platforms."
tags:
  - code-review-graph
  - tree-sitter
  - mcp
  - token-efficiency
  - ai-agents
  - blast-radius
  - incremental-updates
  - cli-tool
  - python-3-10
---

# code-review-graph — Token-Efficient Code Review with AST Graphs

> [!info] Source Reference
>
> | Attribute | Value |
> |-----------|-------|
> | **Name** | `code-review-graph` |
> | **GitHub** | https://github.com/tirth8205/code-review-graph |
> | **Current version** | 2.3.1 (2026-04-11) |
> | **License** | MIT |
> | **Language** | Python 3.10+ |
> | **Core tech** | Tree-sitter, SQLite, MCP |
> | **Key claim** | "Stop burning tokens. Start reviewing smarter." |

## Summary

`code-review-graph` is a CLI tool that builds a persistent, incrementally-updated knowledge graph of source code structure using [Tree-sitter](https://tree-sitter.github.io/tree-sitter/) and exposes it via [Model Context Protocol](https://modelcontextprotocol.io/) (MCP) for AI coding assistants. The tool targets token exhaustion in agentic workflows: instead of re-reading entire codebases on every task, it computes a minimal blast-radius context (only files and functions affected by a change) and provides the AI with structural metadata—call chains, test coverage, dependency edges—so it reads only what matters. Benchmarks across six real repositories report **8.2× average token reduction** (naive vs. graph) and **100% recall** on impact analysis (never misses an actually impacted file). The tool supports 19 languages + Jupyter notebooks and auto-configures MCP for 12+ platforms (Codex, Claude Code, Cursor, Windsurf, Zed, Continue, OpenCode, Antigravity, Kiro, Qwen, and others). Key operational features include sub-second incremental updates on file save/git commit, local SQLite storage with no external dependencies, and optional vector embeddings for semantic search.

---

## Key Insights

### 1. Token efficiency: 8.2× average reduction via structural blast-radius analysis

The graph replaces reading entire source files with a compact structural context covering blast-radius, dependency chains, and test coverage gaps. Raw benchmark averages across six real repositories (express, fastapi, flask, gin, httpx, next.js, 13 commits total):

| Repo | Avg Naive Tokens | Avg Graph Tokens | Reduction |
|------|-----------------:|-----------------:|----------:|
| fastapi | 4,944 | 614 | 8.1× |
| flask | 44,751 | 4,252 | 9.1× |
| gin | 21,972 | 1,153 | 16.4× |
| httpx | 12,044 | 1,728 | 6.9× |
| next.js | 9,882 | 1,249 | 8.0× |
| **Average** | | | **8.2×** |

**Why express shows <1×:** For single-file changes in small packages, the graph metadata (edges, review guidance) can exceed the raw file size. The approach pays off on multi-file changes where it prunes irrelevant code.

### 2. 100% recall on impact analysis — conservative over-prediction is intentional

The blast-radius analysis never misses an actually impacted file (perfect recall). It over-predicts in some cases, which is a deliberate trade-off — better to flag too many files than miss a broken dependency.

| Repo | Avg F1 | Avg Precision | Recall |
|------|-------:|--------------:|-------:|
| express | 0.667 | 0.50 | 1.0 |
| fastapi | 0.584 | 0.42 | 1.0 |
| flask | 0.475 | 0.34 | 1.0 |
| gin | 0.429 | 0.29 | 1.0 |
| httpx | 0.762 | 0.63 | 1.0 |
| next.js | 0.331 | 0.20 | 1.0 |
| **Average** | **0.54** | **0.38** | **1.0** |

### 3. Incremental updates in <2 seconds — git commit or file save triggers

On every git commit or file save, a hook fires. The graph diffs changed files, finds their dependents via SHA-256 hash checks, and re-parses only what changed. A 2,900-file project re-indexes in under 2 seconds.

### 4. Local SQLite storage — no external database, no cloud dependency

The graph lives in a SQLite database file (`.code-review-graph/graph.db`) inside the repository. No external services, no billing, and no data leaving the machine. Optional vector embeddings (sentence-transformers, Google Gemini, MiniMax) are opt-in for semantic search.

### 5. MCP integration — 24 tools + 5 workflow prompts for AI assistants

Once the graph is built, AI assistants use these tools automatically:

- `build_or_update_graph_tool`
- `get_impact_radius_tool` (blast-radius of changed files)
- `get_review_context_tool` (token-optimised context with structural summary)
- `query_graph_tool` (callers, callees, tests, imports, inheritance)
- `detect_changes_tool` (risk-scored change impact)
- `generate_wiki_tool`, `refactor_tool`, `apply_refactor_tool`, `list_flows_tool`, `get_affected_flows_tool`, `list_communities_tool`, `get_architecture_overview_tool`, and 15 more.

**MCP Prompts** (5 workflow templates): `review_changes`, `architecture_map`, `debug_issue`, `onboard_developer`, `pre_merge_check`.

### 6. One-command install — auto-detects all supported platforms and configures MCP

```bash
pip install code-review-graph
code-review-graph install          # auto-detects and configures all platforms
```

The install command:
- Detects which AI coding tools are present.
- Writes the correct MCP configuration for each (`.mcp.json` format).
- Injects graph-aware instructions into platform rules (`CLAUDE.md`, `.cursorrules`, `.windsurfrules`, etc.).
- Auto-detects `uvx` vs `pip`/`pipx` installation and generates the right command path.
- Supports `--platform <name>` to target a specific tool.

Requires Python 3.10+. For best experience, install `uv`.

---

## Deep Analysis

### Why structural graphs beat naive context scanning

Most AI coding tools re-read the entire codebase on every task. This is wasteful because:

1. **Redundancy:** Over 90% of files are unchanged between commits.
2. **Context length:** Large codebases (10k+ files) exceed token budgets long before the AI can read everything.
3. **Signal-to-noise:** The AI must infer impact from textual similarity rather than precise dependency edges.

`code-review-graph` flips this by:

- **Parsing once, querying often:** Tree-sitter builds a stable AST once, then incremental updates touch only changed nodes.
- **Edge-based blast-radius:** Instead of textual search, it traces CALLS, IMPORTS, INHERITS, and TESTS edges to find exactly which functions/classes could be affected.
- **Metadata over raw text:** The AI receives a compact summary (node IDs, edge counts, risk scores) and only reads raw files when needed for detailed review.

### Platform-specific instruction injection — the key to zero-config adoption

The tool's main innovation is not the graph itself, but the **one-command onboarding** that makes the graph usable without configuration:

1. On `code-review-graph install`, it detects Codex, Claude Code, Cursor, Windsurf, Zed, Continue, OpenCode, Antigravity, Kiro, Qwen, etc.
2. For each platform, it writes:
   - MCP server config (`.mcp.json` or platform-specific equivalent).
   - Platform rule file injection (CLAUDE.md, .cursorrules, .windsurfrules) with explicit instructions to prefer graph MCP tools over full scans.
   - Hook registration (git hooks, file-save triggers).

This pattern—auto-detect, write config, inject instructions—is what enables the "install and forget" experience.

### Incremental vs. full rebuild — when to use each

- **Incremental (`code-review-graph update`)**: Triggered on git commit or file save. Re-parses only changed files and updates dependent nodes. <2 seconds for 2,900 files.
- **Full rebuild (`code-review-graph build`)**: Re-parses the entire repository. Used for first-time builds, language/parser upgrades, or recovering from corruption.

The tool stores a hash of each file and only re-parses if the hash changes, avoiding unnecessary work.

### Security hardening — 10+ CVEs and supply-chain mitigations

The project maintains a rigorous security track record:

- **Prompt injection mitigation:** Node names are sanitized (control chars stripped, length capped at 256) before MCP responses.
- **Path traversal protection:** `repo_root` parameter validates target directory contains `.git` or `.code-review-graph` directory.
- **XSS hardening in visualization:** HTML escaping for node names and edge labels.
- **Dependency upper bounds:** All dependencies pinned with upper-bound versions to mitigate supply-chain risk.
- **Symlink protection:** Build, watch mode, and file collection skip symbolic links to prevent parsing files outside the repo.
- **Secure nonce generation:** VS Code webview CSP nonces use `crypto.randomBytes()`.

### Known weaknesses — conservative over-prediction is the trade-off

- **Small single-file changes:** Graph metadata can exceed raw file size for trivial edits (see express benchmark above). The overhead is acceptable because multi-file changes dominate real-world token savings.
- **Search quality (MRR 0.35):** Keyword search finds the right result in the top-4 for most queries, but ranking needs improvement.
- **Flow detection (33% recall):** Only reliably detects entry points in Python repos where framework patterns are recognized. JavaScript and Go flow detection needs work.

---

## Open Questions

- **Multi-hop impact analysis:** The tool currently computes 2-hop dependents by default (`CRG_DEPENDENT_HOPS=2`). How does increasing this affect token savings vs. noise on large monorepos?
- **Vector embedding quality:** The optional embeddings feature supports local (`sentence-transformers`) and cloud (Google Gemini, MiniMax) providers. What's the measurable quality delta between them for semantic search?
- **Community detection for refactoring hints:** The Leiden algorithm clusters related code. Can these communities be surfaced to the AI as "refactoring boundary suggestions"?
- **Cross-repo search:** The multi-repo registry allows registering multiple repos and searching across them. What are the latency characteristics for 10+ repo registries?

---

## Pages Affected — Cross-Reference Flags

The following existing pages reference AI coding assistants or MCP integrations and will need refresh after this synthesis lands. Flagging here (not editing — operator approves promotion):

- [[model-claude-code|Model — Claude Code]] — does not yet mention `code-review-graph` as a popular MCP tool for reducing token expenditure.
- [[src-anthropic-effective-harnesses-long-running-agents|Anthropic — Effective Harnesses for Long-Running Agents]] — token-efficiency is a core theme; this tool directly implements the "context pruning" principle.
- [[ai-agents-domain-overview|AI Agents — Domain Overview]] — should list `code-review-graph` as a tool that extends AI assistants with persistent knowledge graphs.
- [[model-registry|Model Registry]] — may need a new category: "AI-agent-augmentation tools".

---

## Relationships

- RELATES TO: [[src-anthropic-effective-harnesses-long-running-agents|Anthropic — Effective Harnesses for Long-Running Agents]] — the tool implements token-efficient context pruning, a key pattern in the paper.
- RELATES TO: [[model-claude-code|Model — Claude Code]] — the tool's primary integration target with auto-configured MCP and instruction injection.
- RELATES TO: [[ai-agents-domain-overview|AI Agents — Domain Overview]] — provides persistent, incrementally-updated graph context for agent sessions.
- RELATES TO: [[src-anthropic-claude-opus-4-7-release-2026-04-16|Claude Opus 4.7 release (2026-04-16)]] — Opus 4.7's file-system memory improvements align with the graph's persistent SQLite approach.

---

## Backlinks

[[Anthropic — Effective Harnesses for Long-Running Agents]]
[[model-claude-code|Model — Claude Code]]
[[ai-agents-domain-overview|AI Agents — Domain Overview]]
[[Claude Opus 4.7 release (2026-04-16)]]
