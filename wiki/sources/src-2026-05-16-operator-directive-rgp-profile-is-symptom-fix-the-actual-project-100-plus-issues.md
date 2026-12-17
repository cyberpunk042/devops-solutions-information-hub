---
title: "2026-05-16 — Operator directive: RGP profile is symptom; fix the actual root-ghostproxy project based on 100+ reported issues/bugs/glitches"
type: source-synthesis
domain: log
status: synthesized
confidence: high
created: 2026-05-16
updated: 2026-12-15
sources:
  - id: operator-directive-2026-05-16-rgp-profile-is-symptom
    type: raw-note
    file: raw/notes/2026-05-16-operator-directive-rgp-profile-is-symptom-fix-the-actual-project-100-plus-issues.md
tags:
  - operator-directive
  - sacrosanct
  - verbatim
  - root-ghostproxy
  - rgp-profile-is-symptom
  - 100-plus-issues
  - systemic-bugs
  - fix-the-actual-project
  - "2026-05-16"
---

# Synthesis: 2026-05-16 Operator Directive — RGP Profile Is Symptom; Fix The Actual Root-Ghostproxy Project

## Key Insights

- **Profile is scaffolding, not the deliverable**: The RGP profile in `~/.openclaw/agents/root-ghostproxy-rollout/` exists only as a symptom-fix scaffold because the actual root-ghostproxy project is broken and cannot function on its own.
- **Real deliverable**: Fix root-ghostproxy itself, based on the 100+ reported issues / systemic bugs / glitches — not the profile rollout.
- **Cross-project boundary is the problem**: The rule that "RGP cannot edit root-ghostproxy repo content" prevents concrete work; it is the PROBLEM, not the rule.
- **Workload framing**: "Over a year of work" refers to the concrete bug-list (100+ issues), not the 10 SFIF modules describing the rollout.

## Summary

Operator directive (2026-05-16) clarifies that the RGP profile is NOT the deliverable—it is a symptom-fix scaffold that exists because the actual root-ghostproxy project is broken. The real deliverable is fixing root-ghostproxy itself, based on the 100+ reported issues, systemic bugs, glitches, etc.

**Key reframing points:**

1. RGP profile's current behavior (observe + surface multi-vision cascade-candidates in `wiki/`) is NOT progress on the actual project.
2. The cross-project boundary that says "RGP cannot edit root-ghostproxy repo content" is the PROBLEM, not the rule—that boundary is why nothing concrete is being shipped.
3. The 100+ reported issues are the real backlog. Need to locate them and start working through them.
4. "Over a year of work" framing implies a large concrete bug-list, not the 10 SFIF modules in `wiki/backlog/` (which describe the rollout of root-ghostproxy as a second-brain sister, not the fix-the-100+-bugs work).

**Investigation questions identified:**

1. WHERE are the 100+ reported issues?
   - `/root/BUGS.md` or `/root/ISSUES/` directory
   - GitHub issues on the upstream repo (`cyberpunk042/root-ghostproxy`)
   - Operator directive notes (`raw/notes/`) — particularly the 2026-05-08 pain-points-inventory note
   - `wiki/log/2026-05-08-sister-project-investigation-kickoff-spec-root-ghostproxy-foundational-triplet-adaptation.md`
   - The RGP profile workspace's own observation logs
2. Is the actual project source tree accessible from here? (likely `/root/` — need to verify permission)
3. What's the OBSERVATION mode RGP should be in vs the EXECUTION mode it needs to be in?

> [!info] Source Reference
> | Attribute | Value |
> |-----------|-------|
> | Source | 2026-05-16 — Operator directive: RGP profile is symptom; fix the actual root-ghostproxy project based on 100+ reported issues/bugs/glitches · sacrosanct verbatim |
> | Type | raw-note |
> | Ingested | 2026-05-16 |
> | Domain | log |
> | Key claim | Profile is symptom-fix scaffolding; real deliverable is fixing root-ghostproxy itself |

## Verbatim Operator Words (Sacrosanct)

> "TELL WTF IS NOT CLEAR AND WHY IS THE AI ASSISTANT NOT WORKING ON THE 200+ EPICS and tasks that are needed to fix root-ghostproxy ?"

Then (clarifying immediately):

> "THE ONLY REASON THERE IS A ROOT-GHOSTPROXY PROFILE IN THE SECOND-bRAIN IS BECAUSE ITS BROKEN AND IT COULD NOT WORK.. WE NEED TO FIX THE WHOLE PROJECT.. BASED ON EVERY OF THE 100+ REPORTED ISSUES AND SYSTEMIC BUGS AND GLITCH AND ETC..."

## What This Re-Frames

| Current framing (wrong) | Correct framing |
|-------------------------|-----------------|
| RGP profile = deliverable | RGP profile = symptom-fix scaffolding |
| Profile rollout = progress | Fixing root-ghostproxy = progress |
| Cross-project boundary = rule | Cross-project boundary = PROBLEM |
| 10 SFIF modules = backlog | 100+ issues = real backlog |

## Implications

1. RGP profile's current behavior (observe + surface multi-vision cascade-candidates in `wiki/`) is NOT progress on the actual project.
2. The cross-project boundary that says "RGP cannot edit root-ghostproxy repo content" is the PROBLEM, not the rule—that boundary is why nothing concrete is being shipped.
3. The 100+ reported issues are the real backlog. Need to locate them and start working through them.
4. "Over a year of work" framing implies a large concrete bug-list, not the 10 SFIF modules in `wiki/backlog/` (which describe the rollout of root-ghostproxy as a second-brain sister, not the fix-the-100+-bugs work).

## Investigation Questions

| # | Question | Candidates / Notes |
|---|----------|-------------------|
| 1 | WHERE are the 100+ reported issues? | `/root/BUGS.md`, GitHub issues on `cyberpunk042/root-ghostproxy`, operator directive notes (2026-05-08 pain-points), `wiki/log/2026-05-08-sister-project-investigation-kickoff-spec-root-ghostproxy-foundational-triplet-adaptation.md`, RGP profile workspace logs |
| 2 | Is the actual project source tree accessible? | Likely `/root/` — need to verify permission |
| 3 | What mode should RGP be in? | OBSERVATION vs EXECUTION mode distinction |

## Status

**Recorded (2026-05-16)**: "Logged. Investigation continuing."

**Note for future review**: Locate the 100+ reported issues list, verify `/root/` accessibility, and determine the appropriate RGP mode (OBSERVATION vs EXECUTION).

## Forward Chain

- [[root-ghostproxy-rollout]] → [[rgp-profile-is-symptom]]
- [[fix-the-actual-project]] → [[100-plus-issues]]
- [[cross-project-boundary]] → [[execution-mode]]

## Relationships

- [[operator-directive-verbatim]]
- [[root-ghostproxy-symptom-fix-scaffolding]]
- [[bug-list-investigation]]

## Implementation Status

**Recorded status (2026-05-16)**: "Logged. Investigation continuing."

**Note for future review**: Track investigation progress on locating the 100+ reported issues, verifying `/root/` accessibility, and determining appropriate RGP mode.
