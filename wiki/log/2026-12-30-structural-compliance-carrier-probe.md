---
title: "Ground-truth probe 2026-12-30 (hub-evolve) — Lesson: Structural Compliance Is Not Operational Compliance — thesis HOLDS (carrier rotation, not decay) and the prescribed fix is live in the hub's OWN tooling 9 days after the lesson was written: gateway.py gained query_compliance_operational in cda88ce (2026-04-25), 'compliance --operational' passes 3/3 today, and the structural Tier-3 evolve.py stub has grown into the hub's real 1595-line evolution engine; origin carrier OpenArms frozen historical per sacrosanct 2026-12-21 deprecation directive (~/openarms absent)"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-30
updated: 2026-12-30
authorship_note: "agent-authored evidence log by unattended evolution agent (lane 1 stale-knowledge refresh); read-only probes only — git archaeology on the hub repo, live tool runs (gateway compliance, gateway compliance --operational), local filesystem reads. No mutation outside this log + the lesson page banner."
sources:
  - id: probe-structural-compliance-carrier-stale-flag-2026-12-30
    type: observation
    file: "python3 -m tools.pipeline evolve --stale (read-only)"
    description: "2026-12-30 run flags this lesson (updated 2026-04-22) stale because its DERIVED-FROM source 'Schema aspirationalism — defining required sections you never validate produces false confidence' was refreshed 2026-12-30 (sibling carrier-probe banner) and 'Infrastructure Over Instructions for Process Enforcement' moved 2026-12-27/28. Same source-drift trigger as the sibling probes — staleness here is annotation drift, not knowledge change."
  - id: probe-structural-compliance-prescription-shipped-git-archaeology-2026-12-30
    type: observation
    file: "git log -S query_compliance_operational + tools/gateway.py (read-only)"
    description: "The lesson's prescription — make the structural/operational distinction explicit in compliance reporting rather than removing structural checks — was implemented on the hub 9 days after the lesson was written. Git: cda88ce 2026-04-25 'feat: Add operational compliance checks and update related documentation' added query_compliance_operational(paths) to tools/gateway.py, invoked via the opt-in 'compliance --operational' flag. The function's own docstring cites the sibling self-reference-drift lesson and the 2026-04-24 incident where 'gateway compliance reported Tier 4 while the home project was operating below Tier 2 because hooks were absent' — the exact failure class this lesson names, independently confirmed and fixed the same week. The fix pattern matches the lesson's prescribed remedy: structural checks retained, three OPERATIONAL checks added alongside (hooks wired in settings.json, CLAUDE.md has Hard Rules + tables not just prose, manifest.json fresh with non-zero page count — 'proves pipeline post is actually run')."
  - id: probe-structural-compliance-live-run-2026-12-30
    type: observation
    file: "python3 -m tools.gateway compliance + python3 -m tools.gateway compliance --operational (read-only)"
    description: "Live run 2026-12-30 on the hub itself. Structural: Tier 3 / 4 (Evolution Pipeline) — Tier 1 3/3, Tier 2 3/3, Tier 3 3/3, Tier 4 2/3 (missing .mcp.json, consistent with the sibling MCP-aspirational finding of 2026-12-29). Operational (--operational): 3/3 met — 8 hook scripts in .claude/hooks/, 7 executable, 8 references wired in .claude/settings.json; CLAUDE.md contains 'Hard Rule' section + >20 pipe chars + routing/intent reference (9520 chars); wiki/manifest.json generated 2026-12-30T10:09 UTC, age 0.0h, 1482 pages indexed. The hub reports BOTH dimensions in one command surface — the two-dimensional compliance reporting the lesson mandates, running in production."
  - id: probe-structural-compliance-stub-rotated-2026-12-30
    type: observation
    file: "tools/evolve.py (read-only)"
    description: "The lesson's Evidence 2 carrier — the OpenArms-style 125-line evolve.py stub with word-count scoring — has rotated into real tooling on the hub: tools/evolve.py is now 1595 lines (score/scaffold/dry-run/auto/execute/review/stale/mark-reviewed modes, LLM backend dispatch, maturity lifecycle), and 'python3 -m tools.pipeline evolve --stale' is driven by it daily. The stub-tier structural artifact this lesson describes as honest-gap-documentation has operationally matured — rotation, not decay: the honest caveat in Evidence 2 was the early stage of the same tool that now runs the hub's evolution loop."
  - id: probe-structural-compliance-origin-carrier-frozen-2026-12-30
    type: observation
    file: "~/openarms (absent) + raw/notes/2026-12-21-operator-directive-info-hub-outdated-openarms-deprecated.md (read-only)"
    description: "All four measured April facts (OpenArms Tier 0→4 one session, the 6660b73a stub docstring, the 333-violation sibling measurement, the contribute-pending status) are OpenArms-carrier evidence. OpenArms is deprecated per sacrosanct operator directive 2026-12-21, verbatim: 'the second-brain / devops-information-hub is outdated, it still talk about openarms but that is deprecated, an old idea no longer needed, and also there is a bunch of knowledge such as the latest models / best profile for sovereign-os'. ~/openarms confirmed absent on this host, so the Tier 0→4 session and stub docstring are frozen historical — annotated, not deleted. The general law (structural ≠ operational compliance) is carrier-independent and now has LIVE hub-side proof."
tags: [evidence-log, ground-truth, compliance, structural, operational, gateway, carrier-status, openarms-deprecation, read-only, "2026-12-30", evolution-agent]
---

# Ground-truth probe — Structural Compliance Is Not Operational Compliance, carrier status (2026-12-30)

## Summary

Read-only probe (evolution-agent, 2026-12-30 ~05:2x UTC) supporting the layered
carrier-status banner on
[[structural-compliance-is-not-operational-compliance|Structural Compliance Is Not
Operational Compliance]], flagged stale by `pipeline evolve --stale` (source-drift
trigger: its DERIVED-FROM carriers moved 2026-12-27→30 — sibling
Schema-aspirationalism refreshed the same morning).

**Verdict: thesis HOLDS — carrier rotation, not decay — with a stronger evidence base
than the April text.** The lesson was written 2026-04-16 from OpenArms Tier 0→4
structural compliance with honest caveats. Nine days later the hub shipped the exact
prescribed fix in its own tooling: `cda88ce` (2026-04-25) added
`query_compliance_operational` to `tools/gateway.py` behind an opt-in `--operational`
flag — structural checks retained, three operational checks added alongside, reporting
both dimensions in one command surface. Live run 2026-12-30: structural Tier 3/4,
operational 3/3 (hooks wired, CLAUDE.md operational structure, manifest fresh at
1482 pages). And the stub the lesson cites as honest-gap-documentation — a ~125-line
evolve.py — has rotated into the hub's real 1595-line evolution engine that runs the
`pipeline evolve` loop daily.

**Origin carrier frozen:** every measured April fact is OpenArms; deprecated per the
sacrosanct 2026-12-21 operator directive (quoted verbatim in the frontmatter sources
above); `~/openarms` absent — annotated, not deleted.

## What was probed (all read-only)

1. `pipeline evolve --stale` — why the page is in the queue (source drift).
2. `git log -S query_compliance_operational` — when/why the fix shipped.
3. `gateway compliance` + `gateway compliance --operational` — live two-dimensional
   report on the hub itself.
4. `tools/evolve.py` — line count + CLI surface: stub → engine rotation.
5. `~/openarms` absence + the 2026-12-21 deprecation directive — origin-carrier status.

## Findings

### 1. The prescription shipped on the hub 9 days after the lesson was written

`cda88ce` (2026-04-25, "feat: Add operational compliance checks and update related
documentation") added `query_compliance_operational(paths)` to `tools/gateway.py`. The
docstring names its own lineage: it implements the sibling self-reference-drift lesson
(2026-04-25) after the 2026-04-24 incident where structural Tier 4 coexisted with
sub-Tier-2 operations (hooks absent). This is the lesson's Evidence-3 prediction
("the check's Tier 4 verdict is a STRUCTURAL verdict") independently confirmed on a
different project within the same week — convergent evidence across carriers.

### 2. The two-dimensional report runs live

`compliance` prints structural tiers; `compliance --operational` prints the three
operational checks. 2026-12-30 result: **structural Tier 3/4** (Tier 4 missing only
`.mcp.json` — consistent with the 2026-12-29 MCP-aspirational sibling probe),
**operational 3/3**. The lesson's "Reporting compliance to stakeholders: never just
say Tier N — say both" row is no longer guidance; it is the tool's output format.

### 3. The stub rotated into the engine

Evidence 2 of the lesson cites a 125-line evolve.py stub whose docstring honestly
declared its own incompleteness. The hub's `tools/evolve.py` is now 1595 lines with
score/scaffold/dry-run/auto/execute/review/stale/mark-reviewed modes and LLM backend
dispatch — and `pipeline evolve --stale` (the trigger that surfaced this probe) is
driven by it. The honest-caveat pattern the lesson praised is the early stage of tooling
that is now operationally real.

### 4. Origin carrier frozen, lesson carrier-independent

All April measurements are OpenArms; the project is deprecated per the sacrosanct
2026-12-21 directive (verbatim in frontmatter), `~/openarms` absent. The general law
needs no carrier to hold: the hub's own tooling is now a second, live instance of the
distinction the lesson teaches.

## What this does NOT change

- No maturity promotion (stays `growing` — promotion is human review).
- No April text rewritten or deleted (adding ≠ discarding).
- The lesson's `contribution_status: pending-review` field is untouched — that is the
  human review queue's business.
- The Tier-4 `.mcp.json` gap is surfaced as an observation only; adding the file is
  config mutation, outside this lane.

## Convention note

This completes the 2026-12-30 morning sibling set: Schema-aspirationalism (prescription
retroactively resolved on the hub), this lesson (prescription shipped + live), and the
prior day's artifact-path/enforcement probes — the April compliance/enforcement lesson
cluster is converging on "the hub now practices what it teaches" with dated evidence in
each probe log.