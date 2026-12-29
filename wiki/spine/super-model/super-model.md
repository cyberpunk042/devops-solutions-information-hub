---
title: Super-Model — Research Wiki as Ecosystem Intelligence Hub
aliases:
  - "Super-Model — Research Wiki as Ecosystem Intelligence Hub"
  - "Super-Model: Research Wiki as Ecosystem Intelligence Hub"
type: reference
domain: cross-domain
layer: spine
status: synthesized
confidence: authoritative
maturity: growing
created: 2026-04-10
updated: 2026-12-29
last_reviewed: 2026-12-29
authorship_note: "agent-authored; 2026-12-29 census-refresh banner added by unattended evolution agent (historical text retained verbatim)"
sources:
  - id: probe-super-model-census-2026-12-29
    type: wiki
    file: wiki/log/2026-12-29-super-model-census-refresh-probe.md
    title: "Evidence Log — Super-Model Census Refresh Probe (2026-12-29): live census 17 models / 30 standards pages / 1,468 pages / 4,947 relationships vs April-frozen body figures"
    ingested: 2026-12-29
  - id: operator-vision
    type: directive
    file: raw/notes/2026-04-12-mega-vision-directive.md
  - id: session-handoff
    type: wiki
    file: docs/SESSION-2026-04-12-handoff-v2.md
  - id: note-operator-directive-2026-12-21-openarms-deprecated
    type: note
    file: raw/notes/2026-12-21-operator-directive-info-hub-outdated-openarms-deprecated.md
    title: "Operator directive — hub outdated; OpenArms deprecated (verbatim)"
    ingested: 2026-12-21
tags: [super-model, second-brain, hub, ecosystem, adoption, models, standards, integration, quality]
---

# Super-Model — Research Wiki as Ecosystem Intelligence Hub

> [!warning] Census refresh — 2026-12-29 (ground-truth probe)
> This page's body figures are frozen at the 2026-04-28 v2.0 metrics callout
> while the vault moved on. Read-only probe 2026-12-29 (evidence log
> [[2026-12-29-super-model-census-refresh-probe|Evidence Log — Super-Model
> Census Refresh Probe]]): **live census 17 models** (the 17th, [[model-per-project-assistant-profile|Model —
> Per-Project Assistant Profile]], authored 2026-05-09 and registered on the
> [[model-registry|Model Registry]] 2026-12-24 at `maturity: seed` — the
> adoption-order graph below still lists 16; row 17 of the registry is now
> the discoverability path), **30 standards pages** under
> `wiki/spine/standards/` (22 top-level + 8 per-model companions in
> `model-standards/`; the April "26" breakdown predates the taxonomy moves
> recorded in the 2026-12-29 backlog artifact-path audit), and **1,468 pages
> / 4,947 relationships / 27 domains** (manifest 2026-12-29; maturity seed
> 488 / growing 348 / mature 23). This closes the drift item the registry's
> 2026-12-24 banner and two same-day sibling probes deferred "for a sibling
> super-model refresh". All April figures are retained verbatim in place
> (adding ≠ discarding); no body edit; no maturity promotion.

> [!warning] Membership update — 2026-12-21
> OpenArms is **deprecated** per operator directive 2026-12-21 (*"an old idea no
> longer needed"* — verbatim in
> `raw/notes/2026-12-21-operator-directive-info-hub-outdated-openarms-deprecated.md`).
> The ecosystem tables below still list OpenArms as a live project — that is
> historical framing retained (adding ≠ discarding); the live anchors are now
> sovereign-os + selfdef. See [[ecosystem/_index|Ecosystem index]],
> [[openarms|OpenArms (deprecated)]], and
> [[reference-sovereign-os-current-model-profile-2026-12|Sovereign-OS current
> models & active profile (2026-12)]].

## Summary

This is the super-model — the packaging of all 16 models, 26 standards pages, and the full knowledge architecture into a consumable system that any project can adopt. The research wiki is not just a documentation project. It is a central intelligence hub that defines HOW work is done (methodology), WHAT knowledge looks like (LLM Wiki), HOW quality is maintained (failure prevention), and HOW projects integrate (ecosystem architecture). This page is the entry point — whether you are an operator, a solo agent, a harness-managed agent, or a client project adopting the system for the first time.

> [!info] What the hub offers — v2.0
>
> | Layer | What It Provides | Key Models |
> |-------|-----------------|------------|
> | **Knowledge Architecture** | How to build and maintain a structured wiki | [[model-llm-wiki|Model — LLM Wiki]], [[model-second-brain|Model — Second Brain]], [[model-knowledge-evolution|Model — Knowledge Evolution]] |
> | **Work Process** | How to execute tasks with stage gates and quality gates | [[model-methodology|Model — Methodology]], [[model-sfif-architecture|Model — SFIF and Architecture]] |
> | **Agent Configuration** | How to configure Claude Code with skills, hooks, MCP | [[model-claude-code|Model — Claude Code]], [[model-skills-commands-hooks|Model — Skills, Commands, and Hooks]], [[model-markdown-as-iac|Model — Markdown as IaC — Design.md and Agent Configuration]] |
> | **Quality Systems** | How to prevent failures and maintain standards | [[model-quality-failure-prevention|Model — Quality and Failure Prevention]], [[model-wiki-design|Model — Wiki Design]] |
> | **Ecosystem Integration** | How projects connect and share knowledge | [[model-ecosystem|Model — Ecosystem Architecture]], [[model-mcp-cli-integration|Model — MCP and CLI Integration]] |
> | **Research Tooling** | How to use NotebookLM, Obsidian, local AI as complements | [[model-notebooklm|Model — NotebookLM]], [[model-local-ai|Model — Local AI ($0 Target)]], [[model-automation-pipelines|Model — Automation and Pipelines]] |

## Adoption Tiers

Not every project needs everything. Adopt in tiers — each tier builds on the previous:

> [!abstract] Four adoption tiers
>
> | Tier | What You Adopt | Effort | What You Get |
> |------|---------------|--------|-------------|
> | **1. Agent Foundation** | CLAUDE.md as routing table, wiki-schema.yaml, page templates | 1 hour | Structured knowledge base, quality gates on every page |
> | **2. Stage-Gate Process** | methodology.yaml, agent-directive.md, backlog structure | Half day | Stage-gated execution, task tracking, audit trail |
> | **3. Evolution Pipeline** | evolve pipeline, maturity lifecycle, cross-referencing | 1 day | Self-improving wiki, seed→canonical promotion, gap analysis |
> | **4. Hub Integration** | Export profiles, LightRAG sync, MCP tools, bidirectional sync | 2-3 days | Full ecosystem participation, knowledge flows in and out |

**Tier 1 is mandatory. Tiers 2-4 are progressive.** A project at Tier 1 has a structured wiki. At Tier 2 it has disciplined execution. At Tier 3 it generates its own lessons and patterns. At Tier 4 it participates as a full hub member feeding knowledge back to the ecosystem.

## The 16 Models — Dependency Graph

Models are not independent — they build on each other. Here is the adoption order:

> [!tip] Read and adopt in this order
>
> **Foundation (read first):**
> 1. [[model-llm-wiki|Model — LLM Wiki]] — WHAT a wiki IS (schema, operations, quality gates)
> 2. [[model-methodology|Model — Methodology]] — HOW work proceeds (stage gates, task types, composability)
> 3. [[model-wiki-design|Model — Wiki Design]] — HOW pages LOOK (callout vocabulary, styling standards)
>
> **Execution (read after foundation):**
> 4. [[model-claude-code|Model — Claude Code]] — the agent runtime and extension system
> 5. [[model-skills-commands-hooks|Model — Skills, Commands, and Hooks]] — how to extend the agent
> 6. [[model-quality-failure-prevention|Model — Quality and Failure Prevention]] — three-layer defense, failure lessons
> 7. [[model-sfif-architecture|Model — SFIF and Architecture]] — the build lifecycle at every scale
>
> **Depth (read when ready):**
> 8. [[model-knowledge-evolution|Model — Knowledge Evolution]] — maturity lifecycle, scorer, promotion
> 9. [[model-mcp-cli-integration|Model — MCP and CLI Integration]] — tool integration decisions
> 10. [[model-markdown-as-iac|Model — Markdown as IaC — Design.md and Agent Configuration]] — markdown as AI configuration
> 11. [[model-second-brain|Model — Second Brain]] — PKM theory (PARA + Zettelkasten)
>
> **Depth (continued):**
> 12. [[model-context-engineering|Model — Context Engineering]] — structured context as proto-programming, tier budgets, autocomplete chain
>
> **Ecosystem (read when integrating):**
> 13. [[model-ecosystem|Model — Ecosystem Architecture]] — project topology patterns (hub-spoke, federated, etc.)
> 14. [[model-automation-pipelines|Model — Automation and Pipelines]] — pipeline chains, event-driven automation
> 15. [[model-notebooklm|Model — NotebookLM]] — external research tools (NotebookLM, Perplexity, RAG)
> 16. [[model-local-ai|Model — Local AI ($0 Target)]] — cost reduction via local inference routing

## Per-Project Adaptation

Each project adapts the super-model to its context. The second brain maintains an identity profile for each project — see [[identity-profile|ecosystem project profiles]] for the full details.

> [!info] Ecosystem projects at a glance
>
> | Project | Tier | Execution Mode | Profile |
> |---------|------|---------------|---------|
> | **OpenArms** | 4 (full) | Harness v2 (enforced) | [[identity-profile|OpenArms — Identity Profile]] |
> | **OpenFleet** | 4 (full) | Full System (fleet) | [[identity-profile|OpenFleet — Identity Profile]] |
> | **AICP** | 2 (process) | Solo | [[identity-profile|AICP — Identity Profile]] |
> | **devops-control-plane** | 1 (foundation) | Solo | [[identity-profile|devops-control-plane — Identity Profile]] |
> | **Research Wiki** | 4 (reference) | Solo | [[identity-profile|Research Wiki — Identity Profile]] |

## Quality Contract

> [!warning] What the hub guarantees vs what projects must maintain
>
> **The hub guarantees:**
> - Every model page passes validation (frontmatter, required sections, relationships)
> - Every standards page demonstrates what it defines (self-referential integrity)
> - Knowledge flows wiki → projects via export profiles and LightRAG sync
> - The evolution pipeline continuously improves models through cross-referencing
> - All operator directives are preserved verbatim in wiki/log/
>
> **Each project must:**
> - Maintain its own CLAUDE.md as a routing table (not an encyclopedia)
> - Run quality gates appropriate to its stack (the GATE is universal; the COMMAND is per-project)
> - Feed operational learnings back to the wiki (incidents, methodology evolution, tool discoveries)
> - Adopt at least Tier 1 (schema + templates + quality gates)

## Current State — v2.0

> [!abstract] System metrics (updated 2026-04-28)
>
> | Metric | Value |
> |--------|-------|
> | **Pages** | 525 |
> | **Relationships** | 3,298 |
> | **Models** | 16 (+ 9 methodology models in methodology.yaml) |
> | **Standards** | 26 (15 per-type + 8 per-model + gateway-output-contract + harness-contract + session-handoff-standards) |
> | **Lessons** | 41 validated · 4 principles (Layer 7) · 24 in pipeline (2 inbox / 19 drafts / 3 synthesized) · **69 total** |
> | **Patterns** | 15 validated · 1 synthesized · 14 drafts · **30 total** |
> | **Principles** | 4 (Infrastructure > Instructions, Structured Context > Content, Goldilocks, Declarations Are Aspirational Until Verified) |
> | **Decisions** | 16 validated · 10 drafts · **26 total** |
> | **Source syntheses** | 77 — recent: Multica, RLM (paper deep-dive + empirical findings), BrowseComp-Plus, OOLONG, LongBench Pro/v2, Qwen3.6-27B, Kimi K2.6 |
> | **Spine references** | Open-Model Evaluation Framework · 2026 Consumer-Hardware AI Stack · Second-Brain Custom Model Strategy · AI Decision Matrix 2026 · AI Infrastructure Decision Framework 2026 |
> | **Ecosystem profiles** | 5 (OpenArms, OpenFleet, AICP, devops-control-plane, Research Wiki) — all reconciled with consumer-property doctrine |
> | **MCP tools** | 28 (verified by decorator count post phantom-removal 2026-04-27) |
> | **Validation errors** | 0 |
> | **Lint issues** | 5 (pre-existing advisory) |
> | **Super-Model Compliance** | Tier 4/4 (Hub Integration) — all 12 requirements met |
>
> **v2.0 architecture:**
> - 5 sub-super-models as navigation hubs (Goldilocks, Enforcement, Knowledge, Work Management, Integration)
> - 4 domain chains genericized (options by SDLC level, project profiles for specific instances)
> - 3 SDLC profile configs as POLICY (simplified/default/full — draft status)
> - Ecosystem project profiles separating second-brain knowledge from project-specific knowledge
> - [[filename|title]] wikilinks + frontmatter aliases for Obsidian resolution
> - 8 root-level docs implementing three-layer agent context architecture (README + AGENTS + CLAUDE + CONTEXT + ARCHITECTURE + DESIGN + TOOLS + SKILLS) — see [[root-documentation-map|Root Documentation Map]]
> - 16 source syntheses + 3 evolved pages from 2026-04-14 batch ingestion (OpenSpec, spec-kit, BMAD, Agent SDK, Pydantic AI, AutoBE, HRM/TRM, etc.)
>
> **What v2.0 does NOT have:**
> - Canonical maturity on any model (all growing — promotions gated by operator)
> - Multi-agent handoff artifact format (contribution gating documented but handoff TBD)
> - Formal structured context grammar (principle captured, grammar needs research)
> - LightRAG integration for Level 6 (we have the graph; need LightRAG layer)
>
> For detailed version history, see [[methodology-evolution-history|Evolution — Methodology System]].

## Start Here, Go Anywhere

**First question to answer: WHO ARE YOU?** → [[project-self-identification-protocol|Project Self-Identification Protocol — The Goldilocks Framework]]

> [!abstract] Entry Points by Identity
>
> | If You Are... | Start With | Then |
> |---------------|-----------|------|
> | **The operator** | This page (dashboard) → v1.3 assessment | Decide maturity promotions, identify gaps, plan next session |
> | **A solo agent on a project** | [[methodology-adoption-guide|Methodology Adoption Guide]] → pick your tier | Read the model for your task type → follow stage sequence |
> | **A harness-managed agent** | Your stage skill (injected by harness) | The skill points to the right methodology model and artifacts |
> | **An agent from another project connecting to the second brain** | [[ai-methodology-consumption-guide|How AI Agents Consume the Methodology Wiki]] → 4 entry paths | Query methodology, get standards, adapt to your domain |
> | **A system designer** | [[model-methodology|Model — Methodology]] → [[three-pm-levels|Three PM Levels — Wiki to Fleet to Full Tool]] | Design the right PM infrastructure for your scale |
> | **A human learning the system** | [[methodology-fundamentals|Learning Path — Methodology Fundamentals]] → 30 pages in 8 parts | Progressive learning from concepts to execution to enforcement |

> [!tip] The Weave — How Everything Connects
>
> ```
> IDENTITY (who am I?) ←→ GOLDILOCKS (what's "just right"?)
>     ↓                          ↓
> SDLC PROFILE (simplified/default/full) ←→ PROJECT PHASE (POC→Production)
>     ↓                                        ↓
> METHODOLOGY MODEL (which stages?) ←→ DOMAIN PROFILE (which artifacts?)
>     ↓                                    ↓
> ENFORCEMENT (hooks/harness/immune) ←→ PM LEVEL (L1/L2/L3)
>     ↓                                    ↓
> EXECUTION (stages, gates, artifacts) ←→ TRACKING (readiness + progress)
>     ↓                                    ↓
> LEARNING (lessons, patterns, decisions) → feeds back to IDENTITY + METHODOLOGY
> ```
>
> Every node connects to every other node. Enter from ANY point and navigate to what you need. The system is not linear — it's a web with the super-model at the center.

## Sub-Super-Models — Navigate by Domain

> [!abstract] The Root Routes to 5 Domain Hubs
>
> | Sub-Model | Domain | Enter When You Need |
> |-----------|--------|-------------------|
> | [[goldilocks-protocol|Sub-Model — Goldilocks Protocol — Identity and Adaptation]] | Identity, chains, adaptation | "What am I? What process is right for me?" |
> | [[enforcement-hierarchy|Sub-Model — Enforcement Hierarchy — From Instructions to Immune System]] | Enforcement, hooks, harness, compliance | "How do I make agents follow methodology?" |
> | [[knowledge-architecture|Sub-Model — Knowledge Architecture — Layers, Maturity, and Evolution]] | Layers, types, evolution, standards | "How does knowledge grow? What quality bar applies?" |
> | [[work-management|Sub-Model — Work Management — Hierarchy, Tracking, and PM Levels]] | Backlog, readiness/progress, PM levels | "How do I organize and track work?" |
> | [[integration-ecosystem|Sub-Model — Integration and Ecosystem — Dual-Perspective and Feedback]] | Ecosystem, gateway, dual-scope, feedback | "How do I connect to the second brain?" |

Each sub-model is a NAVIGATION HUB for its domain — it lists member pages, entry points (CLI + Obsidian + MCP), and how to navigate from there. Start at the sub-model that matches your question, then drill into specifics.

## Key Pages

| Page | Role |
|------|------|
| [[model-registry|Model Registry]] | All 16 models with status and standards links |
| [[root-documentation-map|Root Documentation Map]] | Repository-level docs: README, AGENTS, CLAUDE, CONTEXT, ARCHITECTURE, DESIGN, TOOLS, SKILLS |
| [[context-file-taxonomy|Context File Taxonomy]] | The 8 dimensions every context file varies along — loading mode, origin, scope, responsibility, audience, aggregation, depth, expansion |
| [[methodology-system-map|Methodology System Map]] | Complete lookup for every methodology component |
| [[methodology-adoption-guide|Methodology Adoption Guide]] | 4-tier adoption with per-domain quick starts |
| [[second-brain-integration-chain|Operations Plan — Second Brain Integration Chain — Complete Walkthrough]] | 17-step integration chain end-to-end |
| [[methodology-fundamentals|Learning Path — Methodology Fundamentals]] | 30-page learning path in 8 parts — from concepts to execution to enforcement |
| [[frontmatter-field-reference|Frontmatter Field Reference — Complete Parameter Documentation]] | Every frontmatter field documented |
| [[four-project-ecosystem|Four-Project Ecosystem]] | The 5-project topology and knowledge flow |

## Open Questions

> [!question] ~~What is the minimum viable super-model for a project that only needs knowledge architecture (no methodology)?~~
> **RESOLVED:** LLM Wiki model + Knowledge Evolution model + wiki-schema.yaml + pipeline post. Tier 1 adoption. No methodology models needed.
> A project that wants structured wiki pages but not stage gates. Tier 1 covers this — but the current Tier 1 bundles schema + methodology. Should there be a Tier 0: "just the wiki, no process"?

> [!question] ~~How should the super-model version when models evolve independently?~~
> **RESOLVED:** Super-model version reflects system-level changes (new sub-models, structural reorganization). Individual model updates don't bump super-model version.
> Model: LLM Wiki might reach mature while Model: Claude Code is still growing. Does the super-model version reflect the lowest common denominator, or the overall system state?

> [!question] ~~Should there be a super-model compliance checker?~~
> **RESOLVED:** Yes — a gateway command that reads CLAUDE.md + methodology.yaml and reports adoption tier + gaps. Future work.
> A tool that reads a project's CLAUDE.md and methodology.yaml and reports which models are adopted, at what tier, and what's missing. This would make adoption measurable.

### How This Connects — Navigate From Here

> [!abstract] From This Page → Related Knowledge
>
> | Direction | Go To |
> |-----------|-------|
> | **All 16 models listed** | [[model-registry|Model Registry]] |
> | **Foundation model: wiki** | [[model-llm-wiki|Model — LLM Wiki]] |
> | **Foundation model: methodology** | [[model-methodology|Model — Methodology]] |
> | **System map (find anything)** | [[methodology-system-map|Methodology System Map]] |
> | **Learning path (read in order)** | [[methodology-fundamentals|Learning Path — Methodology Fundamentals]] |
> | **Adoption guide (get started)** | [[methodology-adoption-guide|Methodology Adoption Guide]] |
> | **Identity protocol** | [[project-self-identification-protocol|Project Self-Identification Protocol]] |

- EVIDENCED BY: [[2026-12-29-super-model-census-refresh-probe|Evidence Log — Super-Model Census Refresh Probe (2026-12-29)]]

## Relationships

- CONTAINS: [[model-registry|Model Registry]]
- CONTAINS: [[adoption-guide|Adoption Guide — How to Use This Wiki's Standards]]
- BUILDS ON: [[methodology-framework|Methodology Framework]]
- BUILDS ON: [[model-llm-wiki|Model — LLM Wiki]]
- ENABLES: [[four-project-ecosystem|Four-Project Ecosystem]]
- FEEDS INTO: [[model-ecosystem|Model — Ecosystem Architecture]]

## Backlinks

[[model-registry|Model Registry]]
[[adoption-guide|Adoption Guide — How to Use This Wiki's Standards]]
[[methodology-framework|Methodology Framework]]
[[model-llm-wiki|Model — LLM Wiki]]
[[four-project-ecosystem|Four-Project Ecosystem]]
[[model-ecosystem|Model — Ecosystem Architecture]]
[[context-file-taxonomy|Context File Taxonomy — The 8 Dimensions of Agent Context]]
[[e010-model-updates-all-15-models-reflect-current-knowledge|E010 — Model Updates — All 16 Models Reflect Current Knowledge]]
[[e013-super-model-evolution-v2-0-with-sub-super-models|E013 — Super-Model Evolution — v2.0 with Sub-Super-Models]]
[[ecosystem-feedback-loop-wiki-as-source-of-truth|Ecosystem Feedback Loop — Wiki as Source of Truth]]
[[methodology-evolution-history|Evolution — Methodology System]]
[[methodology-fundamentals|Learning Path — Methodology Fundamentals]]
[[rlm-thread-evidence-chain-2026-04-27|Learning Path — RLM Thread Evidence Chain (Session Arc 2026-04-27)]]
[[methodology-adoption-guide|Methodology Adoption Guide]]
[[second-brain-complete-system-v2-0|Milestone — Second Brain Complete System — v2.0]]
[[model-ecosystem-vs-four-project-ecosystem|Model — Ecosystem Architecture vs Four-Project Ecosystem]]
[[declarations-are-aspirational-until-infrastructure-verifies-them|Principle — Declarations Are Aspirational Until Infrastructure Verifies Them]]
[[right-process-for-right-context-the-goldilocks-imperative|Principle — Right Process for Right Context — The Goldilocks Imperative]]
[[project-self-identification-protocol|Project Self-Identification Protocol — The Goldilocks Framework]]
[[identity-profile|Research Wiki — Identity Profile]]
[[root-documentation-map|Root Documentation Map — Repository-Level Files]]
[[sdlc-customization-framework|SDLC Customization Framework — Phases, Scale, and Profile Selection]]
[[second-brain-integration-requirements|Second Brain Integration System — Full Chain Requirements]]
[[2026-04-24-session-handoff-brain-refactor-rules-and-hooks|Session Handoff 2026-04-24 — Brain Refactor: Rules Layer, Hook Layer, Model Update]]
[[enforcement-hierarchy|Sub-Model — Enforcement Hierarchy — From Instructions to Immune System]]
[[goldilocks-protocol|Sub-Model — Goldilocks Protocol — Identity and Adaptation]]
[[integration-ecosystem|Sub-Model — Integration and Ecosystem — Dual-Perspective and Feedback]]
[[knowledge-architecture|Sub-Model — Knowledge Architecture — Layers, Maturity, and Evolution]]
[[work-management|Sub-Model — Work Management — Hierarchy, Tracking, and PM Levels]]
[[src-2026-04-10-directive-first-supermodel|Synthesis — Operator Directive (2026-04-10): First Super-Model for Ecosystem Consumption — the Origin of the Super-Model as the Wiki-as-Intelligence-Hub Packaging]]
[[src-2026-04-12-mega-vision-directive|Synthesis — Operator Directive (2026-04-12): Mega Vision — Wiki LLM Gateway, Scale-Aware SDLC Chains, and Structured Context as Proto-Programming]]
[[2026-consumer-hardware-ai-stack|The 2026 Consumer-Hardware AI Stack — Strategic Synthesis]]
[[the-wiki-is-a-hub-not-a-silo|The Wiki Is a Hub, Not a Silo]]
[[2026-04-24-top-layer-routing-refactor-claude-md-gap-analysis|Top-Layer Routing Refactor — Gap Analysis (CLAUDE.md + Loading + Hook Enforcement)]]
