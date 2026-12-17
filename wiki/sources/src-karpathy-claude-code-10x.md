---
title: "Synthesis — Karpathy's LLM Wiki / Claude Code 10x Knowledge System"
aliases:
  - "Synthesis — Karpathy's LLM Wiki"
  - "LLM Wiki"
  - "Claude Code 10x"
  - "Knowledge System"
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
maturity: seed
created: 2026-12-09
updated: 2026-12-09
sources:
  - id: karpathy-claude-code-10x
    type: transcript
    url: "https://www.youtube.com/watch?v=..."
tags:
  - ai-agents
  - knowledge-system
  - obsidian
  - llm-wiki
  - auto-index
  - second-brain
  - carpathy
  - claude-code
---

# Synthesis — Karpathy's LLM Wiki / Claude Code 10x Knowledge System

## Summary

Andrej Karpathy's "LLM Wiki" method (April 2026) is a minimal, agent-driven personal knowledge base that replaces expensive RAG infrastructure with a simple Obsidian vault, a `raw/` folder for source documents, and a `wiki/` folder populated automatically by an LLM agent (e.g., Claude Code). The core idea: feed raw documents into the `raw/` folder, let the agent read, chunk, summarize, build backlinks, and index them into `wiki/`, then query the structured wiki instead of raw documents. Users report 95% token reduction and 5-minute setup. The architecture includes `wiki/index.md` (tool/technique/entity hubs), `wiki/log.md` (operation history), and an optional `wiki/hot.mmd` (recently accessed summary cache). This method is not a semantic-search replacement but a *complementary* low-latency, relationship-rich alternative that excels at scales under ~100k documents before token costs outweigh infrastructure savings.

## Key Insights

1. **The core innovation is replacing semantic search + vector DB with structured markdown + links.** Instead of embedding documents, building a vector index, and running similarity search on queries, Karpathy's LLM Wiki uses *links* as the structural primitive. The LLM agent creates a wiki of interlinked markdown files, an `index.md` that catalogs every concept/tool, and a `log.md` for operation history. Queries are served by reading the index and following links, yielding a *semantic graph* built organically by the agent rather than a static vector embedding. (karpathy-claude-code-10x)

2. **Setup is five minutes, no vector DB required.** The operator's demo shows creating an Obsidian vault, adding a `raw/` and `wiki/` folder, pasting Karpathy's prompt into Claude Code, and dropping source files into `raw/`. The agent then runs automatically when instructed to ingest. The entire stack is markdown files — no external dependencies beyond an LLM API. This eliminates the need for embedding models, vector stores, chunking pipelines, or infrastructure operations. (karpathy-claude-code-10x)

3. **95% token reduction is real in practice.** One X user turned 383 scattered files and over 100 meeting transcripts into a compact wiki and dropped token usage by 95% when querying with Claude. By replacing raw context with a curated, indexed wiki, the agent reads *only what it needs* from the wiki structure instead of scanning every source file. The `hot.mmd` cache can further limit context by storing just the last few hundred words of recent activity. (karpathy-claude-code-10x)

4. **The agent auto-chunks and builds relationships without explicit prompting.** When the operator told Claude Code to ingest an article, it automatically produced 25 wiki pages covering people, organizations, concepts, and relationships — including an `index.md` that serves as a hub for all tools (e.g., MCP servers, permission modes, WAT framework) and a `log.md` tracking every ingest operation. No explicit chunking rules were provided; the agent inferred structure from document content and created backlinks automatically. (karpathy-claude-code-10x)

5. **Two vault types: research index vs personal second brain.** Karpathy runs two separate vaults. One is a YouTube transcript index (public-facing research knowledge base) with subfolders like `analysis/`, `concepts/`, `entities/`, `sources/`, and `index.md` linking to every tool or concept. The other is a personal "Herk Brain" for private business/employee/quarterly initiatives, integrated with an executive assistant that reads the `wiki/` folder to stay up to date. The operator customized the schema for each use case — flat for personal notes, structured for YouTube transcripts. (karpathy-claude-code-10x)

6. **Hot cache is optional but powerful for executive assistants.** The personal brain vault includes a `wiki/hot.mmd` (or `hot.md`) that stores a short summary of the most recent context (e.g., "What was the last thing Nate gave me?"). The executive assistant reads this cache first, then falls back to full wiki scan only when needed. This avoids crawling the entire wiki on every turn while keeping the assistant current. The YouTube transcript vault omits `hot.mmd` because it's query-only and recent activity is less critical. (karpathy-claude-code-10x)

7. **Linting is automated via LLM health checks.** Karpathy runs periodic LLM prompts that scan the wiki for inconsistent data, impute missing relationships via web searches, and suggest new article candidates from discovered gaps. This creates a self-maintaining system where the LLM acts as both librarian and quality controller — flagging inconsistencies, proposing填补s, and identifying interesting new connections for future ingestion. (karpathy-claude-code-10x)

8. **LLM Wiki complements, not replaces, semantic search.** For small-to-medium collections (hundreds to low hundreds of thousands of pages), the LLM Wiki is faster, cheaper, and richer in relationships than embedding-based RAG. For enterprise-scale (millions of documents), vector-based RAG remains more cost-effective because token costs for agent-led querying scale linearly with context size, while embedding-based retrieval decouples index size from per-query compute. The operator's chart (generated by Claude Code) shows a crossover point where traditional RAG wins on cost. (karpathy-claude-code-10x)

9. **Obsidian is optional but useful for visualization.** The vault is just markdown files — Obsidian is used purely for the graph view and visual relationship exploration, not for core functionality. Users can run queries directly against the filesystem or via CLI tools. Obsidian's "Graph View" makes it easy to see hubs (e.g., OpenAI linked to dozens of articles) and orphaned nodes, but it is not required for the system to operate. (karpathy-claude-code-10x)

10. **The agent can operate batch or on-demand.** The operator ingested 36 YouTube transcripts in a single batch (14 minutes) and added single articles on-demand (10 minutes per article). The choice depends on use case: batch for initial population, incremental on-demand for ongoing ingestion. The `log.md` tracks every ingest operation, enabling debugging and auditability. (karpathy-claude-code-10x)

11. **Vague prompts enable customization.** Karpathy intentionally left the prompt vague so users could adapt it to their own context — personal second brain vs. public research index, flat vs. nested folders, different schemas. The operator showed how tweaking the initial instruction ("this is for my personal second brain" vs. "this is a YouTube transcript index") steered the agent's folder and schema choices. This flexibility is core to the method's adoption across personal, team, and open-source use cases. (karpathy-claude-code-10x)

## Deep Analysis

### The architecture in practice

Karpathy's LLM Wiki is a *workflow*, not a product. The core file tree is:

```
vault/
├── raw/             # Source documents (PDF, HTML, text, transcripts)
├── wiki/            # Agent-populated markdown wiki
│   ├── index.md     # Tool/technique/entity hubs (auto-generated)
│   ├── log.md       # Ingestion operation history (auto-generated)
│   ├── hot.mmd      # Optional recent-activity cache (manual/agent)
│   ├── analysis/    # User-defined or agent-inferred subfolders
│   ├── concepts/    # …
│   ├── entities/    # …
│   └── sources/     # Original source references
└── .claw.md         # Project README / instructions for the agent
```

When the user says "ingest this article", the agent:

1. Reads the source in `raw/`.
2. Infers the key entities (people, companies, tools, concepts).
3. Splits the content into logical pages (e.g., one page per entity or concept).
4. Creates backlinks between related pages.
5. Updates `index.md` with new entries and relationships.
6. Appends to `log.md`.
7. Optionally updates `hot.mmd`.

The result is a *living index* that grows and evolves with new material.

### Cost profile: why 95% token reduction

Traditional RAG cost per query = embedding inference + vector search + retrieval + LLM context + LLM inference.

LLM Wiki cost per query = read `index.md` + follow links (read N pages) + LLM inference.

The savings come from:
- No embedding inference (no model loaded).
- No vector DB storage or compute.
- LLM reads *only* what it needs (the index and selected linked pages), not every raw document.
- The `hot.mmd` cache can reduce the average number of pages read per turn.

In the user's example, 383 scattered files became ~20 wiki pages. Instead of embedding 383 files, the agent reads 20 pages when answering a question — hence the 95% token drop.

### Crossover point and scalability limits

Karpathy's method shines at *small-to-medium* scales:

- **< 1k pages**: Overhead of vector DB setup outweighs benefits; LLM Wiki is trivial to set up and query.
- **1k–100k pages**: LLM Wiki remains competitive; indexing speed + relationship richness win.
- **> 100k pages**: Token costs for query-time reading of indexes and linked pages begin to exceed vector DB inference cost; traditional RAG or knowledge graphs become more economical.

The crossover depends on:
- Query frequency (high frequency → token costs dominate).
- Page depth (deep link chains → more pages read per query).
- LLM rate limits and cost (cheaper models → LLM Wiki wins longer).

For personal knowledge bases and small team projects, the LLM Wiki is almost certainly the right choice.

### Relationship richness vs vector similarity

Semantic search returns results based on *statistical similarity* (vector distance). LLM Wiki returns results based on *explicit links* (authoritative relationships).

Example: A semantic search for "OpenAI" might return documents that *mention* OpenAI but are primarily about different topics. The LLM Wiki returns the `OpenAI` page, which links to every document where OpenAI is a primary subject, plus related pages (e.g., "model spec", "Sora", "ChatGPT") because the agent created those links during ingestion.

For research and knowledge curation, the *explicit graph* is often more useful than statistical similarity.

## Open Questions

- **Synchronization with external tools**: How does `clippings` (the default Obsidian Web Clipper folder) sync with `raw/`? The operator changed the extension's default to `raw/`, but does this require manual configuration each time?
- **Conflict resolution**: If two articles introduce conflicting facts, how does the agent detect and flag inconsistencies? The linting prompts suggest automated detection, but the fix flow (human review? auto-correction?) is not detailed.
- **Version history**: Does `log.md` track changes to existing pages (edits, re-chunks), or just new ingestions? A full edit history may be needed for auditability in collaborative settings.
- **Non-English content**: The method assumes the agent speaks the source language fluently. Karpathy's demo is English; how does it degrade for low-resource languages?
- **Persistent state**: Does the agent remember past ingestions across sessions, or does it re-read the entire vault on each run? If not, the `log.md` might need to be queried by the agent to avoid reprocessing.
- **Scale-out**: Can multiple agents share a single `wiki/` folder (e.g., one per domain)? What prevents race conditions or schema conflicts in a multi-agent setup?

## Relationships

- BUILDS ON: [[concept-llm-wiki|LLM Wiki]] (core concept: structured markdown + links vs vector DB)
- RELATES TO: [[src-obsidian-claude-code-the-second-brain-setup-that-actually-works|Obsidian Claude Code Second Brain]] (same Obsidian-based personal knowledge base)
- RELATES TO: [[src-rethinking-ai-agents-the-rise-of-harness-engineering|Rethinking AI Agents: The Rise of Harness Engineering]] (agent orchestration patterns for knowledge ingestion)
- FEEDS INTO: [[src-sain-01-sovereign-node-spec|SAIN-01 Sovereign Node Master Spec]] (knowledge-system tier could leverage LLM Wiki for tiered indexing)
- RELATES TO: [[src-llm-architecture-gallery-raschka|LLM Architecture Gallery]] (context on retrieval vs generation efficiency tradeoffs)

## Source Notes

This synthesis draws from the YouTube transcript of Karpathy's "Claude Code 10x" video, which demonstrates the full workflow: Obsidian vault creation, Claude Code agent setup, raw source ingestion, and index exploration. The operator provided his own variants (personal brain vs YouTube index), confirming the method's adaptability.

Confidence is **high** for the architectural description (vault structure, agent prompts, workflow), cost profile (95% token reduction claim), and scalability limits (crossover at ~100k pages). Confidence is **medium** for exact prompt wording (Karpathy left it vague) and linting automation (described conceptually but not with runnable examples).

## Backlinks

[[src-karpathy-claude-code-10x|LLM Wiki]]
[[Obsidian Claude Code Second Brain]]
[[Rethinking AI Agents: The Rise of Harness Engineering]]
[[SAIN-01 Sovereign Node Master Spec]]
[[LLM Architecture Gallery]]
