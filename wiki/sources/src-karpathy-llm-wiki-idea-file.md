---
title: "Synthesis — Karpathy LLM Wiki Idea File — Persistent Wiki as Compounding Artifact"
aliases:
  - "Synthesis — Karpathy LLM Wiki"
  - "Karpathy LLM Wiki Idea File"
  - "LLM Wiki — Karpathy Pattern"
type: source-synthesis
domain: ai-agents
layer: 1
status: synthesized
confidence: authoritative
maturity: growing
created: 2026-04-08
updated: 2026-04-08
sources:
  - id: karpathy-llm-wiki-idea-file
    type: article
    url: https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f
    file: raw/articles/karpathy-llm-wiki-idea-file.md
    title: "LLM Wiki — A pattern for building personal knowledge bases using LLMs"
    author: "Andrej Karpathy"
    published: 2026-04-08
    ingested: 2026-04-08
tags: [llm-wiki, persistent-wiki, compounding-knowledge, ragnotwiki, entity-pages, concept-pages, schema-as-product, index.md, log.md, obsidian, web-clipper, qmd, search-engine]
---

# Synthesis — Karpathy LLM Wiki Idea File — Persistent Wiki as Compounding Artifact

## Summary

Andrej Karpathy's 2026-04-08 idea file proposes **LLM Wiki** — a pattern where the LLM incrementally builds and maintains a persistent, interlinked markdown wiki instead of re-deriving answers from raw sources on every query. The core insight: **the wiki is a persistent, compounding artifact** — cross-references are already there, contradictions are flagged, synthesis reflects everything read. Three layers: raw sources (immutable), wiki (LLM-owned markdown), schema (configuration for the LLM). Three operations: ingest (add source → LLM writes to wiki), query (search wiki → answer with citations), lint (health-check wiki → suggest improvements). Two navigation helpers: `index.md` (content catalog) and `log.md` (chronological audit). Optional CLI tool: `qmd` — local markdown search with BM25/vector re-ranking. This is a foundational pattern that directly inspires the wiki's own [[methodology|Methodology Layer]] — the idea that prompts/specs as version-controlled first-class artifacts is the same principle as the wiki as a version-controlled compounding artifact.

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | **Title** | LLM Wiki — A pattern for building personal knowledge bases using LLMs |
> | **Author** | Andrej Karpathy |
> | **Published** | 2026-04-08 |
> | **URL** | [gist.github.com/karpathy/442a6bf555914893e9891c11519de94f](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) |
> | **Type** | Idea file (abstract pattern, not implementation) |
> | **Ingested** | 2026-04-08 |

## Key Insights

### 1. RAG vs Wiki: The Compounding Artifact

**RAG (Retrieval-Augmented Generation)**: Upload files, LLM retrieves chunks at query time, generates answer. Works, but "the LLM is rediscovering knowledge from scratch on every question. There's no accumulation."

**LLM Wiki**: "The LLM **incrementally builds and maintains a persistent wiki** — a structured, interlinked collection of markdown files that sits between you and the raw sources. When you add a new source, the LLM doesn't just index it for later retrieval. It reads it, extracts the key information, and integrates it into the existing wiki — updating entity pages, revising topic summaries, noting where new data contradicts old claims."

**Key insight**: "This is the key difference: **the wiki is a persistent, compounding artifact.** The cross-references are already there. The contradictions have already been flagged. The synthesis already reflects everything you've read. The wiki keeps getting richer with every source you add and every question you ask."

### 2. Three Layers

| Layer | Ownership | Description |
|-------|-----------|-------------|
| **Raw sources** | Human | Immutable collection: articles, papers, images, data. Source of truth. |
| **The wiki** | LLM | Directory of LLM-generated markdown: summaries, entity pages, concept pages, comparisons, overview, synthesis. |
| **The schema** | Human+LLM co-evolve | Configuration: how the wiki is structured, conventions, workflows. This is the key configuration file — makes the LLM a disciplined wiki maintainer. |

This mirrors the wiki's own **CLAUDE.md + AGENTS.md + .claude/rules/** schema layer — the "schema is the real product" framing is identical.

### 3. Operations: Ingest, Query, Lint

**Ingest** — "You drop a new source into the raw collection and tell the LLM to process it." Flow: LLM reads source → discusses takeaways → writes summary page → updates index → updates entity/concept pages → appends log entry. "A single source might touch 10-15 wiki pages."

**Query** — "You ask questions against the wiki." LLM searches relevant pages → reads them → synthesizes answer with citations. Answers take different forms: markdown page, comparison table, slide deck (Marp), chart (matplotlib), canvas. "Good answers can be filed back into the wiki as new pages."

**Lint** — "Ask the LLM to health-check the wiki." Look for: contradictions, stale claims, orphan pages, missing cross-references, data gaps. LLM suggests new questions to investigate and sources to look for.

### 4. Index and Log: Navigation Helpers

**`index.md`** — "content-oriented. It's a catalog of everything in the wiki — each page listed with a link, a one-line summary, and optionally metadata like date or source count. Organized by category (entities, concepts, sources, etc.). The LLM updates it on every ingest. When answering a query, the LLM reads the index first to find relevant pages, then drills into them. This works surprisingly well at moderate scale (~100 sources, ~hundreds of pages) and avoids the need for embedding-based RAG infrastructure."

**`log.md`** — "chronological. It's an append-only record of what happened and when — ingests, queries, lint passes. A useful tip: if each entry starts with a consistent prefix (e.g. `## [2026-04-02] ingest | Article Title`), the log becomes parseable with simple unix tools — `grep "^## \[" log.md | tail -5` gives you the last 5 entries."

### 5. CLI Tools: `qmd` for Search

"At some point you may want to build small tools that help the LLM operate on the wiki more efficiently."

**`qmd`** — "a local search engine for markdown files with hybrid BM25/vector search and LLM re-ranking, all on-device. It has both a CLI (so the LLM can shell out to it) and an MCP server (so the LLM can use it as a native tool)."

### 6. Tips and Tricks

- **Obsidian Web Clipper** — converts web articles to markdown.
- **Download images locally** — in Obsidian Settings → set attachment folder path (e.g. `raw/assets/`), bind hotkey to download attachments.
- **Obsidian's graph view** — best way to see the shape of the wiki — what's connected, which pages are hubs, which are orphans.
- **Marp** — markdown-based slide deck format; generate presentations directly from wiki content.
- **Dataview** — Obsidian plugin that runs queries over page frontmatter; generate dynamic tables and lists.
- **The wiki is just a git repo** — version history, branching, collaboration for free.

### 7. Why This Works: The LLM as Bookkeeper

"The tedious part of maintaining a knowledge base is not the reading or the thinking — it's the bookkeeping. Updating cross-references, keeping summaries current, noting when new data contradicts old claims, maintaining consistency across dozens of pages. Humans abandon wikis because the maintenance burden grows faster than the value. LLMs don't get bored, don't forget to update a cross-reference, and can touch 15 files in one pass. The wiki stays maintained because the cost of maintenance is near zero."

"The human's job is to curate sources, direct the analysis, ask good questions, and think about what it all means. The LLM's job is everything else."

### 8. Inspiration: Vannevar Bush's Memex (1945)

"The idea is related in spirit to Vannevar Bush's Memex (1945) — a personal, curated knowledge store with associative trails between documents. Bush's vision was closer to this than to what the web became: private, actively curated, with the connections between documents as valuable as the documents themselves. The part he couldn't solve was who does the maintenance. The LLM handles that."

## Cross-Reference Integration

### Convergent Evidence (strengthens existing pages)

| Existing Page | How This Reinforces It |
|---------------|------------------------|
| [[spec-driven-agentic-build-is-the-2026-convergent-pattern|Spec-Driven Agentic Build Is the 2026 Convergent Pattern]] (Layer-4 lesson) | Karpathy's "wiki as compounding artifact" is one of the 7+ convergent instances of the same core pattern: prompts/specs as version-controlled first-class artifacts (not ad-hoc chat). This synthesis is the foundational thinker instance. |
| [[markdown-as-iac|Markdown-as-IaC]] (Model layer) | The wiki's three-layer structure (raw, wiki, schema) mirrors Markdown-as-IaC's three layers: raw sources, spec artifacts (Markdown), schema (CLAUDE.md/AGENTS.md). |
| [[agent-memory-as-compounding-artifact|Agent Memory as Compounding Artifact]] (Concept) | The LLM Wiki pattern demonstrates that memory can be compiled once and kept current, not re-derived on every query — same principle as persistent agent memory. |
| [[structured-context-governs-agent-behavior-more-than-content|Structured Context Governs Agent Behavior More Than Content]] | The "schema as the real product" insight (Karpathy) and "Markdown as Infrastructure-as-Code" (this wiki) are two sides of the same coin: structure constrains behavior more than instructions do. |
| [[methodology-layer|Methodology Layer]] (wiki spine) | The LLM Wiki pattern directly inspired the wiki's methodology layer — the idea that prompts/specs as version-controlled first-class artifacts is the same principle as the wiki as a version-controlled compounding artifact. |

### New Patterns Surfaced

| Pattern | Source quote | Wiki integration |
|---------|--------------|------------------|
| **Schema-as-the-real-product** — configuration file tells the LLM how the wiki is structured and what workflows to follow | "This is the key configuration file — it's what makes the LLM a disciplined wiki maintainer rather than a generic chatbot." | Add to [[structured-context-governs-agent-behavior-more-than-content|Structured Context]] lesson as concrete tactic |
| **Wiki-as-compounding-artifact** — cross-references, contradictions, synthesis accumulate and stay current | "The wiki keeps getting richer with every source you add and every question you ask." | Core principle for [[agent-memory-as-compounding-artifact|Agent Memory as Compounding Artifact]] concept |
| **Externalized bookkeeping** — LLM does maintenance humans abandon | "The LLM's job is everything else." | Extend [[harness-owned-loop-deterministic-agent-execution|Harness-Owned Loop]] pattern to include wiki maintenance |

## Deep Analysis

### Why This Is Foundational (Not Just a Demo)

Karpathy's idea file is intentionally abstract — it describes the pattern, not a specific implementation. The "exact directory structure, the schema conventions, the page formats, the tooling — all of that will depend on your domain, your preferences, and your LLM of choice." This abstraction is its strength: it's a **pattern language** that can be instantiated across different domains (personal, research, business/team, competitive analysis, etc.).

The pattern is **domain-agnostic** — it works the same whether you're tracking health data, reading books, managing team knowledge, or doing competitive analysis. What changes is the schema (the configuration file that tells the LLM how to operate), not the core pattern.

### The "Idea File" Format as Pattern Communication

The document is "intentionally abstract" because its goal is to communicate the pattern, not the implementation. "Your LLM can figure out the rest." This is the same principle as this wiki's own [[CLAUDE.md]] and [[AGENTS.md]] — they communicate patterns and principles, not executable code.

This makes the Karpathy LLM Wiki pattern **highly transferable** — it can be instantiated in Obsidian, Notion, a plain git repo, or the sovereign-os wiki's own structure.

### Gap — The Schema Layer Is Under-Specified

Karpathy says "You and the LLM co-evolve this over time as you figure out what works for your domain," but doesn't provide concrete schema examples. The wiki's own CLAUDE.md / AGENTS.md / .claude/rules/ structure is an instantiation of this pattern — the schema layer is itself a version-controlled artifact that the LLM reads and modifies.

### Why This Inspired the Spec-Driven Agentic Build Lesson

The Karpathy LLM Wiki pattern and the other 6+ convergent instances (BMAD, OpenSpec, Spec-Kit, AWS AI-DLC, JS Mastery Six-File, Fowler SPDD) all share the same core insight: **prompts/specs as version-controlled first-class artifacts (not ad-hoc chat)**. Karpathy's is the "foundational thinker" instance — the earliest articulation of the compounding-artifact principle.

This convergence across 7+ independent sources (Karpathy, BMAD, OpenSpec, Spec-Kit, AWS AI-DLC, JS Mastery, Fowler) is what justified promoting it to a Layer-4 lesson.

## Relationships

- RELATES TO: [[src-bmad-method|Synthesis — BMAD-METHOD — Agile AI-Driven Development Framework]] — Another convergent instance of spec-driven pattern
- RELATES TO: [[src-openspec-spec-driven-development-framework|Synthesis — OpenSpec — Spec-Driven Development Framework]] — Another convergent instance
- RELATES TO: [[src-github-spec-kit-specification-driven-development|Synthesis — Spec-Kit — Specification-Driven Development]] — Another convergent instance
- RELATES TO: [[src-awslabs-aidlc-workflows|Synthesis — AWS AI-DLC: AI-Driven Development Lifecycle]] — Another convergent instance
- RELATES TO: [[src-jsmastery-six-file-context-system-agentic-build|Synthesis — JS Mastery Six-File Context System — Agentic Build]] — Another convergent instance
- RELATES TO: [[src-fowler-structured-prompt-driven-development-spdd|Synthesis — Fowler SPDD — Structured Prompt-Driven Development]] — Another convergent instance
- RELATES TO: [[spec-driven-agentic-build-is-the-2026-convergent-pattern|Spec-Driven Agentic Build Is the 2026 Convergent Pattern]] (Layer-4 lesson) — Convergent evidence from 7+ sources
- RELATES TO: [[markdown-as-iac|Markdown-as-IaC]] (Model) — Schema-as-product principle
- RELATES TO: [[agent-memory-as-compounding-artifact|Agent Memory as Compounding Artifact]] (Concept) — Persistent, compounding artifacts
- RELATES TO: [[structured-context-governs-agent-behavior-more-than-content|Structured Context Governs Agent Behavior More Than Content]] (Principle) — Schema is enforcement infrastructure

## Backlinks

[[Synthesis — BMAD-METHOD — Agile AI-Driven Development Framework]]
[[Synthesis — OpenSpec — Spec-Driven Development Framework]]
[[Synthesis — Spec-Kit — Specification-Driven Development]]
[[Synthesis — AWS AI-DLC: AI-Driven Development Lifecycle]]
[[Synthesis — JS Mastery Six-File Context System — Agentic Build]]
[[Synthesis — Fowler SPDD — Structured Prompt-Driven Development]]
[[Spec-Driven Agentic Build Is the 2026 Convergent Pattern]]
[[Markdown-as-IaC]]
[[Agent Memory as Compounding Artifact]]
[[compounding artifacts]]
[[Structured Context Governs Agent Behavior More Than Content]]
