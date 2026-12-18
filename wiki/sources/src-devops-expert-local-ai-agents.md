---
title: "Synthesis — AICP AGENTS.md (devops-expert-local-ai): Universal Cross-Tool Agent Context Layer, Stage Gates, 9 Methodology Chains, Second-Brain Connection"
type: source-synthesis
domain: ai-infrastructure
status: synthesized
confidence: high
maturity: seed
created: 2026-12-18
updated: 2026-12-18
sources:
  - id: aicp-agents-md-devops-expert-local-ai
    type: documentation
    project: aicp
    path: AGENTS.md
    file: raw/articles/devops-expert-local-ai-agents.md
    description: "AGENTS.md from the devops-expert-local-ai (AICP) project — a 2026-04-24 capture of the universal Layer-1 cross-tool agent context file: AICP identity, 10 sacrosanct hard rules, 5 stage gates with readiness bands, 9 methodology chains, quality gates, three-layer compliance defense, operating commands, and the Second-Brain Connection block (4 adoption tiers)."
tags:
  - agents-md
  - three-layer-context
  - stage-gates
  - methodology-chains
  - second-brain
  - adoption-tiers
  - aicp
  - devops-expert-local-ai
  - agent-configuration
  - cross-tool-portability
relationships:
  - verb: implements
    targets:
      - Three-Layer Agent Context Architecture
  - verb: relates-to
    targets:
      - Task Lifecycle Stage-Gating
      - Execution Mode Is a Consumer Property, Not a Project Property
---

# AICP AGENTS.md — Universal Cross-Tool Agent Context for devops-expert-local-ai

> [!info] Source Reference
>
> | Attribute | Value |
> |-----------|-------|
> | File | `AGENTS.md` from `~/devops-expert-local-ai` (AICP) |
> | Captured | 2026-04-24 (raw/articles/devops-expert-local-ai-agents.md, 201 lines) |
> | Project | AICP — backend AI platform (Python), phase=production |
> | Scale declared | 61 modules / 94 test files / 1,758 tests / 78 skills |
> | Hardware note | Stage 3 unlocked 2026-04-17 (19GB VRAM) |
> | Sibling capture | `devops-expert-local-ai-claude.md` (CLAUDE.md, Layer-2 delta, 289 lines) |

## Summary

This raw capture is the **Layer-1 universal agent context file** of AICP (`devops-expert-local-ai`), a backend AI platform project in the operator's 5-project ecosystem. It is a concrete, in-production instance of the [Three-Layer Agent Context Architecture](../../patterns/01_drafts/three-layer-agent-context-architecture.md) pattern: AGENTS.md is the universal cross-tool layer read first by any AI agent (Claude Code, Codex CLI, Copilot, Cursor, Gemini, MCP clients), with tool-specific overrides living in CLAUDE.md and rich workflow depth deferred to conditionally-loaded skills (78 of them, in `.claude/skills/`).

The file's content divides into six functional blocks: (1) canonical project identity with an explicit refusal to declare consumer/task properties in the context file; (2) verbatim sacrosanct operator directives; (3) ten hard rules that bind every AI tool reading the project; (4) a five-stage SDLC gate model (document → design → scaffold → implement → test) with readiness bands, allowed/forbidden path tables, and per-stage quality gates; (5) nine methodology chains selectable per task via the second-brain gateway; and (6) operational conveniences — a "where to find things" map, a command cookbook (pytest/ruff/CLI/LocalAI/profiles/models/kb-sync/monitoring), conventions, related projects, a reading order for fresh agents, and the **Second Brain Connection** block with its four adoption tiers.

The document is notable as evidence that the three-layer pattern has been operationalized with enforcement machinery (not just documentation): the file declares a three-layer defense model — structural prevention (~98% compliance via backend guardrails in `aicp/guardrails/`, CI ruff/pytest, IaC enforcement), teaching (~60% via this file + CLAUDE.md + skills + memory), and human review (100% when engaged on approval-gated actions) — and reports Tier 4/4 STRUCTURAL second-brain adoption as of 2026-04-17.

## Key Insights

### 1. Identity declares project properties only; consumer properties are pushed to runtime

The file is careful about what it does *not* say: execution mode (default solo), SDLC profile (default), and methodology model are **not** declared in AGENTS.md — they are set per task by the consuming agent at runtime. This is a direct application of the consumer-property doctrine (see [Execution Mode Is a Consumer Property](../../lessons/01_drafts/execution-mode-is-consumer-property-not-project-property.md)): a project context file that hardcodes task-level choices creates conflation drift, where the same backend gets used differently by different consumers and the file becomes a lie for at least one of them.

### 2. Two verbatim sacrosanct directives anchor the whole document

The file quotes the operator's directives verbatim as non-negotiable:

> "Its important that the main first mission is to make localAI functional and then make it more and more reliable to offload as much as possible the work from claude till one day maybe even try to actually run independently as much as possible."

> "User is in control. Backends are tools, not masters."

The verbatim-quoting convention (rather than paraphrase) means every AI tool reading the file gets the operator's intent without lossy re-interpretation — a pattern consistent with the sovereign-os repo's own CLAUDE.md directives.

### 3. Ten hard rules — an answer-first, ask-before-deciding contract

The ten mandatory rules form a conservative autonomy contract: answer first, act second; ask before deciding (unspecified approach choices); IaC only (all changes reproducible via `make setup` or code — no manual runtime commands); no autonomous escalation (present options, wait for approval); don't repeat failed approaches; one step at a time (plan → "go" → execute); user is in control; no silent assumptions; preserve working state (no destructive commands without explicit instruction); stay in scope (no refactoring beyond the current task). Notably, rule 3 ("IaC only") makes *the agent itself* an IaC consumer — an agent that cannot hand-mutate runtime state cannot drift the environment from its declared configuration.

### 4. Stage gates with readiness bands and allowed/forbidden path tables

The SDLC is enforced through five stages, each with a readiness percentage band, an ALLOWED path list, and a FORBIDDEN path list:

> [!abstract] Stage gate model (AICP backend domain)
>
> | Stage | Readiness | ALLOWED | FORBIDDEN |
> |-------|-----------|---------|-----------|
> | document | 0–25 | `wiki/**`, `docs/**` (understanding, gap analysis) | `aicp/`, `tests/`, `config/profiles/` |
> | design | 25–50 | `wiki/decisions/**`, `wiki/domains/**`, ADRs, tech specs | `aicp/`, `tests/`, `config/profiles/` |
> | scaffold | 50–80 | Type aliases, Protocols, YAML configs, pytest stubs, templates | Business logic, real assertions |
> | implement | 80–95 | `aicp/**/*.py` business logic; new code MUST be wired (imported by ≥1 existing file or exposed via CLI/MCP) | Test modifications |
> | test | 95–100 | `tests/test_*.py`, integration tests | Source modifications |
>
> "Never skip stages." — "Continue" = advance *within* the current stage, not skip ahead.

This is a second concrete instance of [Task Lifecycle Stage-Gating](../ai-agents/patterns/task-lifecycle-stage-gating.md), and it adds a distinctive twist: the implement stage's **wiring requirement** (new code must be imported by an existing file or exposed via CLI/MCP) structurally prevents orphan-code drift — a gate condition most stage-gate systems don't encode.

### 5. Per-stage quality gates escalate from lint to full suite + drift checks

Quality gates are defined per stage in a domain profile (`wiki/config/domain-profiles/backend-ai-platform-python.yaml`): document/design → `ruff check --select F,E` (syntax + undefined names only); scaffold → full `ruff check` + `ruff format --check`; implement → ruff check + format + `pytest tests/ -x --tb=short` (fail fast); test → ruff check + format + full `pytest tests/` + a **test count drift check** (guarding against silently deleted tests). The escalation curve matches the risk curve of each stage.

### 6. Nine methodology chains, selected per task

The gateway exposes nine named methodology chains; the consumer picks one per task via `python3 -m tools.gateway query --chains`:

> [!example]- Methodology chain menu
>
> | Model | Chain | When |
> |-------|-------|------|
> | feature-development | document → design → scaffold → implement → test | New capability |
> | bug-fix | document → implement → test | Fix something broken |
> | hotfix | implement → test | Urgent fix, design known |
> | research | document → design | Investigate, no implementation |
> | refactor | document → scaffold → implement → test | Restructure existing code |
> | integration | scaffold → implement → test | Wire up pre-designed pieces |
> | documentation | document | Knowledge artifacts only |
> | knowledge-evolution | document → implement | Promote existing content/code |
> | project-lifecycle | scaffold → foundation → infrastructure → features (SFIF) | Whole projects |
>
> The chains are *subsets and reorderings* of the same stage vocabulary — hotfix and integration legitimately skip stages by construction, while "never skip stages" applies within a chosen chain.

### 7. Three-layer compliance defense with honest per-layer rates

The file quantifies how compliance is actually achieved: **structural prevention** (~98% compliance) via backend guardrails (`aicp/guardrails/`), CI ruff/pytest, and IaC enforcement; **teaching** (~60%) via AGENTS.md + CLAUDE.md + skills + memory; **review** (100% *when engaged*) via the user reviewing approval-gated actions. The implicit claim is that teaching alone caps out around 60% — the same lesson the harness-engineering literature in this wiki reaches — so the load is carried by structural enforcement.

### 8. Second Brain Connection: adopt, don't depend

The Second Brain Connection block (templated from this wiki's own `wiki/config/templates/second-brain-integration/second-brain-connection-block.md.template`) draws an explicit architecture boundary: the project's brain (AGENTS.md/CLAUDE.md + skills + hooks) is the agent's own; the second brain (research wiki) is a **separate system**. The goal is not runtime dependency but *adoption*: "ADOPT what fits your identity and EVOLVE your own brain." Adoption is measurable in four tiers via `python3 -m tools.gateway compliance`: Tier 1 agent foundation (schema + templates), Tier 2 stage-gate process (methodology + backlog + enforcement), Tier 3 evolution pipeline (maturity lifecycle + scoring), Tier 4 hub integration (bidirectional sync + export + contribute). AICP reports **Tier 4/4 STRUCTURAL as of 2026-04-17**.

> [!tip] The orient-first convention
>
> Every fresh session's first step is `python3 -m tools.gateway orient` — a single entry command that gives any agent full orientation, replacing ad-hoc browsing of sister projects. Browse commands (`tools.view spine/standards/model/lessons/search`) and a contribute-back command (`tools.gateway contribute --type lesson --title "..."`) close the loop bidirectionally.

### 9. The operating surface is fully commanded out

The "How to operate" cookbook exposes the whole system through stable verbs: `pytest tests/` (1,758 tests) and fail-fast variants; `ruff check`/`ruff format`; `python -m aicp.cli`; LocalAI on `:8090` via docker compose; profile management (`make profile-use PROFILE=fast` writes `.env` + restarts containers; `profile-diff` compares); model selection (`make model-qwen3` for an 8GB GPU); knowledge-base sync to LocalAI Collections (`make kb-sync`); Prometheus `:9090` + Grafana `:3000` observability; reliability tooling (`aicp --health-report`, `aicp --retry-dlq` for the dead-letter queue); and second-brain gateway status/compliance/orient. The backend/router internals named (controller, router, modes, profiles, circuit_breaker, dlq) sketch an LLM-routing platform with resilience patterns.

### 10. Related-project map

AGENTS.md positions AICP inside the ecosystem: **OpenFleet** (10-agent orchestration framework *consuming AICP backends*), **OpenArms** (AI assistant vendor/runtime), **DSPD** (project management via Plane), **NNRT** (Narrative-to-Neutral-Report-Transformer), and the second brain (research wiki) as canonical methodology. The reading order for a new agent is: AGENTS.md → CLAUDE.md Identity+Mission → `wiki/backlog/_index.md` → tool-specific overrides → conditionally-loaded skills.

## Relationships

- IMPLEMENTS → [[Three-Layer Agent Context Architecture]] — this file is a production instance of Layer 1 (universal, cross-tool, always-on), with CLAUDE.md as the Layer-2 delta and 78 skills as Layer 3.
- RELATES TO → [[Task Lifecycle Stage-Gating]] — the five-stage gate table with readiness bands and path allow/deny lists is an AICP-domain instantiation, adding the implement-stage wiring requirement.
- RELATES TO → [[Execution Mode Is a Consumer Property, Not a Project Property]] — the file's explicit "consumer/task properties NOT declared here" section applies the doctrine: execution mode, SDLC profile, and methodology model are chosen per task at runtime.
- RELATES TO → [[src-aicp-perspective-ai-infrastructure-decision-2026-04-24|AICP AI Infrastructure Decision Framework]] — same 2026-04-24 capture batch; that page covers the project's hardware/economics decisions, this one its agent-configuration architecture.

> [!question] Open questions
>
> - The sibling capture `devops-expert-local-ai-claude.md` (CLAUDE.md, 289 lines — Identity Profile, Mission, Architecture) has no synthesis page yet; a future batch should synthesize it so the Layer-1/Layer-2 pair is documented together. (Requires: next ingest run, article tier.)
> - Whether AICP's Tier 4/4 STRUCTURAL claim and 1,758-test suite still hold as of 2026-12 — the capture is frozen at 2026-04-24 and sister projects may have moved. (Requires: sister-project query against `~/devops-expert-local-ai`.)