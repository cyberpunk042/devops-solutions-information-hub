---
title: "Synthesis — User Directive (2026-04-09): Systemic Shallow Ingestion — the Context-Mode Page Built from 60 of 1,057 Lines, and the Four-Part Systemic Fix"
aliases:
  - "Synthesis — Systemic Shallow Ingestion Directive (2026-04-09)"
  - "Systemic Shallow Ingestion — Raw Directive Note"
type: source-synthesis
domain: cross-domain
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-21
updated: 2026-12-21
sources:
  - id: directive-2026-04-09-systemic-shallow-ingestion
    type: directive
    file: raw/notes/2026-04-09-user-directive-systemic-shallow-ingestion.md
    title: "User Directive — 2026-04-09 — Systemic Shallow Ingestion Issue"
    description: "Verbatim operator trigger (\"WTF happened in the first place... we have a systemic issue in our system\") after discovery that the context-mode source page had been synthesized from only the first ~60 lines of a 1,057-line raw file. The note's logged interpretation names the root cause (subagent Read-tool default line limit silently truncating large raws), the impact estimate (all ~20 subagent-made source-synthesis pages suspect; 12 YouTube transcripts and detailed READMEs among them), and a four-part required fix (depth audit, full-file offset-read methodology, verify-raw-length rule in the skills, and a pipeline raw-vs-wiki length quality check)."
    ingested: 2026-04-09
tags:
  - operator-directive
  - sacrosanct
  - verbatim
  - shallow-ingestion
  - read-tool-truncation
  - subagent
  - quality
  - systemic-issue
  - ingestion
  - source-synthesis
relationships:
  - verb: FEEDS INTO
    targets:
      - "[[shallow-ingestion-is-systemic-not-isolated|Lesson — Shallow Ingestion Is Systemic, Not Isolated]]"
  - verb: RELATES TO
    targets:
      - "[[src-mksglucontext-mode|Synthesis — Context Mode — Context Window Protection via MCP Sandbox]]"
      - "[[wiki-ingestion-pipeline|Wiki Ingestion Pipeline]]"
---

# Synthesis — User Directive (2026-04-09): Systemic Shallow Ingestion — the Context-Mode Page Built from 60 of 1,057 Lines, and the Four-Part Systemic Fix

## Summary

This raw note captures the operator's sacrosanct-verbatim trigger of 2026-04-09 — **"WTF happened in the first place... we have a systemic issue in our system"** — issued after the discovery that the context-mode source-synthesis page had been authored from only the first ~60 lines of a 1,057-line raw file: the synthesizing subagent never read the source it claimed to summarize. The note's logged interpretation is the load-bearing content, and its central move is the reframe from one bad page to a systemic property: the Read tool's default line limit silently truncates large raws (500+ lines), and the subagent does not know it is missing 90% of the content. Every subagent dispatched for ingestion shared the same tool limitation and the same default behavior, so the note estimates that all ~20 source-synthesis pages made by subagents were suspect — with the 12 YouTube transcripts (some 500+ lines) and detailed READMEs called out as the most exposed. The required fix is four-part and explicitly systemic rather than per-instance: (1) audit every source-synthesis page for depth relative to its raw file length; (2) fix the methodology so subagent prompts instruct full-file reads with multiple offset reads; (3) add a "verify raw file length before synthesizing" rule to the evolve and wiki-agent skills; (4) consider a pipeline quality check comparing raw file length against wiki page length.

> [!info] Source reference card
>
> | Field | Value |
> |---|---|
> | **Raw file** | `raw/notes/2026-04-09-user-directive-systemic-shallow-ingestion.md` (20 lines) |
> | **Type** | operator directive, verbatim trigger + logged interpretation |
> | **Date** | 2026-04-09 |
> | **Trigger artifact** | context-mode source page (≈60 lines of a 1,057-line raw) |
> | **Root cause** | Read-tool default line limit silently truncates 500+ line raws |
> | **Estimated blast radius** | all ~20 subagent-made source-synthesis pages |
> | **Fix** | 4 parts: depth audit · offset-read methodology · skill rule · pipeline length check |

## Key Insights

- **The directive's force is in the escalation, not the complaint.** The operator's one verbatim line refuses the obvious reading ("fix this one page") and names the property instead: "we have a systemic issue in our system." The logged interpretation honors that by reasoning about the *class* of failure — every subagent, same tool, same silent truncation — rather than the instance. This is the same audit-for-the-pattern instinct the downstream validated lesson generalizes: when you find one quality problem, audit every artifact of the same shape.

- **Silent truncation is the specific mechanism.** The failure mode is not that subagents skip reading; it is that the Read tool's default line limit makes a 60-line read of a 1,057-line file *look successful*. The subagent has no signal that it is missing 90% of the content, so the resulting page is confidently shallow. Any mitigation that relies on the subagent noticing the gap cannot work — the check must be external (methodology rule, skill instruction, or pipeline check).

- **The four-part fix spans every enforcement layer.** Audit (detect existing damage), methodology (fix the instruction), skills (fix the durable prompt surface — evolve and wiki-agent), and pipeline check (fix the machine-verifiable layer, comparing raw length vs page length). The layering matters: instructions alone are aspirational until infrastructure verifies them, and this directive is an early instance of that doctrine — parts 3 and 4 exist precisely because parts 1 and 2 cannot police themselves.

- **The ratio rule is the operational descendant.** The wiki-agent skill's "wiki page must be ≥0.25 ratio to raw file length" gate and the `wc -l`-first + multi-offset-read ingest workflow are this directive's direct implementation; the current research-agent contract's "Read the FULL source before synthesizing (`wc -l` first, then read it)" is the same rule promoted into the unattended-run prompt. The four fixes named here are visible as standing practice in the skills and pipeline today.

> [!tip] Most important insight
> The systemic reframe is the transferable move: one shallow page is a bug, but *every subagent sharing the same silent-truncation tool limitation* makes it a property of the system — and system properties require layer-spanning fixes (audit + methodology + skills + pipeline check), not per-instance patches.

## Downstream consumption (visible in the vault)

- The validated lesson `wiki/lessons/03_validated/ingestion-research/shallow-ingestion-is-systemic-not-isolated.md` (layer 4, `confidence: authoritative`) names this raw note as its source, records that **four source pages had to be rewritten after the audit**, and generalizes the rule: fix systemic, not per-instance.
- The wiki-agent skill now carries the ingest workflow this directive forced: `wc -l` first, multiple offset reads for files >200 lines, and the ≥0.25 page-to-raw length ratio quality gate.
- The 2026-04-09 same-day directive arc (no-caps/no-compact/read-full family, formalized 2026-04-15 as "No Caps, No Compact, No Conflate, Read Full") treats read-fullness as a content-integrity charter rule — the same axis this note opens.
- The unattended research-agent contract (`ops/prompts/research-agent.md`) hard-codes the rule again: "Read the FULL source before synthesizing (`wc -l` first, then read it). A wiki page must be a faithful synthesis, not a stub."

## Open Questions (as left by the source)

- Was part 4 (the pipeline raw-vs-wiki length quality check) ever implemented as an automated gate, or did the ≥0.25 ratio remain a skill-level instruction enforced by agent discipline rather than by `tools.pipeline post`?
- The note estimates "all 20 source-synthesis pages may be shallow" — did the audit confirm which of the 20 were actually thin, and were the remaining 16 cleared or fixed?

## Relationships

- FEEDS INTO: [[shallow-ingestion-is-systemic-not-isolated|Lesson — Shallow Ingestion Is Systemic, Not Isolated]] (this note is that lesson's named source; four pages rewritten after the audit it ordered)
- RELATES TO: [[src-mksglucontext-mode|Synthesis — Context Mode — Context Window Protection via MCP Sandbox]] (the source page whose ~60-of-1,057-line synthesis triggered the directive)
- RELATES TO: [[wiki-ingestion-pipeline|Wiki Ingestion Pipeline]] (the pipeline whose skill-level gates now encode this directive's read-full and ratio rules)

## Backlinks

[[Lesson — Shallow Ingestion Is Systemic, Not Isolated]]
[[src-mksglucontext-mode|Synthesis — Context Mode — Context Window Protection via MCP Sandbox]]
[[wiki-ingestion-pipeline|Wiki Ingestion Pipeline]]
