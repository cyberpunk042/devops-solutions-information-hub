# Spine

Strategic architecture: models, standards, domain overviews, and the adoption guide.

**Entry point:** [[model-registry|Model Registry]] — all 16 models with status and standards links.

## Methodology System

| Page | What It Covers |
|------|---------------|
| [[methodology-system-map|Methodology System Map]] | Complete system map — every component, where it lives, how to extend — LOOKUP |
| [[model-methodology|Model — Methodology]] | The 9 named models, stage gates, composition, quality tiers — UNDERSTAND |
| [[model-methodology-standards|Methodology Standards — What Good Execution Looks Like]] | Gold standards for methodology execution with real examples |
| [[methodology-adoption-guide|Methodology Adoption Guide]] | 4-tier adoption from read to enforce, per-domain quick starts |
| [[artifact-chains-by-model|Artifact Chains by Methodology Model]] | Full artifact chains for all 9 models |
| [[model-composition-rules|Model Composition Rules]] | Sequential, nested, conditional, parallel composition |
| [[methodology-evolution-protocol|Methodology Evolution Protocol]] | Evidence-driven versioned improvement |
| [[claude-md-structural-patterns|CLAUDE.md Structural Patterns for Agent Compliance]] | 8 patterns that improve agent compliance |
| [[enforcement-hook-patterns|Enforcement Hook Patterns]] | 4 hook types for infrastructure enforcement |
| [[stage-aware-skill-injection|Stage-Aware Skill Injection]] | Per-stage skill recommendations and restrictions |

## Per-Type Page Standards

Every page type has its own standards doc with: section-by-section quality bar, gold-standard exemplar, common failures, content thresholds, and template reference.

| Type | Standards Page | Exemplar |
|------|--------------|----------|
| concept | [[concept-page-standards|Concept Page Standards]] | [[methodology-framework|Methodology Framework]] |
| source-synthesis | [[source-synthesis-page-standards|Source-Synthesis Page Standards]] | [[src-context-mode|Synthesis — Context Mode — MCP Sandbox for Context Saving]] |
| comparison | [[comparison-page-standards|Comparison Page Standards]] | [[cross-domain-patterns|Cross-Domain Patterns]] |
| reference | [[reference-page-standards|Reference Page Standards]] | [[methodology-adoption-guide|Methodology Adoption Guide]] |
| deep-dive | [[deep-dive-page-standards|Deep-Dive Page Standards]] | [[adoption-guide|Adoption Guide — How to Use This Wiki's Standards]] |
| lesson | [[lesson-page-standards|Lesson Page Standards]] | [[cli-tools-beat-mcp-for-token-efficiency|CLI Tools Beat MCP for Token Efficiency]] |
| pattern | [[pattern-page-standards|Pattern Page Standards]] | [[plan-execute-review-cycle|Plan Execute Review Cycle]] |
| decision | [[decision-page-standards|Decision Page Standards]] | [[execution-mode-edge-cases|Decision — Execution Mode Edge Cases]] |
| domain-overview | [[domain-overview-page-standards|Domain Overview Page Standards]] | [[cross-domain-domain-overview|Cross-Domain — Domain Overview]] |
| evolution | [[evolution-page-standards|Evolution Page Standards]] | [[methodology-evolution-history|Evolution — Methodology System]] |
| learning-path | [[learning-path-page-standards|Learning Path Page Standards]] | [[methodology-fundamentals|Learning Path — Methodology Fundamentals]] |
| operations-plan | [[operations-plan-page-standards|Operations Plan Page Standards]] | [[wiki-post-ingestion-operations-plan|Operations Plan — Wiki Post-Ingestion Validation]] |
| epic | [[epic-page-standards|Epic Page Standards]] | [[E003-artifact-type-system|Artifact Type System]] |
| task | [[task-page-standards|Task Page Standards]] | [[T001-test-openai-backend|Test OpenAI backend with LocalAI]] |
| note | [[note-page-standards|Note Page Standards]] | [[2026-04-09-directive-models-are-not-documents|Models Are Not Documents — They Must Be Usable Systems]] |

## Domain Overviews

| Overview | Domain |
|----------|--------|
| [[ai-agents-domain-overview|AI Agents — Domain Overview]] | Agent orchestration, Claude Code, harness engineering |
| [[ai-models-domain-overview|AI Models — Domain Overview]] | Local LLM quantization, model capabilities |
| [[automation-domain-overview|Automation — Domain Overview]] | Pipelines, MCP integration, event-driven automation |
| [[cross-domain-domain-overview|Cross-Domain — Domain Overview]] | Methodology framework, quality tiers |
| [[devops-domain-overview|Devops — Domain Overview]] | Stage gates, ecosystem, infrastructure patterns |
| [[knowledge-systems-domain-overview|Knowledge Systems — Domain Overview]] | LLM Wiki, PKM theory, evolution pipeline |
| [[tools-and-platforms-domain-overview|Tools And Platforms — Domain Overview]] | Obsidian, NotebookLM, AICP, OpenArms |

## Pages

- [Peace Machine + Core Law — sovereign AI workstation doctrine](doctrine/peace-machine-and-core-law.md) — This page is the doctrinal anchor for the two ultimate solutions (selfdef + sovereign-os) being built across the cybe...
- [AI Agents — Domain Overview](domain-overviews/ai-agents-domain-overview.md) — The ai-agents domain covers the theory, patterns, and practice of building, operating, and orchestrating AI coding ag...
- [AI Models — Domain Overview](domain-overviews/ai-models-domain-overview.md) — The ai-models domain covers LLMs, embeddings, quantization, fine-tuning, and model evaluation — the foundational laye...
- [Automation — Domain Overview](domain-overviews/automation-domain-overview.md) — The automation domain covers scheduling, pipeline orchestration, workflow automation, event-driven patterns, and serv...
- [Cross-Domain — Domain Overview](domain-overviews/cross-domain-domain-overview.md) — The cross-domain area is not a subject-matter domain but a structural layer — it holds concept pages, comparisons, pa...
- [Devops — Domain Overview](domain-overviews/devops-domain-overview.md) — The devops domain covers stage-gate methodology, ecosystem topology, backlog management, task governance, infrastruct...
- [Knowledge Systems — Domain Overview](domain-overviews/knowledge-systems-domain-overview.md) — The knowledge-systems domain covers the theory and architecture of building LLM-powered knowledge bases, from Karpath...
- [Tools And Platforms — Domain Overview](domain-overviews/tools-and-platforms-domain-overview.md) — The tools-and-platforms domain covers the software tools, platforms, CLI utilities, and SaaS products used across the...
- [Evolution — Methodology System](evolution-log/methodology-evolution-history.md) — How the methodology system evolved from prose instructions to infrastructure-enforced stage gates
- [Goldilocks Flow — From Identity to Action](goldilocks-flow.md) — The complete decision flow from "who am I?" to "what do I do next?" — every decision point with criteria, defaults, a...
- [Learning Path — Custom-Tailored Senior-Engineer-Tier Model Group + Recreated Intelligence Layer (Mission Arc 2026-05-04)](learning-paths/custom-tailored-senior-engineer-tier-model-group-2026-05-04.md) — This learning path navigates the operator-authored 2026-05-04 mission arc: **a custom-tailored senior-engineer-tier m...
- [Learning Path — Methodology Fundamentals](learning-paths/methodology-fundamentals.md) — Guided sequence for understanding the research wiki's methodology system — from what a methodology model IS, through ...
- [Learning Path — Multi-Day Pain-Point Resolution + 13-Gate Composition (Mission Arc 2026-05-08)](learning-paths/multi-day-pain-point-resolution-13-gate-composition-2026-05-08.md) — This learning path navigates the 26 wiki artifacts authored 2026-05-08 in response to a 64-hour /root failed-conversa...
- [Learning Path v2 — Multi-Day Pain-Point Resolution Comprehensive 9-Phase Body of Work (Mission Arc 2026-05-08)](learning-paths/multi-day-pain-point-resolution-9-phase-comprehensive-2026-05-08-v2.md) — This learning path navigates the complete 52-piece body of work authored 2026-05-08 across 9 work phases (aggregate /...
- [Learning Path — Post-Anthropic 3-Layer Stack Assembly (Multica + Harness + AICP, Session Arc 2026-04-28)](learning-paths/post-anthropic-3-layer-stack-2026-04-28.md) — Curated reading order for the **~12 wiki artifacts** produced during the 2026-04-28 session arc that assembled the po...
- [Learning Path — RLM Thread Evidence Chain (Session Arc 2026-04-27)](learning-paths/rlm-thread-evidence-chain-2026-04-27.md) — Curated reading order for the **16 wiki artifacts** produced during the 2026-04-27 session arc (initially 11 in Sessi...
- [Learning Path — Trust Layer: Tamper-Proof Inference Pipeline (Cypher + Decypher + Compression for 80–90% Space Saved on Large Context, Session Arc 2026-04-30)](learning-paths/trust-layer-tamper-proof-inference-2026-04-30.md) — Curated reading order for the **~13 wiki artifacts** produced during the 2026-04-30 session arc that authored the **4...
- [Model — Claude Code](models/agent-config/model-claude-code.md) — Claude Code is Anthropic's CLI coding agent — a tool-use loop that reads, writes, and reasons about codebases from th...
- [Model — Markdown as IaC — Design.md and Agent Configuration](models/agent-config/model-markdown-as-iac.md) — The Design
- [Model — Per-Project Assistant Profile](models/agent-config/model-per-project-assistant-profile.md) — A **Per-Project Assistant Profile** is the abstract per-project definition of ONE focused AI-assistant job
- [Model — Skills, Commands, and Hooks](models/agent-config/model-skills-commands-hooks.md) — The AI agent extension ecosystem is a four-level hierarchy: CLAUDE
- [Model — Context Engineering](models/depth/model-context-engineering.md) — Context engineering is the discipline of designing WHAT information reaches an AI agent, in WHAT STRUCTURE, at WHAT D...
- [Model — Knowledge Evolution](models/depth/model-knowledge-evolution.md) — The Knowledge Evolution model describes how raw sources become lessons, patterns, and decisions through a structured,...
- [Model — Local AI ($0 Target)](models/depth/model-local-ai.md) — The Local AI model describes how to reduce AI costs through local inference, model routing, and intelligent fallback ...
- [Model — NotebookLM](models/depth/model-notebooklm.md) — This model addresses a fundamental question for any knowledge wiki: how external grounded research tools complement a...
- [Model — Second Brain](models/depth/model-second-brain.md) — The Second Brain model describes the personal knowledge management (PKM) theoretical foundation that underlies this w...
- [Model — Automation and Pipelines](models/ecosystem/model-automation-pipelines.md) — The Automation and Pipelines model describes how this wiki transforms knowledge work from manual operations into auto...
- [Model — Ecosystem Architecture](models/ecosystem/model-ecosystem.md) — The Ecosystem Architecture model describes how multiple projects form a self-sustaining system where each project has...
- [Model — MCP and CLI Integration](models/ecosystem/model-mcp-cli-integration.md) — The MCP and CLI Integration model resolves one of the most consequential architectural decisions in LLM agent design:...
- [Model — LLM Wiki](models/foundation/model-llm-wiki.md) — The LLM Wiki model defines a knowledge system where an LLM agent maintains a structured markdown wiki — ingesting sou...
- [Model — Methodology](models/foundation/model-methodology.md) — The Methodology model defines a flexible FRAMEWORK for defining, selecting, composing, and adapting work processes
- [Model — Wiki Design](models/foundation/model-wiki-design.md) — The Wiki Design model defines the VISUAL layer of the knowledge system — how pages look and feel, not just what they ...
- [Model — Quality and Failure Prevention](models/quality/model-quality-failure-prevention.md) — Quality and failure prevention for AI agents is not a set of best practices — it is a system with three enforcement l...
- [Model — SFIF and Architecture](models/quality/model-sfif-architecture.md) — The SFIF and Architecture model describes the universal 4-stage build lifecycle (Scaffold → Foundation → Infrastructu...
- [The 2026 Consumer-Hardware AI Stack — Strategic Synthesis](references/2026-consumer-hardware-ai-stack.md) — Between late 2024 and mid-2026, four independent layers of the AI stack crossed the consumer-hardware feasibility thr...
- [Adoption Guide — How to Use This Wiki's Standards](references/adoption-guide.md) — This guide explains how any project in the ecosystem (or outside it) picks up the methodology, stage-gate system, bac...
- [AI Infrastructure Decision Framework 2026 — Full Landscape × Cost × Capability × Privacy](references/ai-infrastructure-decision-framework-2026.md) — The 2026 AI-infrastructure landscape has one dominant empirical finding: **cost-optimization and sovereignty-insuranc...
- [AI Model × Provider × Harness Decision Matrix 2026](references/ai-model-provider-harness-decision-matrix-2026.md) — Single-page lookup to pick (harness, model, provider) triples for any workload
- [Consumer Integration Roadmap — OpenArms Exemplar (First Full Plan)](references/consumer-integration-roadmap-exemplar.md) — The first concrete milestone-level plan for a consumer project integrating with the second brain
- [Context File Taxonomy — The 8 Dimensions of Agent Context](references/context-file-taxonomy.md) — The complexity of agent context is NOT captured by a fixed number of "cognitive contexts
- [Frontmatter Field Reference — Complete Parameter Documentation](references/frontmatter-field-reference.md) — Complete reference for every YAML frontmatter field used in the wiki
- [Gateway Tools Reference — Complete Command Documentation](references/gateway-tools-reference.md) — Complete reference for the wiki gateway — the unified Python interface serving humans (CLI), AI agents (programmatic)...
- [Local Training Playbook 2026 — Wiki Alignment, Tool Calls, Semantic Enhancement](references/local-training-playbook-2026.md) — **Direct answers to operator's three training questions (2026-04-23):**

1
- [Methodology Adoption Guide](references/methodology-adoption-guide.md) — Step-by-step guide for any project to adopt the research wiki's methodology
- [Methodology System Map](references/methodology-system-map.md) — Complete map of the methodology system — every component, where it lives, what it does, and how they connect
- [Model Registry](references/model-registry.md) — This is the entry point for all named models in the wiki
- [Open-Model Evaluation Framework — How to Look at a New Model Announcement](references/open-model-evaluation-framework.md) — Between late 2024 and early 2026, the open-weight reasoning-model landscape went from "years behind closed frontier" ...
- [Operator Workstation — Storage Tiering (authoritative disk map)](references/operator-workstation-storage-tiering.md) — Authoritative disk and filesystem map for the operator's workstation as of **2026-04-22**
- [Provider Pricing Monitoring — Operations Plan](references/provider-pricing-monitoring-operations-plan.md) — Turns the framework's declaration "monitor for 20% price changes" into infrastructure
- [Root Documentation Map — Repository-Level Files](references/root-documentation-map.md) — The repository root contains 8 documentation files (3,044 total lines as of 2026-04-28) that serve as the entry point...
- [Second-Brain Custom Model — Training Strategy and Roadmap](references/second-brain-custom-model-strategy.md) — With the 2026 consumer-hardware AI stack in place (Unsloth training · gpt-oss / Qwen / Qwopus bases · llama
- [Operations Plan — Second Brain Integration Chain — Complete Walkthrough](references/second-brain-integration-chain.md) — Complete step-by-step chain for integrating ANY project with the second brain
- [WSL Ubuntu-24.04 Migration Handoff (pickup-cold procedure)](references/wsl-ubuntu-migration-handoff.md) — This page is the **pickup-cold procedure** for any AI session (or the operator after an absence) that lands in the Po...
- [AICP Fallback Chain — The 5-Tier Backend Cascade Standard](standards/aicp-fallback-chain.md) — The AICP fallback chain is the **ordered backend cascade** the router walks when
the complexity-scored backend is una...
- [Comparison Page Standards](standards/comparison-page-standards.md) — Standards for comparison pages — structured evaluations of alternatives across multiple criteria
- [Concept Page Standards](standards/concept-page-standards.md) — Standards for concept pages — the most common page type in the wiki (114 pages as of 2026-04-28)
- [Cursor State Folder Standards (`.cursor/`) — Common Cross-Project Runtime State Surface for /view · /questions · vision · focus · trace](standards/cursor-state-folder-standards-common-cross-project-runtime-state-surface.md) — The **`
- [Decision Page Standards](standards/decision-page-standards.md) — Standards for decision pages — the highest-layer evolved page type (Layer 6)
- [Deep-Dive Page Standards](standards/deep-dive-page-standards.md) — Standards for deep-dive pages — extended analysis that goes significantly deeper than a concept page
- [Domain Overview Page Standards](standards/domain-overview-page-standards.md) — Standards for domain overview pages — curator pages that assess a domain's knowledge state, classify pages by maturit...
- [Epic Page Standards](standards/epic-page-standards.md) — Standards for epic pages — strategic containers that break into modules and tasks
- [Evolution Page Standards](standards/evolution-page-standards.md) — Standards for evolution pages — historical narratives tracking how a concept, system, or domain changed over time
- [Gateway Output Contract — What Good Tool Output Looks Like](standards/gateway-output-contract.md) — Tool outputs from gateway subcommands are **context injections to the invoking agent, not data returns**
- [Harness Contract — Invariants for a Harness-Neutral Ecosystem](standards/harness-contract.md) — This document defines the invariants any AI-coding harness (Claude Code, OpenCode, Gemini CLI, a custom wrapper) must...
- [Learning Path Page Standards](standards/learning-path-page-standards.md) — Standards for learning path pages — curated sequences that guide a reader through a topic in a specific order
- [Lesson Page Standards](standards/lesson-page-standards.md) — Standards for lesson pages — actionable learnings distilled from convergent evidence across multiple sources
- [Claude Code Standards — What Good Agent Configuration Looks Like](standards/model-standards/model-claude-code-standards.md) — This page defines the quality bar for CLAUDE CODE CONFIGURATION
- [Context Engineering Standards — What Good Structured Context Looks Like](standards/model-standards/model-context-engineering-standards.md) — This page defines the quality bar for CONTEXT ENGINEERING — the discipline of designing what information reaches an A...
- [Evolution Standards — What Good Knowledge Promotion Looks Like](standards/model-standards/model-knowledge-evolution-standards.md) — This page defines the quality bar for KNOWLEDGE EVOLUTION
- [LLM Wiki Standards — What Good Looks Like](standards/model-standards/model-llm-wiki-standards.md) — This page defines the quality bar for every page type in the LLM Wiki model
- [Methodology Standards — What Good Execution Looks Like](standards/model-standards/model-methodology-standards.md) — This page defines the quality bar for METHODOLOGY EXECUTION
- [Quality Standards — What Good Failure Prevention Looks Like](standards/model-standards/model-quality-failure-prevention-standards.md) — This page defines the quality bar for FAILURE PREVENTION
- [Extension Standards — What Good Skills, Commands, and Hooks Look Like](standards/model-standards/model-skills-commands-hooks-standards.md) — This page defines the quality bar for the EXTENSION SYSTEM
- [Wiki Design Standards — What Good Styling Looks Like](standards/model-standards/model-wiki-design-standards.md) — This page defines the quality bar for VISUAL DESIGN in the wiki
- [Note Page Standards](standards/note-page-standards.md) — Standards for note pages — log entries recording directives, session summaries, or completion reports
- [Operations Plan Page Standards](standards/operations-plan-page-standards.md) — Standards for operations plan pages — sequential deterministic checklists that any agent can follow mechanically
- [Pattern Page Standards](standards/pattern-page-standards.md) — Standards for pattern pages — recurring structural phenomena observed across ≥2 independent instances
- [Per-Project Assistant Profile Standards](standards/per-project-assistant-profile-standards.md) — Standards for **Per-Project Assistant Profile** artifacts — abstract, tool-agnostic definitions of what a focused AI ...
- [Reference Page Standards](standards/reference-page-standards.md) — Standards for reference pages — LOOKUP material that readers consult for specific answers, not read linearly
- [AICP Routing Review Ritual — Weekly Routing-Split Review Standard](standards/routing-review-ritual.md) — The routing review ritual is the **weekly cadence that closes the routing
feedback loop**: telemetry the AICP router ...
- [Session Handoff Standards](standards/session-handoff-standards.md) — Standards for session handoff documents — the non-wiki genre that lives in `docs/SESSION-*
- [Source-Synthesis Page Standards](standards/source-synthesis-page-standards.md) — Standards for source-synthesis pages — processed versions of raw sources (articles, videos, papers, repos)
- [Task Page Standards](standards/task-page-standards.md) — Standards for task pages — the atomic work unit
- [Sub-Model — Enforcement Hierarchy — From Instructions to Immune System](super-model/enforcement-hierarchy.md) — Navigation hub for enforcement — how to make agents actually follow methodology
- [Sub-Model — Goldilocks Protocol — Identity and Adaptation](super-model/goldilocks-protocol.md) — Navigation hub for the Goldilocks system — identity declaration, SDLC profile selection, methodology adaptation, and ...
- [Sub-Model — Integration and Ecosystem — Dual-Perspective and Feedback](super-model/integration-ecosystem.md) — Navigation hub for ecosystem integration — how the second brain connects to projects, how feedback flows, and how too...
- [Sub-Model — Knowledge Architecture — Layers, Maturity, and Evolution](super-model/knowledge-architecture.md) — Navigation hub for the knowledge system — how knowledge flows from raw sources through progressive distillation to pr...
- [Super-Model — Research Wiki as Ecosystem Intelligence Hub](super-model/super-model.md) — This is the super-model — the packaging of all 16 models, 26 standards pages, and the full knowledge architecture int...
- [Sub-Model — Work Management — Hierarchy, Tracking, and PM Levels](super-model/work-management.md) — Navigation hub for work management — how work is organized, tracked, and enforced

## Tags

`standards`, `spine`, `quality`, `exemplar`, `model`, `page-type`, `reference`, `methodology`, `domain-overview`, `aicp`, `gold-standard`, `navigation`, `learning-path`, `anti-patterns`, `skills`, `concept`, `routing`, `second-brain`, `ecosystem`, `integration`
