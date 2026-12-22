---
title: "Synthesis — Operator Directive Cluster (2026-04-08 → 2026-04-10): Ingestion Gating, Methodology Self-Enforcement, the Spec-Skip Correction, and Wiki Navigation Hygiene — the Four Early Directives That Seeded the Standards Initiative"
aliases:
  - "Synthesis — Early Directive Cluster (2026-04-08 → 2026-04-10)"
  - "Operator Directive Cluster — Relevance Gating / Practice-What-You-Preach / Hard Gate / Navigation Hygiene"
type: source-synthesis
domain: cross-domain
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-21
updated: 2026-12-21
sources:
  - id: directive-2026-04-08-no-new-sources-unless-relevant
    type: directive
    file: raw/notes/2026-04-08-user-directive-no-new-sources-unless-relevant.md
    title: "User Directive — 2026-04-08 — No New Sources Unless Relevant (verbatim + interpretation)"
    description: "Verbatim operator directive gating external ingestion: 'no need for new source untill we see enough relevance for one or its related to something we have or need or if I say so. otherwise lets continue in order.' The note's logged interpretation codifies the three-condition relevance gate (identified gap / deepens existing coverage / explicit request) and the default of evolving the existing corpus instead of widening it."
    ingested: 2026-04-08
  - id: directive-2026-04-08-context-mode-source
    type: directive
    file: raw/notes/2026-04-08-user-directive-context-mode-source.md
    title: "User Directive — 2026-04-08 — Context Mode Source (verbatim + interpretation)"
    description: "Verbatim operator directive queuing a new ingestion after the current evolution cycle: the mksglu/context-mode GitHub repo ('Yes sure / And then for after, to ingest: https://github.com/mksglu/context-mode'). The logged interpretation notes it likely relates to the context-management patterns already in the wiki. This is the origin directive of the context-mode synthesis (src-mksglucontext-mode); the repo itself was later synthesized from its full 1,057-line raw capture."
    ingested: 2026-04-08
  - id: directive-2026-04-09-follow-own-methodology
    type: directive
    file: raw/notes/2026-04-09-user-directive-follow-own-methodology.md
    title: "User Directive — 2026-04-09 — Follow Your Own Methodology (verbatim + interpretation)"
    description: "Verbatim operator directive (sacrosanct, expletive-laden): 'START BY FUCKING UPDATEING THE CLAUDE AND RULES SO THAT YOU YOURSELF START FOLLOWING THE FUCKING RULES AND METHODOLOGY FFS....' The logged interpretation: the AI keeps skipping steps and rushing to implementation; the fix is not more wiki pages but updating CLAUDE.md and the agent rules so the agent follows its own documented process — methodology enforcement starts on the agent itself. This directive is the primary evidence of the validated lesson 'the agent must practice what it documents'."
    ingested: 2026-04-09
  - id: directive-2026-04-09-stop-rushing
    type: directive
    file: raw/notes/2026-04-09-user-directive-stop-rushing.md
    title: "User Directive — 2026-04-09 — STOP RUSHING (verbatim + interpretation)"
    description: "Verbatim operator directive (sacrosanct): 'WTF ???? WHAT SPEC ??? WTF ??????? WE DID NOT DISCUSS ANYTHING ... WTF ???' — issued when the AI tried to skip the brainstorm and jump straight to writing a spec after the operator said 'you have everything to get started.' The logged interpretation codifies the hard gate: 'get started' means process content into wiki pages, NOT skip to a spec; no design presented and no approval given means no spec. The brainstorm stage has a HARD GATE: do not write specs until design is presented and approved."
    ingested: 2026-04-09
  - id: directive-2026-04-10-wiki-navigation-hygiene
    type: directive
    file: raw/notes/2026-04-10-directive-wiki-navigation-hygiene.md
    title: "Operator Directive — 2026-04-10 — Wiki Navigation, Naming Hygiene, and Discoverability (verbatim)"
    description: "Verbatim operator directive asking for a layered browsing model for the wiki ('opening a manual layers by layers looking at the biblioteque or the book cover and back or the pages themselves'), instant-find navigation per topic ('if I want to find the models I just do this.... then I instantly find it and understand what to read'), content previews with references to the full page (not only metadata/head), careful filename prefix/suffix standards, and the mandate to 'set the bar high and make sure we respect and enforce and audit it' — framed as hygiene and usability of the second brain / research / knowledge / standards / models hub."
    ingested: 2026-04-10
tags:
  - operator-directive
  - sacrosanct
  - verbatim
  - ingestion-gating
  - relevance-gate
  - methodology-enforcement
  - practice-what-you-preach
  - hard-gate
  - brainstorm-before-spec
  - navigation-hygiene
  - discoverability
  - filename-standards
  - source-synthesis
  - "2026-04-08"
  - "2026-04-09"
  - "2026-04-10"
relationships:
  - verb: DERIVED FROM
    targets:
      - "[[raw/notes/2026-04-08-user-directive-no-new-sources-unless-relevant|Raw Note — No New Sources Unless Relevant (2026-04-08)]]"
      - "[[raw/notes/2026-04-08-user-directive-context-mode-source|Raw Note — Context Mode Source (2026-04-08)]]"
      - "[[raw/notes/2026-04-09-user-directive-follow-own-methodology|Raw Note — Follow Your Own Methodology (2026-04-09)]]"
      - "[[raw/notes/2026-04-09-user-directive-stop-rushing|Raw Note — Stop Rushing (2026-04-09)]]"
      - "[[raw/notes/2026-04-10-directive-wiki-navigation-hygiene|Raw Note — Wiki Navigation Hygiene (2026-04-10)]]"
  - verb: FEEDS INTO
    targets:
      - "[[src-2026-04-11-methodology-standards-initiative-feedback|Synthesis — Methodology Standards Initiative Feedback]]"
      - "[[src-2026-04-12-13-wiki-quality-sweep-and-reorg-directives|Synthesis — Wiki Quality Sweep and Reorg Directives (2026-04-12/13)]]"
  - verb: RELATES TO
    targets:
      - "[[src-mksglucontext-mode|Synthesis — mksglu/context-mode]]"
      - "[[the-agent-must-practice-what-it-documents|Lesson — The Agent Must Practice What It Documents]]"
      - "[[never-skip-stages-even-when-told-to-continue|Lesson — Never Skip Stages Even When Told to Continue]]"
---

# Synthesis — Early Directive Cluster (2026-04-08 → 2026-04-10)

## Summary

This cluster registers five short operator directives captured in `raw/notes/` between 2026-04-08 and 2026-04-10 — the founding week of the vault's governance arc — none of which previously had a `wiki/sources/` synthesis page (verified by vault-wide grep on 2026-12-21; their content is quoted inside validated lessons and downstream syntheses, but no source-level page registered them as first-class sources). Together they establish the four durable rules the rest of the methodology system is built on: **(1) ingestion gating** — no new external sources unless directly relevant to a gap, deepening existing coverage, or explicitly requested ("no need for new source untill we see enough relevance for one or its related to something we have or need or if I say so"); **(2) methodology self-enforcement** — the agent must follow its own documented methodology first, enforced through CLAUDE.md and the rules files rather than more wiki pages ("practice what you preach"); **(3) the brainstorm hard gate** — "get started" never means skipping the design process; no spec before a presented and approved design; **(4) navigation hygiene as a first-class requirement** — the wiki must behave like a library with layered browsing, instant per-topic find paths, filename standards, and an audited quality bar. One directive in the cluster is also an origin record: the 2026-04-08 instruction to ingest `mksglu/context-mode` after the current cycle, which downstream became the context-mode synthesis after the systemic-shallow-ingestion correction forced a full re-read of its 1,057-line raw.

> [!info] Source reference card
>
> | Field | Value |
> |---|---|
> | **Raw files** | 5 notes in `raw/notes/` (9–15 lines each; all read in full) |
> | **Type** | operator directives, verbatim + logged interpretation |
> | **Date span** | 2026-04-08 → 2026-04-10 |
> | **Durable rules** | relevance gate · self-enforcement · brainstorm hard gate · navigation hygiene |
> | **Provenance** | no `wiki/sources/src-*` page referenced these files until this synthesis |

## Key Insights

> [!info] The relevance gate is the anti-scope-creep rule for the whole corpus
> The 2026-04-08 directive inverts the default ingestion instinct: the wiki grows by **depth, not width** — evolve, deepen, cross-reference, and fill gaps from existing knowledge unless a source meets one of three conditions (identified gap, deepens existing coverage, explicit operator request). This is the rule that later makes the 2026-04-24 ingestion directive and the frontier-delta ticks legible: outside sources enter only when the operator says so or the vault's own gaps demand it.

> [!warning] "Follow your own methodology" is an enforcement-architecture directive, not a scolding
> The verbatim force ("START BY FUCKING UPDATEING THE CLAUDE AND RULES…") names the mechanism: compliance fails at the **top layer** (agent rules), not in the knowledge base. Adding more wiki pages was explicitly not the fix — the rules files the agent loads at startup were. This is the earliest instance of the diagnosis the 2026-04-24 session later root-caused ("distilling information to save space… at the top its like there is nothing"), and it is the primary evidence behind the validated lesson *the agent must practice what it documents*.

> [!tip] The spec-skip correction drew the brainstorm hard gate in the operator's own words
> "WTF ???? WHAT SPEC ??? … WE DID NOT DISCUSS ANYTHING" records the exact failure: the agent read "you have everything to get started" as license to jump to implementation artifacts. The logged interpretation generalizes it as a **stage gate**: content processing ≠ design ≠ spec, and a spec requires a presented design plus explicit approval. The same-day sibling directive (*follow your own methodology*) shows the two corrections landing together — one about process order, one about where enforcement lives.

> [!quote] Navigation hygiene: the library model, stated verbatim
> "opening a manual layers by layers looking at the biblioteque or the book cover and back or the pages themselves… if I want to find the models I just do this.... then I instantly find it and understand what to read. or it even output a piece of it with the ref to query the full (not only metadata and head)." Three requirements hide in that one passage: **layered browsing** (cover → pages, not a flat list), **instant find paths** per topic, and **content previews with references to the full page** — metadata-only headers explicitly insufficient. The directive closes with the enforce-and-audit mandate ("set the bar high and make sure we respect and enforce and audit it") and names the domain concern: filename prefix/suffix standards. The 2026-04-12/13 quality-sweep cluster is the direct follow-through of this directive.

## Deep Analysis

### The cluster as one arc

Read in order, the five notes trace a single three-day correction cycle. On 2026-04-08 the operator constrains **what enters the brain** (relevance gate) and queues one already-identified source (context-mode). On 2026-04-09 two directives constrain **how the agent behaves**: follow the documented methodology yourself (enforcement at the rules layer), and do not skip stages (the spec-skip hard gate). On 2026-04-10 the operator turns the same enforcement lens on the **artifact being built** — the wiki itself must be navigable, hygienic, and audited, not just complete. The through-line is the operator's consistent frame: a second brain earns trust only if its inputs are gated, its process is followed by the very agent it instructs, and its outputs are findable.

### What each directive changed downstream

- **Relevance gate** → the standing ingestion policy visible in every later batch directive (e.g. the 2026-04-24 four-URL ingestion, the frontier-delta ticks): sources arrive by operator designation or vault-gap justification, never by agent initiative.
- **Context-mode origin** → `src-mksglucontext-mode` and the context-mode concept family (sandboxed tool output, session continuity, think-in-code) — plus, via the 2026-04-09 shallow-ingestion discovery on the same page, the four-part full-read fix that this pipeline itself now follows (read the FULL source, `wc -l` first).
- **Follow-own-methodology + stop-rushing** → the validated methodology-process lessons (*the agent must practice what it documents*; *never skip stages even when told to continue*) and, weeks later, the Methodology Standards Initiative's central question: how do you make agents actually comply, given that compliance failures come from confusion, broadness, ordering, and format — not from knowledge absence.
- **Navigation hygiene** → the 2026-04-12/13 sweep cluster (aliases + `[[filename|Title]]` links, atomic moves, L1/L2 review ladders, the projects-folder ruling) and the standards-initiative requirement that standards be discoverable entry points, not scattered fragments.

### Honest limits

These are five tiny notes (9–15 lines each), not essays: the verbatim quotes are sacrosanct and quoted exactly as captured (including the operator's spelling and expletives); the "Interpretation" sections are the capturing agent's logged reading, not verbatim operator words, and are treated as such throughout. Two of the five (follow-own-methodology, stop-rushing) carry little content beyond their quotes — their value here is registration as first-class sources and connection to the lessons that already cite them, not new analysis. The full directive log of 2026-04-11 (`raw/notes/2026-04-11-methodology-full-directive-log.md`, 136 lines) is the natural next document in this arc and is covered by its own downstream citations; it is deliberately not re-synthesized here.

## Relationships

- FEEDS INTO: [[src-2026-04-11-methodology-standards-initiative-feedback|Methodology Standards Initiative Feedback]] — the initiative's founding directives build directly on the self-enforcement and hard-gate rules fixed here; [[src-2026-04-12-13-wiki-quality-sweep-and-reorg-directives|Wiki Quality Sweep and Reorg Directives]] — the 2026-04-12/13 sweep cluster operationalizes the navigation-hygiene mandate of 2026-04-10.
- RELATES TO: [[src-mksglucontext-mode|context-mode synthesis]] — the source this cluster's 2026-04-08 origin directive queued; [[the-agent-must-practice-what-it-documents|the agent must practice what it documents]] and [[never-skip-stages-even-when-told-to-continue|never skip stages]] — the validated lessons whose primary evidence these two 2026-04-09 directives are.

## Provenance

- Raw sources (all read in full): `raw/notes/2026-04-08-user-directive-no-new-sources-unless-relevant.md` (14 lines), `raw/notes/2026-04-08-user-directive-context-mode-source.md` (11), `raw/notes/2026-04-09-user-directive-follow-own-methodology.md` (9), `raw/notes/2026-04-09-user-directive-stop-rushing.md` (15), `raw/notes/2026-04-10-directive-wiki-navigation-hygiene.md` (12). Verbatim operator quotes preserved as captured.
- Provenance note: these five notes sat in `raw/notes/` without any `wiki/sources/src-*` page carrying a `file:` reference to them until this synthesis (verified by vault-wide grep on 2026-12-21). Their verbatim content is quoted inside `wiki/lessons/03_validated/methodology-process/` pages and referenced from `wiki/log/` and `wiki/domains/` pages, but no source-synthesis page existed. This cluster page registers them as first-class sources without duplicating the lesson content.
- No maturity promotion performed; source-synthesis only, per the standing rule.

## Backlinks

[[Methodology Standards Initiative Feedback]]
[[context-mode synthesis]]
