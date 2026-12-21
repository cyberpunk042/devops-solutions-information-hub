---
title: "Synthesis — Operator Directive (2026-05-05): Blockers-Register SRP Violation — Systemic Rectification, the Dumping-Ground Anti-Pattern, and the Eight-Step Fix"
aliases:
  - "Synthesis — Blockers SRP Violation Systemic Rectification"
  - "Operator Directive — Blockers Are Not Made to Put Random Things"
  - "Blockers Register Dumping-Ground Rectification"
type: source-synthesis
domain: cross-domain
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-20
updated: 2026-12-20
sources:
  - id: operator-directive-2026-05-05-blockers-srp-violation-rectify
    type: directive
    file: raw/notes/2026-05-05-blockers-srp-violation-systemic-rectification-directive.md
    title: "Operator directive — 2026-05-05 — STRONG rectification of blockers SRP violation"
    description: "Verbatim operator directive (sacrosanct) declaring a 'massive systemic failure' in the blockers register: 'blockers a not made to put random things'. The raw note carries the agent's own diagnosis of the failure it introduced (F001-F011 future-decision items dumped into blockers.md alongside B001-B006 real blockers), the four harms of a dumping-ground register, the tightened SRP definition, and an eight-step rectification action plan with a no-conflate guard."
    ingested: 2026-05-05
tags:
  - operator-directive
  - sacrosanct
  - verbatim
  - blockers
  - srp-violation
  - systemic-failure
  - rectification-required
  - governance
  - dumping-ground-anti-pattern
  - register-discipline
  - source-synthesis
relationships:
  - verb: EVIDENCES
    targets:
      - "[[fake-blockers-vs-real-blockers-empirical-verification-required|Lesson — Fake blockers vs real blockers: every 'blocker' claim requires empirical verification, not assumption]]"
  - verb: EVIDENCES
    targets:
      - "[[systemic-bugs-tracker-as-dedicated-governance-register-distinct-from-blockers-decisions-findings|Lesson — Systemic-bugs tracker as a dedicated governance register (distinct from blockers/decisions/findings)]]"
  - verb: RELATES TO
    targets:
      - "[[src-2026-05-05-loop-cron-lifecycle-and-blocker-tools|Synthesis — Operator Directive (2026-05-05): Loop/Cron Auto-Management Policy, Lifecycle Scenario Taxonomy, Blocker-Operations Tools, and the Bulletproof-MVP Target]]"
---

# Synthesis — Operator Directive (2026-05-05): Blockers-Register SRP Violation — Systemic Rectification

> [!info] Source Reference
>
> | Attribute | Value |
> |-----------|-------|
> | Type | Operator directive captured verbatim (sacrosanct), with agent self-diagnosis |
> | Date | 2026-05-05 |
> | Raw source | `raw/notes/2026-05-05-blockers-srp-violation-systemic-rectification-directive.md` (89 lines) |
> | Arc | 2026-05-05 readiness-loop arc (same day as the modes / rules-files / loop-cron-lifecycle directive notes) |
> | Register violated | `wiki/governance/blockers.md` — SRP: "ONLY tracks items requiring operator input to unblock work" |

## Summary

This raw note captures a sacrosanct operator directive from 2026-05-05 in which the operator names a **"massive systemic failure"** in a blockers register he does not personally maintain line-by-line but expects to be trustworthy at a glance:

> "a massive systemic failure was just notice, you can look at it and promote after... I hate to see retard blockers... blockers a not made to put random things.... I think we need to strongly rectify that..."

The note's structure is unusual and worth preserving: the operator issued the verdict, and the **agent diagnosed its own failure** in the same document. The agent had authored `wiki/governance/blockers.md` with two sections — "Active blockers" (B001-B006, legitimate: pending-operator-decision items blocking the active SFIF stage) and "Future-decision items" (F001-F011, a dumping ground). The F-items conflate at least five distinct categories that are NOT blockers: deferred-by-design task authoring (F001-F003), an operator-discretionary state choice (F004, first git commit), a refactor opportunity (F005), future enhancements and harness dependencies (F006, F008-F011), and one already-resolved item (F007). None requires operator input to unblock currently active work — they violate the SRP the agent itself declared at the top of the file. The same conflation was re-appearing in a test-session agent's F-eval findings (F-eval-3 observation, F-eval-6/7 new Epics, F-eval-8 enhancement, F-eval-9 tradeoff), and the agent records that it "was about to promote these into the same broken structure" — the operator's "promote after" sequencing (rectify FIRST, promote only after) intercepted exactly that.

The directive decomposes into four moves: **A — sequencing** (diagnose → rectify → only then consider promotion), **B — severity** ("massive systemic failure... affects the architecture", not a minor bug), **C — verdict** (random items in the register destroy its signal), **D — required action** ("strongly rectify" — a thorough fix, not a soft adjustment). The note's action plan is eight steps: log the directive; refactor `blockers.md` to strictly contain B001-B006 with the tightened SRP ("items where operator input is REQUIRED RIGHT NOW to unblock CURRENTLY ACTIVE work"); author separate homes for the displaced items (`future-work.md` and/or `findings.md`, each with its own SRP); move F001-F011 + the F-evals to their proper homes; update `tools.blockers` + the `/blockers` command + mode brain pieces to the strict definition; update the operating-principles "remediation+explanation" pattern (keep registers clean per their SRP); register the lesson in the second brain as a sister-project-applicable SRP-discipline failure case; and only THEN consider F-eval promotion — which the rectified SRP renders mostly moot.

The four harms of a dumping-ground register, in the operator's framing: it loses operator attention (signal-to-noise drops), hides real blockers behind ceremony entries, makes the `/blockers` command useless ("look how much there is to do" when most isn't actionable), and defeats the perspective-gap fix the governance layer was supposed to deliver.

## Key Insights

### 1. A register's declared SRP is a contract, and the author is the first violator

The sharpest fact in the note is that the agent declared the SRP ("ONLY tracks items requiring operator input to unblock work") and then broke it in the same file it authored. Register discipline is not a review-stage checkpoint; it is a property the author must hold from the first write. The rectification therefore tightens the SRP wording itself (adds "REQUIRED RIGHT NOW" + "CURRENTLY ACTIVE") rather than just moving items — the definition was too soft to enforce the intent.

### 2. "Random" is a category error, not a volume complaint

"Blockers a not made to put random things" names a taxonomic failure, not a clutter complaint. The F-item inventory shows the conflation spans deferred work, discretionary choices, refactor proposals, enhancements, resolved items, and observations — six categories, one register. The structural answer (per the companion systemic-bugs-tracker lesson) is a complementary set of registers with distinct SRPs: blockers / decisions / findings / systemic-bugs (plus future-work as the displaced-items home).

### 3. Sequencing protects the structure: rectify BEFORE promoting

The operator's "you can look at it and promote after" encodes a general ordering rule: never promote content into a structure whose SRP is broken — fixing the container comes first, filling it comes after. The note applies this twice: to the F-items (rectify, then reconsider promotion) and to the F-evals (which the rectified SRP then shows mostly do not belong as blockers at all — promotion "now moot").

### 4. Signal-to-noise is an operator-attention budget

The "why this matters" section is explicit that the register exists to spend a scarce resource — operator attention. Every ceremony entry that is not a real blocker taxes that budget twice: once by occupying the register, and again by forcing the operator to verify it is not actionable. This is the same economics behind the statusline directive's thesis (the interface should answer "what is the agent doing and what is it costing" without asking) and behind the SDD denotation directive's traceability argument: registers are cost-visibility surfaces, and pollution defeats their purpose.

### 5. The no-conflate guard as interpretive discipline

The note closes with a guard distinguishing what the directive is NOT: the operator did not name the dumping-ground items (the agent diagnoses and cleans up), "promote after" is sequencing not permission, and "strongly rectify" forbids half-measures. This mirrors the sibling 2026-05-05 directive notes (modes-are-for-doing-work, rules-files-and-ccstatusline) — the same-day arc consistently separates sacrosanct quote from interpretation, and consistently warns against reading additive corrections as rejections of prior work.

## Relationships

- **EVIDENCES** [[fake-blockers-vs-real-blockers-empirical-verification-required|Lesson — Fake blockers vs real blockers]] — the validated lesson generalizes this directive: the SRP violation here (category conflation) plus the same-day root-ghostproxy correction ("none of them are blockers") jointly produced the empirical-verification-before-blocked rule.
- **EVIDENCES** [[systemic-bugs-tracker-as-dedicated-governance-register-distinct-from-blockers-decisions-findings|Lesson — Systemic-bugs tracker as a dedicated governance register]] — the four-register complementary set (blockers / decisions / findings / systemic-bugs) is the structural answer this directive's action plan steps 3-4 anticipated.
- **RELATES TO** [[src-2026-05-05-loop-cron-lifecycle-and-blocker-tools|Synthesis — Loop/Cron Lifecycle + Blocker-Operations Tools]] — same day, same arc: that directive adds the blocker-operations tool surface (add / look / operate on blockers); this directive fixes what the surface must refuse to accept.

---

*Synthesized 2026-12-20 from `raw/notes/2026-05-05-blockers-srp-violation-systemic-rectification-directive.md` (89 lines), read in full. Source-synthesis only — no maturity promotion; lesson/pattern/decision promotion belongs to human review.*