---
title: "Ground-truth probe 2026-12-29 (hub-evolve) — Lesson: Never Present Speculation as Fact — staleness trigger is source-date drift, not carrier loss; Layer-1 directive evidence INTACT (relocated to wiki/log/2026-04-09/methodology/); Layer-2 live carriers (context-management page re-verified, quality-failure-prevention model page) confirm thesis HOLDS"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-29
updated: 2026-12-29
authorship_note: "agent-authored evidence log by unattended evolution agent (lane 1 stale-knowledge refresh); read-only probes, no wiki/sovereign-os mutation beyond this log + banner"
sources:
  - id: probe-never-present-speculation-stale-flag-2026-12-29
    type: observation
    file: "pipeline evolve --stale output (read-only)"
    description: "2026-12-29 'pipeline evolve --stale' flags Lesson — Never Present Speculation as Fact (updated 2026-04-13, tied with Systemic Incompleteness, Always Plan Before Executing, Skills Architecture as oldest stale [lesson] entries) because both DERIVED-FROM sources moved: 'Claude Code Context Management' updated 2026-12-22 (commit 2dd17fa cross-link hygiene) and 'Never Synthesize from Descriptions Alone' updated 2026-12-28 (commit df33825 carrier re-verification banner). Sibling lanes refreshed those two sources; this probe covers the derived lesson."
  - id: probe-layer1-directive-evidence-relocated-2026-12-29
    type: observation
    file: "wiki/log/2026-04-09/methodology/2026-04-09-directive-stop-guessing-false-claims.md (read-only)"
    description: "The lesson's Layer-1 evidence — the operator directive 'Stop Guessing — False Claims in Models' (2026-04-09, verbatim operator quotes intact: 'This is completley false... you are generalizing at which window it is more probably to have such an event but this is completly random... you could reach the 0% remaining without a single hickups...') — survives in-vault. Frontmatter source path `wiki/log/2026-04-09-directive-stop-guessing-false-claims.md` points to a pre-relocation location; the file was moved to `wiki/log/2026-04-09/methodology/` per the log taxonomy. The _index.md correctly links to the relocated path. Content verbatim: operator directive + 'What Failed' section + fix description."
  - id: probe-layer2-context-management-re-verified-2026-12-29
    type: observation
    file: "wiki/domains/ai-agents/claude-code/claude-code-context-management.md (read-only, updated 2026-12-22)"
    description: "Layer-2 carrier (the page whose fabricated thresholds triggered the 2026-04-09 directive) survives and carries the fix verbatim: threshold table now states 'Quality degradation markers | 40%, 60%, 80% (probabilistic)' with explicit source attribution; body text 'one practitioner reported rough degradation markers at 40%, 60%, 80% context utilization (probabilistic, not deterministic)'. The lesson's core rule (unverified = say so; cite sources; mark gaps) is LIVE in current synthesis — line 130 marks the 5-minute TTL as 'unverified by Anthropic' with a (Requires:) gap annotation. The 2026-12-22 update (commit 2dd17fa) was cross-link hygiene, not knowledge change; all April-era probabilistic-language fixes remain intact."
  - id: probe-layer2-quality-failure-prevention-link-2026-12-29
    type: observation
    file: "wiki/spine/models/quality/model-quality-failure-prevention.md (read-only, line 552)"
    description: "The lesson is a live backlink target on the Model — Quality and Failure Prevention page (FEEDS INTO relationship verified). That page's 2026-12-28 carrier re-verification (probe sibling) confirmed spine enforcement artifacts intact at sovereign-os HEAD d9872b29. The lesson's 'Self-Check — Am I About to Make This Mistake?' section remains a live navigational node for synthesis quality discipline."
tags: [evidence-log, ground-truth, never-present-speculation-as-fact, false-claims, speculation, verification, stale-lesson, read-only, "2026-12-29", evolution-agent]
---

# Ground-truth probe — Lesson: Never Present Speculation as Fact — staleness trigger + evidence survival (2026-12-29)

## Summary

Read-only probe supporting the 2026-12-29 layered staleness banner on
[[never-present-speculation-as-fact|Never Present Speculation as Fact]]
(frozen `updated: 2026-04-13`), flagged by `pipeline evolve --stale` this run:
both DERIVED-FROM sources moved (Claude Code Context Management → 2026-12-22,
Never Synthesize from Descriptions Alone → 2026-12-28) while the lesson stayed
April. Same probe shape as the 2026-12-26/27/28/29 sibling carrier probes —
with the verdict: **no carrier lost, evidence base INTACT**.

## Findings

1. **The staleness trigger is source-date drift, not carrier loss.** The
   `evolve --stale` detector fires when a DERIVED-FROM source's `updated:` is
   newer than the derived page's. Both sources moved because of annotation
   sweeps (cross-link hygiene on context-management 2026-12-22; carrier
   re-verification banner on never-synthesize 2026-12-28) — not knowledge
   changes that would invalidate the lesson's thesis.

2. **The Layer-1 directive evidence survives in-vault (relocated).** The
   triggering incident — fabricated context-degradation thresholds (20%, 40%,
   60%, 80%) presented as deterministic facts — produced the operator directive
   logged 2026-04-09. The directive page
   [[2026-04-09-directive-stop-guessing-false-claims|Stop Guessing — False Claims in Models]]
   survives at its relocated path
   `wiki/log/2026-04-09/methodology/` (log taxonomy reorganization). The
   lesson's frontmatter source path is pre-relocation; the _index.md correctly
   links to the new location. Verbatim operator quotes intact: "This is
   completley false... you are generalizing at which window it is more probably
   to have such an event but this is completly random... you could reach the 0%
   remaining without a single hickups..."

3. **Layer-2 carriers confirm the thesis HOLDS and the fix is live.** The
   [[claude-code-context-management|Claude Code Context Management]] page —
   the page whose fabricated thresholds triggered the directive — now carries
   the corrected probabilistic language verbatim: thresholds attributed to
   practitioners, marked "probabilistic, not deterministic," with explicit gap
   annotations ("unverified by Anthropic", "(Requires: ...)"). The lesson's
   core rule is not a frozen April claim; it is an enforced synthesis standard
   visible in current hub output. The lesson is a live FEEDS INTO target on
   [[model-quality-failure-prevention|Model — Quality and Failure Prevention]]
   (line 552), whose own 2026-12-28 carrier re-verification confirmed spine
   enforcement artifacts intact.

## Verdict

**Thesis HOLDS.** The lesson's mechanism (unverified quantitative claims =
speculation; downgrade confidence language; cite sources or mark gaps) is
domain-general, unaffected by the source-date drift, and its enforcement is
live in the hub's synthesis output. All April text in the lesson page is
retained verbatim per adding≠discarding.

## Probe method

- `pipeline evolve --stale` output (read-only) — identified the stale flag
- `git log -- wiki/domains/ai-agents/claude-code/claude-code-context-management.md` —
  confirmed 2026-12-22 commit was cross-link hygiene (2dd17fa)
- `git log -- wiki/lessons/03_validated/ingestion-research/never-synthesize-from-descriptions-alone.md` —
  confirmed 2026-12-28 commit was carrier re-verification banner (df33825)
- `grep -n "probabilistic\|40%\|unverified" wiki/domains/ai-agents/claude-code/claude-code-context-management.md` —
  verified Layer-2 fix language live
- `grep -n "never-present-speculation" wiki/spine/models/quality/model-quality-failure-prevention.md` —
  verified FEEDS INTO relationship active
- `find wiki/log -name "*stop-guessing*"` — confirmed directive relocated to
  `wiki/log/2026-04-09/methodology/`
- `head -30 wiki/log/2026-04-09/methodology/2026-04-09-directive-stop-guessing-false-claims.md` —
  verified verbatim operator quotes intact