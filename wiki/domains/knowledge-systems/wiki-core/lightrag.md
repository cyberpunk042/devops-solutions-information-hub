---
title: LightRAG
aliases:
  - "LightRAG"
type: concept
layer: 2
maturity: growing
domain: knowledge-systems
status: synthesized
confidence: high
created: 2026-04-08
updated: 2026-12-23
sources:
  - id: src-lightrag-docs
    type: documentation
    url: https://github.com/HKUDS/LightRAG
    title: LightRAG — Graph-Based RAG Framework
    ingested: 2026-04-08
  - id: src-openfleet-local
    type: documentation
    project: openfleet
    path: CLAUDE.md
    title: OpenFleet — LightRAG Integration
    ingested: 2026-04-08
  - id: src-lightrag-live-2026-12-23
    type: documentation
    url: https://github.com/HKUDS/LightRAG
    title: "HKUDS/LightRAG — live repo state (GitHub API, release notes v1.5.6–v1.5.9rc2, raw README; fetched 2026-12-23)"
    ingested: 2026-12-23
tags: [lightrag, rag, knowledge-graph, entity-extraction, graph-retrieval, vector-search, hybrid-search, mcp, openfleet]
---

# LightRAG

> [!info] Dated update — 2026-12-23: upstream moved fast since this page froze (v1.5.6→v1.5.9rc, 5 query modes, first-party CLI + MCP)
> This page froze on 2026-04-10. Ground-truth check 2026-12-23 (GitHub API + release notes + raw README, https://github.com/HKUDS/LightRAG; PyPI for version numbers):
> - **Scale + cadence**: repo ~41.3k stars, last push 2026-12-22. Stable latest **v1.5.8** (2026-11-23); release candidates **v1.5.9rc1** (2026-12-06) and **v1.5.9rc2** (2026-12-09). Between v1.5.6 (2026-08-06) and v1.5.8 the project added: **PGTableGraphStorage** — a PostgreSQL-native graph backend with no Apache AGE dependency, making PostgreSQL a single all-in-one backend for all storage types (v1.5.6); **RAGAS evaluation + Langfuse tracing** integration; **OpenSearch** as a unified storage backend (2026-03); a **setup wizard** with local embedding/reranker/storage deployment via Docker (2026-03); **role-specific LLM configuration** — 4 independent roles: EXTRACT, QUERY, KEYWORDS, VLM (2026-05); **RAG-Anything merged in** — multimodal parsing via MinerU/Docling services (2026-05); selectable **text-chunking strategies** — Fix, Recursive, Vector, Paragraph, custom (2026-05); **Smart Heading** recognition for poorly-formatted DOCX (2026-07, extended in v1.5.9rc2); and an end-user-facing **`/workspace` WebUI entry** — query-only chat surface with customizable branding, vs the `/webui` admin console (v1.5.7).
> - **Five query modes, and `mix` is the default** — superseding this page's four-mode table and its "Hybrid/Mix with reranking" framing: `local` (entity-centric), `global` (relationship-centric), `hybrid` (local+global merge), `naive` (chunks only, no graph), and `mix` — the **default** mode, merging local + global + naive retrieval. Reranking (recommended local `BAAI/bge-reranker-v2-m3`) can be enabled at query time and adds ~1–2s latency; unlike the embedding model, the reranker can be changed at any time.
> - **First-party client CLI + MCP server (v1.5.9 RCs)** — superseding the page's MCP framing, which described only OpenFleet's custom `daniel-lightrag-mcp` (22 tools): upstream now ships **`lightrag`**, a REST client for a running `lightrag-server` (one JSON document per command, meaningful exit codes — built for scripts, CI, and coding agents), published standalone as **`lightrag-cli`** (single dependency: aiohttp). `pip install 'lightrag-cli[mcp]'` adds **`lightrag-mcp`**, a stdio MCP adapter exposing **10 read-only tools by default** (server/pipeline status, query with references, raw retrieval, graph label search + subgraph, document listing/status/failures/accepted-types); the two write tools are off until `--allow-write` / `LIGHTRAG_MCP_ALLOW_WRITE=true`. Delete/clear are never exposed over MCP.
> - **Embedding-lock claim refined, not just "vector table recreation"**: v1.5.8 added a **configuration storage** (KV namespace holding per-workspace embedding baselines). Changing the embedding model on an existing workspace now **refuses startup** instead of failing silently (old behavior could serve wrong neighbours or an empty vector space). The documented switch path is **`lightrag-rebuild-vdb`** (rebuild vectors from graph + chunks) — the README explicitly says not to delete vector tables or the working directory as a substitute. v1.5.9rc1 additionally counts embedding tokens with the embedding model's **own tokenizer** (`EMBEDDING_TOKENIZER` setting; fixes ~1.3x undercount for bge-m3/multilingual-e5/jina-v3) and makes ingestion **survive provider rate limits** (waits out 429s honoring Retry-After; partial-flush recovery with backoff).
> - **Offline migration tooling (v1.5.9rc2)**: `python -m lightrag.tools.migrate_kv_storage` moves a workspace from JSON files to PostgreSQL without re-indexing (documents, chunks, recovery anchors, status as one unit; graph/vectors/config have their own migration tools).
> - **Security note the page predates**: `lightrag-server` binds 0.0.0.0 with auth off by default; upstream now warns to bind private or set `LIGHTRAG_API_KEY` / `AUTH_ACCOUNTS` + `TOKEN_SECRET` before any shared-network start (v1.5.9rc1 also hardens CORS to same-origin defaults, revokes tokens on account changes, and bounds untrusted input sizes).
> OpenFleet-side facts on this page (port 9621, 1,545 entities / 2,295 relationships, kb_sync.py bypass, daniel-lightrag-mcp's 22 tools) describe the OpenFleet deployment as of its last verification and are **not** re-verified here — treat them as historical deployment state, not upstream current state. The OpenFleet page was refreshed 2026-12-21 and still carries those numbers.
> All historical content below is retained verbatim (adding ≠ discarding); where the update above supersedes a statement, read the dated banner as authoritative.

## Summary

LightRAG is a graph-based Retrieval-Augmented Generation framework from HKU Data Science (EMNLP 2025) that incorporates knowledge graph structures into text indexing and retrieval. Unlike traditional vector-only RAG that treats documents as isolated chunks, LightRAG extracts entities and relationships to build a knowledge graph, then retrieves via graph traversal. It provides four query modes (naive, local, global, hybrid/mix), supports incremental updates without full reconstruction, and runs as a REST API server with MCP integration. In OpenFleet, it serves as the knowledge graph backend (port 9621) with 1,545 entities and 2,295 relationships, indexed via kb_sync.py which bypasses LLM-based extraction in favor of explicit relationship parsing.

## Key Insights

> [!info] Four query modes
>
> | Mode | What It Searches | Best For |
> |------|-----------------|----------|
> | **Naive** | Chunks only | Simple factual retrieval |
> | **Local** | Entity-centric graph | Specific queries ("what does X do?") |
> | **Global** | Relationship-centric graph | Abstract queries ("how does AI influence education?") |
> | **Hybrid/Mix** | Local + global with reranking | Recommended default |

**Three-phase indexing.** (1) Entity & relationship extraction from chunks via LLM → (2) LLM profiling for global themes → (3) Deduplication to merge identical entities.

**Dual-level retrieval.** LLM extracts local keywords (specific entities) + global keywords (broader concepts). Local match entities; global match relationships. One-hop graph traversal enriches context.

- **Incremental updates without full reconstruction**: For new document D', apply same indexing steps and combine via graph union. No full community hierarchy reconstruction required (unlike GraphRAG). Same token cost as processing new documents in isolation.

- **Performance dominance**: Agriculture domain: LightRAG 62.4% vs GraphRAG 43.6%. Legal domain: 54.3% vs 45.7%. Cost: <100 tokens + 1 API call per query vs GraphRAG's 610,000 tokens + hundreds of API calls.

- **OpenFleet's kb_sync bypass**: LightRAG's LLM-based entity extraction (hermes 7B) produced inconsistent results (32/0, 15/7, 21/21 entities/relations across runs). kb_sync extracts relationships from the KB's explicit `## Relationships` sections and inserts directly via REST API — zero randomness, deterministic.

- **REST API + MCP server**: Server at `localhost:9621` with endpoints for document insertion, querying, entity/relation CRUD, deletion. MCP server available via stdio and streamable-http transport. Web UI for visualization.

- **Storage backends**: Graph (Neo4j, PostgreSQL+AGE, JSON), Vector (embedding indices per model), Key-Value (LLM response cache, entity metadata). Embedding model must be locked before indexing — switching requires vector table recreation.

- **Model requirements**: Minimum 32B parameters, 32KB context (64KB recommended) for language model. Embedding: bge-m3 or text-embedding-3-large. Reranker: bge-reranker-v2-m3 (enables mix mode as default).

## Deep Analysis

### Knowledge Graph vs Vector-Only RAG

The fundamental insight: vector-only RAG treats documents as bags of chunks and loses the relationships between concepts. LightRAG's graph structure preserves these relationships explicitly. When asked "How does AI influence education?", vector RAG retrieves the most similar chunks about AI and education separately. LightRAG traverses the graph from AI entities through relationship edges to education entities, following the actual conceptual connections.

This maps directly to the research wiki's design philosophy. The wiki's `## Relationships` sections (BUILDS ON, ENABLES, COMPARES TO, etc.) are essentially a manually curated knowledge graph. LightRAG can ingest this graph directly (via kb_sync.py in OpenFleet) and make it queryable with natural language.

### OpenFleet Integration Architecture

In OpenFleet, LightRAG serves as the fleet's long-term memory:
- **Indexing**: kb_sync.py parses 219 KB entries, extracts 1,545 entities and 2,295 relationships, inserts via REST API
- **Querying**: Navigator (fleet/core/navigator.py) queries LightRAG graph for agent context assembly
- **LLM backend**: Indexing uses Claude (quality), querying uses LocalAI hermes-3b (cheap), embeddings use bge-m3 (local, free)
- **MCP**: daniel-lightrag-mcp exposes 22 tools for fleet agents

### Research Wiki Integration Path

The wiki's relationship format (`- VERB: Target Name`) is directly compatible with kb_sync.py's regex parser. Export to LightRAG would:
1. Parse wiki/manifest.json for pages + relationships
2. Create entities for each page (title, type, domain, description from Summary)
3. Create relationships from `## Relationships` sections
4. Enable natural language queries against wiki knowledge: "What contradicts the LLM Wiki Pattern?" → graph traversal through CONTRADICTS edges

## Open Questions

- How does query latency scale with graph size beyond 10K entities? (Requires: external benchmarking data or LightRAG documentation on graph traversal performance at scale; existing wiki pages document the current 1,545 entity / 2,295 relationship state in OpenFleet but do not project latency beyond 10K entities)

### Answered Open Questions

**Q: Should the research wiki maintain its own LightRAG instance separate from OpenFleet's, or share one?**

Cross-referencing `OpenFleet` and `AICP`: the OpenFleet page documents LightRAG running at port 9621 as part of the OpenFleet service stack, indexed with 1,545 entities and 2,295 relationships from 219 KB entries from OpenFleet's own knowledge base and AICP SKILL.md files. The research wiki's relationship format is compatible with `kb_sync.py`'s regex parser and could be loaded into the same instance. However, AICP documents a dual-machine target architecture where each machine runs its own LocalAI cluster and Mission Control stack — implying service separation rather than sharing. The `LightRAG` page itself documents that storage backends include JSON, making a lightweight per-project instance feasible without full Neo4j infrastructure. The practical answer from existing wiki knowledge: a shared instance is simpler operationally but couples the wiki's graph to OpenFleet's operational concerns (their entities, their KB structure). A separate wiki LightRAG instance allows independent indexing, independent query tuning, and clean separation of domains. The LightRAG `--storage-type json` backend makes a lightweight wiki-only instance viable with no database dependency — the same `kb_sync.py` approach works against any LightRAG instance.

**Q: Can LightRAG's incremental updates handle the wiki's update-in-place model (editing existing pages vs only adding new ones)?**

Cross-referencing `LightRAG` and `Wiki Knowledge Graph`: the LightRAG page documents that "incremental updates" work by processing new document D' and combining via graph union — "No full community hierarchy reconstruction required (unlike GraphRAG)." However, this describes the case of *adding* new documents. The wiki's update-in-place model (editing an existing page's relationships, updating its summary) is a different operation: it requires identifying that entity/relationship records already exist for that page, deleting the old records, and inserting the updated ones. The LightRAG page documents REST API endpoints for "entity/relation CRUD, deletion" — confirming that delete+reinsert is available. The `Wiki Knowledge Graph` page documents that kb_sync.py "inserts directly via REST API" — the implementation would need to first delete existing records for a changed page, then re-parse and re-insert. This is feasible using LightRAG's deletion API, though `kb_sync.py` as documented for OpenFleet appears to be a full-rebuild sync rather than incremental. The answer: LightRAG's API supports the update-in-place pattern via delete+reinsert, but kb_sync.py would need to be extended with change detection (comparing manifest.json timestamps) to avoid full rebuilds on every sync.

**Q: What is the optimal chunk size for wiki pages that are already structured with sections?**

Cross-referencing `LLM Wiki vs RAG` and `Wiki Knowledge Graph`: the LightRAG page documents that LightRAG's indexing pipeline extracts entities and relationships from document chunks via LLM — but critically, the OpenFleet integration bypasses this entirely via `kb_sync.py`, which "extracts relationships from the KB's explicit `## Relationships` sections and inserts directly via REST API." This bypass was adopted precisely because LLM-based extraction "produced inconsistent results (32/0, 15/7, 21/21 entities/relations across runs)." For wiki pages, which are already structured with sections and explicit relationship declarations, the answer is: chunking is largely irrelevant when using the `kb_sync.py` direct-insert approach. Each wiki page becomes one entity, and its `## Relationships` section provides the edges — no chunking or LLM extraction step is needed. If using LightRAG's native LLM extraction path (not recommended for structured wiki pages), the optimal chunk size would align with section boundaries (one section per chunk), preserving the `## Summary`, `## Key Insights`, and `## Deep Analysis` sections as coherent semantic units rather than splitting mid-section.

### How This Connects — Navigate From Here

> [!abstract] From This Page → Related Knowledge
>
> | Direction | Go To |
> |-----------|-------|
> | **What principle applies?** | [[right-process-for-right-context-the-goldilocks-imperative|Principle — Right Process for Right Context — The Goldilocks Imperative]] |
> | **What is my identity?** | [[project-self-identification-protocol|Project Self-Identification Protocol — The Goldilocks Framework]] |
> | **System map** | [[methodology-system-map|Methodology System Map]] |

## Relationships

- USED BY: [[openfleet|OpenFleet]]
- ENABLES: [[wiki-knowledge-graph|Wiki Knowledge Graph]]
- COMPARES TO: [[llm-wiki-vs-rag|LLM Wiki vs RAG]]
- RELATES TO: [[agentic-search-vs-vector-search|Agentic Search vs Vector Search]]
- RELATES TO: [[wiki-ingestion-pipeline|Wiki Ingestion Pipeline]]
- USED BY: [[aicp|AICP]]
- RELATES TO: [[llm-wiki-pattern|LLM Wiki Pattern]]

## Backlinks

[[openfleet|OpenFleet]]
[[wiki-knowledge-graph|Wiki Knowledge Graph]]
[[llm-wiki-vs-rag|LLM Wiki vs RAG]]
[[agentic-search-vs-vector-search|Agentic Search vs Vector Search]]
[[wiki-ingestion-pipeline|Wiki Ingestion Pipeline]]
[[aicp|AICP]]
[[llm-wiki-pattern|LLM Wiki Pattern]]
[[wiki-first-with-lightrag-upgrade-path|Decision — Wiki-First with LightRAG Upgrade Path]]
[[graph-enhanced-retrieval-bridges-wiki-and-vector-search|Graph-Enhanced Retrieval Bridges Wiki Navigation and Vector Search]]
[[local-llm-quantization|Local LLM Quantization]]
[[src-gemma4-searxng-openclaw|Synthesis — Gemma 4 + SearXNG for Free Private OpenClaw]]
[[src-turboquant-122b-macbook|Synthesis — TurboQuant 122B LLM on MacBook]]
