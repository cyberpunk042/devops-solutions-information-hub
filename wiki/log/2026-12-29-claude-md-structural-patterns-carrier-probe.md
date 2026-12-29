---
title: "CLAUDE.md Structural Patterns — Carrier-Status Probe 2026-12-29"
type: note
domain: cross-domain
status: active
confidence: high
created: 2026-12-29
updated: 2026-12-29
sources: []
tags: [probe, evolution-agent, carrier-status, claude-md, sovereign-os, evidence]
---

# CLAUDE.md Structural Patterns — Carrier-Status Probe 2026-12-29

## Summary

Read-only carrier-status probe (evolution-agent, lane 1) backing the 2026-12-29
refresh banner on [[claude-md-structural-patterns|CLAUDE.md Structural Patterns for
Agent Compliance]]: the pattern HOLDS with a stronger infrastructure-backed carrier
(this hub's generated claude-code-env template, re-applied every SessionStart), a new
router-CLAUDE.md instance shape verified in sovereign-os at HEAD `d9872b29`, one
mirror-drift row flagged for operator, and the April OpenArms roster recorded as
frozen historical state (deprecated 2026-12-21). No maturity promotion.

Evidence log for the layered refresh banner on
[[claude-md-structural-patterns|CLAUDE.md Structural Patterns for Agent Compliance]]
(lane 1, stale per `pipeline evolve --stale`; updated 2026-04-13, DERIVED-FROM source
"Never Skip Stages Even When Told to Continue" refreshed 2026-12-28 by a sibling lane).

Read-only probes against `/home/jfortin/sovereign-os` at HEAD `d9872b29` and this hub's
own tree, 2026-12-29 ~07:5x UTC.

## Findings

1. **The generated CLAUDE.md template (hub, `scripts/claude-code-env/templates/CLAUDE.md`,
   180 lines) is now a live carrier of most patterns**, and it is a *generated* artifact
   mirrored to `~/.claude/env-bootstrap/templates/` and re-applied idempotently by
   `apply.sh` (SessionStart hook). Structural technique inventory:
   - **Sacrosanct section**: present — operator overrides at the very top, quoted
     verbatim with dates ("Operator words sacrosanct" section: *"Quote the operator
     verbatim when their words shape a rule… Never paraphrase, dilute, or summarize."*).
   - **Hard/soft rule separation as tables**: present — 29 table rows across PR-type,
     lifecycle-event, SDD/TDD-principle, and anti-pattern sections.
   - **ALLOWED/FORBIDDEN-style enumerable constraints**: present in spirit — the
     "Never stop" three anti-patterns are enumerated numbered refusals with explicit
     "Exceptions (legitimate stops)" list; PR-draft rule is enumerable state→type table.
   - **Progressive disclosure**: present — operator overrides precede everything,
     standing directives before background; post-compaction re-orientation hook
     (`post-compact-reorient.sh`, re-injects standing directives after compaction —
     the pattern-4 compaction premise operationalized as infrastructure).
   - **Section dividers**: `#`-level sections with `---` breaks; moderate use.
   - **Anchor phrases**: "sacrosanct" / "standing directive" / "verbatim" recur across
     sections (grep hits: lines 51, 70, 119 of the template).
   - **Concrete examples**: yes — verbatim operator quotes, exact file paths, exact
     command lines.
   - **Command checkpoints**: no slash-command table in the template itself; the
     sovereign-os CLAUDE.md carries an operator-intent routing table instead.

2. **Mirror drift, recorded not fixed (adding≠discarding; template edits are operator
   lane):** the sovereign-os copy of the template (`~/sovereign-os/scripts/claude-code-env/
   templates/CLAUDE.md`, 181 lines) differs from the hub copy by exactly one table row —
   sovereign-os added a **Parallel-session protocol (SDD-100 band)** row (session
   self-identification via `scripts/git/session_comms.py whoami`, inbox check,
   `sdd_conflict_resolver.py` self-heal). The hub copy lacks that row. Flag for
   operator: back-merge one row or promote the sovereign-os version as canonical.

3. **The repo-level router pattern (sovereign-os CLAUDE.md 50 lines + AGENTS.md 62
   lines, DRAFT v2 agent-authored 2026-07-20, operator revises/promotes)** is a new
   instance shape this pattern predicted: *routers over existing canon, not new
   doctrine* — CLAUDE.md carries only the Claude-Code delta and an
   operator-intent routing table ("Operator says… | Do"); AGENTS.md holds the
   cross-tool contract. 24 standing-directive files under
   `docs/standing-directives/` (latest 2026-12-17-qwen4-qualification) are the
   sacrosanct-verbatim corpus the router points at.

4. **April instance roster is frozen historical state.** OpenArms was deprecated
   2026-12-21 per the sacrosanct operator directive (already banner-quoted in
   [[../ecosystem/_index|ecosystem index]]: *"an old idea no longer needed"*); its
   GitHub is 404 per the sibling 2026-12-29 probes (see
   [[2026-12-29-follow-method-of-work-carrier-probe|follow-method-of-work carrier probe]]).
   The 410-line/424-line comparison figures in the Instances section describe
   April-era documents and must not be re-measured against current repos.

## Verdict

Pattern HOLDS and gained a stronger, infrastructure-backed carrier: the generated
template is re-asserted at every session start and post-compaction (the pattern's
core claim — structure beats prose — is now enforced by the harness itself, not by
agent discipline). No numeric drift: the page's 75%→90% figures cite OpenArms
overnight-run data and are frozen historical evidence. No maturity promotion.

## Backlinks

[[claude-md-structural-patterns|CLAUDE.md Structural Patterns for Agent Compliance]]
