---
title: "Ground-truth probe 2026-12-27 (hub-evolve) — Decision: Stage-Gate Operational Decisions vs live carriers: the one-commit-per-stage + stage-vocabulary protocol carrier is LIVE in .claude/rules/methodology.md and matches methodology.yaml; max_stage_retries=2 + valid_promotions are live config; the decision's 'lint extension comparing artifacts paths against filesystem' was never built; no code enforces simple-average readiness propagation or epic review ceiling"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-27
updated: 2026-12-27
authorship_note: "agent-authored evidence log by unattended evolution agent (lane 1 stale-knowledge refresh); read-only probes, no wiki/sovereign-os mutation beyond this log + banner"
sources:
  - id: probe-rules-methodology-2026-12-27
    type: observation
    file: ".claude/rules/methodology.md"
    description: "Live read 2026-12-27: the rules file carries the protocol carrier verbatim — 'One commit per stage. Don't advance without the stage's quality gate passing.' and \"'Continue' = advance within CURRENT stage. NEVER skip ahead.\" The task-type→model table maps the same stage sequences as methodology.yaml (bug-fix document→implement→test; documentation document-only; project-lifecycle SFIF scaffold→foundation→infrastructure→features), plus the quality-tier ladder (Skyscraper 'full process, every stage, every gate, every artifact') and the config map table ('9 models, 5 stages, ALLOWED/FORBIDDEN, gates, end conditions, modes'). So decision 1's mechanism (CLAUDE.md/rules MUST-MUST-NOT + one-commit-per-stage, 'the audit trail is the git log') has a LIVE, current carrier — unlike the OpenArms-repo-only framing, the convention was re-homed into the hub's own .claude/rules/ and session-start.sh hook ('9 models, 5 stages' pointer lines)."
  - id: probe-methodology-yaml-2026-12-27
    type: observation
    file: "wiki/config/methodology.yaml (defaults:, conditional_runtime: blocks)"
    description: "Live read 2026-12-27: defaults: carries max_stage_retries: 2 — the exact retry budget the decision page's discovery-task answer ('Return to Design stage. Max 2 retries applies') relies on. conditional_runtime.valid_promotions encodes the promotion graph (documentation→[research,feature-development], research→[feature-development,refactor], etc.) with promotion_rules preserving completed stages; the model-selection premise (bug-fix has no design stage, research capped at readiness 50) matches the page's stage vocabulary. readiness_range bands 0-25/25-50/50-80/80-95/95-100 on the 5 universal stages unchanged."
  - id: probe-artifacts-lint-2026-12-27
    type: observation
    file: "tools/ (lint.py, validate.py, gateway.py, evolve.py)"
    description: "Live grep 2026-12-27: the decision's named future tool — 'A lint extension that compares artifacts paths against the filesystem would catch this automatically' — DOES NOT EXIST. Zero filesystem-artifact-existence checks in tools/lint.py or tools/validate.py; gateway.py query --stage serves allowed/forbidden/gate metadata from methodology.yaml but does not verify artifact files on disk. Partial carrier only: tools/validate.py warns 'Backlog page has readiness=N but stages_completed is empty or missing' — a frontmatter-consistency check, NOT the artifacts-vs-filesystem check the decision specified. So 'readiness is computed, not self-reported' is honored at the metadata-consistency level and aspirational at the filesystem level (declarations-aspirational pattern)."
  - id: probe-review-ceiling-2026-12-27
    type: observation
    file: "wiki/domains/devops/backlog-hierarchy-rules.md + tools/cross_project_task.py"
    description: "Live read 2026-12-27: the epic-review decision ('agent sets to review, logs what was done, stops') is documented as doctrine in the source page ('Status ceiling = review (never automatically moved to done); human confirmation required') and the semi-autonomous mode in methodology.yaml sets human_review: true — but no code implements the ceiling: cross_project_task.py manages parent_epic wiring only, and no tool computes a module/epic readiness average or blocks done-status. Simple-average-no-weighting: methodology.yaml mentions 'weighted average' ONLY in the nested-composition propagation note (inner→outer readiness); the flat simple-average rule for modules/epics has no code carrier in any tools/ file — doctrine-only."
  - id: probe-retroactive-2026-12-27
    type: observation
    file: "wiki/ + tools/ (grep retroactive)"
    description: "Live grep 2026-12-27: the '(retroactive — created after implementation)' marking convention appears nowhere in methodology.yaml, .claude/rules/, or templates; hits are only in historical wiki/log/ narrative pages. The retroactive-staging decision stands as guidance but has no enforcing or conventionalized carrier — an agent following only the live config would never know to mark post-hoc artifacts."
tags: [evidence-log, ground-truth, stage-gate, readiness, one-commit-per-stage, retroactive, epic-review, "2026-12-27", evolution-agent]
---

# Ground-truth probe — Stage-Gate Operational Decisions vs live carriers (2026-12-27)

## Summary

Read-only probe supporting the 2026-12-27 layered refresh of
[[stage-gate-operational-decisions|Decision — Stage-Gate Operational Decisions]]
(frozen `updated: 2026-04-13`, empty `sources:`), flagged by `pipeline evolve
--stale` this run as the next stale evolved decision page (sources 'Stage-Gate
Methodology', 'Task Lifecycle Stage-Gating', 'Backlog Hierarchy Rules' all
updated 2026-12-22/23). Eleven operational decisions; verified which have live
carriers eight-plus months later.

## Findings

1. **Protocol carrier is LIVE and re-homed.** Decision 1's mechanism —
   CLAUDE.md MUST/MUST NOT + one-commit-per-stage — now lives in the hub's own
   `.claude/rules/methodology.md` ('One commit per stage. Don't advance without
   the stage's quality gate passing.' / "'Continue' = advance within CURRENT
   stage. NEVER skip ahead."), pointed at by the session-start hook. The
   April-era OpenArms repo attribution is historical (origin project deprecated
   2026-12-21, operator directive verbatim sacrosanct), but the convention
   itself survived migration into this hub.

2. **Stage vocabulary + retry budget match config exactly.** methodology.yaml
   carries the same 5 stages / 9 models, per-type stage sequences (bug-fix has
   no design stage), readiness bands, and `defaults: max_stage_retries: 2` —
   the numeric anchor of the discovery-task decision. `valid_promotions`
   encodes the promotion graph the page's discovery/split answer presumes.

3. **The artifacts-vs-filesystem lint extension was never built.** Decision 2's
   "readiness is computed, not self-reported" named a concrete tool
   (lint comparing `artifacts` paths against disk). It does not exist in any
   tools/ file. Closest live partial: validate.py's readiness/stages_completed
   frontmatter-consistency warning. Classified declarations-aspirational —
   same verdict class as the 2026-12-27 execution-mode and stage-extension
   probes.

4. **Epic review ceiling + simple-average readiness are doctrine-only.** The
   `review` status ceiling and human-confirmation rule are documented in the
   source page and echoed by methodology.yaml's `human_review: true` semi-
   autonomous mode, but no code enforces the ceiling or computes average
   readiness; cross_project_task.py only wires parent_epic. "Weighted average"
   appears in config ONLY for nested composition — the flat simple-average
   decision is convention, not infrastructure.

5. **Retroactive-staging marking convention has no carrier.** The
   `(retroactive — created after implementation)` annotation is absent from
   config, rules, and templates; hits only in historical logs.

## Verdict

Decisions stand; drift is split between a SUCCESS case (decision 1's protocol
carrier migrated and is live) and the hub's recurring declarations-aspirational
pattern (decisions 2-5's enforcing tooling — artifacts lint, readiness
computation, review ceiling, retroactive marking — never built). Building any
of them is new-lane work (backlog), not a refresh-lane action; the artifacts-
vs-filesystem lint extension is the single highest-leverage candidate because
it would give every other readiness claim an automatic honesty check.