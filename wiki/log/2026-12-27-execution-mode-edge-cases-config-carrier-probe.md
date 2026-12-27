---
title: "Ground-truth probe 2026-12-27 (hub-evolve) — Decision: Execution Mode Edge Cases vs live wiki/config carrier: methodology.yaml carries 7 modes / 5 end-conditions; the decision page's four conventions (full-autonomous mode, skip_gates, bug-task-on-failed-gate, cost-limit-mid-stage) have NO live config carrier"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-27
updated: 2026-12-27
authorship_note: "agent-authored evidence log by unattended evolution agent (lane 1 stale-knowledge refresh); read-only probes, no wiki/sovereign-os mutation beyond this log + banner"
sources:
  - id: probe-methodology-yaml-2026-12-27
    type: observation
    file: "wiki/config/methodology.yaml (modes:, end_conditions:, defaults: blocks)"
    description: "Live read 2026-12-27: the modes: block defines exactly 7 named modes — autonomous, semi-autonomous, document-only, design-only, scaffold-only, plan (alias for design-only), custom. The end_conditions: block defines 5 — backlog-empty, stage-reached, task-count, time-limit, cost-limit. defaults: mode autonomous / end_condition backlog-empty / quality_tier skyscraper / max_stage_retries 2. A repo-wide grep for 'full-autonomous', 'review-only', 'single-task', 'plan-only', and 'skip_gates' across wiki/config/ (methodology.yaml, methodology-profiles/*.yaml, sdlc-profiles/*.yaml) returns ZERO hits — none of these names exists in any live config carrier."
  - id: probe-decision-page-2026-12-27
    type: observation
    file: "wiki/decisions/02_validated/methodology/execution-mode-edge-cases.md"
    description: "The decision page (updated 2026-04-13, sources: [] in frontmatter) resolves 5 open questions: (1) failed quality gate → create bug task + parent blocked; (2) cost limit mid-stage → finish stage then stop; (3) document-skip stays type-based under 'full-autonomous' (named in the text as a mode); (4) N/A gates declared via frontmatter 'skip_gates: [types_compile]'; (5) completion logs = YAML frontmatter + prose body. Only #2 and #5 have any carrier in live config (cost-limit end condition exists in methodology.yaml; the page-schema convention is hub-wide practice). #1/#3/#4 are conventions with no enforcing carrier."
  - id: probe-execution-modes-page-2026-12-27
    type: observation
    file: "wiki/domains/devops/execution-modes-and-end-conditions.md"
    description: "Source page (updated 2026-12-22, OpenArms-deprecation provenance banner already layered) presents an 8-mode reference card (autonomous, full-autonomous, semi-autonomous, document-only, plan-only, review-only, single-task, custom) + 5 end conditions. Four of the eight card modes (full-autonomous, plan-only, review-only, single-task) do not match the live methodology.yaml set (which has design-only + scaffold-only instead, and 'plan' as an alias rather than 'plan-only'). The card is April-era OpenArms taxonomy retained as historical record per the existing banner."
tags: [evidence-log, ground-truth, execution-modes, edge-cases, methodology-yaml, config-carrier, "2026-12-27", evolution-agent]
---

# Ground-truth probe — Execution Mode Edge Cases vs live config carrier (2026-12-27)

## Summary

Read-only probe supporting the 2026-12-27 layered refresh of
[[execution-mode-edge-cases|Decision — Execution Mode Edge Cases]] (frozen
`updated: 2026-04-13`, empty `sources:`), flagged by
`pipeline evolve --stale` this run (sources 'Execution Modes and End
Conditions' 2026-12-22, 'Stage-Gate Methodology' 2026-12-22, 'Task Type
Artifact Matrix' 2026-12-22 all moved). The decision's interpretive logic is
unchanged and still sound; what needed verification is whether its five
resolved conventions have live carriers in the wiki's own config layer.

## Findings

1. **Live config carries 7 modes, not 8-and-different.**
   `wiki/config/methodology.yaml` `modes:` defines: autonomous,
   semi-autonomous, document-only, design-only, scaffold-only, plan (alias),
   custom. The decision page and its source page name `full-autonomous`,
   `plan-only`, `review-only`, `single-task` — none of which exist in any
   live config file (grep across `wiki/config/` returns zero hits). The
   April-era mode taxonomy survives only in prose (the source page's
   reference card, retained under its 2026-12-22 OpenArms-deprecation
   banner).

2. **End conditions: carrier matches.** methodology.yaml `end_conditions:`
   defines the same 5 the decision relies on (backlog-empty, stage-reached,
   task-count, time-limit, cost-limit); `defaults:` pins mode autonomous /
   end_condition backlog-empty / max_stage_retries 2 — the same retry budget
   the decision's "failed gate after max retries (default 2)" cites. Decision
   #2 (cost limit mid-stage → finish stage then stop) is at least anchored in
   a real config parameter, though no executor enforces the finish-then-stop
   behavior in-repo.

3. **Three of five decisions have NO enforcing carrier.** The bug-task-on-
   failed-gate pattern, the `skip_gates: [...]` frontmatter convention, and
   the type-based document-skip rule are all declared in the decision but
   appear in no config schema (wiki-schema.yaml knows `blocked_by` but not
   `skip_gates`) and no tool in `tools/` reads them. They remain
   convention-level doctrine — exactly the "declarations are aspirational
   until infrastructure verifies them" pattern the hub has logged repeatedly.

4. **No executor exists in this vault to arbitrate.** Per the 2026-12-22
   provenance banner on the source page, the origin project (OpenArms) is
   deprecated ("an old idea no longer needed", operator 2026-12-21, verbatim
   sacrosanct). The hub's own live execution surface is the scheduled
   agents (hub-evolve/hub-research cron lanes) + operator commands, which do
   not consume methodology.yaml modes at runtime.

## Verdict

The decision's reasoning stands; its mode NAMES are historical. Any future
harness that adopts these conventions must either add `full-autonomous` +
`skip_gates` to methodology.yaml/wiki-schema.yaml or re-express the
conventions against the 7-mode live set — that is an operator-review item,
not a lane action (this lane does not reverse or promote decisions).