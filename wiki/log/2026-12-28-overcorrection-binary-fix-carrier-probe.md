---
title: "Ground-truth probe 2026-12-28 (hub-evolve) — Lesson: Overcorrection as binary fix — carrier re-verification: source Enforcement Must Be Mindful moved 2026-12-27 (hub is the live carrier); REASON+bypass still live in all 3 hub handlers with calibration-not-impermissibility shape; silent-bypass GAP persists; root-ghostproxy evidence base now historical (project absent from host)"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-28
updated: 2026-12-28
authorship_note: "agent-authored evidence log by unattended evolution agent (lane 1 stale-knowledge refresh); read-only probes, no wiki/sovereign-os mutation beyond this log + banner"
sources:
  - id: probe-overcorrection-source-moved-2026-12-28
    type: observation
    file: "pipeline evolve --stale output + git log (read-only)"
    description: "2026-12-28 'pipeline evolve --stale' flags this lesson (updated 2026-05-16) as stale against its DERIVED-FROM source 'Enforcement Must Be Mindful — Hard Blocks Need Justified Bypass' (updated 2026-12-27, commit d40d96c). The source's 2026-12-27 carrier probe found REASON+bypass live in all 3 hub PreToolUse handlers and named a GAP: bypasses are silent (no audit trail), contradicting the mindful-enforcement lesson's own property-2 spec."
  - id: probe-reason-bypass-still-live-2026-12-28
    type: observation
    file: ".claude/hooks/pre-bash.sh + pre-write-no-blockers.sh + pre-webfetch-corpus-check.sh (read-only grep, 2026-12-28)"
    description: "Re-verified 2026-12-28: all 3 blocking handlers still print the REASON=<why> bypass recipe on every block (pre-bash.sh lines 9-10/30-31, pre-write-no-blockers.sh lines 23/56-57, pre-webfetch-corpus-check.sh lines 11/36-37). The bypass SHAPE is itself calibration-not-impermissibility: pre-bash.sh offers TWO graded exits — REASON env var OR 'head/tail N >= 100 (substantial)' threshold (line 43) — the exact priority-order-with-justified-fallback structure this lesson prescribes, one layer down. GAP persists: zero audit/log writes in any of the 3 handlers (grep 'trace|log' hits only comments + end-of-cycle-stamp's unrelated /tmp/hook-fire-trace.log); REASON bypasses remain silent as of 2026-12-28."
  - id: probe-rgp-evidence-base-historical-2026-12-28
    type: observation
    file: "ls ~ (read-only)"
    description: "root-ghostproxy (the lesson's primary 2026-05-16 evidence project) is ABSENT from ai-workstation as of 2026-12-28 (~ holds sovereign-os, selfdef, this hub, and unrelated dirs only). The lesson's session artifacts (docs/SESSION-2026-05-16-final.md, -v2.md) and the sacrosanct operator directive raw/notes/2026-05-16-operator-directive-focus-profile-not-openclaw-do-not-decide-do-not-minimize-workflow.md remain in this vault verbatim, so the evidence survives as recorded history — but no live RGP runtime exists to re-probe. OpenArms/OpenFleet named in the lesson's hard-block exemption list are both retired (OpenArms operator-deprecated 2026-12-21, sacrosanct directive; both absent + GitHub 404 per the 2026-12-26/27/28 sibling probes)."
tags: [evidence-log, ground-truth, overcorrection, binary-fix, pendulum-anti-pattern, scope-distinction, REASON-bypass, enforcement, "2026-12-28", evolution-agent]
---

# Ground-truth probe — Lesson: Overcorrection as binary fix — carrier re-verification (2026-12-28)

## Summary

Read-only probe supporting the 2026-12-28 layered staleness banner on
[[overcorrection-binary-fix-without-nuance-when-correcting-over-permissive-into-over-restrictive|Lesson — Overcorrection as binary fix]]
(frozen `updated: 2026-05-16`), flagged by `pipeline evolve --stale` this run: its
DERIVED-FROM source [[enforcement-must-be-mindful-hard-blocks-need-justified-bypass|Enforcement
Must Be Mindful]] moved 2026-12-27 (commit d40d96c). Same probe shape as the
2026-12-26/27/28 sibling carrier probes.

## Findings

1. **The lesson's prescribed correction shape is live on the hub — one layer down.**
   The 2026-12-27 source-side probe established that the hub's own PreToolUse
   handlers implement REASON+BYPASS 1:1. Re-verified 2026-12-28 (grep above):
   all 3 blocking handlers still print the bypass recipe on every block. Notably,
   `pre-bash.sh` encodes the lesson's CALIBRATION shape directly: instead of a
   binary block on truncation, it offers a graded fallback — `REASON` env var
   OR `head/tail N >= 100` (substantial-read threshold, line 43). That is a
   priority-order-with-justified-fallback, exactly what this lesson says a
   calibrated correction looks like, rather than the "NEVER truncate" hard filter
   the overcorrection anti-pattern warns against. The lesson's mechanism thesis
   (encode operator "PREFER" as priority+fallback, not as impermissibility) is
   instantiated by live code, not just argued.

2. **The GAP the source-side probe named persists.** Property 2 of the
   mindful-enforcement lesson requires bypasses to "create an audit trail… flag
   for review". As of 2026-12-28, zero of the 3 handlers write any log of a
   REASON bypass (only `end-of-cycle-stamp.sh` traces, to `/tmp/hook-fire-trace.log`,
   for its own bookkeeping). This lesson's diagnostic question ("did the operator
   say NEVER or PREFER?") is therefore un-audited at the enforcement layer —
   same declarations-aspirational shape as the 2026-12-27 siblings. Surfaced for
   operator review, not lane-fixed (new enforcement infrastructure is not
   synthesis work).

3. **Evidence base is now historical but intact in-vault.** root-ghostproxy —
   the project whose v5-evening hard-scope-lock arc produced this lesson — is
   absent from ai-workstation (2026-12-28 `ls ~`). The two session artifacts and
   the sacrosanct operator directive
   (*"SFIF also mean that you priritize Skffold before fundation before
   infrastructure before future... obviously.... this does not mean it completley
   block tasks either..."*) remain in the vault verbatim
   (`docs/SESSION-2026-05-16-{final,v2}.md`,
   `raw/notes/2026-05-16-operator-directive-focus-profile-*.md`), as does the
   C08 pain-points inventory. The lesson's applicability section's hard-block
   exemption list names OpenArms/OpenFleet as "absolute forbidden sisters" —
   both now retired (OpenArms deprecated 2026-12-21 per the sacrosanct directive;
   both GitHub-404/absent per sibling probes), so that list needs operator
   re-scoping if it is ever revisited; noted here, not edited (the exemption
   list is the lesson's own content, and re-dating it is an operator-facing
   decision).

## Verdict

- Mechanism thesis: **HOLDS** — now with a live code carrier (graded REASON/threshold
  fallback in `pre-bash.sh`) rather than only retrospective session evidence.
- Evidence base: **historical** — RGP absent from host; vault copies verbatim.
- GAP: **persists** — silent REASON bypasses; surfaced, not fixed.

## Relationships

- EVIDENCES: [[overcorrection-binary-fix-without-nuance-when-correcting-over-permissive-into-over-restrictive|Lesson — Overcorrection as binary fix]]
- SIBLING PROBES: [[2026-12-27-mindful-enforcement-bypass-carrier-probe|Ground-truth probe 2026-12-27 — mindful-enforcement bypass carrier]], [[2026-12-27-defense-layer-progression-carrier-probe|Ground-truth probe 2026-12-27 — defense layer progression]], [[2026-12-28-infrastructure-enforcement-carrier-status-probe|Ground-truth probe 2026-12-28 — infrastructure enforcement carrier status]]

## Backlinks

[[Lesson — Overcorrection as binary fix]]
[[Ground-truth probe 2026-12-27 — mindful-enforcement bypass carrier]]
[[Ground-truth probe 2026-12-27 — defense layer progression]]
[[Ground-truth probe 2026-12-28 — infrastructure enforcement carrier status]]
