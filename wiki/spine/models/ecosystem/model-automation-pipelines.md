---
title: Model — Automation and Pipelines
aliases:
  - "Model — Automation and Pipelines"
  - "Model: Automation and Pipelines"
type: concept
domain: cross-domain
layer: spine
status: synthesized
confidence: high
maturity: growing
created: 2026-04-09
updated: 2026-12-26
authorship_note: "agent-authored; 2026-12-26 executor-infrastructure banner added by unattended evolution agent (historical text retained verbatim)"
sources:
  - id: note-hub-evolve-ground-truth-postchain-watcher-probe-2026-12-26
    type: note
    file: tools/pipeline.py
    title: "Hub-evolve 2026-12-26 read-only ground-truth probe: live post_chain structure + watcher state on ai-workstation"
    ingested: 2026-12-26
  - id: src-pipeline-py
    type: code
    file: tools/pipeline.py
    title: Wiki Pipeline Orchestrator
  - id: src-wiki-automation-ops
    type: wiki
    file: wiki/domains/knowledge-systems/wiki-core/wiki-ingestion-pipeline.md
    title: Wiki Ingestion Pipeline
tags: [model, concept, spine, automation, pipelines, orchestration, event-driven, post-chain]
---

# Model — Automation and Pipelines

> [!warning] Executor-infrastructure note — 2026-12-26 (evolution-agent probe)
> This spine model froze 2026-04-13 and several instance-level claims below
> describe the WSL2-era execution stack as live. Ground truth re-probed
> 2026-12-26 on ai-workstation (read-only):
> (1) **Post-chain shape moved.** The live `post_chain` in `tools/pipeline.py`
> executes five numbered steps — indexes (domain + all layer indexes +
> backlog + log, folded into step 1), manifest, validate, relationship-fix +
> wikilink regeneration, lint. The "six non-negotiable steps" list (which puts
> layer-index rebuild last, as step 6) is the April ordering; substance is
> intact, sequencing is superseded — see the 2026-12-25 banner on
> [[wiki-post-ingestion-operations-plan|Wiki Post-Ingestion Operations Plan]]
> and [[wiki-ingestion-pipeline|Wiki Ingestion Pipeline]].
> (2) **The watcher daemon does not run here.** `tools/watcher.py` exists but
> no watcher process or systemd unit exists; `.watcher-state.json` is frozen —
> its internal timestamp is `2026-04-08T10:45` and every snapshot mtime falls
> 2026-04-07→04-08 (WSL2 era; the file's Aug-20 mtime is a checkout artifact,
> not a run).
> The "quality enforcement loop" diagram (watcher detects → post-chain fires
> automatically) is history; the live executor of the same pipeline CLI is
> scheduled OpenClaw agents plus operator-invoked commands.
> (3) **The chain catalogue grew.** `pipeline chain --list` now offers 14
> chains (April page names 5): added since — `ingest-local`, `publish`,
> `mirror`, `research`, `deep`, `distill`, `distill-auto`, `spine-refresh`,
> `healthcheck`, `checkin`; `evolve` is a standalone command
> (`--score/--auto/--review`), not a chain.
> (4) **Maturity ladder is exceeded.** The table's "300+ pages" event-driven
> tier and "500+ pages" scheduled tier are far behind reality: manifest
> reports 1,357 pages. The automation model itself (patterns, boundaries,
> force-multiplier doctrine) is affirmed executor-agnostic; only the
> executor and instance facts changed. All historical text retained verbatim
> (adding ≠ discarding). Per operator directive 2026-12-21 (verbatim,
> sacrosanct): *"the second-brain / devops-information-hub is outdated"*.
> Cross-refs: [[wiki-ingestion-pipeline|Wiki Ingestion Pipeline]] and
> [[wiki-event-driven-automation|Wiki Event-Driven Automation]] 2026-12-25
> banners; [[claude-code-scheduling|Claude Code Scheduling]] 2026-12-23
> refresh.

## Summary

The Automation and Pipelines model describes how this wiki transforms knowledge work from manual operations into automated, composable pipelines. The central mechanism is `tools/pipeline.py` — a Python orchestrator that chains six deterministic steps after every change: rebuild indexes, regenerate manifest, validate, regenerate wikilinks, lint, and rebuild layer indexes. Beyond post-ingestion maintenance, the model extends to event-driven hooks that fire on file system changes, schedule-triggered research loops, and multi-pass ingestion with parallel subagents. The goal is to offload every repeatable task to tooling so human attention is reserved for judgment-level decisions.

## Key Insights

- **The post-chain is the quality enforcement mechanism.** Every wiki change — whether a new ingestion, a page edit, or a relationship addition — must pass through the 6-step post-chain. The chain is not optional; it is the gate that prevents schema drift, orphan pages, and broken wikilinks from accumulating silently. Running `python3 -m tools.pipeline post` is the canonical way to close any change.

- **Three execution patterns compose into complex workflows.** Sequence/Chain (A → B → C, each step feeds the next), Group/Parallel (A + B + C run simultaneously, results merged), and Tree (branch into parallel paths, merge at synthesis points). These three primitives cover every research automation need: a single URL ingestion is a sequence; a batch of 12 URLs is a group; a topic research run with deepening passes is a tree.

- **Multi-pass ingestion is architecturally fundamental.** Single-pass ingestion produces thin pages with weak relationships. The correct model is: Extract → Cross-reference → Identify gaps → Deepen. Each pass adds structural density. The current implementation executes two passes; the target architecture adds a third deepening pass with parallel subagents per source cluster.

- **Event-driven hooks fire at six trigger points.** On new source (auto-ingest + entity extraction), on session start (load relevant context), on session end (compress and file session reasoning), on query (quality-gated auto-filing), on memory write (contradiction check), and on schedule (periodic lint + retention decay). The watcher daemon (`tools/watcher.py`) implements the filesystem-triggered subset of this.

- **The pipeline is the product.** The wiki's value is not only the pages it contains but the automated system that keeps those pages valid, linked, and current. A wiki with 500 pages but no pipeline degrades; a wiki with 100 pages and a functioning pipeline compounds.

## Deep Analysis

### Generic Knowledge Automation Patterns

The automation principles apply to ANY knowledge system, not just this wiki's specific tooling.

> [!abstract] Automation Patterns by Knowledge System Type
>
> | Pattern | What It Automates | Tools (examples) | When to Use |
> |---------|------------------|-------------------|-------------|
> | **Post-change validation** | Schema check, link integrity, structure | Custom scripts, GitHub Actions, pre-commit hooks | Every system with >50 pages |
> | **Index regeneration** | Navigation pages, manifests, search indexes | Static site generators, custom scripts, MkDocs | Systems with organized sections |
> | **Change detection + sync** | File watching, cross-system propagation | inotify, fswatch, rsync, Obsidian sync | Multi-tool setups (WSL↔Windows, vault↔CI) |
> | **Evolution scoring** | Candidate identification for knowledge promotion | Custom scorers, graph analysis, staleness detection | Mature systems (>200 pages) |
> | **Content generation** | Template scaffolding, prompt-driven content | LLM APIs, template engines | Systems using AI-assisted authoring |
> | **Quality reporting** | Gap analysis, orphan detection, coverage metrics | Custom lint tools, graph queries | Any system tracking quality |

> [!info] Automation Maturity Levels
>
> | Level | What's Automated | Human Role | Typical Scale |
> |-------|-----------------|-----------|---------------|
> | **0 — Manual** | Nothing | Everything | <50 pages |
> | **1 — Validation** | Schema + link checks | Run manually after changes | 50-100 pages |
> | **2 — Post-chain** | Full validation + index rebuild | Run one command after changes | 100-300 pages |
> | **3 — Event-driven** | Post-chain fires on filesystem changes | Review reports, make decisions | 300+ pages |
> | **4 — Scheduled** | Periodic health checks, evolution scoring, research | Approve promotions, judge quality | 500+ pages |

### Instance — This Wiki's Pipeline

### The Post-Chain: Six Non-Negotiable Steps

The post-chain (`python3 -m tools.pipeline post`) runs six steps in sequence, each producing input for the next:

1. **Rebuild `_index.md` files** — Scans all domain and layer folders, regenerates the index pages that make every page reachable from its domain root.
2. **Regenerate `manifest.json`** — Rebuilds the full page inventory with layer/maturity stats, used by the gaps and crossref tools.
3. **Validate all pages** — Schema validation against `config/schema.yaml`. Errors block completion; the chain halts on any schema violation.
4. **Regenerate wikilinks** — Runs `tools/obsidian.py` to rewrite ``[[wikilinks]]`` across the vault, keeping the Obsidian graph accurate.
5. **Lint checks** — Runs `tools/lint.py` to catch structural problems: missing sections, thin summaries, broken relationships, orphan pages.
6. **Rebuild layer indexes** — Regenerates the `lessons/`, `patterns/`, `decisions/`, and `spine/` layer indexes.

Every step is mandatory because each catches a different failure mode. Skipping step 3 allows invalid pages to accumulate; skipping step 4 breaks the Obsidian graph; skipping step 5 allows orphan pages to escape review.

### The Three Execution Patterns

[[Research Pipeline Orchestration]] defines the three fundamental operation modes:

**Sequential chains** — Steps execute in dependency order. The canonical example is the post-chain itself: indexes before manifest, manifest before validation, validation before obsidian, obsidian before lint. Each step's output is the next step's input.

**Parallel groups** — Independent operations run concurrently. A batch ingestion of 12 URLs runs them as a parallel group: each URL fetches, parses, and writes its raw file independently. Results merge at the post-chain step.

**Tree operations** — Branch into parallel paths, merge at synthesis. A topic research run: (1) identify subtopics → (2) research each subtopic in parallel → (3) cross-reference across subtopics → (4) synthesize into a deep-dive page. The tree pattern enables multi-hop research that would take hours manually.

These three patterns are not just theoretical. They are implemented via `python3 -m tools.pipeline chain <name>`:

- `ingest` — Sequential chain for single source ingestion
- `analyze` — Parallel group for gap and crossref analysis
- `full` — Full tree: fetch + ingest + post + gaps + crossref
- `health` — Weekly health check tree
- `evolve` — Evolution scoring + scaffolding + review

### Event-Driven Automation

[[Wiki Event-Driven Automation]] describes the six hooks that extend the pipeline beyond manual invocation:

> [!info] Event hooks reference
>
> | Hook | Trigger | Implementation |
> |------|---------|----------------|
> | On new source | File dropped in `raw/` | `tools/watcher.py` → post-chain |
> | On session start | Claude Code conversation open | Load context skill |
> | On session end | Stop hook | Crystallize session into wiki page |
> | On query | PostToolUse hook | Quality-score the answer, auto-file if threshold met |
> | On memory write | Memory tool call | Contradiction check against existing pages |
> | On schedule | systemd timer | Periodic lint + consolidation |

The watcher daemon (`python -m tools.watcher --watch`) covers the filesystem-triggered hooks. It polls for changes (not inotify — see [[Decision — Polling vs Event-Driven Change Detection]] for the WSL2 portability rationale), detects new files in `raw/`, and fires the post-chain automatically.

> [!tip] Crystallization is the most powerful hook
> A completed debugging session, research thread, or analysis becomes a structured wiki page automatically — capturing the reasoning before the session context evaporates.

### The Quality Enforcement Loop

The post-chain and event hooks together form a quality enforcement loop:

```
Human action → change in wiki/ or raw/
  → watcher detects change
  → post-chain fires automatically
  → validation blocks if schema invalid
  → lint reports structural issues
  → wikilinks regenerated
  → graph stays coherent
```

This loop means the wiki degrades gracefully under load. A burst of 50 new pages triggers one post-chain run, not 50. Errors surface immediately rather than accumulating over days.

### Automation Boundaries

> [!warning] The pipeline is a force multiplier for human judgment, not a replacement for it.

The automation model deliberately does not automate judgment. The pipeline handles:
- Mechanical validation (schema, structure, relationships)
- Graph maintenance (indexes, manifests, wikilinks)
- Quality reporting (lint scores, gap analysis, orphan detection)
- Content generation scaffolding (templates, evolution prompts)

It does NOT automate:
- The decision to ingest a source (quality gate is human-set)
- Cross-domain synthesis (requires reasoning, not just pattern matching)
- Relationship semantics (BUILDS ON vs RELATES TO is a judgment call)
- Evolution decisions (which pages to promote from seed to canonical)

### Key Pages

| Page | Layer | Role in the model |
|------|-------|-------------------|
| [[research-pipeline-orchestration|Research Pipeline Orchestration]] | concept | The architectural vision for automated knowledge acquisition |
| [[wiki-event-driven-automation|Wiki Event-Driven Automation]] | concept | Event hooks that extend the pipeline beyond manual invocation |
| [[plan-execute-review-cycle|Plan Execute Review Cycle]] | pattern | The recurring 3-phase cycle the pipeline implements |
| [[polling-vs-event-driven-change-detection|Decision — Polling vs Event-Driven Change Detection]] | decision | Why polling over inotify on WSL2 |
| [[multi-stage-ingestion-beats-single-pass|Multi-Stage Ingestion Beats Single-Pass Processing]] | lesson | Why multi-pass is architecturally fundamental |
| [[automated-knowledge-validation-prevents-wiki-decay|Automated Knowledge Validation Prevents Silent Wiki Decay]] | lesson | Why the post-chain is non-negotiable |

### Lessons Learned

| Lesson | What was learned |
|--------|-----------------|
| [[multi-stage-ingestion-beats-single-pass-processing|Multi-Stage Ingestion Beats Single-Pass Processing]] | Single-pass produces thin pages with weak relationships; Extract → Cross-ref → Gap → Deepen is the correct model. The pipeline is the product, not just the pages. |
| [[shallow-ingestion-is-systemic-not-isolated|Shallow Ingestion Is Systemic, Not Isolated]] | Automating judgment (relationship semantics, evolution decisions) causes silent quality erosion. Automation boundaries must be explicit. |
| [[automation-is-the-bridge-between-knowledge-and-action|Lesson — Automation Is the Bridge Between Knowledge and Action]] | Knowledge documented but never automated is suggestion. Knowledge encoded in pipeline steps, hooks, and gate commands is enforcement. |

### State of Knowledge

> [!success] Well-covered
> - The 6-step post-chain and why each step is mandatory
> - Three execution patterns (sequential, parallel, tree) with concrete implementations
> - Event-driven hooks and the watcher daemon
> - Automation boundaries (what to automate vs what requires human judgment)

> [!warning] Thin or missing
> - Parallel post-chain feasibility (currently sequential, no analysis of safe parallelism)
> - Crystallization quality threshold (no formal score defined)
> - Tree depth limits (3 passes mentioned but not empirically validated)

### How to Adopt

> [!info] What you need
> - `tools/pipeline.py` as the primary entry point for all operations
> - `tools/watcher.py` for filesystem-triggered automation
> - Named chains configured for your workflow (`ingest`, `analyze`, `full`, `health`, `evolve`)

> [!warning] Invariants (do not change per project)
> - The post-chain runs after every wiki change — no exceptions, no partial runs
> - Validation (step 3) blocks completion — errors are not warnings
> - Event hooks fire deterministically — no probabilistic triggers

> [!tip] Per-project adaptations
> - Chain definitions can be extended with project-specific steps
> - Watcher poll interval adjustable per environment (`--interval` flag)
> - Event hook set can grow — on-deploy, on-merge, on-release are natural extensions for sister projects

### Gateway as Pipeline Tool

The gateway (`tools/gateway.py`) is a pipeline entry point that provides structured queries, operations, and agent write-back through a unified interface. It works in dual-scope (second brain + project wiki), enabling both human operators and automated agents to interact with the knowledge system through the same API. See [[wiki-gateway-tools-unified-knowledge-interface|Wiki Gateway Tools — Unified Knowledge Interface]].

### SDLC Profile Configs as Automation Targets (NEW)

The three SDLC profiles (`wiki/config/sdlc-profiles/simplified.yaml`, `default.yaml`, `full.yaml`) are policy configs that define enforcement level, available methodology models, and stage policy per project phase and scale. These configs are automation targets — a harness reads the profile config to determine which gates to enforce, which artifact checks to run, and whether to block or advise on stage transitions. The gateway's `--profile` parameter targets these configs; `--chain` targets methodology artifact chains per model. See [[sdlc-rules-and-structure-customizable-project-lifecycle|SDLC Rules and Structure — Customizable Project Lifecycle]].

## Open Questions

> [!question] Parallel post-chain
> Can the 6 steps be partially parallelized (e.g., lint and obsidian run concurrently after manifest)? Current implementation is purely sequential.

> [!question] Failure recovery
> If step 3 (validation) fails, should the chain attempt partial repair or halt completely? Current behavior is halt.

> [!question] Crystallization threshold
> What quality score should trigger auto-filing from session hooks? No formal threshold is implemented yet.

> [!question] Tree depth limits
> How many deepening passes before diminishing returns? The target architecture mentions 3 passes but no empirical data supports this number.

### How This Connects — Navigate From Here

> [!abstract] From This Page → Related Knowledge
>
> | Direction | Go To |
> |-----------|-------|
> | **MCP and CLI integration** | [[model-mcp-cli-integration|Model — MCP and CLI Integration]] |
> | **Knowledge evolution** | [[model-knowledge-evolution|Model — Knowledge Evolution]] |
> | **Methodology model** | [[model-methodology|Model — Methodology]] |
> | **Gateway tools** | [[gateway-tools-reference|Gateway Tools Reference]] |

## Relationships

- BUILDS ON: [[research-pipeline-orchestration|Research Pipeline Orchestration]]
- BUILDS ON: [[wiki-event-driven-automation|Wiki Event-Driven Automation]]
- RELATES TO: [[model-knowledge-evolution|Model — Knowledge Evolution]]
- RELATES TO: [[model-quality-failure-prevention|Model — Quality and Failure Prevention]]
- FEEDS INTO: [[model-local-ai|Model — Local AI ($0 Target)]]
- RELATES TO: [[model-notebooklm|Model — NotebookLM]]
- IMPLEMENTS: [[plan-execute-review-cycle|Plan Execute Review Cycle]]
- ENABLES: [[polling-vs-event-driven-change-detection|Decision — Polling vs Event-Driven Change Detection]]

## Backlinks

[[research-pipeline-orchestration|Research Pipeline Orchestration]]
[[wiki-event-driven-automation|Wiki Event-Driven Automation]]
[[model-knowledge-evolution|Model — Knowledge Evolution]]
[[model-quality-failure-prevention|Model — Quality and Failure Prevention]]
[[model-local-ai|Model — Local AI ($0 Target)]]
[[model-notebooklm|Model — NotebookLM]]
[[plan-execute-review-cycle|Plan Execute Review Cycle]]
[[polling-vs-event-driven-change-detection|Decision — Polling vs Event-Driven Change Detection]]
[[model-second-brain|Model — Second Brain]]
[[src-firecrawl-web-scraper-for-ai-agents|Synthesis — Firecrawl: Web Scraper API for AI Agents (Search · Scrape · Agent · Change-Tracking)]]
