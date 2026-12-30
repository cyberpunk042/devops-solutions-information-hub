---
title: "Evidence log 2026-12-30 — block-with-reason-and-justified-escalation carrier probe"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-30
updated: 2026-12-30
sources:
  - id: probe-block-with-reason-2026-12-30-self
    type: observation
    file: .claude/hooks/pre-bash.sh
    description: "Direct read of hub PreToolUse handlers + .claude/rules, 2026-12-30 (read-only)."
  - id: probe-block-with-reason-2026-12-30-sovereign-os
    type: observation
    file: /home/jfortin/sovereign-os/crates/sovereign-cockpit-permission-prompt/src/lib.rs
    description: "Read-only probe of sovereign-os HEAD d9872b29 (2026-12-21) for live escalation-protocol carriers."
tags: [evidence-log, enforcement, escalation, bypass, carrier-probe, hub-evolve]
---

## Summary

Read-only carrier probe 2026-12-30 for the lane-1 stale refresh of Pattern —
Block With Reason and Justified Escalation (page frozen at updated 2026-04-22,
flagged by `pipeline evolve --stale` under three refreshed carriers). Findings:

1. **April carriers retired.** `~/OpenArms`, `~/openarms`, `~/OpenFleet`,
   `~/openfleet` all absent from ai-workstation (re-verified 2026-12-30,
   consistent with sibling probes 2026-12-25/27/30). OpenArms deprecated per
   operator directive 2026-12-21 (verbatim, sacrosanct): *"it still talk about
   openarms but that is deprecated, an old idea no longer needed."* All
   T085/T086/`fleet_alert`/`fleet_escalate` figures are April history.

2. **Hub is now the primary carrier of elements 1-3.** The hub's own
   `.claude/hooks/` handlers implement Block + Reason + Offer:
   - `pre-bash.sh` prints `BLOCKED: <action>. REASON: <rule>. <citation>` plus
     an `INSTEAD:` correct alternative and a `REASON="<why>"` bypass recipe;
     documents provenance "Pattern borrowed from
     ~/openarms/scripts/methodology/hooks/pre-bash.sh" — the April design was
     carried forward even though the carrier repo is gone.
   - `pre-write-no-blockers.sh` prints `Bypass: REASON=operator-asked-this-
     specific-question …`.
   - `.claude/rules/hook-architecture.md` codifies the convention: hook prints
     `INSTEAD: <correct command>. BYPASS: <how to legitimately escalate if
     needed>` and cites this very pattern by name ("the whole point of
     `block-with-reason-and-justified-escalation` … is that enforcement must be
     MINDFUL").

3. **Element 4 (Justification receipt) is still protocol-only — GAP
   unchanged.** No hub handler logs REASON bypasses (grep-verified 2026-12-30,
   confirming the 2026-12-27 mindful-enforcement probe finding). No
   `escalations.jsonl` or equivalent receipt pipeline exists in `.claude/`.
   The page's own "What the Pattern Requires to Be Real Infrastructure"
   checklist (structured emit, receipt pipeline, timeout-default, retro-audit
   log) remains unbuilt. Surfaced for operator review, not lane-fixed (new
   enforcement infrastructure is not synthesis work).

4. **The live ecosystem anchor specifies escalation at the policy layer.**
   sovereign-os HEAD d9872b29 (2026-12-21):
   - `crates/sovereign-cockpit-permission-prompt`: `request(subject, cap,
     rationale)` → Pending state with recorded rationale; `resolve()` →
     Granted/Denied with sticky `remember` — the escalation emit + operator
     decision + audit-record shape, as a Rust state machine.
   - `config/agent/m053-implementation-build-phases.yaml`: PolicyDecision
     shape `"allow / deny / ask / sandbox / escalate"`; runtime_decides
     includes `escalated`.
   - `config/agent/m054-typed-interfaces.yaml`: decision_values include
     `ask_user`, `sandbox`, `escalate_to_oracle`.
   - `config/execution/m057-task-lifecycle.yaml`: task outcomes include
     `escalate`.
   - `crates/sovereign-policy-questions` (M049): 7 canonical policy questions
     at every action boundary.
   Caveat: these are spec/config + library-carrier surfaces in the design
   repo; runtime wiring of `escalate` beyond the permission-prompt crate was
   not exhaustively probed (out of lane scope). The pattern's portability
   claim ("implementation is per-project") holds: sovereign-os implements the
   offer/decision machinery as policy fabric, the hub implements block+reason+
   offer as PreToolUse hooks, and neither yet ships the full four-element
   receipt loop this page specifies.

5. **Verdict.** Pattern HOLDS as portable design. Instance evidence is
   frozen-April; live carrier role has moved from OpenArms/OpenFleet to
   (a) the hub's own hook conventions and (b) sovereign-os policy fabric.
   No content superseded; annotation only.

All probes read-only. sovereign-os untouched.