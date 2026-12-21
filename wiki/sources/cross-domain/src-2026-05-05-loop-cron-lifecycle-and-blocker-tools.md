---
title: "Synthesis — Operator Directive (2026-05-05): Loop/Cron Auto-Management Policy, Lifecycle Scenario Taxonomy, Blocker-Operations Tools, and the Bulletproof-MVP Target"
aliases:
  - "Synthesis — Loop/Cron Lifecycle and Blocker Tools Directive"
  - "Operator Directive — Loop-Cron Lifecycle + Bulletproof MVP (2026-05-05)"
type: source-synthesis
domain: cross-domain
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-19
updated: 2026-12-19
sources:
  - id: operator-directive-2026-05-05-loop-lifecycle-and-blocker-tools
    type: directive
    file: raw/notes/2026-05-05-loop-cron-lifecycle-policy-blockers-tools-and-bulletproof-mvp-directive.md
    title: "Operator directive — 2026-05-05 — loop/cron lifecycle policy + blocker-operations tools + bulletproof MVP"
    description: "Verbatim operator directive granting conditional autonomous permission to remove/update a loop/cron bound to a hard context-sense ruling (example: completely blocked with no advancement possible for WIKI LLM PM / Spec / Docs), optional install-time opt-in enforcement hooks, an explicit asymmetry (some loops must never be cancelled; some self-terminate), a multi-scenario + mode-dependent evaluation mandate (epic-to-epic, milestone-to-milestone, spec-to-work, ready_to_work 0→100, work_progress 0→100 transitions sourced from methodology config), the second-brain-teaches-harnessing principle (adopt / overlay / copy-whole-base), a blocker-operations tool surface (add / look / operate on blockers), a don't-get-sidetracked clause, and the goal-state 'lets continue till this feel like a proper bulletproof MVP'."
    ingested: 2026-05-05
tags:
  - operator-directive
  - sacrosanct
  - verbatim
  - loop-cron-lifecycle
  - auto-management
  - hard-ruling
  - mode-aware
  - blockers-tools
  - bulletproof-mvp
  - methodology-harnessing
  - second-brain-teaching
  - source-synthesis
relationships:
  - verb: RELATES TO
    targets:
      - "[[cron-loop-management-pattern-self-governance-and-forward-anchored-stop-conditions|Cron-Loop Management Pattern — Self-Governance and Forward-Anchored Stop Conditions]]"
      - "[[agent-modes-three-mode-pattern-with-mode-aware-loop-cycles|Pattern — Agent Modes (Three-Mode: PM / Architect / Dual) with Mode-Aware /loop Cycles]]"
      - "[[refine-triggers-not-revoke-permissions-when-fixing-overzealous-rules|Lesson — When fixing overzealous rules: refine the TRIGGER, don't revoke the operator-granted PERMISSION]]"
  - verb: FEEDS INTO
    targets:
      - "[[src-2026-05-05-modes-are-for-doing-work-not-just-cycle-surveys|Synthesis — Operator Directive (2026-05-05): Modes Are for DOING Work, Not Just Cycle Surveys]]"
---

# Synthesis — Operator Directive (2026-05-05): Loop/Cron Auto-Management Policy + Blocker Tools + Bulletproof MVP

## Summary

This raw note logs one of the densest sacrosanct operator directives of the 2026-05-05 readiness arc, captured verbatim mid-session during the thorough-review / bulletproof-MVP work. It grants a **conditional permission**, defines its **governance**, mandates a **scenario taxonomy**, names a **tool surface**, and sets the **goal-state** — in a single message:

> "btw when its really logical to remove or even possibly update a loop/cron you can but it has to be probably bound to some hard ruling about that it has to make sense in the context and be relative for example to being completely blocked and not even being able to advance some WIKI LLM PM or Spec or Docs data or whatever relevant. ... lets continue till this feel like a proper bulletproof MVP"

The note's decomposition extracts twelve distinct clauses (A–L):

**A — Autonomous loop/cron management permission.** The agent MAY remove or update a loop/cron when "really logical" — a granted permission, not a standing directive to cancel.

**B — Hard ruling required.** The permission is bound to a documented hard rule: the cancellation must make sense in context and be relative (example given: "completely blocked and not even being able to advance some WIKI LLM PM or Spec or Docs data or whatever relevant").

**C — Enforcement hooks, opt-in.** Hooks can strengthen the rule; they are a "voluntered opt in at the install" — a future feature, not a current build order.

**D — Asymmetry.** "obviously some loops make no sense to be cancelled as much as they might have other reason to come to and end themselves or not" — some loops are non-cancellable by the agent; some have natural self-terminating end conditions; others end by operator decision or time.

**E — Multi-scenario evaluation.** "I used the completely blocked example but that's just one example" — the rule must be designed over a scenario taxonomy, not a single case.

**F — Mode-dependent.** Cancellation evaluation varies by mode (PM Scrum Master / DevOps Architect / Dual Expert): PM cancels when blockers resolved and no work in flight; Architect when the implementation milestone is done; Dual when both lenses report idle.

**G — Lifecycle transitions.** Concrete scenario examples: epic-to-epic, milestone-to-milestone, resolving-blockers-to-spec-to-work phase shifts, `ready_to_work` 0%→100%, `work_progress` 0→100.

**H — Methodology config governs.** "we have methodology config for this kind of stuff" — lifecycle awareness must be sourced from the methodology engine (`methodology.yaml` stage gates + transitions), not invented per-project.

**I — Second brain teaches harnessing.** "the second-brain is supposed to teach us to use it and even augment our harnessing with it and adapt it to our needs. some even copy the whole base." Three adoption postures: teach-and-adapt via project overlays, or full adoption by copying the base.

**J — Blocker-operations tools.** A tool surface to be identified and properly developed: **add** a blocker, **look at** a blocker, **operate on** a blocker (status, priority, downstream effects, resolution) — the note's action plan maps these to `tools.blockers add/get/update/resolve` plus composing slash commands.

**K — Don't get sidetracked.** The directive is complementary to the in-flight work: "I am adding information but I do not want you to get sidetracked either. continue and also process this as it complementary and related."

**L — Bulletproof-MVP goal-state.** "lets continue till this feel like a proper bulletproof MVP" — the arc's completion criterion is a felt quality bar, not a checklist; do not declare done prematurely.

The note's **no-conflate guard** preserves the interpretive boundaries: "you can" is permission-not-directive; opt-in hooks are future-not-now; the tools clause is MVP-scope-not-exhaustive; and the bulletproof-MVP clause means continue, don't stop early.

## Key Insights

### 1. Permission-with-hard-ruling is the operator's signature governance shape

The directive neither grants free rein nor forbids autonomous loop management: it grants the permission and binds it to a context-sense hard rule with install-time opt-in enforcement. This shape recurs across the corpus (see the refine-triggers lesson: fix the over-firing TRIGGER, never revoke the PERMISSION) — the synthesis-relevant invariant is that operator-granted permissions are sacrosanct even when a specific exercise of them misfires.

### 2. The scenario taxonomy is lifecycle-state-driven, not failure-driven

The operator's examples are mostly *transitions* (epic→epic, milestone→milestone, progress 0→100), not failures — "completely blocked" is explicitly "just one example." A loop-lifecycle rule designed only around blocked-state cancellation would miss the majority of the intended scenarios: healthy loops reaching natural end conditions must also be recognized. This is why the sourced-from-methodology-config clause (H) matters: the transition vocabulary already exists in the stage-gate model.

### 3. Mode-dependence ties loop governance to the modes architecture

The same directive that governs loop cancellation also declares it mode-dependent — connecting the loop-lifecycle question to the three-mode pattern (each mode's `/cycle` has its own idle/termination semantics). The two 2026-05-05 directives (this one and modes-are-for-doing-work) are complementary halves: modes define what the agent does between cycles; loop lifecycle defines when the cycle engine itself stops.

### 4. The second-brain-as-teacher principle generalizes harnessing

Clause I is a standing architecture principle for the ecosystem: the second brain does not just store knowledge, it *teaches* projects how to harness themselves — adopt wholesale (copy the base) or adapt via overlays. Any project-side harnessing augmentation should cite the brain source it derives from, keeping the teaching relationship observable.

### 5. Tool-surface growth is directed at MVP scope

The blocker-operations clause (J) is a directive to identify AND develop tools — but the no-conflate guard pins it at MVP scope. The action plan's mapping (tools.blockers subcommands + composing slash commands per the "command can use tools" pattern) is the concrete instantiation; the exhaustive surface is explicitly not required now.

## Relationships

- **RELATES TO** [[cron-loop-management-pattern-self-governance-and-forward-anchored-stop-conditions|Cron-Loop Management Pattern — Self-Governance and Forward-Anchored Stop Conditions]] — the pattern is the later codification of loop self-governance; this directive is the originating permission + hard-ruling mandate the pattern operates within.
- **RELATES TO** [[agent-modes-three-mode-pattern-with-mode-aware-loop-cycles|Pattern — Agent Modes (Three-Mode: PM / Architect / Dual) with Mode-Aware /loop Cycles]] — clause F makes loop-cancellation evaluation mode-dependent; the modes pattern supplies the per-mode cycle semantics.
- **RELATES TO** [[refine-triggers-not-revoke-permissions-when-fixing-overzealous-rules|Lesson — When fixing overzealous rules: refine the TRIGGER, don't revoke the operator-granted PERMISSION]] — that lesson's sources point at this very directive file; the lesson is the correction pattern for over-firing exercises of the permission granted here.
- **FEEDS INTO** [[src-2026-05-05-modes-are-for-doing-work-not-just-cycle-surveys|Synthesis — Operator Directive (2026-05-05): Modes Are for DOING Work, Not Just Cycle Surveys]] — same-day, same readiness arc: the work-between-cycles doctrine and the loop-lifecycle policy jointly define autonomous operation semantics.

---

*Synthesized 2026-12-19 from `raw/notes/2026-05-05-loop-cron-lifecycle-policy-blockers-tools-and-bulletproof-mvp-directive.md` (118 lines), read in full. Source-synthesis only — no maturity promotion; lesson/pattern/decision promotion belongs to human review.*