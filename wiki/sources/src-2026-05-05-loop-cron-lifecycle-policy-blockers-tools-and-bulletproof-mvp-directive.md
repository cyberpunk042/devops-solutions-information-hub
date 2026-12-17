---
title: "2026-05-05 — Operator directive: loop/cron auto-management policy + lifecycle scenarios + blocker-operations tools + bulletproof MVP target"
type: source-synthesis
domain: cross-domain
status: synthesized
confidence: high
created: 2026-05-05
updated: 2026-12-15
sources:
  - id: operator-directive-2026-05-05-loop-lifecycle-and-blocker-tools
    type: directive
    title: "Operator directive: loop/cron lifecycle + blockers tools + bulletproof MVP"
    file: raw/notes/2026-05-05-loop-cron-lifecycle-policy-blockers-tools-and-bulletproof-mvp-directive.md
tags: [note, operator-directive, sacrosanct, verbatim, loop-cron-lifecycle, auto-management, hard-ruling, mode-aware, blockers-tools, bulletproof-mvp, methodology-harnessing, second-brain-teaching]
---

# 2026-05-05 — Loop/Cron lifecycle + blocker-operations + bulletproof MVP

## Summary

Operator directive establishes permission for autonomous loop/cron lifecycle management under strict hard rules, defines blocker-operations tooling requirements, and sets bulletproof MVP as the target state. Key elements: (1) agents may autonomously stop/update loops ONLY when context-logical per documented hard ruling; (2) hooks may be optionally installed at deploy time to enforce/validate rules; (3) loop termination depends on scenario and mode (PM/Architect/Dual); (4) blocker tools need `add`, `get`, `update`, `resolve` commands; (5) synthesis is complementary to in-flight thorough review work.

## Key Insights

| Insight | Description |
|---------|-------------|
| Autonomy boundary | Agent may stop/update loops ONLY when context-logical per documented hard ruling |
| Hooks opt-in | Hooks are future feature, not current directive — opt-in at install time |
| Mode dependency | PM/Architect/Dual modes evaluate cancellation differently with distinct termination triggers |
| Lifecycle transitions | Epic→Epic, milestone→milestone, phase shifts, readiness transitions (0%→100%) |
| Methodology source | Lifecycle awareness must be sourced from `/root/wiki/config/methodology.yaml` |
| Blocker tooling | Need `add`, `get`, `update`, `resolve` subcommands on `tools.blockers` |
| Complementary work | This directive layers on top of thorough review + bulletproof MVP, not replaces it |

## Relationships

- [[src-2026-05-05-rules-files-and-ccstatusline-module-directive]] — related directive on rules files and ccstatusline module
- [[src-2026-05-06-ollama-cloud-top-tier-slow-empirical-observation-and-subscription-vs-per-token-tradeoff]] — related directive on subscription models
- [[src-2026-05-08-auto-compact-detection-failure-and-auto-compact-must-be-disabled-priority]] — related directive on auto-compact detection
- [[src-2026-05-09-operator-correction-turn-6-profiles-plural-per-project-each-is-one-focused-assistant-job-continuous-research-ingestion-synthesis-stop-conflating]] — related directive on profiles and assistant jobs
- [[methodology]] — methodology config governs loop lifecycle scenarios and transitions
- [[blockers]] — blocker tools are a required extension per directive

## Verbatim

> "btw when its really logical to remove or even possibly update a loop/cron you can but it has to be probably bound to some hard ruling about that it has to make sense in the context and be relative for example to being completely blocked and not even being able to advance some WIKI LLM PM or Spec or Docs data or whatever relevant. obviously we can even add hooks to strenghtens this and it can be a voluntered opt in at the install for the hooks. obviously some loops make no sense to be cancelled as much as they might have other reason to come to and end themselves or not. I used the completely blocked example but that's just one example, we can properly evaluate and think through the scenarios and how it might vary depending on the modes too. another light example is passing from one Epic to the next or one milestone to the next or shifting from resolving blockers or from spec to work and etc... from ready_to_work on 0% to 100% or from work_progress 0 to 100 and so on. we have methodology config for this kind of stuff for example. the second-brain is supposed to teach us to use it and even augment our harnessing with it and adapt it to our needs. some even copy the whole base. (adding to the blocking or looking at it or doing operatoin on it are also the kind of things that can become highly useful tools. all those tools needs to be identified and properly developped.... (like right now there are also moment I am adding information but I do not want you to get sidetracked either. continue and also process this as it complementary and related) lets continue till this feel like a proper bulletproof MVP"

## Synthesis

### A — Loop/Cron Autonomous Management Permission

Permission granted: agent MAY autonomously stop or update a loop/cron.

**Hard ruling required:** The decision must be context-logical and documented. Example: "completely blocked and not even being able to advance some WIKI LLM PM or Spec or Docs data or whatever relevant."

**Not all loops are cancellable:** Some loops should NEVER be cancelled by an agent; some loops have NATURAL end conditions (self-terminating); some have OTHER reasons to end (operator decision, time-based).

### B — Hooks to Strengthen

Hooks may be added to enforce/validate the rule before allowing cancellation.

> "obviously we can even add hooks to strenghtens this and it can be a voluntered opt in at the install for the hooks"

This is a **future feature**, not current directive to build.

### C — Mode-Dependent Scenarios

Different modes (PM Scrum Master / DevOps Architect / Dual Expert) evaluate cancellation differently:

| Mode | Termination scenario |
|------|---------------------|
| PM | All blockers resolved + no work in flight |
| Architect | Current implementation milestone done |
| Dual | Both lenses report idle |

### D — Lifecycle Transitions

Operator names several transitions where autopilot may pause/restart:

- passing from one Epic to the next (epic completion)
- one milestone to the next (milestone close)
- shifting from resolving blockers to spec → work (phase shift)
- `ready_to_work` 0% → 100% (readiness transition)
- `work_progress` 0 → 100 (progress transition)

### E — Methodology Config Governs This

> "we have methodology config for this kind of stuff for example"

The methodology engine (`/root/wiki/config/methodology.yaml`) defines stage gates and transitions. Lifecycle awareness should be sourced from methodology config, not invented.

### F — Second Brain Teaches Harnessing

> "the second-brain is supposed to teach us to use it and even augment our harnessing with it and adapt it to our needs. some even copy the whole base."

- Second brain provides methodology + teaching pattern
- Project augments via project-specific overlays
- Some projects copy the whole base (fully adopt); others adapt selectively

### G — Tools for Blocker Operations

Tool surface for blockers needs to grow:

| Command | Description |
|---------|-------------|
| `tools.blockers add B### --title ... --priority ... --context ...` | Add a blocker |
| `tools.blockers get B###` | Look at a blocker |
| `tools.blockers update` | Update status/priority |
| `tools.blockers resolve` | Mark resolved |

> "(adding to the blocking or looking at it or doing operatoin on it are also the kind of things that can become highly useful tools. all those tools needs to be identified and properly developped..."

### H — Don't Sidetrack

> "like right now there are also moment I am adding information but I do not want you to get sidetracked either. continue and also process this as it complementary and related"

This directive is **COMPLEMENTARY** to in-flight thorough review + bulletproof MVP work. Don't lose the main thread; integrate as related extension.

### I — Bulletproof MVP Target

> "lets continue till this feel like a proper bulletproof MVP"

Goal-state: **bulletproof MVP**

## Action Plan

1. Log this directive verbatim — done (this file).
2. Author rule file `/root/.claude/rules/loop-cron-lifecycle.md` defining hard ruling for autonomous cancellation/update + scenario taxonomy + mode-dependent evaluation.
3. Extend `tools.blockers` with subcommands: `add`, `get`, `update`, `resolve` (in addition to existing list/check).
4. Author `/blocker-add`, `/blocker-update`, `/blocker-resolve` slash commands composing the tools (per "command can use tools" pattern).
5. Update mode brain pieces (pm-scrum-master, devops-architect, dual-expert) to declare per-mode loop-lifecycle scenarios — when each mode's `/cycle` autopilot would self-terminate or pause.
6. Identify remaining bulletproof-MVP gaps; capture in `blockers.md` F-items or address inline.

## No-Conflate Guards

- "you can" (autonomously remove/update loops) = **permission**, not directive — the agent USES this when context-logical, not always.
- "voluntered opt in at the install for the hooks" = **future feature**, NOT current directive to build.
- "all those tools needs to be identified and properly developped" = directive to identify + develop, but at MVP scope (not exhaustive).
- "this directive is complementary" = layer on top of thorough review, don't displace it.
- "lets continue till this feel like a proper bulletproof MVP" = continue, don't declare done prematurely.
