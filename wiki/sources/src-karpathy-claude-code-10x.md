---
title: "Synthesis — Karpathy's LLM Wiki: Building a Personal Knowledge Base with Claude Code"
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
maturity: seed
created: 2026-12-17
updated: 2026-12-17
sources:
  - id: karpathy-claude-code-10x
    type: transcript
    title: "Karpathy Claude Code 10x - YouTube Transcript"
    author: YouTube Transcript
    ingested: 2026-04-27
    file: raw/transcripts/karpathy-claude-code-10x.txt
    description: "Transcript of YouTube video demonstrating Andrej Karpathy's LLM knowledge base approach — using Obsidian, Claude Code, and raw/wiki folder structure to build compounding knowledge systems. Shows practical implementation of the 'LLM wiki' pattern for personal knowledge management."
tags:
  - llm-knowledge-base
  - personal-knowledge-management
  - obsidian
  - claude-code
  - knowledge-compounding
  - second-brain
  - karpathy-pattern
  - raw-wiki-architecture
relationships:
  - verb: builds-on
    targets:
      - LLM Knowledge Base Architecture
  - verb: enables
    targets:
      - Executive Assistant
      - YouTube Knowledge System
  - verb: compares-to
    targets:
      - Semantic Search RAG
---

## Summary

Andrej Karpathy's "LLM Knowledge Base" approach provides a simple yet powerful method for building compounding knowledge systems using raw/wiki folder architecture. The core idea is to give raw source documents to Claude Code (or any capable LLM), which then organizes them into a structured wiki with automatic indexing, relationship mapping, and queryable summaries. This replaces traditional semantic search/RAG with a file-based knowledge system that compounds over time.

Key components:
- **Raw folder**: Accepts unprocessed source documents (PDFs, articles, transcripts)
- **Wiki folder**: Auto-generated structured knowledge with relationships
- **Index files**: Queryable lists of tools, techniques, concepts, sources
- **Log files**: Operation history for auditing changes
- **cloud.md**: Project configuration explaining the system

The approach emphasizes simplicity — no vector databases or embeddings required. Instead, it uses markdown files with clear relationships that LLMs can navigate efficiently.

---

## Key Insights

### 1. Raw/Wiki Architecture — The Core Pattern

The fundamental structure separates raw inputs from processed outputs:

```
vault/
├── raw/                 # Source documents (PDFs, articles, transcripts)
├── wiki/                # Auto-generated structured knowledge
│   ├── index/           # Queryable indexes (tools, techniques, concepts, sources)
│   ├── log/             # Operation history
│   ├── analysis/        # Analysis files
│   ├── concepts/        # Concept pages
│   ├── entities/        # Entity pages
│   └── sources/         # Source synthesis pages
└── cloud.md             # Project configuration
```

This separation enables:
- **Non-destructive processing**: Raw files are never modified
- **Automatic regeneration**: Wiki can be rebuilt from raw sources at any time
- **Clear provenance**: Every wiki page can trace back to its source

### 2. Claude Code as the Knowledge Processor

Claude Code acts as the knowledge processing engine:

1. **Data ingestion**: Load raw documents into the raw folder
2. **Automatic synthesis**: Claude Code reads sources and creates wiki pages
3. **Relationship mapping**: Automatically discovers and creates connections
4. **Index maintenance**: Updates index files with new content
5. **Gap detection**: Identifies missing information that requires additional research

The key is providing clear context: "You are now my LLM wiki agent. Implement this exact idea file as my complete second brain."

### 3. Index as a Query Accelerator

Instead of searching through entire documents, the index provides:
- **Direct navigation**: Click on a tool/concept to jump to its page
- **Discoverability**: See what's already been processed at a glance
- **Query targeting**: LLMs can read the index first, then selectively access relevant pages

The index categorizes content by:
- **Tools**: MCP servers, extensions, applications
- **Techniques**: Methods, workflows, frameworks
- **Concepts**: Abstract ideas and patterns
- **Sources**: Original documents with their summaries

### 4. Hot Cache for Performance Optimization

For frequently-accessed context, a `hot.mmd` file stores recent interactions:

```
# Hot Cache
- Most recent conversation summary
- Current project focus
- Recent decisions or insights
```

This avoids expensive searches across the entire wiki for context that's likely to be relevant. Use hot cache for executive assistants; optional for knowledge repositories where speed matters less.

### 5. Cost Efficiency — Token Reduction Through Structure

One X user demonstrated dramatic cost savings:
- **Input**: 383 scattered files and 100+ meeting transcripts
- **Result**: Compact wiki with 95% token reduction in queries
- **Mechanism**: Indexes and summaries allow targeted context instead of full document loads

The LLM can read the index, identify relevant pages, and load only those instead of searching through all documents via vector similarity.

### 6. Linting for Quality Assurance

Karpathy runs automated health checks on the wiki:
- **Inconsistency detection**: Find conflicting information
- **Missing data imputation**: Fill gaps with web searches
- **Connection discovery**: Suggest new relationships between pages

These linting operations can be scheduled daily or weekly to maintain quality over time.

### 7. Scalability Boundaries — Wiki vs. RAG

The LLM wiki pattern excels at small-to-medium scale:
- **Ideal**: Hundreds to thousands of pages
- **Optimal**: Projects under 100,000 words
- **Transition point**: At millions of documents, semantic search becomes more practical

The tradeoff is infrastructure complexity vs. maintenance overhead:
- **Wiki approach**: No vector database, embeddings, or chunking pipeline — just markdown files
- **Semantic search**: Requires embedding model, vector database, and maintenance for re-embedding when content changes

---

## Deep Analysis

### LLM Wiki vs. Semantic Search RAG — A Comparative Framework

| Dimension | LLM Knowledge Wiki | Semantic Search RAG |
|-----------|-------------------|---------------------|
| **Indexing** | Human-readable links + auto-generated indexes | Vector similarity search |
| **Context access** | Follow links, read specific pages | Retrieve similar chunks by embedding |
| **Infrastructure** | Obsidian + markdown files | Vector database + embedding model |
| **Maintenance** | Run linting, add articles | Re-embed when content changes |
| **Cost** | Only token costs | Embedding + storage + token costs |
| **Discoverability** | Explicit relationships visible | Hidden in embedding space |

The wiki approach makes relationships **explicit and visible**, enabling human review and debugging. Semantic search hides relationships in vector space, making them opaque but scalable.

### The Role of LLM Intelligence in Knowledge Organization

The LLM wiki approach assumes the model possesses:
- **Semantic understanding**: Recognize relationships between concepts
- **Contextual awareness**: Know where information belongs
- **Structural reasoning**: Design appropriate folder hierarchies
- **Gap detection**: Identify missing or inconsistent information

This shifts knowledge organization from manual curation to guided automation — the LLM handles the heavy lifting, humans provide oversight.

### Portability and Transferability

Because the system is file-based, it's highly portable:
- **Export**: Copy the wiki folder to another location
- **Import**: Share with others who can run the same LLM workflow
- **Migration**: Move between different LLM providers without changing structure

The `cloud.md` file serves as the "recipe" that tells any capable LLM how to operate within the system.

---

## Open Questions

1. **Cross-vault relationships**: Can knowledge systems be meaningfully connected across separate vaults? What conventions enable this?

2. **Version control**: How should wiki evolution be tracked? Git history? Operation logs? Both?

3. **Concurrency control**: What happens when multiple LLMs attempt to update the same wiki simultaneously?

4. **Semantic drift**: Over time, relationships may become outdated. How can the system detect and correct this?

5. **Hybrid approaches**: Can wiki indexing be used to improve RAG retrieval quality by providing structured context for embeddings?

---

## Implementation Notes

### Setting Up a New LLM Knowledge Wiki

1. **Create vault structure**:
   ```
   mkdir my-wiki && cd my-wiki
   mkdir -p raw wiki/index wiki/log
   touch cloud.md
   ```

2. **Configure cloud.md**:
   ```markdown
   # LLM Knowledge Wiki Configuration
   
   This is a personal knowledge base for [topic].
   Use raw/wiki architecture with automatic synthesis.
   
   ## Project Context
   - Purpose: [research/personal/business]
   - Domain: [ai-agents/llm/development/etc]
   - Scale: [small/medium/large]
   
   ## Workflow
   1. Drop sources into `raw/`
   2. Ask Claude Code to "ingest new sources"
   3. Review index updates in `wiki/index/`
   ```

3. **Start ingesting**:
   - Place raw documents in `raw/`
   - Run: "Hey, I just threw in [document]. Can you please go ahead and ingest that?"
   - Add context: "This project is specifically for [topic]. Help me keep it organized."

### Recommended Folder Structure

```
wiki/
├── index/               # Queryable indexes
│   ├── tools.mmd
│   ├── techniques.mmd
│   ├── concepts.mmd
│   ├── sources.mmd
│   └── domain/          # Domain-specific sub-indexes
├── analysis/            # Analysis files
├── concepts/            # Concept pages
├── entities/            # Entity pages
├── sources/             # Source synthesis pages
└── hot.mmd              # Recent context cache (optional)
```

### Linting Workflow

Schedule periodic health checks:
```bash
# Daily at 9 AM
0 9 * * * cd /path/to/wiki && python3 -m tools.pipeline lint
```

Or use Claude Code directly:
```
"Hey, run a health check on this wiki. Find inconsistencies, missing data, and interesting connections."
```

---

## Relationships

- **Six-File Context Methodology** [[BUILDS ON]]: The LLM wiki uses a similar raw/wiki structure with automatic synthesis, extending it to personal knowledge management rather than project documentation.

- **Executive Assistant** [[ENABLES]]: The hot cache mechanism provides fast access to recent context, essential for executive assistant workflows where response time matters.

- **YouTube Knowledge System** [[RELATES TO]]: Karpathy demonstrated the pattern with a YouTube knowledge base, processing 36 videos into 23 wiki pages in 14 minutes.

- **Semantic Search RAG** [[COMPARES TO]]: The LLM wiki approach competes with semantic search by using explicit relationships instead of vector similarity, trading some scalability for transparency and lower infrastructure costs.

- **Personal Knowledge Management** [[RELATES TO]]: The system provides a practical implementation of the "second brain" concept, enabling compounding knowledge growth.

---

## Limitations Acknowledged in Source

The transcript acknowledges several limitations:

1. **Scalability ceiling**: Wiki approach works well for hundreds to thousands of pages but becomes less practical at millions of documents where semantic search scales better.

2. **Computational cost**: While infrastructure costs are minimal (only markdown files), token costs for processing can accumulate with large batches.

3. **No vector search**: For very large corpora, vector similarity search may be faster than reading indexes and following links.

4. **LLM-dependent quality**: The system's effectiveness depends on the LLM's ability to understand relationships and structure content appropriately.

5. **Single-wiki limitation**: Each vault is isolated; cross-vault relationships require manual linking or additional infrastructure.

---

## References

- Karpathy, A. (2026). LLM Knowledge Bases — Personal Knowledge Management. [Tweet thread with implementation details]
- Claude Code Documentation. Obsidian Integration and MCP Servers.
- Obsidian Documentation. Linking, Graph View, and Custom Workflows.
- RAG vs. LLM Wiki comparison: Token efficiency and infrastructure tradeoffs.
