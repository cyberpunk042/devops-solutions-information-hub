---
title: "Synthesis — Andrej Karpathy's LLM Wiki Methodology: Building Personal Knowledge Bases with 5-Minute Setup"
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
maturity: seed
created: 2026-12-18
updated: 2026-12-18
sources:
  - id: youtube-andrej-karpathy-just-10xd-everyones-claude-code
    type: transcript
    title: "Andrej Karpathy Just 10x'd Everyone's Claude Code — YouTube Transcript"
    author: YouTube Transcript
    ingested: 2026-04-08
    file: raw/transcripts/andrej-karpathy-just-10xd-everyones-claude-code.txt
    url: https://www.youtube.com/watch?v=sboNwYmH3AY
    description: "YouTube transcript (2026-04-08) synthesizing Karpathy's LLM wiki methodology for building personal knowledge bases using Claude Code. Demonstrates 5-minute setup with raw/wiki folder structure, auto-generated indexes, and relationship building."
tags:
  - llm-wiki
  - personal-knowledge-base
  - karpathy
  - obsidian
  - claude-code
  - second-brain
  - knowledge-compound
  - token-efficiency
relationships:
  - verb: builds-on
    targets:
      - Six-File Context Methodology
      - AI Workflow Rules
  - verb: compares-to
    targets:
      - Rethinking AI Agents
      - RAG
  - verb: enables
    targets:
      - Obsidian Skills
      - MCP Servers
---

# Andrej Karpathy's LLM Wiki Methodology — Personal Knowledge Bases with 5-Minute Setup

> [!info] Source Reference
>
> | Attribute | Value |
> |-----------|-------|
> | Title | Andrej Karpathy Just 10x'd Everyone's Claude Code |
> | Author | Andrej Karpathy (via YouTube transcript) |
> | Venue | YouTube |
> | Date | 2026-04-08 |
> | URL | [sboNwYmH3AY](https://www.youtube.com/watch?v=sboNwYmH3AY) |
> | Ingested | 2026-04-08 |

## Summary

Andrej Karpathy's LLM Wiki methodology addresses a fundamental limitation of traditional AI interactions: **ephemeral conversations where knowledge disappears after the session ends**. Instead, Karpathy's approach uses Claude Code to build persistent, organized personal knowledge bases from raw documents (PDFs, articles, YouTube transcripts) that compound like interest in a bank. The system automatically organizes content into a wiki with relationships, indexes, and metadata, making it queryable and accessible to AI agents across sessions.

Key achievements:
- **5-minute setup** — No complex infrastructure, vector databases, or embeddings required
- **Knowledge compounding** — Knowledge persists and grows like compound interest
- **383 scattered files → 1 compact wiki** — One user reduced tokens by 95% when querying
- **Self-organizing** — Claude Code automatically creates wiki pages, indexes, and relationships from raw content

> [!abstract] The thesis in one sentence
>
> Instead of fancy RAG or vector databases, you give an LLM a folder of raw markdown files and let it auto-organize them into a wiki with indexes and relationships — making AI feel like a tireless colleague who remembers everything.

---

## Key Insights

### 1. The Three-Layer Architecture — Raw → Wiki → Query

The core structure is intentionally simple:

```
vault/
├── raw/        # Source documents (PDFs, articles, transcripts, web clippings)
├── wiki/       # Auto-generated wiki pages, indexes, and relationships
│   ├── index/  # Hierarchical navigation
│   ├── log/    # Operation history
│   └── [domain folders]/  # Concepts, entities, analysis, sources
└── CLAUDE.md   # Project instructions for the agent
```

This three-layer approach ensures:
- **Raw is sacred** — Source documents are never modified
- **Wiki is generated** — The LLM creates and maintains the organized structure
- **CLAUDE.md is the contract** — Agent knows how to interact with the project

### 2. Knowledge Compounds Like Interest — Persistent AI Memory

Normal AI chats are ephemeral: knowledge disappears after the conversation. The LLM wiki approach makes knowledge compound:

- **Initial ingest**: 100 articles, ~500K words
- **Subsequent queries**: LLM reads indexes and relationships rather than re-ingesting
- **Long-term growth**: New documents are added and automatically integrated
- **Token efficiency**: 95% reduction in query tokens once wiki is established

This creates a feedback loop: the more you use it, the more valuable it becomes, exactly like compound interest in a bank account.

### 3. Obsidian as the IDE — Visual Exploration of Relationships

While the system works with plain markdown, Obsidian provides:
- **Graph view** — Visualize relationships between concepts
- **Bidirectional links** — See how pages connect
- **Daily notes integration** — Attach new thoughts to existing knowledge

Karpathy maintains two separate vaults:
- **YouTube transcripts vault** — Research-focused, large knowledge base
- **Personal brain vault** — Business and personal context for executive assistant

This separation reflects the principle: keep different contexts separate to avoid confusion.

### 4. Hot Cache for Efficiency — Balanced Performance

For time-sensitive contexts (like executive assistant interactions), a `hot.mdd` file caches recent information:

- **Size**: ~500 words or characters
- **Purpose**: Avoid crawling the entire wiki for recent context
- **Tradeoff**: Larger hot cache = faster queries but more token usage

For research projects where time isn't critical, the hot cache is omitted entirely.

### 5. LLM Health Checks — Automated Quality Assurance

Karpathy runs daily/weekly health checks using an LLM to:

- **Find inconsistent data** — Identify conflicting information
- **Impute missing data** — Auto-fill gaps using web searches
- **Find interesting connections** — Suggest new article candidates
- **Generate questions** — Identify knowledge gaps that need filling

This creates a self-improving knowledge base that gets better over time.

### 6. Wiki Graph vs. Traditional RAG — The Scalability Tradeoff

Karpathy's chart comparing the approaches:

| Dimension | Wiki Graph | Semantic Search RAG |
|-----------|------------|---------------------|
| Retrieval | Read indexes and follow links | Similarity search |
| Infrastructure | Plain markdown | Embedding model + vector DB |
| Cost | Only token costs | Ongoing compute/storage |
| Maintenance | Run lint (clean up, add articles) | Re-embed when data changes |
| Scalability | Hundreds of pages | Millions of documents |

**Rule of thumb**: 
- **Wiki graph**: Best for hundreds of pages with good indexes
- **Traditional RAG**: Needed when scaling to millions of documents

### 7. The LLM Wiki Prompt Pattern

The core prompt template (left vague by Karpathy for customization):

```
You are now my LLM wiki agent. Implement this exact idea file as my complete second brain. Guide me step by step. Create the CLAUDE.md schema, raw/wiki folder structure, and all supporting files.
```

Follow-up context:
```
This project is specifically for [personal research / business knowledge / YouTube transcripts].
Help me keep all that organized so that I can query it.
```

The vagueness allows users to customize the behavior to their specific use case.

---

## Deep Analysis

### LLM Wiki vs. NLAH: Different Levels of Abstraction

The Natural-Language Agent Harnesses (NLAHs) externalize harness orchestration patterns as portable natural-language artifacts. The LLM wiki externalizes the **knowledge organization** pattern.

Both share a philosophical alignment:
- **Externalize control logic**: Rather than burying it in controller code or implicit runtime conventions, both make it explicit and executable
- **Shared runtime semantics**: Both rely on a shared understanding of file structure and conventions
- **Portable artifacts**: Both treat their core abstraction (NLAH harness, LLM wiki) as first-class artifacts

The key difference is scope:
- **NLAHs** operate at the harness orchestration level (stages, contracts, roles, adapters)
- **LLM wiki** operates at the knowledge organization level (raw documents → wiki pages → relationships)

### The CLAUDE.md Contract — Agent Onboarding Protocol

The `CLAUDE.md` file is not just documentation — it's a **contract** that tells the agent:

1. **How to interact with the project** — What commands to use, what folders to read
2. **What context to maintain** — Which folders contain hot cache vs. archival data
3. **How to update** — When to run lint, when to re-organize, when to ask for guidance

This is the same pattern as the Six-File Context Methodology: one file that tells the agent everything it needs to know to interact with the project.

### LLM-Driven Linting — The Self-Improving Knowledge Base

The daily/weekly LLM health checks are a key innovation. Instead of manual cleanup, the LLM:

1. Reads the entire wiki
2. Identifies inconsistencies and gaps
3. Uses web search to impute missing information
4. Suggests new connections between concepts

This creates a **self-improving** knowledge base that gets smarter over time without human intervention.

---

## Open Questions

1. **Cross-vault relationships**: Can the LLM create relationships across multiple vaults? How does it handle duplicate concepts?

2. **Conflict resolution**: What happens when two source documents contradict each other? Does the LLM flag this or pick one?

3. **Scaling beyond 100K pages**: The paper acknowledges the LLM wiki doesn't scale to millions of pages. What's the actual limit before token costs dominate?

4. **Cross-agent knowledge sharing**: If two agents each build their own LLM wiki about the same topic, can they merge or should they stay separate?

5. **Version control**: How does the LLM handle edits to the wiki over time? Does it track which pages were created/modified in which session?

6. **Multi-modal content**: Can the LLM wiki handle images, audio, or video beyond just text? How does it index these?

7. **Privacy concerns**: If the LLM is querying the web to impute missing data, does it leak sensitive information about the user's knowledge base?

---

## Relationships

- **Six-File Context Methodology** [[BUILDS ON]] — The Six-File Methodology specifies `CLAUDE.md` as the contract between agent and human. The LLM wiki uses the same pattern: `CLAUDE.md` tells the agent how to interact with the raw/wiki structure.

- **AI Workflow Rules** [[BUILDS ON]] — Karpathy's methodology assumes the LLM follows specific workflow rules (ingest → organize → index → relationship → query). These rules are made explicit in `CLAUDE.md`.

- **Obsidian Skills** [[ENABLES]] — Obsidian provides the visual interface for exploring the knowledge graph. The wiki structure is designed to work with Obsidian's graph view and bidirectional links.

- **MCP Servers** [[RELATES TO]] — MCP servers can be integrated into the LLM wiki as "skills" or "tools" that the agent can query. The wiki can document MCP server capabilities and configurations.

- **RAG** [[COMPARES TO]] — The LLM wiki is compared to traditional RAG in the source material. For hundreds of pages, the wiki approach is cheaper and more effective. For millions of pages, traditional RAG may be necessary.

- **Meta-Harness** [[RELATES TO]] — The LLM wiki uses a self-organizing harness pattern where the agent creates and maintains the wiki structure. Meta-Harnesses discover harnesses automatically; the LLM wiki creates them automatically.

- **Natural-Language Agent Harnesses** [[RELATES TO]] — NLAHs externalize harness orchestration; the LLM wiki externalizes knowledge organization. Both use natural language artifacts executed under shared runtime semantics.

---

## Implementation Notes

The practical setup for users:

1. **Create vault structure**: `raw/` and `wiki/` directories with subdirectories (analysis, concepts, entities, sources)

2. **Create CLAUDE.md**: Project instructions explaining the raw/wiki contract

3. **Drop raw documents**: PDFs, articles, transcripts into `raw/`

4. **Instruct Claude Code**: "Hey Claude Code, ingest the new document into the wiki"

5. **Claude Code does the rest**: Reads raw, creates wiki pages, indexes, and relationships

6. **Query the wiki**: "What does Karpathy say about LLM wiki?" — Claude reads indexes and relationships

7. **Daily health check**: Run LLM lint to find gaps and inconsistencies

The key insight is that the LLM handles the heavy lifting — users just drop in content and let the LLM organize it.

---

## Limitations Acknowledged in Source

The source material acknowledges several limitations:

1. **Scaling limits**: The LLM wiki works well for hundreds of pages but may not scale to millions of documents without traditional RAG

2. **Token costs**: While cheaper than RAG for small-to-medium knowledge bases, the token costs can still add up for large-scale queries

3. **No version control by default**: The wiki doesn't track which pages were created/modified in which session

4. **Single-agent focus**: The current implementation is designed for one agent per vault; cross-agent sharing requires manual intervention

5. **Web search imputation risks**: When imputing missing data, the LLM may leak sensitive information about the user's knowledge base

6. **No multi-modal support**: The current implementation focuses on text; images, audio, and video require special handling

---

## References

- Karpathy, A. (2026). LLM knowledge bases. [Gist](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)
- YouTube Transcript. (2026-04-08). Andrej Karpathy Just 10x'd Everyone's Claude Code. [YouTube](https://www.youtube.com/watch?v=sboNwYmH3AY)
- Six-File Context Methodology — CLAUDE.md contract pattern
- Obsidian Skills — Visual exploration of relationships
- Meta-Harness — Automatic harness discovery
- Rethinking AI Agents — Agent = Model + Harness
