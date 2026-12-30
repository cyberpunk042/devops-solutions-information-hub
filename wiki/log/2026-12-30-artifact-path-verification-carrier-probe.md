---
title: "Ground-truth probe 2026-12-30 (hub-evolve) — Pattern: Artifact Path Verification at Gate Close — oldest stale [pattern] (updated 2026-04-22); thesis HOLDS and the pattern just completed a full observe→fix→verify cycle on the hub itself: the 2026-12-29 manual sweep predicted the drift, this run re-measured it (161 declarations / 1 miss vs the audit's 183 / 41), and the one surviving miss is the TRUE phantom the pattern is designed to block"
aliases:
  - "Artifact Path Verification Carrier Probe 2026-12-30"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-30
updated: 2026-12-30
authorship_note: "agent-authored evidence log by unattended evolution agent (lane 1 stale-knowledge refresh); read-only re-measurement only — no mutation outside this log and the pattern page banner."
sources:
  - id: probe-stale-flag-2026-12-30
    type: observation
    file: "python3 -m tools.pipeline evolve --stale (read-only)"
    description: "2026-12-30 run flags Artifact Path Verification at Gate Close (updated 2026-04-22) stale because DERIVED-FROM source 'Agent Failure Taxonomy — Seven Classes' moved 2026-12-22. Tied with Block With Reason and Progressive Structural Enrichment as the oldest updated [pattern] pages; this probe takes the one with the richest same-window evidence chain."
  - id: probe-recount-2026-12-30
    type: observation
    file: "python3 recount over wiki/backlog/**/*.md frontmatter `artifacts:` lists vs os.path.exists (read-only)"
    description: "Independent re-measurement 2026-12-30: 131 backlog files scanned, 161 resolvable path declarations (annotations stripped per the 2026-12-29 repair convention), 1 missing — wiki/log/2026-04-24-k2-6-local-first-light.md declared by e008-m003-first-light-benchmark (readiness 70, stage design). The 2026-12-29 audit measured 183 declarations / 41 missing across 17 files BEFORE repair; the delta is the repair working, and the count difference (183 vs 161) reflects annotation-stripped and wikilink declarations that the audit's parser also counted."
  - id: probe-pattern-page-carrier
    type: wiki
    file: wiki/patterns/01_drafts/artifact-path-verification-at-gate-close.md
    description: "The pattern page: Instance 1 (OpenArms verify-done-when.cjs, commit b4ed8349) frozen historical — the project is deprecated 2026-12-21 per sacrosanct operator directive; Instance 2 (Research Wiki gap — not yet implemented) was converted by the 2026-12-29 audit log from 'gap' to 'gap observed and manually swept once; durable fix still deferred to the tooling lane'. This probe re-verifies both statements as of 2026-12-30."
  - id: probe-tooling-defer-2026-12-30
    type: observation
    file: "grep over tools/validate.py + tools/pipeline.py (read-only)"
    description: "The durable-fix deferral is still accurate: tools/validate.py (387 lines) contains no artifacts-vs-filesystem check; pipeline post does not read backlog `artifacts:` lists. The ~30-line validate-chain addition the 2026-12-29 log described remains unimplemented — tooling lane, not this write lane."
tags: [evidence-log, ground-truth, artifact-path-verification, gate-close, readiness-lies, backlog, phantom-artifacts, observe-fix-verify, carrier-status, evolution-agent, read-only, "2026-12-30"]
---

# Ground-truth probe — Artifact Path Verification at Gate Close carrier status (2026-12-30)

## Summary

Read-only probe (evolution-agent, 2026-12-30 ~07:1x UTC) supporting the layered
banner on [[artifact-path-verification-at-gate-close|Artifact Path Verification
at Gate Close]] (`updated: 2026-04-22`, oldest stale [pattern] per
`pipeline evolve --stale`).

**Verdict: the pattern HOLDS — rotation, not decay — and it now has the hub's own
three-day observe→fix→verify arc as evidence:**

- **2026-04-16 (Instance 1, frozen historical):** OpenArms `verify-done-when.cjs`
  implemented the check at gate close (commit `b4ed8349`). The project is
  deprecated 2026-12-21 per the sacrosanct operator directive; the instance is
  retained as history, not a live carrier.
- **2026-12-29 (observe + fix):** the manual backlog sweep found 41 phantom/stale
  declared paths across 17 files — the exact "readiness lies" class the page
  predicts, arriving via path rotation (tier/namespace reorg) instead of phantom
  production. 14 files repaired in place; 3 declarations deliberately left.
- **2026-12-30 (verify, this probe):** independent recount — **161 resolvable
  declarations, 1 missing**. The single survivor is
  `wiki/log/2026-04-24-k2-6-local-first-light.md` on
  `e008-m003-first-light-benchmark` (readiness 70, stage design) — a TRUE
  phantom: the benchmark log was never produced and the module is not done. The
  2026-12-29 log's reasoning stands: deleting the declaration would launder
  incomplete work, so it stays and the gate SHOULD block on it. That is the
  pattern doing its job on a live target.

## Findings

1. **Stale flag is source-movement, not thesis decay.** The DERIVED-FROM source
   that moved is Agent Failure Taxonomy (2026-12-22, six→seven classes arc); the
   taxonomy page still names the artifact-pollution failure class this pattern
   addresses (Class 1 variant). No carrier contradicts the pattern.

2. **The instance set rotated, it did not empty.** Instance 1 froze with the
   OpenArms deprecation (sacrosanct 2026-12-21 directive); Instance 2's gap was
   observed and manually swept (2026-12-29 audit log), and this probe re-verifies
   the sweep's result is stable 24h later. The hub itself is now the pattern's
   most recent instance — declared in the 2026-12-29 audit log's frontmatter and
   re-measured here.

3. **The durable fix remains a tooling-lane item, accurately deferred.**
   `tools/validate.py` still has no artifacts-vs-filesystem check; `pipeline post`
   still does not read backlog `artifacts:` lists. The ~30-line addition stays
   with the hub's tooling lane — surfaced here, not lane-fixed (mutation of tools/
   is outside this write lane).

4. **No maturity promotion.** The page carries maturity: growing, status:
   synthesized, confidence: medium. The three-day evidence arc strengthens the
   case for promotion, but promotion stays with human review per lane doctrine;
   the banner only records the arc.

## Post-chain

`python3 -m tools.pipeline post` — result recorded in the commit message for this
run (requirement: 0 validation errors).