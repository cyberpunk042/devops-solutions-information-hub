---
title: "Ground-truth probe 2026-12-27 (hub-evolve) — Lesson: Mandatory Without Verification Is Not Enforced — carrier re-verification: OpenArms evidence base retired (deprecated 2026-12-21), pattern CONFIRMED LIVE on a different carrier — sovereign-os hook schemas declare mandatory: true but zero code reads it"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-27
updated: 2026-12-27
authorship_note: "agent-authored evidence log by unattended evolution agent (lane 1 stale-knowledge refresh); read-only probes, no wiki/sovereign-os mutation beyond this log + banner"
sources:
  - id: probe-openarms-evidence-base-retired-2026-12-27
    type: observation
    file: "ls ~ + GitHub API (read-only)"
    description: "The lesson's entire evidence base is OpenArms (Part 22 integration notes, v8→v10 quantified baseline, 5 methodology skills, skill-stage-mapping.yaml, .methodology/invoked-skills.log). Re-verified 2026-12-27: ~/openarms absent; github.com/cyberpunk042/openarms HTTP 404 via api.github.com. OpenArms was operator-deprecated 2026-12-21 (verbatim, sacrosanct: 'it still talk about openarms but that is deprecated, an old idea no longer needed' — captured in [[src-2026-12-21-operator-directive-info-hub-outdated-openarms-deprecated]]). Every number in the lesson (75%→0% violations, ~60% vs 100% compliance, 5 ungated skills) is now historical record about a retired project."
  - id: probe-mandatory-schema-carrier-2026-12-27
    type: observation
    file: "~/sovereign-os schemas/ + scripts/ (read-only, HEAD d9872b29 unchanged since 2026-12-21)"
    description: "Search-before-hedging applied (operator directive 2026-12-21: 'you need to have searched online first' — extended to local ground truth per rule 6): before writing any 'the pattern is now moot' hedge, searched for a LIVE carrier of the mandatory-declaration pattern. FOUND one, structurally isomorphic. sovereign-os schemas/mixin.schema.yaml (line ~130) and schemas/profile.schema.yaml (line ~531) define `mandatory: {type: boolean}` on hook entries — lifecycle stages pre_install / during_install / post_install_first_boot / post_install_recurrent / decommission. profiles/minimal.yaml declares 6 hooks with mandatory: true/false; profiles/sain-01.yaml declares mandatory: true hooks. sovereign-osctl `hooks add` writes the flag (MAND env → YAML); `hooks list` renders ' [mandatory]' as display; build-configurator-api.py line 213 surfaces it into panel JSON. BUT: zero code READS the flag to enforce anything — rg for mandatory across scripts/ (every file) and crates/ (every .rs) finds no conditional on the value; orchestrate.sh 'preflight' runs EVERY executable in scripts/hooks/pre-install/ regardless of mandatory (count/count all-ran semantics); provision-bake.sh installs recurrent timers by globbing systemd units, not by reading the flag."
  - id: probe-no-skill-gate-carrier-2026-12-27
    type: observation
    file: "~/.claude/ + ~/.openclaw/skills + sovereign-os skills surface (read-only)"
    description: "The lesson's specific mechanism (skill-invocation gates, .methodology/invoked-skills.log, /stage-complete verification) has no live carrier on ai-workstation: ~/.claude/hooks in settings.json is empty {}; ~/.claude/commands absent; no invoked-skills.log or skill-stage-mapping anywhere in sovereign-os (rg 0 hits); ~/.claude/skills holds only a 'synced' dir with one opaque UUID subtree. So the April lesson's fix recipe is unexercised here — only its generalizable form lives on, in the sovereign-os hook schema layer."
tags: [evidence-log, ground-truth, mandatory-without-verification, enforcement, gate-verification, sovereign-os, openarms-deprecated, "2026-12-27", evolution-agent]
---

# Ground-truth probe — Mandatory Without Verification Is Not Enforced: carrier re-verification (2026-12-27)

## Summary

Read-only probe supporting the 2026-12-27 layered staleness banner on
[[mandatory-without-verification-is-not-enforced|Mandatory Without Verification Is
Not Enforced — Skill-Layer Instance of Infrastructure > Instructions]] (frozen
`updated: 2026-04-22`), flagged by `pipeline evolve --stale` this run as the
stalest evolved page whose source material had moved.

## Findings

1. **Evidence base fully retired.** All four evidence items in the lesson cite
   OpenArms (Part 22 notes, v8→v10 quantified baseline, 5 methodology skills,
   skill-stage-mapping). `~/openarms` is absent and the GitHub repo 404s;
   OpenArms was operator-deprecated 2026-12-21 (verbatim sacrosanct directive
   carried in [[src-2026-12-21-operator-directive-info-hub-outdated-openarms-deprecated]]).
   The lesson's ~60%-vs-100% compliance figures are April history about a
   retired project — same posture as the 2026-12-27 sibling probes
   (cost-optimization-stack, defense-layer-progression).

2. **The pattern is NOT dead — it re-instantiated on a live carrier.**
   sovereign-os (HEAD d9872b29, unchanged since 2026-12-21) ships the exact
   structural shape the lesson describes, one layer up:
   - **Declaration exists:** `mandatory: {type: boolean}` in
     `schemas/mixin.schema.yaml` + `schemas/profile.schema.yaml` (hook entries);
     `profiles/minimal.yaml` and `profiles/sain-01.yaml` carry real
     `mandatory: true` values; `sovereign-osctl hooks add` writes the flag.
   - **No gate reads it:** zero code anywhere in `scripts/` or `crates/`
     conditionally branches on `mandatory`. `orchestrate.sh preflight` runs
     every executable pre-install hook unconditionally; `provision-bake.sh`
     installs recurrent hooks by timer glob; `hooks list` and the panel API
     only *display* the flag.
   - Net: `mandatory: true` in a sovereign-os profile is, today, a
     **display annotation** — the very "aspirational naming" the parent
     [[aspirational-declaration-without-enforcement|meta-pattern]] predicts.
     The lesson's thesis is confirmed on a new carrier, in the hook-lifecycle
     layer rather than the skill-invocation layer.

3. **The lesson's specific fix recipe has no live carrier here.** No
   `.methodology/invoked-skills.log`, no `skill-stage-mapping.yaml`, no
   `/stage-complete`-style gate, empty user hooks config
   (`~/.claude/settings.json` hooks = {}). The April prescription was written
   against OpenArms's harness shape; on ai-workstation the structural law
   holds but the skill-gate instance does not exist to fix.

## Verdict

Interpretive core **HOLDS and is independently re-evidenced** by a live
system; the OpenArms instance and all quantified figures are historical.
Re-scoping the page's present-tense framing and deciding whether the
sovereign-os hook-layer instance deserves promotion to a first-class page is
left to operator review (lane does not reverse or promote).