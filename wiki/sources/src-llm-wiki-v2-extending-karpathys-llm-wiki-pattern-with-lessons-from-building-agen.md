---
title: "LLM Wiki v2 — Extending Karpathy's Pattern with Production Lessons"
aliases:
  - "LLM Wiki v2 — Rohit Gupta et al."
type: source-synthesis
domain: ai-agents
subdomain: persistent-memory
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-09
updated: 2026-12-09
sources:
  - id: llm-wiki-v2-gist-2067ab416f7bbe447c1977edaaa681e2
    type: article
    url: https://gist.github.com/rohitg00/2067ab416f7bbe447c1977edaaa681e2
    file: raw/articles/llm-wiki-v2-extending-karpathys-llm-wiki-pattern-with-lessons-from-building-agen.md
    description: "Extended LLM Wiki pattern with production lessons from agentmemory — Rohit Gupta, Apr 8 2026."
    author: Rohit Gupta
    published: 2026-04-08
    ingested: 2026-04-08
tags: [llm-wiki, knowledge-management, persistent-memory, agent-memory, production-patterns, 2026, source-synthesis]
---

# LLM Wiki v2 — Extending Karpathy's Pattern with Production Lessons

**Original idea:** [Andrej Karpathy's LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)  
**Extended by:** Rohit Gupta  
**Date:** April 8, 2026  
**Extension source:** https://gist.github.com/rohitg00/2067ab416f7bbe447c1977edaaa681e2  
**Production use:** [[agent-memory]] engine (rohitg00/agentmemory)

---

## Summary

This document extends Karpathy's original LLM Wiki pattern — a method for building personal knowledge bases using LLMs — with **practical production lessons** learned by running the pattern at scale in the `agentmemory` project. It identifies five critical gaps in the original approach: memory lifecycle, knowledge graph structure, scalable search, automation hooks, and quality governance. Each gap is addressed with concrete mechanisms that turn a fragile personal wiki into a robust, self-maintaining knowledge engine.

---

## Key Insights

1. **The original pattern is fragile at scale** — Karpathy's LLM Wiki works well for small collections (<100 pages) but breaks when the index page becomes too long for the LLM context window and when stale or contradictory claims accumulate.

2. **Knowledge has a lifecycle, not a permanent state** — Confidence decays over time and strengthens with reinforcement. A fact confirmed 24 hours ago matters more than one from six months ago. The wiki should automatically deprioritize old, unverified claims rather than treating them as equally valid.

3. **Structure beats flat pages** — Typed relationships (`uses`, `depends_on`, `contradicts`, `supersedes`) enable graph traversal that catches connections keyword search misses. Entity extraction turns freeform text into navigable nodes in a knowledge graph.

4. **Automation is non-negotiable for 24/7 operation** — Manual bookkeeping causes wikis to rot. Event hooks (on source ingest, session end, query, memory write) keep the wiki self-maintaining. Humans provide direction; automation handles filing, linting, and consolidation.

5. **Quality must be enforced, not assumed** — LLMs can generate plausible but incorrect content. Quality scoring, self-healing lint, and contradiction resolution ensure the wiki earns trust over time. The Memex is buildable because we have librarians that actually do the work.

---

## Core Extension: Five Production Gaps

The original wiki pattern works for small collections but breaks at scale. LLM wikis are especially vulnerable because every edit and query goes through an unbounded language model context window. LLM Wiki v2 adds machinery to keep the wiki healthy and useful as it grows.

### 1. Memory Lifecycle

**Problem:** The original treats all wiki content as equally valid forever. In practice, knowledge has a lifecycle: recent facts matter more than old ones; well-confirmed patterns are more reliable than one-off observations.

**Solutions:**
- **Confidence scoring** — Every fact carries a confidence score reflecting source count, last confirmation, and contradictions.
- **Supersession** — When new information contradicts old, the new entry explicitly supersedes the old (linked, timestamped, stale marker).
- **Forgetting** — Facts not accessed or reinforced for months gradually fade from priority (Ebbinghaus forgetting curve).
- **Consolidation tiers** — Raw observations → episodic memory → semantic memory → procedural memory, each tier more compressed and longer-lived.

### 2. Typed Knowledge Graph

**Problem:** Pages with simple `[[wikilinks]]` work for small collections but lose structural meaning at scale. Not all relationships are equal.

**Solutions:**
- **Entity extraction** — When ingesting a source, extract structured entities (people, projects, libraries, concepts, files, decisions) with types and attributes.
- **Typed relationships** — Different relationship types (`uses`, `depends_on`, `contradicts`, `caused`, `fixed`, `supersedes`) carry semantic weight and affect query behavior.
- **Graph traversal** — Queries start at a node and walk edges (`depends_on`, `uses`) to discover downstream impacts automatically.

The graph augments, not replaces, wiki pages. Pages are for reading; the graph is for navigation and discovery.

### 3. Hybrid Search That Scales

**Problem:** The original relies on `index.md` (a single catalog file listing every page), which becomes too long for the LLM to read in one pass beyond ~100–200 pages.

**Solutions:**
- **BM25** — Keyword matching with stemming and synonym expansion.
- **Vector search** — Semantic similarity via embeddings.
- **Graph traversal** — Entity-aware relationship walking.

Results are fused with reciprocal rank fusion. Each stream catches what the others miss:
- BM25 finds exact terms.
- Vectors find semantic similarity.
- The graph finds structural connections.

`index.md` remains as a human-readable catalog but is no longer the LLM's primary search mechanism.

### 4. Event-Driven Automation

**Problem:** The original is manual. You drop a source and tell the LLM to process it. You remember to run lint. You decide when to file an answer back.

**Solutions:** Hooks fire automatically on events:
- **On new source** — Auto-ingest, extract entities, update graph, update index.
- **On session start** — Load relevant context from the wiki based on recent activity.
- **On session end** — Compress session into observations, file insights.
- **On query** — Check if the answer is worth filing back (quality score > threshold).
- **On memory write** — Check for contradictions, trigger supersession.
- **On schedule** — Periodic lint, consolidation, retention decay.

The human remains in the loop for curation and direction; automation handles bookkeeping.

### 5. Quality and Governance

**Problem:** Not all LLM-generated content is good; without controls, the wiki accumulates noise.

**Solutions:**
- **Quality scoring** — Every piece of content gets a score (structure, citation, consistency). Low-quality content is flagged or rewritten.
- **Self-healing lint** — Lint automatically fixes what it can (orphan pages get linked; stale claims get marked; broken references repaired).
- **Contradiction resolution** — The LLM proposes which claim is more likely correct (source recency, authority, supporting observations). Human overrides if needed.
- **Privacy filtering** — On ingest, strip sensitive data (API keys, tokens, PII).
- **Audit trail** — Every operation logged (timestamp, what changed, why).

---

## Implementation Spectrum

All extensions are modular; you don't need everything on day one.

| Level | Features | When to add |
|-------|----------|-------------|
| **MVP** | Raw sources + wiki pages + index.md + schema | Start here. Works for <100 pages. |
| **Add lifecycle** | Confidence scoring, supersession, retention decay | When the wiki grows past ~100 pages and stale claims appear. |
| **Add structure** | Entity extraction, typed relationships, knowledge graph | When keyword search misses important connections. |
| **Add automation** | Auto-ingest hooks, auto-lint, context injection | When manual bookkeeping becomes a burden. |
| **Add scale** | Hybrid search, consolidation tiers, quality scoring | When the wiki passes ~200 pages. |
| **Add collaboration** | Mesh sync, shared/private scoping, work coordination | When multiple agents or people contribute to the same wiki. |

---

## Why This Matters

Karpathy's original insight remains correct: **the bottleneck is bookkeeping, and LLMs eliminate that bottleneck.** What LLM Wiki v2 adds is the machinery that keeps the wiki healthy as it scales:
- **Lifecycle management** so knowledge doesn't rot.
- **Structure** so connections aren't lost.
- **Automation** so humans focus on thinking rather than filing.
- **Quality controls** so the wiki earns trust over time.

The Memex is finally buildable — not because we have better documents or better search, but because we have librarians that actually do the work.

---

## Relationships

- **SOURCES** [[agent-memory]] — Production engine implementing this pattern (rohitg00/agentmemory)
- **RELATES TO** [[iii-engine]] — Backend powering agentmemory (iii-hq/iii)
- **RELATES TO** [[2026-llm-operations-stack]] — Knowledge management layer of the 2026 LLM ops stack
- **RELATES TO** [[persistent-memory-patterns]] — Other persistent memory approaches for AI agents

---

## Backlinks

[[agent-memory]]
[[persistent-memory-patterns]]
[[2026-llm-operations-stack]]
[[agent-workflow-patterns]]
