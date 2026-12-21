---
title: "Synthesis — Operator Directive (2026-05-16): \"Proceed With Everything, GO\" — All Four RGP First-Real-Install Gates Authorized in Dependency Order"
aliases:
  - "Synthesis — Proceed With Everything GO Directive"
  - "Operator Directive — RGP Install GO (2026-05-16)"
type: source-synthesis
domain: cross-domain
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-20
updated: 2026-12-20
sources:
  - id: operator-directive-2026-05-16-proceed-with-everything-go
    type: directive
    file: raw/notes/2026-05-16-operator-directive-proceed-with-everything-go-rgp-install.md
    title: "Operator directive — 2026-05-16 — GO: proceed with all gates A/B/C/D for root-ghostproxy-rollout first real install"
    description: "Sacrosanct verbatim operator authorization ('Proceed with everything, GO') answering the agent's 4-gate status update: A = v5 systemPromptOverride activation, B = Opus 1M context via Path G, C = gateway nvm-Node concern, D = INSTALL: GO operator signal. The raw note records the dependency-driven execution order (gateway first, then 1M config, then agent re-registration, then the worker-readable GO marker, then first-fire bootstrap, then verification), five acceptance criteria (6/6 cron jobs, Ctx 1M not 195k, bootstrap planning artifact picking T014, no deletions to root-ghostproxy or wiki under R20 sacrosanct hold), and five acknowledged risks (Anthropic beta-flag string, Node >=22 for gateway install --force, agents-delete blast radius, v3 sessions-history loss, ~2x cost of 1M context)."
    ingested: 2026-05-16
tags:
  - operator-directive
  - sacrosanct
  - verbatim
  - root-ghostproxy
  - rgp-rollout
  - install-go
  - gate-a-v5-systemprompt
  - gate-b-opus-1m
  - gate-c-gateway
  - gate-d-operator-signal
  - dependency-ordered-execution
  - acceptance-criteria
  - risk-acknowledgment
  - openclaw
  - source-synthesis
relationships:
  - verb: RELATES TO
    targets:
      - "[[src-2026-05-16-operator-directive-rgp-profile-is-symptom-fix-the-actual-project-100-plus-issues|Synthesis — Operator Directive (2026-05-16): RGP Profile Is Symptom, Not Deliverable — Fix the Actual root-ghostproxy Project Based on the 100+ Reported Issues]]"
      - "[[src-2026-05-16-operator-directive-rgp-worker-quality-bar-sdd-tdd-sfif-augment-not-rewrite|Synthesis — Operator Directive (2026-05-16): RGP Worker Quality Bar — Respect the Second-Brain, SDD+TDD, SFIF, Augment-Not-Rewrite, Super-Strong Before Launch]]"
      - "[[src-2026-05-16-operator-correction-cross-project-target-new-workspace-mode|Synthesis — Operator Correction (2026-05-16): cross_project_target IS a New Workspace Mode — Do Not Minimize the Task]]"
      - "[[src-2026-05-17-operator-recalibration-output-governance-boundary-is-execution-not-recommendation|Synthesis — Operator Recalibration (2026-05-17): The Operator-Territory Boundary Is Execution, Not Recommendation]]"
  - verb: FEEDS INTO
    targets:
      - "[[cascade-candidate-root-ghostproxy-rollout-resequence-after-operator-correction-rgp-really-bad-2026-05-16|Cascade candidate — RGP rollout re-sequence after operator correction (RGP 'really bad', CR 'wasn't that bad')]]"
---

# Synthesis — Operator Directive (2026-05-16): "Proceed With Everything, GO"

## Summary

This synthesis covers the sacrosanct verbatim operator authorization of 2026-05-16: in direct response to an agent status update enumerating four outstanding gates for the first real install of the `root-ghostproxy-rollout` agent (A — v5 systemPromptOverride activation; B — Opus 1M context via Path G; C — the gateway nvm-Node concern; D — the INSTALL: GO operator signal), the operator replied **"Proceed with everything, GO"**, authorizing all four at once. The raw note is the execution record that follows: a dependency-driven plan (gateway infrastructure before agent re-registration; config before prompt; the worker-readable GO marker written before the install command so the worker sees it on first fire), five explicit acceptance criteria, and five acknowledged risks with best-faith fallbacks. It is one of several same-day directives in the RGP arc and, unlike its siblings, it is a green-light artifact rather than a correction.

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |---|---|
> | Source | `raw/notes/2026-05-16-operator-directive-proceed-with-everything-go-rgp-install.md` |
> | Type | Operator directive (verbatim, sacrosanct) + agent execution plan |
> | Date | 2026-05-16 |
> | Arc | root-ghostproxy-rollout first real install (OpenClaw agent registration) |
> | Verbatim | "Proceed with everything, GO" |

## Key Insights

> [!tip] A two-word authorization, deliberately structured into a full execution contract
> The operator's entire input is four words. Everything else in the note is the agent's obligation to convert that authorization into a safe, ordered, verifiable plan: dependency-driven execution order, binary acceptance criteria, and per-risk fallbacks. This is the "prepare questions and pre-answers before presenting them" work style the operator has repeatedly mandated — the GO is cheap; the plan around it is the deliverable.

- **Execution order is dependency-driven, not gate-labeled.** The four gates are not executed A→B→C→D; they are re-sequenced by dependency: C (gateway `openclaw gateway install --force`) first because it affects all agents and must be stable before re-registration; then B (patch `~/.openclaw/openclaw.json` with the `anthropic-beta: context-1m-2025-08-07` header entry and `contextWindow: 1000000`, and switch the primary model to `anthropic/claude-opus-4-7[1m]`); then A (delete the stale v3 agent registration, re-install with the v5 worker prompt); then D (write the `INSTALL: GO` marker into `.assistant/_state/root-ghostproxy-rollout-operator-directives.md` BEFORE the install command so the worker reads it on first fire).

- **Acceptance criteria are binary and observable.** 6/6 cron jobs registered + v5 registration + gateway active; `openclaw models list` shows Ctx 1M (NOT 195k); the bootstrap first-fire produces a planning artifact in the inbox (`_state/root-ghostproxy-rollout-inbox.md`) — with the specific expectation, from Pre-Launch Dry-Run #1, that it would pick task T014; and two R20 sacrosanct holds: no deletions to `/home/jfortin/root-ghostproxy/` and no deletions to wiki/ or .assistant/ tracked files.

- **Risks were named with fallbacks, not hidden.** (1) The Anthropic beta-flag string would be verified against the second-brain corpus before applying, with `[NEEDS OPERATOR REVIEW]` as the honest-failure path if absent. (2) If system Node >=22/24 is not on PATH (vs nvm-managed), Gate C defers with a documented workaround rather than installing Node (declared out of scope). (3) `openclaw agents delete` blast radius is bounded to the agent's isolated workspace (OpenClaw scratch), explicitly NOT the cross-project target. (4) Loss of today's v3 fire sessions (which surfaced Q97) is accepted because the artifact survives in `wiki/backlog/operator-decision-queue.md`. (5) The ~2× cost of 1M context was operator-acknowledged by "everything GO".

- **The 1M-context move is config-level, not model-swap.** Opus 1M arrives as a provider-model entry with an `anthropic-beta` header plus a `[1m]` alias on the same `claude-opus-4-7` model — the cheapest possible way to test whether the beta flag is accepted, with the Ctx-1M-vs-195k check in the acceptance criteria as the empirical gate.

## Deep Analysis

### Where this sits in the 2026-05-16 RGP arc

The same day produced three other RGP directives, all synthesized in this vault: the "profile is symptom — fix the actual project" re-frame, the worker quality bar (SDD+TDD, SFIF, augment-not-rewrite, super-strong-before-launch), and the cross-project-target-mode correction. The raw note for this GO directive carries no timestamp beyond the date, so this synthesis does not assert its position in that day's sequence; what it does show is the same agent working style the corrections demanded — a written dependency order, explicit safety bounds (R20 holds), and empirical acceptance checks — applied to an authorization rather than a reprimand.

> [!warning] The note records a plan, not a verified outcome
> The raw note ends "Logged. Executing in dependency order." — it captures the authorization and the plan. Whether the install actually reached 6/6 cron jobs, whether Anthropic accepted the beta flag, and whether the first-fire bootstrap picked T014 are NOT recorded here. This synthesis preserves the plan as stated rather than asserting the install succeeded.

### The pattern worth keeping

The structure — verbatim authorization → dependency-ordered steps → binary acceptance criteria → per-risk fallback → sacrosanct no-delete holds — is a reusable template for any operator-authorized mutation on this host. It converts a two-word GO into an auditable contract, which is exactly the "structural enforcement over documentation" discipline the vault's own lessons demand: the authorization is safe because the plan around it is written, ordered, and checkable.

## Relationships

- RELATES TO: [[src-2026-05-16-operator-directive-rgp-profile-is-symptom-fix-the-actual-project-100-plus-issues|Synthesis — RGP Profile Is Symptom Directive]] — same-day sibling; the GO authorizes the rollout install that the symptom re-frame questions the value of
- RELATES TO: [[src-2026-05-16-operator-directive-rgp-worker-quality-bar-sdd-tdd-sfif-augment-not-rewrite|Synthesis — RGP Worker Quality Bar Directive]] — the quality bar the installed v5 worker is expected to meet ("super-strong before launch")
- RELATES TO: [[src-2026-05-16-operator-correction-cross-project-target-new-workspace-mode|Synthesis — Cross-Project Target Correction]] — the boundary discipline (isolated workspace vs target project) that bounds the `agents delete` blast radius acknowledged here
- RELATES TO: [[src-2026-05-17-operator-recalibration-output-governance-boundary-is-execution-not-recommendation|Synthesis — Operator Recalibration (2026-05-17)]] — next-day generalization; this note is an example of execution-shaped operator governance (authorize + execute + verify)
- FEEDS INTO: [[cascade-candidate-root-ghostproxy-rollout-resequence-after-operator-correction-rgp-really-bad-2026-05-16|Cascade Candidate — RGP Rollout Resequence]] — the re-sequencing context in which the install gates were enumerated

## Backlinks

[[src-2026-05-16-operator-directive-rgp-profile-is-symptom-fix-the-actual-project-100-plus-issues|Synthesis — RGP Profile Is Symptom Directive]]
[[src-2026-05-16-operator-directive-rgp-worker-quality-bar-sdd-tdd-sfif-augment-not-rewrite|Synthesis — RGP Worker Quality Bar Directive]]
[[Synthesis — Cross-Project Target Correction]]
[[Synthesis — Operator Recalibration (2026-05-17)]]
[[Cascade Candidate — RGP Rollout Resequence]]
