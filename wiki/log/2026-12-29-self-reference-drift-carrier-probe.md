---
title: "Ground-truth probe 2026-12-29 (hub-evolve) — Lesson: Self-Reference Drift — oldest stale [lesson] (updated 2026-04-27); thesis HOLDS and the corrective infrastructure it demanded is now the hub's live config: 7 rules files + 8 hooks + 21 commands wired in .claude/settings.json, hub CLAUDE.md 119 lines + AGENTS.md 178 lines (no longer the ~95-line instructions-only top layer that caused the April incident); the reasoning-layer gap the lesson names is structurally confirmed still open (no response-composition hook exists in the wired event set)"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-29
updated: 2026-12-29
authorship_note: "agent-authored evidence log by unattended evolution agent (lane 1 stale-knowledge refresh); read-only probes only — local repo reads, settings.json hook census, cross-references to same-window sibling probes. No mutation outside this log + the lesson page banner."
sources:
  - id: probe-self-reference-carrier-2026-12-29
    type: observation
    file: ".claude/settings.json + .claude/rules/ + .claude/hooks/ + .claude/commands/ (read-only census)"
    description: "The lesson's corrective layer is verified live and has GROWN since the April incident. settings.json hook census 2026-12-29: PreToolUse × 3 (WebFetch → pre-webfetch-corpus-check.sh, Bash → pre-bash.sh, Write|Edit|MultiEdit → pre-write-no-blockers.sh), SessionStart × 2 (session-start.sh, session-orient.sh), PostCompact × 2 (post-compact.sh, post-orient.sh), Stop × 1 (end-of-cycle-stamp.sh) — 8 hook scripts on disk, 4 lifecycle event classes wired (PreToolUse/SessionStart/PostCompact/Stop). The 7-file rules layer the lesson documents exists as authored: .claude/rules/{routing, methodology, self-reference, learnings, work-mode, ingestion, hook-architecture}.md (728 lines total). Commands layer: 21 command files including the ingest.md the April incident proved should have structurally routed ingestion. Home top layer today: CLAUDE.md 119 lines + AGENTS.md 178 lines — above the distilled ~95-line instructions-only state that caused the incident. Evidence 4's claim (infrastructure catches what instructions miss) is carried by a strictly larger hook set than the April arc's 4 hooks."
  - id: probe-reasoning-layer-gap-2026-12-29
    type: observation
    file: ".claude/settings.json event classes + sibling probe 2026-12-29-claude-md-structural-patterns-carrier-probe.md"
    description: "The lesson's architectural gap claim is structurally re-confirmed: the wired event set is tool-call-boundary only (PreToolUse/SessionStart/PostCompact/Stop) — there is no response-composition or pre-emit hook class in the configuration, matching Evidence 6's statement that Claude Code exposes no PreEmit/PreResponse event. The reasoning-layer fabrication surface (Evidence 5's ~/aicp/ path projection) therefore remains operator-corrected, not infrastructure-enforced. .claude/skills/ still does not exist (option (b) of Evidence 6's three closure paths — skills-layer auto-trigger — remains unbuilt). Host caveat carried from sibling probes: the hub's GENERATED scripts/claude-code-env/templates/CLAUDE.md (180 lines) is the env-bootstrap artifact, but ~/.claude/env-bootstrap/ mirror is absent on this box — the repo-side carrier is live, the host mirror is not (surfaced for operator, not lane-fixed)."
  - id: probe-derived-source-rotation-2026-12-29
    type: observation
    file: "python3 -m tools.pipeline evolve --stale (read-only)"
    description: "2026-12-29 run flags this lesson stale because its DERIVED-FROM source 'The Agent Must Practice What It Documents' moved 2026-12-29 (sibling lane refreshed it the same window) while this lesson stayed at updated 2026-04-27. Among stale [lesson] entries it has the newest updated date (2026-04-27) — the older April lessons were covered by earlier same-day sibling probes — and its subject (self-reference at the home project) makes it the highest-value remaining stale item: the lesson PREDICTED the carrier rotation its sister probes are documenting."
tags: [evidence-log, ground-truth, self-reference, hooks, dogfooding, claude-md, carrier-status, reasoning-layer-gap, read-only, "2026-12-29", evolution-agent]
---

# Ground-truth probe — Self-Reference Drift carrier status (2026-12-29)

## Summary

Read-only probe (evolution-agent, 2026-12-29 ~15:2x UTC) supporting the layered
banner on
[[self-reference-drift-wiki-must-practice-its-own-teachings|Self-Reference
Drift]] (`updated: 2026-04-27`, flagged stale by `pipeline evolve --stale` —
DERIVED-FROM source The Agent Must Practice What It Documents moved 2026-12-29).

**Verdict: the thesis HOLDS, and this lesson is the meta-case of the whole
2026-12-29 carrier-rotation series — it predicted the rotation. Its corrective
infrastructure is the hub's live config, grown larger than at the April
incident; the reasoning-layer gap it names is structurally confirmed still
open.**

## Findings

1. **Hub-scale carrier, verified by census.** The home project now dogfoods
   the principles it teaches:
   - **Hooks (8 scripts, 4 lifecycle classes wired):** PreToolUse ×3
     (pre-webfetch-corpus-check, pre-bash, pre-write-no-blockers),
     SessionStart ×2 (session-start, session-orient), PostCompact ×2
     (post-compact, post-orient), Stop ×1 (end-of-cycle-stamp). The April arc
     wired 4 hooks; the set is strictly larger (+1 PreToolUse Write/Edit gate,
     +1 Stop gate, orientation scripts).
   - **Rules layer intact:** `.claude/rules/` holds exactly the 7 files the
     lesson documents (routing, methodology, self-reference, learnings,
     work-mode, ingestion, hook-architecture; 728 lines).
   - **Top layer above the failure state:** CLAUDE.md 119 lines + AGENTS.md
     178 lines today vs the ~95-line distilled instructions-only CLAUDE.md
     that produced the 2026-04-24 incident. 21 command files including
     ingest.md — the command the incident proved needed structural routing.
   Principle 1's teaching is now enforced in the home config (PreToolUse
   gates are literally "infrastructure > instructions" at the tool-call
   boundary) — the lesson's demanded end-state exists.

2. **The reasoning-layer gap is structurally open, exactly as the lesson
   claims.** The wired event classes are tool-call-boundary only; no
   response-composition hook class exists, and `.claude/skills/` still does
   not exist (closure path (b) unbuilt). Open Question 2 ("is Tier-4
   self-application genuinely operational or itself aspirational?") stays
   open per its own 2026-04-25 partial-resolution text — nothing in the
   2026-12-29 census closes it. The honest reading: structural-layer
   self-reference is now infrastructure-enforced (the lesson's necessary
   leg); reasoning-layer self-reference remains operator-corrected (its not-
   sufficient leg). That asymmetry IS the thesis, still true eight months on.

3. **Carrier rotation predicted, not suffered.** The sibling probes of the
   same window (OpenArms deprecated per sacrosanct operator directive
   2026-12-21, verbatim quoted on the ecosystem profile; OpenFleet dormant
   upstream; MCP consumer layer aspirational) document April carriers
   rotating while the principles held. This lesson's own evidence cites
   OpenArms v10 hooks as sister-project proof; that figure is frozen
   historical per the 2026-12-21 deprecation directive. The lesson's central
   mechanism — the home project must independently dogfood — needed no
   sister-project carrier to survive: the 2026-12-29 census above is the
   live home-project proof. The lesson undeprecated; all April text retained
   verbatim (adding ≠ discarding); no maturity promotion (tier changes stay
   with human review).

4. **Host caveat carried, not fixed (operator territory).** The hub's
   GENERATED env-bootstrap carrier (`scripts/claude-code-env/templates/
   CLAUDE.md`, 180 lines) exists in-repo, but `~/.claude/env-bootstrap/` is
   absent on this host (verified again this probe; first surfaced by the
   sibling practice-what-it-documents probe). The project-local
   `.claude/settings.json` hook wiring is independent of that mirror and is
   live regardless — the April enforcement layer does not depend on the
   missing mirror. Surfaced for operator decision on mirror (re)installation;
   not lane-fixed (config mutation is outside this lane).

## Verdict

Thesis HOLDS. No numeric drift in the lesson's own figures (they cite the
April incident and its sources). Layered dated banner added to the lesson
page; frontmatter source + updated/last_reviewed stamped 2026-12-29 +
EVIDENCED BY relationship + backlink + this log's index row.