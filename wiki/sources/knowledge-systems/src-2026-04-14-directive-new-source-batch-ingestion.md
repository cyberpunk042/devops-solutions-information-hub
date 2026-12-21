---
title: "Synthesis — Operator Directive (2026-04-14): New Source Batch Ingestion — Deep Integration, Tiered Priorities, and the Anti-Laziness Clause"
aliases:
  - "Synthesis — New Source Batch Ingestion Directive (2026-04-14)"
  - "Operator Directive — New Source Batch Ingestion (2026-04-14)"
type: source-synthesis
layer: 1
maturity: seed
domain: knowledge-systems
status: synthesized
confidence: high
created: 2026-12-20
updated: 2026-12-20
sources:
  - id: 2026-04-14-new-source-batch-ingestion-directive
    type: directive
    file: raw/notes/2026-04-14-new-source-batch-ingestion-directive.md
    title: "Directive — New Source Batch Ingestion (2026-04-14), operator verbatim + 17-source tiered list"
    description: "Verbatim operator directive of 2026-04-14 queuing a 17-source batch (tiered: spec/methodology frameworks → ecosystem/agent architecture → skills/config/LLM patterns → articles/research → videos) for DEEP ingestion through all pipeline levels, with the anti-laziness clause ('a source is not always only one pages') and the standards-first priority rule."
    ingested: 2026-04-14
tags:
  - operator-directive
  - verbatim
  - sacrosanct
  - ingestion
  - deep-integration
  - source-batch
  - e021
  - source-synthesis
relationships:
  - verb: FEEDS INTO
    targets:
      - "[[wiki-ingestion-pipeline|Wiki Ingestion Pipeline]]"
  - verb: RELATES TO
    targets:
      - "[[e021-new-source-ingestion-10-15-sources-through-full-pipeline|E021 — New Source Ingestion — 10-15 Sources Through Full Pipeline]]"
  - verb: BUILDS ON
    targets:
      - "[[src-2026-04-08-founding-directives-learning-framework-and-continuous-evolution|Synthesis — Founding Directives (2026-04-08): Learning Framework, Continuous Evolution Loop, Ingestion Queue, and Every-Interface Parity]]"
---

# Synthesis — Operator Directive (2026-04-14): New Source Batch Ingestion

## Summary

This raw note captures the operator's verbatim directive of 2026-04-14 queuing a 17-source batch for ingestion, and it is the clearest statement yet of the wiki's **deep-integration ingestion doctrine**. The four sacrosanct quotes establish the rules of engagement: sources will be "processed through all the levels up to the deep integration" (not surface summaries); "a source is not always only one pages..... its the amount of page needed for the given sources to understand it fully" — an explicit anti-laziness clause requiring drilling into repos, reading actual specs/code, and searching the web for context; sources are not all equal, so "we have to find the important part of each or discard them if really needed but I doubt it"; and "standards are the most important things," with foundation/infrastructure improvements allowed first when they make ingestion easier and better. The 17 sources are organized in five tiers — Tier 1 spec/methodology frameworks (OpenSpec, spec-kit, BMAD-METHOD), Tier 2 ecosystem and agent architecture (code-review-graph, openclaw-billing-proxy, Claude Agent SDK, Managed Agents tools, opensrc), Tier 3 skills/config/LLM patterns (a roman01la gist, skill/claude/agents config comparison, Pydantic AI, Raschka's LLM architecture gallery), Tier 4 articles and research (AutoBE local LLM, the InfoWorld 27-questions LLM-selection piece, an eWeek Claude guide), and Tier 5 two YouTube videos needing transcript capture. The note's own interpretation registers this as **E021 executing ahead of schedule** and distills six requirements: fetch all sources into `raw/`, read each deeply (README + actual specs + code), produce pages at all levels (L1 synthesis, L2 concepts, cross-references), update existing models/standards where new knowledge applies, and never discard.

## Reference Card

> [!info] Directive at a glance
>
> | Property | Value |
> |---|---|
> | Raw file | `raw/notes/2026-04-14-new-source-batch-ingestion-directive.md` (53 lines, read in full) |
> | Date / type | 2026-04-14 · directive (verbatim + tiered source list) |
> | Batch size | 17 sources across 5 tiers |
> | Core mandate | DEEP ingestion — "all the levels up to the deep integration" |
> | Anti-laziness clause | "a source is not always only one pages" — as many wiki pages as understanding requires |
> | Priority rule | "Obviously standards are the most important things" |
> | Epic linkage | E021 — New Source Ingestion (executing ahead of schedule) |

## Key Insights

> [!tip] Depth is measured in pages produced, not sources consumed
> The directive's operative rule is that a source's wiki footprint equals "the amount of page needed for the given sources to understand it fully" — a single repo can legitimately spawn an L1 synthesis plus multiple L2 concept pages, and skipping the drill-down (reading the actual spec/method files, not just the README) is the failure mode named "lazy." This is the ingestion-time counterpart of the [[progressive-distillation|Progressive Distillation]] pattern: ingestion is the entry point to the ladder, never its end.

- **Tiering is a priority contract, not a queue order.** The tiers rank by expected impact on the wiki's own methodology: frameworks and standards (Tier 1) before ecosystem tooling (Tier 2), config patterns (Tier 3), secondary articles (Tier 4), and video (Tier 5). The operator pre-authorized triage — "find the important part of each or discard them if really needed" — but expressed doubt that anything in this batch would actually be discardable.
- **Infrastructure-first is permitted when it serves ingestion.** "We can improve the fundation and infrastructure first if it make the ingestion of those easier and better" — tooling work during an ingestion batch is legitimate only when it demonstrably improves the pipeline, which keeps the vault's own tooling improvements tethered to knowledge outcomes rather than drifting into feature work.
- **The batch is E021 materialized.** The [[e021-new-source-ingestion-10-15-sources-through-full-pipeline|E021]] epic's Done-When list (synthesis per source, learnings integrated into model pages, affected pages updated, `pipeline post` at 0 errors) is exactly the six-requirement list this directive restates — the directive is the operator's verbatim authorization of that epic's definition.
- **The lineage runs back to the founding directives.** The 2026-04-08 [[src-2026-04-08-founding-directives-learning-framework-and-continuous-evolution|Founding Directives]] established the layer ladder and the continuous-evolution loop; this note is the first concrete batch put through that loop at scale, and its "deep integration" phrasing becomes the standard later ingestion directives (and the wiki-agent skill's depth-verification rule) enforce.

## Deep Analysis

### The anti-laziness clause as an epistemic rule

Read against the vault's Hard Rules, "a source is not always only one pages" is the ingestion-domain instance of a general principle this project keeps re-deriving: a knowledge artifact is only as complete as the verification it embodies. A surface summary of OpenSpec's README tells you what OpenSpec claims; the directive demands the stage-gate file, the templates, and the actual method — the L1/L2 depth verification the [[wiki-ingestion-pipeline|Wiki Ingestion Pipeline]] later formalized (including the rule that describing a format is not understanding it; you must read a real instance). The clause also protects against a subtler failure: discarding "important stuff like standards we need to adhere too" during triage, which would corrupt the standards layer the whole methodology depends on.

### What became of the batch

The tiered list is a snapshot of the 2026-04-14 corpus state, not current backlog: the wiki already carries syntheses for most Tier 1–3 items (OpenSpec, spec-kit, BMAD-METHOD, code-review-graph, the Agent SDK reference, opensrc, the skill/claude/agents three-layer comparison, Pydantic AI) and for the Tier 4 InfoWorld piece, so the durable value of this note is the **doctrine** (depth, tiering, standards-first, no-discard) rather than the list itself. Future ingestion batches should treat the six requirements as the acceptance criteria for any operator-queued source batch.

## Relationships

- **Wiki Ingestion Pipeline** [[FEEDS INTO]]: the deep-integration requirements are the operator-level authorization of the pipeline's EXTRACT→INTEGRATE depth rules
- **E021 — New Source Ingestion — 10-15 Sources Through Full Pipeline** [[RELATES TO]]: this directive is E021 executing ahead of schedule; its six requirements restate the epic's Done-When criteria
- **Synthesis — Founding Directives (2026-04-08)** [[BUILDS ON]]: extends the founding layer-ladder and continuous-evolution doctrine into the first concrete large batch
- **Progressive Distillation** [[RELATES TO]]: "as many pages as understanding requires" is the distillation ladder applied at ingestion time