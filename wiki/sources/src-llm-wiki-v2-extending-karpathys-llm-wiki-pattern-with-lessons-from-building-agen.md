---
title: "LLM Wiki v2 — Extending Karpathy's LLM Wiki Pattern with Lessons from Building Agentmemory"
type: source-synthesis
domain: knowledge-systems
status: draft
confidence: high
created: 2026-12-22
updated: 2026-12-22
sources:
  - id: llm-wiki-v2-extending-karpathys-llm-wiki-pattern-with-lessons-from-building-agen
    type: article
    url: https://gist.github.com/rohitg00/2067ab416f7bbe447c1977edaaa681e2
    title: "LLM Wiki v2 — extending Karpathy's LLM Wiki pattern with lessons from building agentmemory"
    author: rohitg00
    ingested: 2026-04-08
tags:
  - knowledge-management
  - llm-memory
  - knowledge-graph
  - agent-memory
  - wiki-architecture
  - lifecycle-management
relationships:
  - verb: extends
    targets:
      - LLM Wiki Pattern
  - verb: complements
    targets:
      - Memory Lifecycle Management
  - verb: relates-to
    targets:
      - Wiki Knowledge Graph
      - Knowledge Evolution Pipeline
---

> [!warning] Duplicate-source note (2026-12-22)
> This raw source (`raw/articles/llm-wiki-v2-extending-karpathys-llm-wiki-pattern-with-lessons-from-building-agen.md`) was
> already synthesized on 2026-04-08 as
> [[src-llm-wiki-v2-agentmemory|Synthesis — LLM Wiki v2 — Extending Karpathy's Pattern with Agentmemory Lessons]],
> which additionally carries Deep Analysis, answered open questions, and cross-referenced vault context. This page is a
> second, complementary synthesis emphasizing the implementation spectrum, privacy/governance, and crystallization sections.
> Both are retained per the adding-≠-discarding doctrine; this page is the secondary entry point, the 2026-04-10 page is canonical.

## Summary

A production-hardened extension of Andrej Karpathy's original LLM Wiki idea, written from lessons learned building [agentmemory](https://github.com/rohitg00/agentmemory), a persistent memory engine for AI coding agents. The core insight of the original — "stop re-deriving, start compiling" — stands: RAG retrieves and forgets, while a wiki accumulates and compounds. The three-layer architecture (raw sources, wiki, schema) and basic operations (ingest, query, lint) are the right foundation, but this document adds what breaks at scale and what keeps a wiki useful rather than rotting: memory lifecycle, knowledge-graph structure, scalable search, automation, quality controls, collaboration, privacy governance, and crystallization.

## Key Insights

### The missing layer: memory lifecycle
The original treats all wiki content as equally valid forever; in practice knowledge has a lifecycle.
- **Confidence scoring**: every fact carries a score based on how many sources support it, how recently it was confirmed, and whether anything contradicts it. Confidence decays with time and strengthens with reinforcement, turning the wiki into a living model where the LLM can distinguish "fairly sure about X" from "less sure about Y."
- **Supersession**: when new information contradicts an existing claim, the new claim explicitly supersedes the old one — linked, timestamped, old version preserved but marked stale. Version control for knowledge, not just files.
- **Forgetting**: a retention curve (Ebbinghaus-style exponential decay, reset by each reinforcement) deprioritizes stale facts rather than deleting them. Architecture decisions decay slowly; transient bugs decay fast.
- **Consolidation tiers**: working memory (recent raw observations) → episodic memory (session summaries) → semantic memory (cross-session facts) → procedural memory (workflows from repeated semantics). Each tier is more compressed, more confident, and longer-lived; information is promoted upward as evidence accumulates.

### Beyond flat pages: the knowledge graph
- **Entity extraction**: ingestion should extract typed structured entities (people, projects, libraries, concepts, files, decisions), not just prose.
- **Typed relationships**: "uses," "depends on," "contradicts," "caused," "fixed," "supersedes" carry different semantic weight than a bare "relates to" link.
- **Graph traversal for queries**: an impact question ("what breaks if we upgrade Redis?") should walk `depends on`/`uses` edges outward from the Redis node, catching connections keyword search misses. The graph augments pages — pages are for reading, the graph is for navigation and discovery.

### Search that actually scales
`index.md` works to maybe 100–200 pages; beyond that, use **hybrid search** fusing BM25 (keyword), vector search (semantic), and graph traversal (structural) with reciprocal rank fusion. Each stream catches what the others miss. Keep index.md as a human-readable catalog, not the LLM's primary search past ~100 pages.

### Automation: from manual to event-driven
The biggest practical gap in the original is that everything is manual. Event-driven hooks remove the bookkeeping burden that makes people abandon wikis: on new source (auto-ingest, extract entities, update graph/index), on session start (load relevant context), on session end (compress into observations, file insights), on query (file back high-quality answers), on memory write (contradiction check, trigger supersession), on schedule (lint, consolidation, retention decay). Humans stay in the loop for curation and direction.

### Quality and self-correction
- **Score everything**: every LLM-written piece of content gets a quality score (structure, citations, consistency); sub-threshold content is flagged or rewritten.
- **Self-healing**: lint should automatically fix what it can — link orphans, mark stale claims, repair broken cross-references — so the wiki trends toward health on its own.
- **Contradiction resolution**: beyond flagging, the LLM should propose which claim is more likely correct from source recency, authority, and number of supporting observations, with human override available.

### Multi-agent and collaboration
- **Mesh sync**: parallel agents merge observations into a shared wiki; last-write-wins for most cases, timestamp-based resolution with manual override for conflicts.
- **Shared vs. private scoping**: personal knowledge rolls up into shared knowledge when promoted.
- **Work coordination**: lightweight "who's doing what / what's blocked / what's done" tracking to prevent duplicate work — not a full task system.

### Privacy and governance
- **Filter on ingest**: strip API keys, tokens, passwords, and PII automatically before anything hits the wiki.
- **Audit trail**: log every operation (ingest, edit, delete, query) with timestamp, what changed, and why — the accountability layer.
- **Bulk operations with governance**: bulk-delete, export, and entity-merge operations must be audited and reversible.

### Crystallization: compounding from exploration
Take a completed chain of work (research thread, debugging session, analysis) and automatically distill it into a structured digest — question, findings, entities involved, lessons — as a first-class wiki page, with lessons extracted as standalone facts. Explorations are sources, just like articles or papers.

### Output formats beyond markdown
Outputs should match audience and question: comparison tables, timelines, dependency graphs, slide decks, JSON/CSV exports, or a brief for a teammate.

### The schema is the real product
The schema document (CLAUDE.md, AGENTS.md) is the most important file in the system — it turns a generic LLM into a disciplined knowledge worker by encoding entity types, ingest rules, page-vs-update policy, quality standards, contradiction handling, consolidation schedules, and privacy scoping. You and the LLM co-evolve it; it is transferable to others in the same domain.

## Implementation Spectrum

The pattern is modular; pick an entry point by need:
1. **Minimal viable wiki**: raw sources + pages + index.md + a schema describing ingest/query/lint. It works — start here.
2. **Add lifecycle**: confidence scoring, supersession, basic retention decay — prevents the junk-drawer failure mode.
3. **Add structure**: entity extraction, typed relationships, knowledge graph.
4. **Add automation**: hooks for auto-ingest, auto-lint, context injection — maintenance burden drops to near zero.
5. **Add scale**: hybrid search, consolidation tiers, quality scoring — needed past a few hundred pages.
6. **Add collaboration**: mesh sync, shared/private scoping, work coordination.

## Relevance to This Vault

This source describes the same architecture this information hub implements (raw → wiki → schema), and its lifecycle/quality ideas map onto the hub's maturity promotion and validation gates. Notably, the article's "consolidation tiers … promote as evidence accumulates" is the same principle behind this hub's rule that lessons/patterns/decisions are human-promoted, not auto-promoted — the article's crystallization model argues for automated distillation of completed work, while the hub deliberately keeps promotion gated.

## Notes

- Source is a gist (documentation), ingested 2026-04-08; built on Karpathy's original LLM Wiki idea file (gist 442a6bf555914893e9891c11519de94f) and the agentmemory engine on iii-engine.
## Relationships

- EXTENDS [[LLM Wiki Pattern]] — v2 adds lifecycle, graph, automation, and scale machinery to Karpathy's original pattern.
- COMPLEMENTS [[Memory Lifecycle Management]] — confidence scoring, supersession, and retention decay operationalize the lifecycle ideas.
- RELATES-TO [[Wiki Knowledge Graph]] — entity extraction, typed relationships, and graph traversal as the query substrate.
- RELATES-TO [[Knowledge Evolution Pipeline]] — consolidation tiers mirror the working → episodic → semantic → procedural promotion ladder.
