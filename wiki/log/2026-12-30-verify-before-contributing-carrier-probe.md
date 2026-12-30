---
title: "Ground-truth probe 2026-12-30 (hub-evolve) — Lesson: Verify Before Contributing to External Knowledge Systems (frozen at 2026-04-22): the FEEDS INTO prescription (--verify-claim gate) was never built; every factual anchor in the lesson was re-probed against live host state and re-classified (contributor repo absent = historical, hub-side anchors = corrected or re-confirmed); the lesson's own self-check protocol was applied to this very probe"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-30
updated: 2026-12-30
authorship_note: "agent-authored evidence log by unattended evolution agent (lane 1 stale-knowledge refresh); read-only probes only — grep/ls/python reads of tools/gateway.py, wiki/config/contribution-policy.yaml, ~/.claude.json, host paths. No mutation beyond this log + the lesson-page banner."
sources:
  - id: probe-verify-claim-flag-2026-12-30
    type: observation
    file: "tools/gateway.py (grep + argparse read 2026-12-30)"
    description: "The lesson's FEEDS INTO section prescribes a `gateway contribute --verify-claim <file> --claim '...'` flag to turn the self-check from agent discipline into gate enforcement (Principle 1 applied). Live read 2026-12-30: the flag does NOT exist — grep for 'verify' across tools/gateway.py returns 0 hits; the contribute subparser accepts only --type/--title/--content/--domain/--contributor/--source/--reason/--target; op_contribute() contains no verification logic. The prescription remains aspirational infrastructure — which is itself an instance of the principle the lesson teaches (declarations are aspirational until infrastructure verifies them), now on the lesson's own FEEDS INTO line."
  - id: probe-contributor-repo-2026-12-30
    type: observation
    file: "ls /home/jfortin/openfleet (2026-12-30) + wiki/config/contribution-policy.yaml (read 2026-12-30)"
    description: "The lesson's contributor (/home/jfortin/openfleet, contributed_by openfleet-solo-session 2026-04-17) is ABSENT from ai-workstation — the repo does not exist on this host (same family as the 2026-12-27 probes finding ~/openfleet, ~/openarms, ~/devops-expert-local-ai, ~/devops-control-plane absent). The full-version pointer at the lesson's end ('OpenFleet wiki at wiki/lessons/00_inbox/...') therefore names an unverifiable carrier. Contribution policy v1.0 (last_updated 2026-04-14) still names OpenArms v10 as a harness-trusted tier example — historical, not live membership. The lesson's April evidence rows (4 self-failures, operator quotes) are frozen measurements from the first-consumer session; the lesson's PRESCRIPTION (self-check protocol before every contribution) is project-agnostic and unaffected by the contributor repo's absence."
  - id: probe-anchors-reclassified-2026-12-30
    type: observation
    file: "grep/ls across hub tools + ~/.claude.json + host paths (2026-12-30)"
    description: "Anchor-by-anchor re-probe of claims the lesson or its ecosystem context makes about mutable state: (1) 'gateway contribute' exists — CONFIRMED (tools/gateway.py op_contribute, lands contributions in 00_inbox/log with contribution_status: pending-review audit trail intact). (2) The hub's own schema-validity gate is live — CONFIRMED (pipeline post runs validate on system python3; 2026-12-30 sibling probes measured 0 required-sections violations). (3) MCP consumer state — unchanged since the 2026-12-27/28/29 probes: no .mcp.json in the hub, ~/.claude.json mcpServers empty at top level and across both project entries. (4) The lesson's own frontmatter carries an escaped-quote artifact (review_note: \\\"...\\\") — a form-validity defect in the contribution's own schema, noted for operator; NOT lane-fixed (frontmatter surgery on a reviewed contribution is not this lane's)."
  - id: probe-self-check-applied-2026-12-30
    type: observation
    file: "this probe's own procedure"
    description: "The lesson's self-check protocol was applied to this refresh itself: every factual anchor above was verified with a single tool call against current host state within the last minutes, per the lesson's own step 3 ('Did I run that verification in the last 5 minutes, against the current repo state?'). The banner added to the lesson page cites only anchors verified here or by named prior probes."
tags: [probe, ground-truth, evidence-log, verify-before-contributing, contribution, gateway, openfleet, historical, self-check, evolution-agent, "2026-12-30"]
---

# Ground-truth probe 2026-12-30 — Verify Before Contributing to External Knowledge Systems, carrier status

> [!info] Read-only probe. Evidence log for the layered 2026-12-30 refresh
> banner on [[verify-before-contributing-to-external-knowledge-systems|Lesson —
> Verify Before Contributing to External Knowledge Systems]] (hub-evolve lane 1,
> page frozen at `updated: 2026-04-22` for 8+ months while its FEEDS INTO
> prescription and contributor context were mutable reality). No hub content was
> mutated by this probe; it only read.

## Summary

The lesson needed refresh because two of its claims describe mutable reality:
the FEEDS INTO section prescribes infrastructure (`gateway contribute
--verify-claim`) that may or may not have shipped, and the lesson's
contributor/context (OpenFleet, first-consumer session) is tied to a repo whose
live status changed. Verdict:

1. **The prescription was never built.** `--verify-claim` does not exist in
   `tools/gateway.py` (0 grep hits for "verify" in the file; the contribute
   subparser takes only --type/--title/--content/--domain/--contributor/--
   source/--reason/--target). The proposed gate remains aspirational — an
   on-page instance of the very principle the lesson extends.
2. **The contributor repo is absent.** `/home/jfortin/openfleet` does not exist
   on ai-workstation (consistent with the 2026-12-27/30 sibling probes). The
   lesson's April evidence rows and its pointer to the OpenFleet-side full
   version are frozen historical record; the prescription (the 4-step
   self-check before every contribution) is project-agnostic and stands.
3. **Live anchors re-confirmed.** `gateway contribute` itself works and keeps
   its audit trail (contribution_status: pending-review); the hub's schema
   gate runs clean on system python3; MCP consumer state is unchanged
   (no registered consumer — sibling probes 2026-12-27/28/29).
4. **One form defect surfaced, not fixed.** The lesson's frontmatter
   `review_note` carries escaped-quote artifacts (`\"...\"`). Noted for
   operator; frontmatter surgery on an accepted contribution is outside the
   evolution lane.

## Probe table

| Probe (read-only) | Result | Bearing |
|---|---|---|
| `grep -rn "verify" tools/gateway.py` | 0 hits | `--verify-claim` never shipped; FEEDS INTO remains a proposal |
| `contribute` argparse + `op_contribute()` | 8 flags, no verification logic, pending-review audit trail intact | Contribution path itself live and unchanged |
| `ls /home/jfortin/openfleet` | absent | Contributor repo historical; evidence rows frozen April facts |
| `wiki/config/contribution-policy.yaml` | v1.0, last_updated 2026-04-14; OpenArms v10 named as tier example | Policy text is pre-deprecation; membership reading is historical |
| `ls .mcp.json` / `~/.claude.json` mcpServers | absent / empty (top + both project entries) | Consumer state unchanged since 2026-12-27/28/29 probes |
| `python3 -m tools.pipeline` (system python3) | clean | Hub-side schema gate live, per lesson's cost-asymmetry claim (<1s verification) |

## Verdict

**Lesson HOLDS; its forward-looking claims needed and received dated
annotation.** The staleness was real (a prescription page frozen while its
prescribed infrastructure stayed unbuilt and its contributor context moved),
but the failure direction is the benign one: the lesson's mechanism, evidence,
and self-check protocol are unaffected; only the FEEDS INTO line and the
contributor framing required historical/banner treatment. The refresh added to
the lesson page follows the lesson's own rule — every anchor verified by a
single tool call against current state within minutes of writing.
