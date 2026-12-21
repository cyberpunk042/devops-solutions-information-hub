---
title: "Synthesis — AICP Decision: Skills as the Primary Extension Pattern over MCP-everywhere or Hooks-only (2026-04-18)"
aliases:
  - "Synthesis — AICP Skills as Primary Extension Pattern"
type: source-synthesis
domain: ai-infrastructure
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-21
updated: 2026-12-21
sources:
  - id: aicp-skills-extension-decision-draft
    type: article
    file: raw/articles/from-aicp/decisions/01_drafts/skills-as-primary-extension-pattern.md
    title: "Decision: Skills as the primary AICP extension pattern (over MCP-everywhere or hooks-only) (AICP contribution draft, 2026-04-18)"
    description: "AICP's contribution decision spec for its capability-extension architecture: 78 conditional skills (.claude/skills/) as the primary pattern, 11 always-available MCP tools (aicp/mcp/server.py) reserved for external programmatic access, and guardrails (aicp/guardrails/) reserved for fail-closed enforcement. The split is justified by load timing and enforcement need: skills load conditionally (no per-message context cost), MCP tools load eagerly (worth it only for cross-process interop), guardrails are deterministic (instructions can be reasoned around — ~25% instruction-only vs ~60% structured-rules vs ~98% guardrail compliance). Four rejected alternatives argued in detail: MCP-everywhere (15,000+ tokens of schema overhead per conversation; 12x cost differential per the cli-tools-beat-mcp lesson), skills-only (no cross-process schema, no fail-closed enforcement), hooks-only (the everything-hook anti-pattern: 100ms × every tool call), and one-mega-skill-per-role (collapsing per-operation quality bars into conditional-logic walls). Includes the 47%-boilerplate audit finding as a quality-bar hazard, not a refutation."
    author: AICP (contributed_by aicp, from ~/devops-expert-local-ai)
    ingested: 2026-04-18
tags:
  - aicp
  - skills
  - mcp
  - guardrails
  - extension-patterns
  - claude-code
  - agent-architecture
  - decision
  - source-synthesis
relationships:
  - verb: SYNTHESIZES
    targets:
      - "[[skills-as-primary-extension-pattern|AICP Decision: Skills as Primary Extension Pattern]]"
  - verb: RELATES TO
    targets:
      - "[[src-aicp-4-tier-router-with-profiles-2026-04-18|Synthesis — AICP 4-Tier Router with Profiles (2026-04-18)]]"
      - "[[src-aicp-contribution-drafts-enforcement-runtime-2026-04-18|Synthesis — AICP Contribution Drafts: Enforcement + Runtime (2026-04-18)]]"
      - "[[src-aicp-qwen3-8b-as-main-reasoning-model-2026-04-18|Synthesis — AICP Qwen3-8B Main Reasoning Model (2026-04-18)]]"
  - verb: BUILDS ON
    targets:
      - "[[cli-tools-beat-mcp-for-token-efficiency|CLI Tools Beat MCP for Token Efficiency]]"
---

# Synthesis — AICP Decision: Skills as the Primary Extension Pattern

## Summary

This raw contribution draft (staged in `raw/articles/from-aicp/decisions/01_drafts/` on 2026-04-18, contributed by AICP from the `~/devops-expert-local-ai` project) specifies AICP's **capability-extension architecture**: three mechanisms with strictly matched roles — **78 conditional skills** (`.claude/skills/`, loaded just-in-time per task) as the primary extension pattern, **11 always-available MCP tools** (`aicp/mcp/server.py`: chat, vision, route, deep_health, profile, kb_search, task_status, dlq_status, …) reserved for cross-conversation programmatic access from external clients, and **guardrails** (`aicp/guardrails/`: path protection, response filtering, mode enforcement) reserved for fail-closed enforcement that must survive any reasoning. The organizing principle is *match the extension mechanism to its load timing and enforcement need*: skills cost nothing per message until triggered; MCP schemas load eagerly into every conversation and are justified only for external interop; guardrails are deterministic checks that instructions cannot be reasoned around. The draft rejects four alternatives with quantified reasoning and includes an honest quality finding: a 2026-04-17 audit found 47% of the 78 skills were identical generic boilerplate — treated as an authoring-discipline hazard to fix (5 of 16 fleet-referenced skills rewritten as of 2026-04-18), not as evidence the pattern is wrong.

> [!info] Source Reference
>
> | Attribute | Value |
> |-----------|-------|
> | Draft | AICP contribution decision (layer 6), 2026-04-18 |
> | Split | 78 skills (primary) + 11 MCP tools (external interop) + guardrails (fail-closed) |
> | Compliance ladder | instructions ~25% · structured rules ~60% · hooks/guardrails ~98% |
> | Key rejected cost | MCP-everywhere ≈ 15,000+ tokens schema overhead before first user message |
> | Convergent evidence | OpenArms (50+ skills + MCP marketplace + hooks), second brain (9 skills + 21 MCP tools) |
> | Reversibility | Moderate — coordinated changes across skills, MCP server, fleet integration |

## The mechanism-to-role table

| Capability shape | Mechanism | Why |
|------------------|-----------|-----|
| Domain workflow with multiple operations + quality bar | **Skill** in `.claude/skills/<name>/SKILL.md` | Conditional loading — no per-message context cost; body teaches the agent HOW |
| External programmatic access (fleet agents, other projects) | **MCP tool** in `aicp/mcp/server.py` | Cross-process integration protocol; worth eager-load cost when external clients need it |
| Fail-closed enforcement (path protection, mode enforcement, dangerous-op blocking) | **Guardrail** in `aicp/guardrails/` | Deterministic runtime check; cannot be reasoned around; survives any prompt |
| Cross-cutting always-needed knowledge | **AGENTS.md / CLAUDE.md** | Loaded every message — only what's needed every message goes here |

## Rejected alternatives (the transferable part)

1. **MCP-everywhere (expose all 78 capabilities as MCP tools)**: rejected because MCP loads every tool schema into the context at conversation startup whether used or not — 78 schemas × ~200 tokens ≈ 15,000+ tokens before the user types anything. The vault's own [[cli-tools-beat-mcp-for-token-efficiency|CLI-vs-MCP lesson]] quantifies a 12x cost differential, and AICP's heartbeat profile (target: 500 tokens/request) is structurally incompatible with MCP-everywhere.
2. **Skills-only (no MCP, no guardrails)**: rejected on two grounds — (a) cross-process integration degrades to HTTP-with-no-schema or shell-piping, losing structured tool use (fleet agents calling `aicp_route` need the typed interface); (b) fail-closed enforcement disappears: instructions alone get ~25% compliance, structured rules ~60%, guardrails ~98% — removing guardrails means Claude responses route with no path-protection check and reasoning attacks could escape the permission mode.
3. **Hooks-only / guardrails-only**: rejected because "the everything hook" is an explicit anti-pattern — 100ms × every tool call × 50 calls/task = 5 seconds of hook overhead per task. Hooks should target dangerous operations and structural boundaries (stage gates), not encode domain workflows. AICP today ships no PreToolUse hooks (Step 9.5 pending) and enforces via backend-layer guardrails with the same fail-closed property on a narrower surface.
4. **One mega-skill per role (collapse 78 into ~10)**: rejected because "a good skill is a system, not a text file" — a mega-skill becomes either a wall of conditional logic ("if doing implement, then… if doing test, then…") or a leaky abstraction. The feature-development chain (5 stages × ~180 lines of focused guidance) beats one 1000-line engineer skill. **Specificity is the value.**

> [!tip] The reusable rule
> Route each capability by two questions: (1) when does it need to load — every message (CLAUDE.md), on trigger (skill), or every conversation (MCP)? (2) must it be un-bypassable — if yes, it is a guardrail, not an instruction. Most capability taxonomies collapse to these three layers, and mixing them (MCP-everywhere, instructions-as-enforcement, mega-skills) defeats each layer's purpose.

## Rationale highlights

- **Conditional loading is the only way 78 capabilities fit in a context window.** 78 skills × ~150-200 lines = 14,000+ lines of operational guidance — far too much for CLAUDE.md (<200 lines standard), fine as 78 conditional files.
- **MCP for external interop pays for the eager cost.** Only the 11 capabilities that genuinely need cross-process discoverability justify schema cost; the other 67 are project-internal.
- **Guardrails complement skills with the enforcement gap.** Skills teach (~60% compliance); guardrails enforce (~98%) — a three-layer defense per AICP's Quality Standards.
- **The boilerplate audit is a quality hazard, not a refutation.** 47% of skills were identical generic Process boilerplate (instruction-dump anti-pattern) — the skill *mechanism* is sound; the implementation needs Standards-level authoring discipline.
- **The ecosystem converges on this split independently.** OpenArms (50+ skills + ClawHub MCP marketplace + R01-R13 hooks) and the second brain (9 skills + 21 MCP tools + minimal hooks) arrived at the same three-layer shape; AICP's 78+11+guardrails is the same pattern scaled.

## Reversibility and dependencies

Rated **moderate** — the split is well-established but reversing requires coordinated changes: MCP-everywhere means rewriting 78 SKILL.md files as tool registrations plus fleet config rewrites (1-2 weeks); skills-only means deleting the MCP server and guardrails and accepting the 38% compliance gap plus fragile fleet integration (multiple weeks); hooks-only requires Step 9.5 to ship first (multiple months). The cheap direction is incremental quality: rewriting boilerplate skills changes the implementation, not the design. Dependencies if reversed: fleet integration (`config/agent-tooling.yaml` references 18 AICP skills + MCP tools — reversal breaks fleet in either direction), the in-progress skills audit/rewrite epic, and CLAUDE.md/AGENTS.md routing. Extension path: marketplace skills (agentskills.io) would need loader support plus Standards-level schema validation.

## Key Insights

- **Load timing is the primary design axis.** Eager (MCP/CLAUDE.md) vs conditional (skills) vs runtime-deterministic (guardrails) — each has a real cost, and the cost structure, not taste, decides placement.
- **Enforcement and instruction are different jobs.** The ~25%/~60%/~98% compliance ladder is the quantified argument for keeping "don't write .env files" (skill) separate from blocking .env writes (guardrail).
- **Scale exposes authoring discipline.** At 78 skills, boilerplate accumulated to 47% — the pattern's own success rate becomes its main quality risk; per-operation quality bars are the countermeasure.
- **Convergence across independently-built systems is strong evidence.** Three projects (AICP, OpenArms, second brain) landing on the same three-layer split without coordination suggests a stable attractor for agent-capability architecture.

## Why this matters for this vault

This decision generalizes well beyond AICP: it is the vault's most concrete statement on the **skills-vs-MCP-vs-hooks** architecture question that recurs across Claude Code, OpenClaw, and fleet-agent discussions. It complements the [[src-aicp-4-tier-router-with-profiles-2026-04-18|4-tier router]] (config-driven coordination) and the enforcement/runtime draft batch (hooks + guardrails), and it operationalizes the vault's validated [[cli-tools-beat-mcp-for-token-efficiency|CLI-tools-beat-MCP lesson]] into a placement policy rather than a one-off measurement. The compliance-ladder numbers (~25/60/98%) are directly reusable for any agent platform's enforcement design.

## Relationships

- SYNTHESIZES: [[skills-as-primary-extension-pattern|AICP Decision: Skills as Primary Extension Pattern]] — the raw contribution draft this page synthesizes
- BUILDS ON: [[cli-tools-beat-mcp-for-token-efficiency|CLI Tools Beat MCP for Token Efficiency]] — the validated lesson (12x cost differential) this decision implements as a placement policy
- RELATES TO: [[src-aicp-4-tier-router-with-profiles-2026-04-18|Synthesis — AICP 4-Tier Router with Profiles]] — sibling decision; both concern config-driven coordination
- RELATES TO: [[src-aicp-contribution-drafts-enforcement-runtime-2026-04-18|Synthesis — AICP Contribution Drafts: Enforcement + Runtime]] — the companion batch covering layered PreToolUse hooks and the active-state mechanism
- RELATES TO: [[src-aicp-qwen3-8b-as-main-reasoning-model-2026-04-18|Synthesis — AICP Qwen3-8B Main Reasoning Model]] — sibling decision from the same contribution week

## Backlinks

[[AICP Decision: Skills as Primary Extension Pattern]]
[[cli-tools-beat-mcp-for-token-efficiency|CLI Tools Beat MCP for Token Efficiency]]
[[Synthesis — AICP 4-Tier Router with Profiles]]
[[Synthesis — AICP Contribution Drafts: Enforcement + Runtime]]
[[Synthesis — AICP Qwen3-8B Main Reasoning Model]]
