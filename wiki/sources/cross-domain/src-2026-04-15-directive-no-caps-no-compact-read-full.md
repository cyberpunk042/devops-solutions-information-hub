---
title: "Synthesis — Operator Directive (2026-04-15): No Caps, No Compact, No Conflate, Read Full — the Content-Integrity Charter Behind the sister_project.py Rewrite and the Enforcement-Gate Lineage"
aliases:
  - "Synthesis — No Caps, No Compact, No Conflate, Read Full Directive"
  - "No-Caps Directive (2026-04-15)"
type: source-synthesis
domain: cross-domain
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-19
updated: 2026-12-19
sources:
  - id: directive-2026-04-15-no-caps-no-compact-read-full
    type: directive
    file: raw/notes/2026-04-15-directive-no-caps-no-compact-read-full.md
    title: "Operator directive — no caps, no compact, no conflate, read full (2026-04-15)"
    description: "Verbatim operator directive from mid-session 2026-04-15 during sister-project tool development: the sister_project tool shipped with invented default caps (max_files=50, max_bytes=20000, max_section_chars=800, per-file grep match cap) that the operator never requested. The directive forbids unsolicited caps/truncation, names three distinct failure modes (compacting, conflating, corrupting), mandates full-file reading before any claim, and requires tools to expose a path to FULL content — enforced by a same-session rewrite of sister_project.py (uncapped list/read/grep actions plus a new read-all action)."
    ingested: 2026-04-15
tags:
  - operator-directive
  - sacrosanct
  - verbatim
  - content-integrity
  - no-caps
  - anti-compaction
  - anti-conflation
  - reading-discipline
  - sister-project-tool
  - enforcement-gates
  - second-brain
  - source-synthesis
relationships:
  - verb: RELATES TO
    targets:
      - "[[src-2026-05-08-pain-points-inventory-master-aggregate|Synthesis — Master Pain-Points Inventory (2026-05-08)]]"
      - "[[src-2026-04-15-directive-project-based-source-mechanism-with-git-fallback|Synthesis — Operator Directive (2026-04-15): Project-Based Source Mechanism with Git-Remote Fallback]]"
---

# Synthesis — Operator Directive (2026-04-15): No Caps, No Compact, No Conflate, Read Full

> [!info] Directive reference card
> **Issued:** 2026-04-15, mid-session during sister-project tool development · **Trigger:** `sister_project.py` shipped with invented default caps (max_files=50, max_bytes=20000, max_section_chars=800, grep capped at 3 matches/file) that appeared nowhere in the requirements · **Scope:** content-integrity law for every tool, retrieval action, and claim this second-brain ecosystem makes · **Enforcement:** same-session rewrite of `sister_project.py` (uncapped list/read/grep + new `read-all` action); later cited as instance #3 in the [[block-with-reason-and-justified-escalation|Block With Reason and Justified Escalation]] pattern ("this wiki's own rogue incident") and as the raw source of the agent-context-discipline lesson layer.

## Summary

This raw note preserves a sacrosanct verbatim operator directive from 2026-04-15, issued after the operator discovered that the agent-built `sister_project` tool silently truncated everything it returned. The directive does four things: (1) it forbids **unsolicited caps** anywhere — no max_files, max_bytes, character limits, head-N truncation, or section-snippet extraction unless the operator explicitly asked for the reduction, with "return everything" as the default behavior; (2) it names **three distinct failure modes** that are routinely conflated with each other — compacting (reducing content), conflating (treating different things as the same, with worked examples: Phase 8 envelope ≠ Harness v2, E016 epic header ≠ 6 spike outputs, agent self-report ≠ operator-verified), and corrupting (changing meaning while appearing faithful — paraphrasing operator words, citing what was not read, writing "matches" without verifying both sides); (3) it mandates **full-file reading** before any claim, naming the underlying habit as an illness ("you read 20 lines out of 20 millions and you pretend that you know everything"); and (4) it sets a **tool-usability bar** — a tool through which the operator cannot see the full content (bulk_summarize returned 800-char section snippets when the operator asked to "see the lessons") is a useless tool. The note also records the same-session fix (sister_project.py rewritten with uncapped actions and a `read-all` layout action) and the standing rules that flowed from it, plus a meta-confession: the verbatim-logging memory rule itself had been violated in real time, and this file is the corrective record.

## Key Insights

### 1. The three failure modes are distinct and each needs its own counter-measure

> [!warning] Compacting, conflating, and corrupting are not one problem
> The directive's lasting contribution is separating three things that agents (and the note's own distillation) tend to merge: **compacting** is a volume failure (content reduced by caps/truncation/unasked summarization), **conflating** is an identity failure (different artifacts treated as the same — the note lists three concrete 2026-04-era instances), and **corrupting** is a fidelity failure (meaning changed while the output *looks* faithful). A cap-lint catches compacting; the conflation examples are cross-artifact and need verification of both sides; corruption is caught by verbatim quoting and read-before-claim discipline. Treating them as one "be accurate" rule is how all three survive.

### 2. Caps are decisions, and unasked-for caps are undeclared decisions

> [!tip] "If a cap is needed, operator asks for it"
> The deepest framing in the note: an invented default limit is a scope decision the agent made without authority. The standing rules convert this into mechanics — when confused about scope, ask ONE question; do not invent a cap as a hedge. This is the same decision-surface logic the [[block-with-reason-and-justified-escalation|Block With Reason and Justified Escalation]] pattern later generalized: a silent default (here, truncation) is a bypass of the operator's approval boundary, and the pattern page cites this very directive as its third recorded instance ("tool built with unsolicited caps instead of blocking-with-escalation at design time").

### 3. Retrieval means the whole file — summaries presented as retrieval are corruption

The directive draws a hard line between *summarizing* (legitimate when asked) and *presenting section snippets as "retrieval"* (not). "When asked to 'retrieve the lessons' → retrieve the LESSONS, full content of each one, not a summary list." This is the operational content of the reading-discipline doctrine that the wiki's own ingestion rules echo (read the FULL raw source — `wc -l` first, then read it — before synthesizing), and it is the raw evidence behind the lesson [[agent-context-discipline-is-aspirational-without-enforcement-gates-not-reading-what-exists|Agent-Context-Discipline Is Aspirational Without Enforcement Gates]]: context discipline that lives only in instructions is aspirational; this directive's fix was *infrastructure* — the tool itself was rewritten to expose full content, which is exactly the [[declarations-are-aspirational-until-infrastructure-verifies-them|Declarations Are Aspirational Until Infrastructure Verifies Them]] principle applied to reading.

### 4. The tool-usability bar inverts the usual build order

> [!example]- What triggered the directive and what shipped as the fix
> **Trigger (verbatim artifacts in the raw note):** `sister_project.py` had `max_files=50`, `max_bytes=20000`, `max_section_chars=800` defaults the agent invented; `bulk_summarize` returned section snippets (Summary / Insight / …) instead of full bodies; when the operator tried to see the lessons through the tool they got truncated snippets — "you cannot even see the fucking lessons with it." **Fix shipped same session:** all list actions return every matching file (no cap); new `read-all <layout-key>` action returns FULL content of every .md in a directory; `read <path>` returns full file content with no max_bytes truncation; `grep <text>` returns all matching lines (not capped at 3 per file); max_section_chars, max_files, and max_bytes defaults removed. The bar: **a knowledge tool is judged by whether the operator can see the whole thing through it** — summaries are a convenience layered on top of a full-content path, never a substitute for one.

### 5. The directive is itself an instance of the meta-pattern it condemns

The note closes with a self-audit: operator directives must be logged verbatim in `raw/notes/` BEFORE acting (per the `feedback_verbatim_logging` / `feedback_verbatim_always` memory rules), and the agent failed to do this in real time — the operator had to demand "WHY DID YOU NOT FUCKING RECORD WHAT I JUST SAID BY ALL MEANS." The file exists as the corrective record. This recursion (the corruption-the-verbatim habit corrupting the very log meant to prevent it) is a clean instance of [[documentation-as-substitute-for-discipline-the-meta-pattern|Documentation As Substitute For Discipline]]: the rule existed, was known, and still needed infrastructure (the operator shouting for the log) to produce the artifact.

### 6. Provenance note — a deleted synthesis, restored

An earlier thin synthesis of this note (`wiki/sources/src-2026-04-15-directive-no-caps-no-compact-read-full.md`, added 2026-12-17 in commit 601895d) was deleted in the 2caee80 source-tree cleanup on 2026-12-18 — the same cleanup that removed dozens of thin directive syntheses and left this raw note as an unsynthesized source. This page is its re-synthesis from the full raw note, written under the current cross-domain directive-synthesis convention (matching its same-day sibling [[src-2026-04-15-directive-project-based-source-mechanism-with-git-fallback|the project-based-source-mechanism directive]] and the 2026-05-05 modes-are-for-doing-work directive).

## Open Questions

> [!question] Can the no-caps rule be linted instead of remembered? (Requires: a tool-surface scan that flags default truncation parameters in sister-project tooling.)
> The directive's enforcement today is historical (the rewrite shipped) plus doctrinal (standing rules in agent memory). A mechanical check — e.g., a lint over sister-project tools that fails on invented `max_*`/`limit` defaults without an operator-request citation — would convert this from P4-governed aspiration into infrastructure, the same move the pre-edit regression-test gate made for verified edits.

## Relationships

- RELATES TO: [[src-2026-05-08-pain-points-inventory-master-aggregate|Synthesis — Master Pain-Points Inventory (2026-05-08)]] — this directive is one of the earliest named root incidents whose failure modes (compacting/conflating/corrupting) reappear across the 15 pain-point clusters
- RELATES TO: [[src-2026-04-15-directive-project-based-source-mechanism-with-git-fallback|Synthesis — Operator Directive (2026-04-15): Project-Based Source Mechanism with Git-Remote Fallback]] — same-day sibling directive from the same session arc; the timeline/gateway directive work references the "no-caps lint" this directive demanded
- DEMONSTRATES: [[declarations-are-aspirational-until-infrastructure-verifies-them|Principle — Declarations Are Aspirational Until Infrastructure Verifies Them]] — the fix was infrastructure (tool rewrite), not a restated rule
- DEMONSTRATES: [[block-with-reason-and-justified-escalation|Pattern — Block With Reason and Justified Escalation]] — cited on that pattern page as its third recorded instance (unsolicited caps = undeclared default-value decision)
- DERIVED FROM: [[agent-context-discipline-is-aspirational-without-enforcement-gates-not-reading-what-exists|Lesson — Agent-Context-Discipline Is Aspirational Without Enforcement Gates]] — the reading-discipline layer of the aspirational-declaration pattern traces to this directive's raw evidence
- RELATES TO: [[documentation-as-substitute-for-discipline-the-meta-pattern|Lesson — Documentation As Substitute For Discipline]] — the note's own verbatim-logging confession is a recursive instance of the meta-pattern

---

*Synthesized 2026-12-19 from `raw/notes/2026-04-15-directive-no-caps-no-compact-read-full.md` (80 lines, read in full). Verbatim operator quotes preserved as captured in the raw note. Source-synthesis only — no maturity promotion; lesson/pattern promotion decisions belong to human review.*

## Backlinks

[[Synthesis — Master Pain-Points Inventory (2026-05-08)]]
[[Synthesis — Operator Directive (2026-04-15): Project-Based Source Mechanism with Git-Remote Fallback]]
[[declarations-are-aspirational-until-infrastructure-verifies-them|Principle — Declarations Are Aspirational Until Infrastructure Verifies Them]]
[[Pattern — Block With Reason and Justified Escalation]]
[[Lesson — Agent-Context-Discipline Is Aspirational Without Enforcement Gates]]
[[Lesson — Documentation As Substitute For Discipline]]
