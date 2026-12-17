---
title: "Source — Agents that Remember: Introducing Agent Memory"
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
maturity: seed
created: 2026-05-06
updated: 2026-05-06
sources:
  - id: cloudflare-agent-memory-2026
    type: article
    url: https://blog.cloudflare.com/introducing-agent-memory/
    author: Tyson Trautmann, Rob Sutter
    outlet: Cloudflare Blog
tags:
  - agent-memory
  - persistent-memory
  - context-rot
  - cloudflare
  - managed-service
  - retrieval-augmented-memory
  - agent-harness
---

# Source — Agents that Remember: Introducing Agent Memory

## Summary

Cloudflare's Agent Memory is a managed service that extracts information from agent conversations and makes it available when needed, without filling the context window. It gives AI agents persistent memory, allowing them to recall what matters, forget what doesn't, and get smarter over time. The service addresses the unsolved problem of context rot—where aggressive pruning loses information agents need later—by decoupling memory storage from the context window.

The architecture uses a retrieval-based approach with five parallel retrieval channels fused via Reciprocal Rank Fusion (RRF). Memories are stored as classified facts, events, instructions, and tasks, each with a normalized topic key for supersession chains. The ingestion pipeline runs deterministically with content-addressed IDs, verification against source transcripts, and async vectorization with query-anchored embedding prepending.

## Key Insights

1. **Context rot is not solved by larger windows.** Even with million-token context, quality degrades on full-context retention. Agent Memory preserves knowledge on compaction instead of discarding it permanently.

2. **Retrieval quality requires multiple channels.** No single retrieval method works best for all queries. Cloudflare runs full-text search, exact fact-key lookup, raw message search, direct vector search, and HyDE vector search in parallel, then fuses with RRF.

3. **Memory classification enables intelligent supersession.** By classifying memories into Facts, Events, Instructions, and Tasks—and keying Facts and Instructions by normalized topic—old memories are superseded rather than deleted, creating forward-pointing chains.

4. **The ingestion pipeline is deterministic and idempotent.** Content-addressed IDs (SHA-256 hash truncated to 128 bits) mean re-ingesting the same conversation produces identical memories, eliminating duplicate storage and enabling safe retries.

5. **Synthesis is delegated from the primary agent.** The agent sees only constrained tools: recall, remember, forget, list. The actual storage strategy and query design remain outside the agent's context, preventing token burn on retrieval strategy.

6. **Model selection is nuanced.** Llama 4 Scout (17B) handles structured classification tasks efficiently; Nemotron 3 (120B MoE) is used for synthesis where larger reasoning capacity improves natural-language answer quality. Bigger isn't always better.

## Deep Analysis

### Architecture Components

Agent Memory is implemented as a Cloudflare Worker coordinating three primitives:

- **Durable Objects (DO):** SQLite-backed storage for raw messages and classified memories. Each memory profile gets its own DO instance for strong tenant isolation without infrastructure overhead.

- **Vectorize:** Vector search index over embedded memories. Vectors are created asynchronously after classification.

- **Workers AI:** LLM and embedding models deployed on Cloudflare's network. All AI calls use session affinity headers for prompt caching benefits.

### The Ingestion Pipeline

1. **Deterministic ID generation.** Content-addressed SHA-256 IDs make re-ingestion idempotent.

2. **Two-pass extraction.** Full pass chunks messages at ~10K characters with 2-message overlap; detail pass focuses on concrete values (names, prices, versions) that broad extraction misses.

3. **Verification.** Eight checks covering entity identity, object identity, location context, temporal accuracy, organizational context, completeness, relational context, and inference validity.

4. **Classification.** Memories tagged as Facts (atomic, stable), Events (temporal), Instructions (procedures), or Tasks (ephemeral). Facts and Instructions keyed for supersession.

5. **Storage and async vectorization.** INSERT OR IGNORE prevents duplicates; vectors prepended with 3-5 search queries bridge declarative writing and interrogative search.

### The Retrieval Pipeline

1. **Query analysis + embedding.** Produces ranked topic keys, full-text search terms with synonyms, and HyDE (hypothetical document embedding).

2. **Five parallel channels.** Full-text (Porter stemming), exact fact-key, raw message, direct vector, HyDE vector search.

3. **RRF fusion.** Fact-key matches weighted highest; vectors weighted by signal strength; raw message matches included as safety net with low weight.

4. **Synthesis.** Top candidates passed to LLM to generate natural-language answer. Temporal computations handled deterministically via regex/arithmetic, not LLM.

### Agent Integration Pattern

```typescript
export default {
  async fetch(request: Request, env: Env): Promise<Response> {
    const profile = await env.MEMORY.getProfile("my-project");
    
    // Bulk ingestion at compaction
    await profile.ingest(conversationHistory, { sessionId: "session-001" });
    
    // Direct tool use by model
    const memory = await profile.remember({ 
      content: "API rate limit increased to 10,000 req/s",
      sessionId: "session-001" 
    });
    
    // Recall for retrieval
    const results = await profile.recall("What package manager does the user prefer?");
    console.log(results.result); // "The user prefers pnpm over npm."
    
    return Response.json({ ok: true });
  }
};
```

### Use Cases at Cloudflare

1. **Coding agent memory.** OpenCode plugin with Agent Memory shares knowledge across team members, preventing repeated questions and mistake repetition.

2. **Agentic code review.** Reviewer remembers past feedback patterns, staying quiet on previously flagged but intentionally kept patterns—reviews get less noisy over time.

3. **Chat bots.** Internal chat bot lingers, ingests messages, and answers based on previous conversations.

### Design Principles

- **Retrieval-based over raw filesystem access.** Tight ingestion and retrieval pipelines are superior to giving agents raw DB access, which burns tokens on storage strategy.

- **Managed service with exportable data.** Your memories are yours—every memory is exportable. Trust is earned by making leaving easy.

- **Shared memory across agents, people, and tools.** A memory profile doesn't belong to a single agent; teams can share profiles so knowledge accumulates as durable team asset.

## Open Questions

- How does the supersession chain behave under concurrent modifications to the same topic key? Is there conflict resolution or last-write-wins?
- What is the actual latency P99 for recall with large memory profiles (10K+ memories)? Does vector search scale linearly?
- Are there plans to expose programmatic querying beyond the constrained tool interface? The document mentions it's "useful for edge cases."

## Relationships

- RELATES TO: [[agent-harness|Concept — Agent Harness]]
- RELATES TO: [[context-rot|Concept — Context Rot]]
- RELATES TO: [[retrieval-augmented-memory|Concept — Retrieval-Augmented Memory]]
- RELATES TO: [[managed-agents|Concept — Managed Agents]]
- FEEDS INTO: [[agent-memory-pattern|Pattern — Agent Memory]]

## Backlinks

[[Concept — Agent Harness]]
[[Concept — Context Rot]]
[[Concept — Retrieval-Augmented Memory]]
[[Concept — Managed Agents]]
[[Pattern — Agent Memory]]
