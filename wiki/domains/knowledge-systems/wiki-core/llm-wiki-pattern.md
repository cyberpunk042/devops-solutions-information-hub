---
title: LLM Wiki Pattern
aliases:
  - "LLM Wiki Pattern"
type: concept
layer: 2
maturity: growing
domain: knowledge-systems
status: synthesized
confidence: high
created: 2026-04-08
updated: 2026-12-25
authorship_note: "agent-authored; 2026-12-25 ecosystem-membership banner added by unattended evolution agent (historical text retained verbatim)"
sources:
  - id: note-operator-directive-2026-12-21-openarms-deprecated
    type: directive
    file: raw/notes/2026-12-21-operator-directive-info-hub-outdated-openarms-deprecated.md
    title: Operator directive — hub outdated; OpenArms deprecated (verbatim)
    ingested: 2026-12-21
  - id: src-karpathy-claude-code-10x
    type: youtube-transcript
    file: raw/transcripts/karpathy-claude-code-10x.txt
    title: Andrej Karpathy Just 10x'd Everyone's Claude Code
    ingested: 2026-04-08
  - id: src-karpathy-llm-wiki-idea-file
    type: documentation
    url: https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f
    file: raw/articles/karpathy-llm-wiki-idea-file.md
    title: Karpathy LLM Wiki Idea File
    ingested: 2026-04-08
  - id: src-llm-wiki-v2-agentmemory
    type: documentation
    url: https://gist.github.com/rohitg00/2067ab416f7bbe447c1977edaaa681e2
    file: raw/articles/llm-wiki-v2-extending-karpathys-llm-wiki-pattern-with-lessons-from-building-agen.md
    title: LLM Wiki v2 -- Extending Karpathy's LLM Wiki Pattern with Lessons from Building Agentmemory
    ingested: 2026-04-08
tags: [llm-wiki, knowledge-base, markdown, karpathy, second-brain, index-files, memex, schema, compounding-knowledge]
---

# LLM Wiki Pattern

> [!warning] Ecosystem-membership note — 2026-12-25 (evolution-agent sweep)
> The OpenFleet `kb_sync.py` → LightRAG "already implemented" claims below (and the
> `[[openfleet|OpenFleet]]` USED BY edge / backlink) are **historical ecosystem
> references**, not live integration. Per operator directive 2026-12-21 (verbatim,
> sacrosanct —
> `raw/notes/2026-12-21-operator-directive-info-hub-outdated-openarms-deprecated.md`):
> *"it still talk about openarms but that is deprecated, an old idea no longer
> needed"*. Ground truth re-probed 2026-12-25: `~/OpenFleet`, `~/openfleet`,
> `~/OpenArms`, `~/openarms`, `~/AICP`, `~/devops-control-plane` all absent from
> ai-workstation; no `manifest.json` exists at hub root. The **pattern knowledge
> stands** (Karpathy's index + interlink + compounding-maintenance architecture is
> executor-agnostic) and is what this hub implements today; the LightRAG upgrade-path
> remains a *documented option*, not a running component (see
> [[llm-wiki-vs-rag|LLM Wiki vs RAG]] 2026-12-25 banner and
> [[wiki-knowledge-graph|Wiki Knowledge Graph]] 2026-12-25 banner). Live anchors:
> sovereign-os + OpenClaw ([[reference-sovereign-os-current-model-profile-2026-12|Sovereign-OS
> current models & active profile (2026-12)]], [[ecosystem/_index|Ecosystem index]]).
> All historical text is retained verbatim (adding ≠ discarding).

## Summary

The LLM Wiki Pattern is Andrej Karpathy's approach to building personal knowledge bases using LLMs and plain markdown files. Rather than relying on vector databases and embedding pipelines, you maintain a structured folder of markdown files with indexes and interlinks that an LLM can read, navigate, and maintain. The LLM ingests raw source documents, autonomously creates wiki pages with summaries and relationship links, and maintains a master index. Knowledge compounds over time — unlike ephemeral chat conversations — while keeping infrastructure as simple as a folder of text files. The core philosophical insight: "Humans abandon wikis because the maintenance burden grows faster than the value. LLMs don't get bored. The wiki stays maintained because the cost of maintenance is near zero."

> [!info] Pattern Architecture Reference Card
>
> | Component | What It Is | Role |
> |-----------|-----------|------|
> | `raw/` | Source material (any format) | Input layer — provenance preserved permanently |
> | `wiki/` | LLM-generated structured pages | Knowledge layer — compounds over time |
> | `index.md` | Master navigation to all pages | Replaces vector search with structural navigation |
> | `_index.md` (per domain) | Domain-level navigation | Scalable sub-indexes for hierarchical browsing |
> | `CLAUDE.md` | Schema + instructions for the LLM | "The most important file" — co-evolved, not static |
> | `log.md` | Operation history | Audit trail for all wiki changes |
>
> **Three core operations:** Ingest (process source → 10-15 pages), Query (search → synthesize → file answer back as new page), Lint (health checks for contradictions, stale claims, orphans).

## Key Insights

### The Compounding Principle

> [!tip] Knowledge compounds — the wiki is a persistent artifact, not an ephemeral chat
> Normal AI conversations are ephemeral — context vanishes after the session. The wiki pattern makes knowledge persist and accumulate. Each new source enriches the existing graph of relationships. Critically, when a query produces a valuable comparison or connection, it gets filed back as a new wiki page: "Your explorations compound just like ingested sources do." This is the key feedback loop that distinguishes the pattern from a simple document store.

**Automatic relationship discovery.** When processing a source, the LLM doesn't create a single page — it may produce 5, 10, or 25 pages depending on content density, automatically discovering cross-links between them. The wiki grows denser and more interconnected with each ingestion without manual curation.

**Token efficiency through structure.** Converting scattered files into a structured wiki reduces token consumption dramatically. One user reported 95% token reduction after migrating 383 files into the wiki format. The structure IS the optimization — indexes eliminate the need to load everything into context.

### The Human-AI Division of Labor

> [!abstract] "The human curates sources and thinks about what it all means. The LLM does everything else."
> Karpathy's division: human as curator, LLM as librarian. "Obsidian is the IDE; the LLM is the programmer; the wiki is the codebase." Three independent sources converge on the same boundary: (1) Karpathy's "librarian vs curator", (2) Harness Engineering's 5-verb workflow where humans approve Plan before Work, (3) the Knowledge Evolution Pipeline's `--review` flag as the explicit human gate at growing → mature.

### The Schema Is the Real Product

> [!warning] CLAUDE.md is "the most important file in the system"
> The schema document is not static configuration — it is something "you and the LLM co-evolve over time as you figure out what works for your domain." The LLM Wiki v2 extends this further: the schema encodes entity types, ingestion workflows, quality standards, and contradiction handling. It is transferable domain operational knowledge — more valuable than any individual page because it governs how ALL pages are created.

### Architecture and Scale

**Index-driven navigation replaces similarity search.** The LLM maintains index files with links to every concept, tool, and source. This replaces RAG's vector similarity search with explicit structural navigation. Karpathy confirms: "works surprisingly well at moderate scale (~100 sources, ~hundreds of pages)."

**Customizable and multi-vault.** Karpathy left the prompt intentionally vague for adaptation. Flat files or domain subfolders. Separate vaults for different purposes (research, personal) connected to different agents.

**Broad use cases.** Personal (goals, health), Research (papers with evolving thesis), Reading ("think fan wikis like Tolkien Gateway"), Business/team (Slack threads, meeting transcripts), and more (competitive analysis, due diligence, trip planning, course notes).

> [!abstract] Memex lineage
> Karpathy connects the pattern to Vannevar Bush's 1945 Memex — "private, actively curated, with the connections between documents as valuable as the documents themselves. The part he couldn't solve was who does the maintenance. The LLM handles that."

## Deep Analysis

The LLM Wiki Pattern represents a shift in how we think about AI knowledge management. Traditional approaches treat the knowledge retrieval problem as a search problem — embed everything into vectors, find nearest neighbors. Karpathy's insight: at small to medium scale (up to hundreds of pages, ~500K words), a well-organized set of markdown files with explicit indexes is both simpler and more effective.

The pattern works because modern LLMs with large context windows can read an index, identify relevant pages, follow links, and synthesize with full contextual understanding. This is fundamentally different from vector similarity search, which retrieves chunks based on surface semantics without understanding structural relationships between documents.

The architecture is self-improving: each ingestion updates indexes, creates cross-references, and may restructure existing pages. The wiki becomes denser and more interconnected without manual curation beyond feeding raw sources.

A practical advantage is radical simplicity. No databases, no embedding models, no infrastructure. Just files on disk — version-controlled with Git, synced with any tool, referenced from any Claude Code project via CLAUDE.md. "The wiki is just a git repo of markdown files. You get version history, branching, and collaboration for free."

> [!warning] Scale limitation
> At hundreds of pages the pattern works well. At millions of documents, indexes become too large for context and sequential link-following becomes slow compared to vector search. The v2 document identifies the boundary at ~100-200 pages for index-only navigation and proposes hybrid search (BM25 + vector + graph traversal). For enterprise-scale, traditional RAG or knowledge graph solutions may be necessary.

### Evolution: LLM Wiki v2 Extensions

> [!info] Maturation path from personal tool to production system
>
> | Extension | What It Adds | Impact |
> |-----------|-------------|--------|
> | Memory lifecycle | Confidence scoring, supersession, forgetting (Ebbinghaus), 4-tier consolidation | Flat store → probabilistic model |
> | Typed knowledge graph | Entity extraction, typed relationships ("uses", "contradicts") | Text search → graph traversal |
> | Event-driven automation | Hooks (on-new-source, on-session-end, on-query, on-schedule) | Manual operations → automated bookkeeping |
> | Self-healing lint | Auto-fix orphans, stale claims, broken cross-refs, contradiction resolution | Flagging → self-correcting |
> | Schema as product | Schema encodes transferable domain operational knowledge | Configuration → the real product |
>
> Implementation spectrum: start with minimal viable wiki (Karpathy's original), progressively add lifecycle, structure, automation, scale, and collaboration.

### This Wiki as Practitioner Instance

> [!example]- How this wiki implements the LLM Wiki Pattern (as of 2026-04-13)
>
> | Pattern Component | This Wiki's Implementation |
> |-------------------|---------------------------|
> | Raw sources | `raw/` with articles, transcripts, notes, dumps (114 files) |
> | Structured pages | `wiki/` with 297 pages across 10+ domains, 1,982 relationships |
> | Index navigation | Hierarchical: `wiki/index.md` + per-domain `_index.md` |
> | Schema co-evolution | CLAUDE.md at ~300 lines, evolved from simple instructions to full methodology engine with 16 models, 22 standards pages |
> | Three operations | `pipeline post` (6-step ingest chain), MCP wiki_search (query), `tools/lint.py` (lint) |
> | Compounding queries | Answered Open Questions filed back as page content |
> | v2 extensions | Maturity lifecycle (seed→canonical), typed relationships (15 verbs), event-driven pipeline chains, self-healing obsidian.py, ecosystem project profiles |
> | Git as infrastructure | Full version history, branching for features |
> | Scale approach | 297 pages (approaching index-only ceiling), LightRAG upgrade path documented |

## Open Questions

- ~~At what exact scale does the wiki pattern start to degrade compared to vector-based RAG?~~ **PARTIALLY RESOLVED (2026-04-15):** **The ceiling is ~200 pages for index-only navigation; this wiki is at 334 pages and past it structurally** — but operational because the graph-RAG upgrade-path ([[wiki-first-with-lightrag-upgrade-path|decision]]) is already available via OpenFleet's `kb_sync.py` which reads `## Relationships` into a LightRAG graph (2,295 explicit relationships). The degradation is **gradual** at the navigation layer (index becomes harder to read in one LLM pass) but **mitigated-by-graph** at the query layer (graph traversal is O(relationships) not O(pages)). Exact sharp-vs-gradual at query-accuracy level requires empirical benchmarking still.
- ~~Can the wiki structure be automatically migrated to a graph database or RAG pipeline when scale demands it, preserving the relationships?~~ **RESOLVED (2026-04-15):** **Yes — already implemented.** OpenFleet's `kb_sync.py` parses the wiki's `## Relationships` sections (via regex `^([A-Z][A-Z /\-]+?):\s*(.+)$`) and writes them into LightRAG. Per [[four-project-ecosystem|Four-Project Ecosystem]]: 2,295 explicit relationships from 219 KB entries, no separate graph database needed on the wiki side — the markdown-embedded relationships ARE the source of truth, and `kb_sync.py` is the migration adapter. Migration is continuous (runs on change), not a one-time event. No Neo4j/ArangoDB needed unless scale pushes beyond LightRAG's ceiling.
- ~~Is there a recommended approach for merging multiple single-user wikis into a shared team wiki?~~ **PARTIALLY RESOLVED (2026-04-15):** **This wiki's current approach is hub-and-spoke, NOT mesh-merge.** Per [[ecosystem-feedback-loop-wiki-as-source-of-truth|Ecosystem Feedback Loop]]: this wiki is the hub; sister projects (AICP, OpenFleet, etc.) maintain their own wikis and feed lessons back via the gateway contribution flow (`python3 -m tools.gateway contribute ...`). Contributions land in `00_inbox`; promotion through the maturity ladder happens with operator review. Hub-and-spoke avoids the semantic-conflict problem of mesh sync by making the hub authoritative. For true mesh sync (multiple peers writing to the same graph), the LLM Wiki v2 last-write-wins proposal is still genuinely external — this wiki doesn't need it because the hub-and-spoke topology is operationally sufficient at 5-project scale.

### Answered Open Questions

**Resolved by wiki cross-reference** (2026-04-15):

- **Scale ceiling ~200 pages for index-only; LightRAG graph-layer mitigates** — wiki is at 334 pages past the ceiling, but graph layer is operational via `kb_sync.py`.
- **Automatic migration to graph DB/RAG** — already implemented via `kb_sync.py`. Markdown `## Relationships` is the source of truth; migration is continuous.
- **Multi-user wiki merge (partial)** — hub-and-spoke works at ecosystem scale via gateway contribution flow. Mesh-sync with conflict resolution still external.

## Answered Questions

> [!example]- How does the pattern handle conflicting sources?
> The Knowledge Evolution Pipeline implements a maturity ladder (seed → growing → mature → canonical) where each promotion requires multi-source synthesis. When sources conflict, the scorer favors higher source counts and cross-domain references — the more corroborated claim accumulates more relationships. The `--review` flag surfaces candidates for human inspection before mature → canonical promotion. The v2 document proposes automated contradiction resolution; this wiki handles it through promotion gates and human review.

> [!example]- Optimal index granularity — master or hierarchical?
> This wiki uses hierarchical sub-indexes: each domain folder has `_index.md`, and a master `wiki/index.md` serves as top-level navigation. The ingestion pipeline automatically maintains both levels as part of the `post` chain. Hierarchical is correct because the master index becomes too large for single-pass navigation beyond ~50 pages, while domain indexes remain scannable at all scales this wiki will reach.

> [!example]- How does CLAUDE.md evolve in practice?
> This wiki's schema has evolved from simple frontmatter fields to include: 12 explicit page types, status lifecycle (raw → processing → synthesized → verified → stale), confidence levels, maturity levels (seed → canonical), and ingestion modes (auto, guided, smart). This is the v2 document's "schema co-evolution" made concrete — compare early Karpathy prompts (minimal) with this project's current CLAUDE.md (comprehensive operational knowledge).

> [!example]- Are LLM Wiki Pattern and Skills Architecture structurally parallel?
> Yes. Both use markdown files as LLM-readable persistent artifacts that compound over time. Wiki pages accumulate synthesized knowledge; skill files accumulate operational knowledge. Both have index structures, both compound through iterative refinement, both solve the same maintenance problem (LLM does bookkeeping). This confirms the LLM Wiki Pattern is an instance of a more general "LLM-readable persistent artifact" pattern.

> [!example]- Is the human-AI boundary independently derived?
> Three sources converge: (1) Karpathy's "librarian vs curator", (2) Harness Engineering's Plan-before-Work approval, (3) Knowledge Evolution's `--review` flag at growing → mature. All independently place the human at the same point: direction-setting and critical transition validation. The LLM handles all maintenance and bookkeeping. Convergence across independent sources strengthens reliability.

### How This Connects — Navigate From Here

> [!abstract] From This Page → Related Knowledge
>
> | Direction | Go To |
> |-----------|-------|
> | **What principle applies?** | [[right-process-for-right-context-the-goldilocks-imperative|Principle — Right Process for Right Context — The Goldilocks Imperative]] |
> | **What is my identity?** | [[project-self-identification-protocol|Project Self-Identification Protocol — The Goldilocks Framework]] |
> | **System map** | [[methodology-system-map|Methodology System Map]] |

## Relationships

- DERIVED FROM: [[src-karpathy-claude-code-10x|Synthesis — Karpathy LLM Wiki Method via Claude Code]]
- DERIVED FROM: [[src-karpathy-llm-wiki-idea-file|Synthesis — Karpathy's LLM Wiki Idea File]]
- DERIVED FROM: [[src-llm-wiki-v2-agentmemory|Synthesis — LLM Wiki v2 -- Extending Karpathy's Pattern with Agentmemory Lessons]]
- COMPARES TO: [[llm-wiki-vs-rag|LLM Wiki vs RAG]]
- ENABLES: [[wiki-ingestion-pipeline|Wiki Ingestion Pipeline]]
- ENABLES: [[memory-lifecycle-management|Memory Lifecycle Management]]
- ENABLES: [[wiki-knowledge-graph|Wiki Knowledge Graph]]
- ENABLES: [[wiki-event-driven-automation|Wiki Event-Driven Automation]]
- USED BY: [[obsidian-knowledge-vault|Obsidian Knowledge Vault]]
- FEEDS INTO: [[llm-knowledge-linting|LLM Knowledge Linting]]
- RELATES TO: [[claude-code-context-management|Claude Code Context Management]]
- RELATES TO: [[notebooklm|NotebookLM]]
- RELATES TO: [[skills-architecture-patterns|Skills Architecture Patterns]]
- RELATES TO: [[agentic-search-vs-vector-search|Agentic Search vs Vector Search]]
- CONTRASTS WITH: [[lightrag|LightRAG]]
- USED BY: [[openfleet|OpenFleet]] <!-- historical ecosystem reference — OpenFleet absent from host as of 2026-12-25 probe; retained verbatim -->
- ENABLED BY: [[claude-code|Claude Code]]

## Backlinks

[[src-karpathy-claude-code-10x|Synthesis — Karpathy LLM Wiki Method via Claude Code]]
[[src-karpathy-llm-wiki-idea-file|Synthesis — Karpathy's LLM Wiki Idea File]]
[[src-llm-wiki-v2-agentmemory|Synthesis — LLM Wiki v2 -- Extending Karpathy's Pattern with Agentmemory Lessons]]
[[llm-wiki-vs-rag|LLM Wiki vs RAG]]
[[wiki-ingestion-pipeline|Wiki Ingestion Pipeline]]
[[memory-lifecycle-management|Memory Lifecycle Management]]
[[wiki-knowledge-graph|Wiki Knowledge Graph]]
[[wiki-event-driven-automation|Wiki Event-Driven Automation]]
[[obsidian-knowledge-vault|Obsidian Knowledge Vault]]
[[llm-knowledge-linting|LLM Knowledge Linting]]
[[claude-code-context-management|Claude Code Context Management]]
[[notebooklm|NotebookLM]]
[[skills-architecture-patterns|Skills Architecture Patterns]]
[[agentic-search-vs-vector-search|Agentic Search vs Vector Search]]
[[lightrag|LightRAG]]
[[openfleet|OpenFleet]]
[[claude-code|Claude Code]]
[[automated-knowledge-validation-prevents-wiki-decay|Automated Knowledge Validation Prevents Silent Wiki Decay]]
[[claude-code-best-practices|Claude Code Best Practices]]
[[context-aware-tool-loading|Context-Aware Tool Loading]]
[[cross-domain-patterns|Cross-Domain Patterns]]
[[wiki-first-with-lightrag-upgrade-path|Decision — Wiki-First with LightRAG Upgrade Path]]
[[design-md-pattern|Design.md Pattern]]
[[graph-enhanced-retrieval-bridges-wiki-and-vector-search|Graph-Enhanced Retrieval Bridges Wiki Navigation and Vector Search]]
[[knowledge-evolution-pipeline|Knowledge Evolution Pipeline]]
[[llm-maintained-wikis-outperform-static-documentation|LLM-Maintained Wikis Outperform Static Documentation]]
[[automation-is-bridge-between-knowledge-and-action|Lesson — Automation Is the Bridge Between Knowledge and Action]]
[[knowledge-systems-is-foundational-domain|Lesson — Knowledge Systems Is the Foundational Domain for the Entire Wiki]]
[[schema-is-the-real-product|Lesson — Schema Is the Real Product — Not the Content]]
[[methodology-framework|Methodology Framework]]
[[model-llm-wiki|Model — LLM Wiki]]
[[multi-stage-ingestion-beats-single-pass|Multi-Stage Ingestion Beats Single-Pass Processing]]
[[notebooklm-skills|NotebookLM Skills]]
[[notebooklm-as-grounded-research-engine|NotebookLM as Grounded Research Engine Not Just Note Storage]]
[[obsidian-cli|Obsidian CLI]]
[[obsidian-skills-ecosystem|Obsidian Skills Ecosystem]]
[[obsidian-as-knowledge-infrastructure|Obsidian as Knowledge Infrastructure Not Just Note-Taking]]
[[para-methodology|PARA Methodology]]
[[progressive-distillation|Progressive Distillation]]
[[research-pipeline-orchestration|Research Pipeline Orchestration]]
[[second-brain-architecture|Second Brain Architecture]]
[[skill-specification-is-key-to-interoperability|Skill Specification Is the Key to Ecosystem Interoperability]]
[[src-shanraisshan-claude-code-best-practice|Synthesis — Claude Code Best Practice (shanraisshan)]]
[[src-notebooklm-claude-code-workflow|Synthesis — NotebookLM + Claude Code Workflow via notebooklm-py]]
[[src-obsidian-claude-code-second-brain|Synthesis — Obsidian + Claude Code Second Brain Setup]]
[[src-kepano-obsidian-skills|Synthesis — kepano-obsidian-skills]]
[[src-remarkjs-remark|Synthesis — remarkjs/remark: Markdown-as-Structured-Data and the unified Plugin Ecosystem]]
[[wiki-maintenance-problem-solved-by-llm-automation|The Wiki Maintenance Problem Is Solved by LLM Automation]]
[[wiki-backlog-pattern|Wiki Backlog Pattern]]
[[zettelkasten-methodology|Zettelkasten Methodology]]
[[notebooklm-py-cli|notebooklm-py CLI]]
