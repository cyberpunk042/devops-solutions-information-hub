---
title: "Ground-truth probe 2026-12-28 (hub-evolve) — Lesson: Never Synthesize from Descriptions Alone — staleness trigger is source-date drift, not carrier loss; Layer-1 artifacts intact in vault (312-line Claude DESIGN.md raw capture) + Layer-2 pattern now instantiated in-vault (hub DESIGN.md 355 lines, live since 2026-04-14); one open question ANSWERED"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-28
updated: 2026-12-28
authorship_note: "agent-authored evidence log by unattended evolution agent (lane 1 stale-knowledge refresh); read-only probes, no wiki/sovereign-os mutation beyond this log + banner"
sources:
  - id: probe-never-synthesize-stale-flag-2026-12-28
    type: observation
    file: "pipeline evolve --stale output (read-only)"
    description: "2026-12-28 'pipeline evolve --stale' flags Lesson — Never Synthesize from Descriptions Alone (updated 2026-04-13, one of the oldest stale [lesson] entries) because its DERIVED-FROM source 'Design.md Pattern' moved 2026-12-25 (commit f1de1fd, ecosystem-membership banner) while the lesson stayed April. Unlike the 2026-12-27/28 carrier probes, no evidence carrier here has been retired — this probe checks whether the lesson's own artifacts survived."
  - id: probe-layer1-artifacts-intact-2026-12-28
    type: observation
    file: "raw/articles/claude-design-md-example.md + wiki/sources/wiki-methodology/src-awesome-design-md.md + wiki/sources/tools-and-platforms/src-design-md-pattern-research.md (read-only)"
    description: "The Layer-1 artifact the lesson demanded (the actual 312-line DESIGN.md) is preserved in-vault as raw capture (raw/articles/claude-design-md-example.md, 'Claude (Anthropic) DESIGN.md — Full 312-line Example'), and is cited in frontmatter of the awesome-design-md synthesis. The dedicated research-notes synthesis (src-design-md-pattern-research.md, 2026-12-19) explicitly documents the vault's own depth-verification arc: 'The notes predate the vault's depth-verification lesson... That gap was closed by the subsequent ingests' — the lesson is a live cross-reference in current synthesis, not a frozen April claim."
  - id: probe-layer2-instantiated-2026-12-28
    type: observation
    file: "DESIGN.md (hub repo root, read-only wc/git) + wiki/log/2026-12-26-markdown-as-iac-live-companion-file-probe.md"
    description: "The vault's own Layer-2 instantiation: DESIGN.md at the hub repo root is 355 lines ('Wiki Visual Design System'), added 2026-04-14 (commit e9b5332) — re-verified live 2026-12-28 (wc -l = 355, unchanged) — and self-declares its source authority (model-wiki-design, model-standards/model-wiki-design-standards, model-markdown-as-iac). This ANSWERS open question #1 on the Design.md Pattern page ('Should this wiki adopt a DESIGN.md for its own Obsidian vault appearance?') — the wiki did, 8 months ago; the open-question list on that page is stale. Companion-file convention extended: hub ships CLAUDE.md (119) + AGENTS.md (178) + CONTEXT.md alongside DESIGN.md, matching the pattern page's 'companion files ecosystem' insight in the vault's own repo."
tags: [evidence-log, ground-truth, never-synthesize-from-descriptions-alone, depth-verification, layer-model, design-md, stale-lesson, read-only, "2026-12-28", evolution-agent]
---

# Ground-truth probe — Lesson: Never Synthesize from Descriptions Alone — staleness trigger + artifact survival (2026-12-28)

## Summary

Read-only probe supporting the 2026-12-28 layered staleness banner on
[[never-synthesize-from-descriptions-alone|Never Synthesize from Descriptions Alone]]
(frozen `updated: 2026-04-13`), flagged by `pipeline evolve --stale` this run: its
DERIVED-FROM source [[design-md-pattern|Design.md Pattern]] moved 2026-12-25 while
the lesson stayed April. Same probe shape as the 2026-12-26/27/28 sibling carrier
probes — with one structural difference: **no evidence carrier was lost**.

## Findings

1. **The staleness trigger is source-date drift, not carrier loss.** The
   `evolve --stale` detector fires when a DERIVED-FROM source's `updated:` is
   newer than the derived page's. Here the source page moved because of the
   2026-12-25 ecosystem-membership banner (OpenFleet/AICP citations re-anchored
   to the live plane) — an annotation sweep, not a knowledge change. The lesson's
   April mechanism (Layer 0 description vs Layer 1 instance) is domain-general
   and unaffected by any of that.

2. **The Layer-1 artifacts survive in-vault and are still cited.** The lesson's
   triggering incident (synthesizing DESIGN.md from the awesome-design-md README
   without opening a real file) produced raw captures that remain: the 312-line
   Claude DESIGN.md example (`raw/articles/claude-design-md-example.md`, cited in
   frontmatter of
   [[src-awesome-design-md|Synthesis — awesome-design-md]]) and the research-notes
   compilation
   [[src-design-md-pattern-research|Synthesis — Design.md Pattern Research Notes]].
   The research-notes page documents the vault's own arc explicitly: *"The notes
   predate the vault's depth-verification lesson (Never Synthesize from
   Descriptions Alone): they describe the format but contain no full instance of
   one. That gap was closed by the subsequent ingests"* — the lesson is a live
   cross-reference in current synthesis, not a frozen historical claim.

3. **The pattern has a live Layer-2 instance in the vault — and one open question
   is now ANSWERED.** [[design-md-pattern|Design.md Pattern]] carries an open
   question: *"Should this wiki adopt a DESIGN.md for its own Obsidian vault
   appearance?"* It did — `DESIGN.md` (355 lines, "Wiki Visual Design System")
   has sat at the hub repo root since 2026-04-14 (commit e9b5332; re-verified
   live 2026-12-28, wc -l = 355 unchanged), citing the vault's own spine models
   as source authority. The hub also ships the full companion-file set
   (CLAUDE.md 119, AGENTS.md 178, CONTEXT.md) — the pattern page's "companion
   files ecosystem" insight instantiated in this repo. (Corroborated by the
   2026-12-26 markdown-as-IaC companion-file probe.)

## Verdict

The lesson's thesis HOLDS and its evidence base is INTACT — the strongest verdict
of the 2026-12-28 probe family (no retired carriers, no refuted claims). The
staleness is detector drift: a source-page annotation date outpacing an
unrevived lesson. The correct refresh is a dated banner recording artifact
survival + the answered open question, not a content rewrite. Disposition:
banner added to the lesson (adding≠discarding; all April text retained verbatim),
open question annotated as ANSWERED on the Design.md Pattern page (question text
retained verbatim per adding≠discarding; answer banner layered below it), no
maturity promotion, backlinks added.