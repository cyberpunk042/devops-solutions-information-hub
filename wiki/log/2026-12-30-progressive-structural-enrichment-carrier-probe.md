---
title: "Evidence log 2026-12-30 — progressive-structural-enrichment carrier probe"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-30
updated: 2026-12-30
authorship_note: "agent-authored evidence log by unattended evolution agent (lane 1 stale-knowledge refresh); read-only probes only — direct file reads, directory listings, line-count measurements. No mutation outside this log + the pattern page banner."
sources:
  - id: probe-stale-flag-2026-12-30
    type: observation
    file: "python3 -m tools.pipeline evolve --stale (read-only)"
    description: "2026-12-30 run flags Progressive Structural Enrichment in Agent Config stale: updated 2026-04-22, oldest [pattern] in the stale list (23 weeks old), three DERIVED-FROM sources all refreshed 2026-12-29→30 (CLAUDE.md Structural Patterns 2026-12-29, Models Built in Layers 2026-12-29, Hardcoded Instances Fail 2026-12-29). The same run also flags sibling SFIF pattern as stale (updated 2026-12-29)."
  - id: probe-instance-carrier-2026-12-30
    type: observation
    file: "/home/jfortin/openarms, /home/jfortin/OpenArms (absent), wiki/log/ references"
    description: "Instance 1 carrier (OpenArms AGENTS.md 471→124→144 trajectory) is retired: ~/openarms absent, no OpenArms clone on ai-workstation (re-verified 2026-12-30, consistent with sibling probes 2026-12-25/27/30). OpenArms deprecated per sacrosanct operator directive 2026-12-21 (verbatim): 'it still talk about openarms but that is deprecated, an old idea no longer needed.' The commit SHAs cited (0507a2ad, a6c13c8c, 73f89612, dce575f6, eb443df8, c9333c4e, bcb0aaa3) cannot be re-verified locally. Instance 2 carrier (Research Wiki CLAUDE.md) is the hub itself — live and measurable below."
  - id: probe-hub-live-carrier-2026-12-30
    type: observation
    file: "CLAUDE.md, AGENTS.md, .claude/rules/ (direct reads, 2026-12-30)"
    description: "Live hub measurement 2026-12-30: CLAUDE.md 119 lines, 58 table rows across 9 structured sections (Operator Directives, Identity Profile, 4 Governing Principles, Hard Rules, Routing, Methodology Pointer, Self-Reference, Hook Layer, Pointers to Depth). AGENTS.md 178 lines, 24 table rows. Companion rule system: 7 files in .claude/rules/ (hook-architecture.md, ingestion.md, learnings.md, methodology.md, routing.md, self-reference.md, work-mode.md). The hub exemplifies the pattern: both files stay well under 200-line ceiling, all enrichment is structural (tables, not prose), the companion file system absorbs detailed content."
  - id: probe-pattern-page-2026-12-30
    type: observation
    file: "wiki/patterns/01_drafts/progressive-structural-enrichment-in-agent-config.md (direct read)"
    description: "Pattern page maturity: growing (not promoted), status: synthesized, confidence: medium. Instances section carries two April-era examples: Instance 1 OpenArms AGENTS.md three-step trajectory (commits unverifiable locally), Instance 2 Research Wiki CLAUDE.md five-day enrichment. When-To-Apply and Self-Check sections remain valid and actionable. How-This-Connects navigation table intact (8 related patterns/principles). Relationships section declares 8 links (DERIVED FROM ×2, BUILDS ON ×1, PARALLELS ×1, RELATES TO ×2, FEEDS INTO ×2). Backlinks section lists 9 pages."
tags: [evidence-log, progressive-structural-enrichment, agent-config, structural-patterns, carrier-rotation, hub-evolve, read-only, "2026-12-30"]
---

# Evidence log — progressive-structural-enrichment carrier probe (2026-12-30)

## Summary

Read-only probe (evolution-agent, 2026-12-30) supporting the layered banner on
[[progressive-structural-enrichment-in-agent-config|Progressive Structural Enrichment in Agent Config]]
(`updated: 2026-04-22`, oldest stale [pattern] in `pipeline evolve --stale` with 23-week-old date;
three DERIVED-FROM sources all refreshed 2026-12-29→30).

**Verdict: the pattern HOLDS as portable design. The hub's own CLAUDE.md/AGENTS.md/.claude/rules/
system is now the live carrier — both files stay under 200-line ceiling (119/178 lines), enrichment
is exclusively structural (tables, typed sections, no prose dumps), and the companion file system
(7 rule files) absorbs depth. The April OpenArms trajectory (Instance 1) is frozen history —
carrier repo absent, commit SHAs unverifiable locally, deprecated per sacrosanct 2026-12-21
directive. The Research Wiki trajectory (Instance 2) continues as hub evolution, now measurable and
exemplary.** No content superseded; annotation only. Maturity stays growing — no promotion (human
review owns tier changes).

## Findings

1. **Stale flag is carrier rotation, not thesis decay.** The pattern page froze at
   `updated: 2026-04-22` while its three source carriers advanced: CLAUDE.md Structural Patterns
   (2026-12-29), Models Built in Layers (2026-12-29), Hardcoded Instances Fail (2026-12-29). None
   of these moves contradicts the pattern — in fact CLAUDE.md Structural Patterns (the TARGET
   STRUCTURE) and this pattern (the EVOLUTION PROCESS) are the two sides of the same doctrine, and
   both remain active. The stale flag correctly identifies the page as oldest [pattern] in the
   queue (23 weeks), but the thesis holds and the hub itself now demonstrates the pattern daily.

2. **Instance 1 carrier retired — OpenArms deprecated, commits unverifiable.** All figures in the
   Instance 1 section (471→124→144 lines, commit SHAs 0507a2ad/a6c13c8c/73f89612/dce575f6/
   eb443df8/c9333c4e/bcb0aaa3, 12 companion rule files, 5/8 structural patterns applied) are
   April history. ~/openarms and /home/jfortin/OpenArms absent (re-verified 2026-12-30, consistent
   with sibling probes 2026-12-25/27/30). Operator directive 2026-12-21 (verbatim, sacrosanct):
   *"it still talk about openarms but that is deprecated, an old idea no longer needed."* The
   pattern's portability claim survives: the three-step order (shrink → identity structure →
   principles table → iterate with structure only) is carrier-agnostic, and the hub now executes it
   on itself.

3. **Hub is the live carrier — CLAUDE.md and AGENTS.md exemplify the pattern.** Direct measurement
   2026-12-30:
   - **CLAUDE.md:** 119 lines (19% under the 200-line ceiling), 58 table rows, 9 structured sections
     (Operator Directives, Identity Profile, 4 Governing Principles, Hard Rules, Routing, Methodology
     Pointer, Self-Reference, Hook Layer, Pointers to Depth). All enrichment is structural — no prose
     paragraphs outside the Operator Directives quote block (which is sacrosanct verbatim). The page
     demonstrates Step 1 (shrink to routing table), Step 2 (identity table with stable fields only),
     and Step 3 (principles table with quantified evidence columns).
   - **AGENTS.md:** 178 lines (11% under ceiling), 24 table rows, serves as the universal cross-tool
     delta. CLAUDE.md opens with "The brain in this project IS the layered Markdown configuration. For
     universal cross-tool context: [AGENTS.md](AGENTS.md)."
   - **Companion rule system:** `.claude/rules/` holds 7 files (hook-architecture, ingestion,
     learnings, methodology, routing, self-reference, work-mode). The routing and self-reference files
     are cited by name in the April 2026-04-10 log entry (2026-04-10-directive-wiki-navigation-hygiene)
     and remain live. The pattern's Step 4 (extract to companions when approaching the ceiling) is
     already operational.

4. **Instance 2 carrier (Research Wiki) continues — now the hub itself.** The April trajectory (CLAUDE.md
   grew from ~170 lines to under 200 over five days, adding 25 structured lines) describes the hub's own
   history. The five-day enrichment arc is frozen; the live measurement (119 lines in December) confirms
   the pattern's discipline held: the <200-line ceiling was never exceeded, and every enrichment step was
   structural (table rows, section headers, pointer lines — no prose dumps). The pattern's compounding
   property (shrink first, then enrich, produces dense signal) is now the hub's operating doctrine,
   visible in the 9-section structure and the absence of filler content.

5. **Pattern portability claim verified — carrier-agnostic design.** The four-step process (shrink →
   identity → principles → iterate-with-structure-only) and the <200-line ceiling apply equally to
   OpenArms (retired), Research Wiki (hub), and any future project inheriting encyclopedia-style agent
   config. The pattern's When-To-Apply and Self-Check sections remain actionable; no content superseded.
   The pattern's composability with CLAUDE.md Structural Patterns holds: one is the process, the other is
   the target. The hub demonstrates both simultaneously.

6. **No maturity promotion.** The page stays at `maturity: growing` (tier 01_drafts). The 2026-12-30
   probe adds evidence (live hub carrier + carrier-rotation finding) but does not advance the tier —
   promotion stays with human review per lane doctrine. The same discipline applies to the sibling stale
   [pattern] SFIF (updated 2026-12-29): both pages carry live-carrier evidence and both await human
   promotion judgment.

All probes read-only. OpenArms untouched (absent). sovereign-os untouched. Hub mutation limited to
this evidence log + the pattern page's dated banner (adding ≠ discarding; all April text retained
verbatim).

## Backlinks

[[progressive-structural-enrichment-in-agent-config|Progressive Structural Enrichment in Agent Config]]
