---
title: "Synthesis — Agents that Remember: Introducing Agent Memory — Cloudflare"
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-03
updated: 2026-12-03
sources:
  - id: cloudflare-agent-memory
    type: article
    url: https://blog.cloudflare.com/introducing-agent-memory/
    file: raw/articles/agents-that-remember-introducing-agent-memory.md
    description: "Cloudflare documentation introducing Agent Memory, a managed service that gives AI agents persistent memory, allowing them to recall what matters, forget what doesn't, and get smarter over time."
    author: Tyson Trautmann, Rob Sutter
    published: 2026-04-17
    ingested: 2026-05-06
tags: [agent-memory, cloudflare, ai-agents, persistent-memory, retrieval-augmentation, 2026, source-synthesis]
---

# Synthesis — Agents that Remember: Introducing Agent Memory

## Summary

Cloudflare's **Agent Memory** is a managed service that gives AI agents persistent memory, allowing them to recall what matters, forget what doesn't, and get smarter over time. Rather than relying on ever-growing context windows (which cause context rot and degrade model quality), Agent Memory extracts information from conversations at compaction time and stores it in a retrievable format. Agents can then query this memory at runtime without bloating their context window. The service is built on Cloudflare Workers, using Durable Objects for storage, Vectorize for vector search, and Workers AI for LLM inference. It provides four key operations: `ingest` (bulk extraction at compaction), `remember` (explicit storage by the model), `recall` (search with synthesized answer), and `forget` (remove specific memories).

## Key Insights

### 1. The Context Rot Problem

As context windows grow past one million tokens, the quality of model outputs degrades due to noise, token budget pressure, and diminishing returns on context. Discarding information during compaction causes permanent loss of valuable knowledge. Agent Memory solves this by preserving knowledge on compaction instead of losing it.

### 2. Managed Service Architecture

Agent Memory is a Cloudflare Worker that coordinates three systems:
- **Durable Object**: Stores raw messages and classified memories (SQLite-backed)
- **Vectorize**: Provides vector search over embedded memories
- **Workers AI**: Runs LLMs (Llama 4 Scout 17B for extraction, Nemotron 3 120B for synthesis)

Each memory profile maps to its own Durable Object instance and Vectorize index, ensuring strong tenant isolation.

### 3. Two-Pipeline Architecture

The service separates ingestion and retrieval:

**Ingestion Pipeline** (when harness compacts context):
- Deterministic ID generation: SHA-256 hash of session ID + role + content (truncated to 128 bits) → idempotent re-ingestion
- Parallel full pass (chunks at ~10K characters, 2-message overlap, up to 4 chunks concurrently)
- Detail pass for longer conversations (9+ messages) extracts concrete values missed by broad extraction
- Verification: 8 checks covering entity identity, object identity, location context, temporal accuracy, organizational context, completeness, relational context, and inference validity
- Classification into 4 types: **Facts** (atomic stable knowledge), **Events** (time-bound occurrences), **Instructions** (procedures/workflows), **Tasks** (ephemeral current work)
- Supersession: Facts and instructions get normalized topic keys; new memory with same key supersedes old (version chain)
- Asynchronous vectorization: Embeddings prepended with search queries to bridge declarative memory vs interrogative queries

**Retrieval Pipeline** (when agent searches):
- Query analysis + embedding run concurrently
- Five retrieval channels in parallel: full-text search (Porter stemming), exact fact-key lookup, raw message search, direct vector search, HyDE (Hypothetical Document Embedding) vector search
- Reciprocal Rank Fusion (RRF) merges results with weights: fact-key highest, full-text/HyDE/direct vectors weighted by signal strength, raw messages as safety net
- Synthesis model generates natural-language answer; temporal queries handled deterministically via regex/arithmetic (not LLM)

### 4. Four Operations

Agent Memory exposes a constrained API that keeps memory logic out of the agent's main context:

```javascript
// Get a profile — an isolated memory store shared across sessions, agents, users
const profile = await env.MEMORY.getProfile("my-project");

// Ingest — extract memories from a conversation (typically at compaction)
await profile.ingest([
  { role: "user", content: "Use pnpm, not npm. And dark mode by default." },
  { role: "assistant", content: "Got it — pnpm and dark mode as default." },
], { sessionId: "session-001" });

// Remember — store a single memory explicitly (direct tool use by the model)
const memory = await profile.remember({
  content: "API rate limit increased to 10,000 req/s per zone after the April 10 incident.",
  sessionId: "session-001",
});

// Recall — retrieve memories and get a synthesized answer
const results = await profile.recall("What package manager does the user prefer?");
console.log(results.result); // "The user prefers pnpm over npm."
```

### 5. Memory Types and Supersession

Facts and instructions are keyed and supersede when a new memory has the same topic key, creating a version chain with a forward pointer. Tasks are excluded from the vector index (leaner) but remain discoverable via full-text search. Events are time-bound and don't supersede.

### 6. Shared Memory Across Agents, People, and Tools

A memory profile doesn't have to belong to a single agent. A team can share a profile so that knowledge learned by one person's coding agent is available to everyone: coding conventions, architectural decisions, tribal knowledge that would otherwise be lost during context pruning. A code review bot and a coding agent can share memory so that review feedback shapes future code generation.

### 7. Your Memories Are Yours

Agent Memory is a managed service, but your data is yours. Every memory is exportable. Cloudflare is committed to making it easy to leave — the knowledge your agents accumulate can move with you if your needs change. This vendor-neutrality is essential for long-term trust.

### 8. Use Cases at Cloudflare

Cloudflare uses Agent Memory internally for:
- **Coding agent memory**: Internal OpenCode plugin wires Agent Memory for in-session compaction and across-session persistence. The shared profile means agents know what other team members have already learned.
- **Agentic code review**: The reviewer remembers which comments were relevant in past reviews, which patterns were flagged but kept intentionally. Reviews get less noisy over time.
- **Chat bots**: Internal chat bot ingests message history, lurks and remembers new messages, then answers questions based on previous conversations.

## Deep Analysis

### Agent Memory vs. Existing Approaches

Existing agentic memory systems vary widely:
- **Managed services** (Agent Memory, etc.) handle extraction and retrieval in the background
- **Self-hosted frameworks** (LangChain, LlamaIndex, etc.) require you to run the memory pipeline
- **Constrained APIs** (Agent Memory) vs **raw database access** (gives model full query power, burns tokens on storage strategy)
- **In-context storage** (fits everything into context window) vs **retrieval-based** (Agent Memory uses retrieval to surface only relevant items)

Agent Memory's opinionated, constrained API + retrieval architecture is the right default for production workloads because:
- Tighter ingestion and retrieval pipelines are superior to raw filesystem access
- Better cost and performance characteristics
- Stronger foundation for complex reasoning (temporal logic, supersession, instruction following)

### Implementation Considerations

**Model selection insight**: A bigger, more powerful model isn't always better. Cloudflare uses:
- **Llama 4 Scout (17B, 16-expert MoE)** for extraction, verification, classification, and query analysis
- **Nemotron 3 (120B MoE, 12B active parameters)** for synthesis

Scout handles structured classification tasks efficiently; Nemotron's larger reasoning capacity improves natural-language answer quality.

**Compute isolation**: Each memory profile gets its own Durable Object with SQLite-backed store, providing strong isolation without infrastructure overhead. DO's getByName() addressing means any request can reach the right memory profile by name.

### Vectorization and Embedding Strategy

The embedding text prepends the 3-5 search queries generated during classification to the memory content itself. This bridges the gap between how memories are written (declaratively: "user prefers dark mode") and how they're searched (interrogatively: "what theme does the user want?").

### Temporal Computation Handling

Models are unreliable at date math and temporal computation. Agent Memory handles this deterministically via regex and arithmetic during the synthesis stage, not by asking the LLM to compute dates.

### Background Processing

Vectorization runs asynchronously after the main response returns. Cloudflare sees opportunities to improve memory storage by asynchronously replaying and strengthening connections (similar to how the human brain consolidates memories during sleep) and is currently testing various strategies.

## Open Questions

- How does Agent Memory's supersession model handle conflicting facts from different sources? Is there a conflict resolution mechanism?
- What happens to memories when a session ID is reused vs. a new session ID created for the same logical user?
- Can Agent Memory be integrated with non-Cloudflare agent frameworks? The REST API suggests yes, but how mature is that integration?
- Does the export capability support full migration to another memory system, or just individual memory access?

## Relationships

- RELATES TO: [[model-agents|Model — Agents]] (Agent Memory is a memory layer for AI agents)
- RELATES TO: [[model-retrieval-augmented-generation|Model — Retrieval Augmented Generation]] (Agent Memory uses retrieval-based architecture, though optimized for agent-specific patterns)
- RELATES TO: [[model-openclaw|Model — OpenClaw]] (Agent Memory demonstrates production-scale agent memory patterns relevant to OpenClaw ecosystem)
- RELATES TO: [[model-harness-engineering|Model — Harness Engineering]] (Agent Memory provides infrastructure for harness-level context management)
- RELATES TO: [[model-ai-sdk|Model — AI SDK]] (Vercel's AI SDK includes tools like `bash-tool` for AI-interactive docs; Agent Memory serves a similar role for persistent state)
- FEEDS INTO: [[pattern-agent-context-lifecycle|Pattern — Agent Context Lifecycle]] (Agent Memory formalizes the compaction stage of agent context lifecycle)
- FEEDS INTO: [[pattern-persistent-memory|Pattern — Persistent Memory]] (Agent Memory operationalizes persistent memory for agents)

## Key Takeaways

1. **Persistent memory ≠ growing context window**: Agent Memory preserves knowledge across compaction without bloating context, avoiding context rot
2. **Managed service with vendor-neutrality**: Cloudflare provides the service but makes memories exportable, enabling trust through easy migration
3. **Two-pipeline architecture**: Separation of ingestion (extraction → verification → classification → supersession) and retrieval (multi-channel RRF fusion → synthesis) enables optimization
4. **Constrained API surface**: The model interacts with memory via `ingest`/`remember`/`recall`/`forget` tools, not raw database queries, preventing token waste on storage strategy
5. **Shared memory across agents**: Memory profiles can be shared across people, agents, and tools, turning ephemeral knowledge into durable team assets

## Implementation Guidance

To integrate Agent Memory (or similar persistent memory) into an agent system:

1. **Define memory profile structure**: Create isolated memory stores per project/team/agent, not one global memory
2. **At compaction time**: Ship conversation history to memory service for `ingest` before discarding context
3. **At tool call time**: Provide `remember` and `recall` tools to the model so it can explicitly store and query memories
4. **At response time**: Include `recall` results as context without exceeding token limits (only top-k relevant memories)
5. **Periodic review**: Export and audit memories to ensure quality and catch drift or incorrect supersession chains

For OpenClaw or similar self-hosted systems, similar patterns apply:
- Extract memories at compaction (not loss)
- Store in a dedicated memory store (database/file/DO)
- Provide constrained tools for `remember`/`recall`/`forget`
- Use retrieval (not raw context) to surface memories at query time

## References

- Original article: https://blog.cloudflare.com/introducing-agent-memory/
- Cloudflare Agents documentation: https://developers.cloudflare.com/agents/
- Cloudflare Agents SDK memory: https://developers.cloudflare.com/agents/concepts/memory/

## Backlinks

[[Model — Agents]]
[[Model — Retrieval Augmented Generation]]
[[Model — OpenClaw]]
[[Model — Harness Engineering]]
[[Model — AI SDK]]
[[Pattern — Agent Context Lifecycle]]
[[Pattern — Persistent Memory]]
