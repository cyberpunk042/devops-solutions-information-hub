---
title: "Ground-truth probe 2026-12-27 (hub-evolve) — Decision: When to Use Milestone vs Epic vs Module vs Task vs live hub backlog: all 4 decisions HOLD interpretively; the 4-level hierarchy is the live board structure (3 milestones / 30+ epics / 28 modules / 37 tasks); Rule 4 upward-average propagation has NO code carrier and epic numbers are hand-set (drift measured); Rule 1/2 review-ceiling convention unexercised — 3 containers sit at status done (ceiling breach, operator review); OpenArms single-readiness model is historical (origin project deprecated 2026-12-21); tasks/ has no _index carrier"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-27
updated: 2026-12-27
authorship_note: "agent-authored evidence log by unattended evolution agent (lane 1 stale-knowledge refresh); read-only probes of wiki/backlog/ frontmatter; no mutation beyond this log + the decision-page banner"
sources:
  - id: probe-milestone-epic-hierarchy-2026-12-27
    type: observation
    file: "wiki/backlog/{milestones,epics,modules,tasks}/ frontmatter (system python3, read-only)"
    description: "Live read 2026-12-27: milestones/ = 3 files (sain-01, post-anthropic-self-autonomous-stack, second-brain-complete-system-v2-0), each with an epics: list; epics/ = 3 dirs (milestone-sain01 E100-E110, milestone-v2 E010-E024, pre-milestone E001-E012 + 5 named) = 30 epic files; modules/ = 28 eXXX-mYYY files (8 epics have modules: E007,E008,E009,E010,E011,E012,E022,E024) + 12 named-prefix modules; tasks/ = 37 TXXX files + _index.md. No 'program', 'feature', or 'subtask' level exists anywhere — Alternative 2 (7-level PMO) rejection holds."
  - id: probe-rule4-rule5-drift-2026-12-27
    type: observation
    file: "wiki/backlog/ tasks+epics frontmatter mean-computation cross-check (system python3, read-only)"
    description: "Live read 2026-12-27: Rule 4's epic_readiness = mean(child readiness) is NOT implemented — measured epic-vs-children gaps: milestone-v2/E011 epic 80/80 vs children mean 92/0 (16 tasks, 0 done); pre-milestone/E009 epic 15/0 vs 96/38; E011-routing epic 10/0 vs 92/0. Two different E011 ids exist (milestone-v2 'Standards Exemplification' vs pre-milestone 'Routing Integration AICP tiers') and task parent ids are ambiguous across them. Rule 5 status propagation also uncoded: no parent auto-moves when children complete. tools/gateway.py --backlog prints readiness/progress per item verbatim (no recomputation). The 14 methodology CJS scripts named in the 2026-04-16 implementation table belong to the OpenArms repo, not this hub — the hub has no equivalent script layer."
  - id: probe-review-ceiling-2026-12-27
    type: observation
    file: "wiki/backlog/modules/e008-m002, e010-m001, e010-m002 frontmatter"
    description: "Live read 2026-12-27: 3 MODULE-level containers carry status: done (e008-m002-k2-6-q2-gguf-download-and-verify, e010-m001-64gb-ram-install-and-verify, e010-m002-dev-sdd-mount-procedure) — Rule 2's ceiling says modules reach review only, with human confirmation for done. Either human review happened informally or the ceiling is unexercised convention; surfaced for operator review, NOT corrected by this lane (backlog state is operator-owned)."
tags: [carrier-probe, staleness, evidence-log, evolution-agent, hierarchy, milestone, epic, module, task, readiness, rule-4, rule-5, review-ceiling]
---

# Ground-truth probe 2026-12-27 — Decision: When to Use Milestone vs Epic vs Module vs Task vs live hub backlog

## Summary

All four interpretive decisions on
[[when-to-use-milestone-vs-epic-vs-module-vs-task|the decision page]] HOLD:
the 4-level hierarchy is the live hub board structure (3 milestones, 30 epics,
28 modules, 37 tasks), the rejected single-field tracking alternative is now
purely historical (OpenArms deprecated 2026-12-21), and Rules 4/5 propagation
plus the review ceiling remain advisory — with measured drift (epic numbers
hand-set vs children means; duplicate E011 ids; 3 modules at `status: done`)
surfaced as operator-review items, not lane fixes.

Read-only carrier probe supporting the layered staleness banner on
[[when-to-use-milestone-vs-epic-vs-module-vs-task|Decision — When to Use
Milestone vs Epic vs Module vs Task]]
(flagged by `pipeline evolve --stale`: page `updated: 2026-04-13`, both
derived_from sources moved 2026-12-22). Method: system python3, read-only,
no venv, 2026-12-27. Complements the 2026-12-27 sibling probes
(stage-gate, task-type-edge-cases, methodology-framework).

## 1. The 4-level hierarchy IS the live board — structure confirmed

The decision's core claim (4 levels: milestone → epic → module → task) maps
1:1 onto the hub's own live backlog:

| Level | Decision page | Live hub carrier (2026-12-27) |
|---|---|---|
| Milestone | delivery coordination | `wiki/backlog/milestones/` — 3 files, each with an `epics:` list |
| Epic | strategic container | `wiki/backlog/epics/` — 3 dirs / 30 epic files |
| Module | design boundary | `wiki/backlog/modules/` — 28 `eXXX-mYYY` files across 8 epics |
| Task | execution boundary | `wiki/backlog/tasks/` — 37 `TXXX` files |

**Alternative 2 (deep 7-level PMO hierarchy) rejection holds** — no program /
feature / subtask level exists anywhere in the board or in
`wiki/config/methodology.yaml`. The decision's own decomposition tests
("task needing its own design ⇒ module"; "epic with >5 tasks and no modules
⇒ implicit modules") remain the operative guidance and were not contradicted
by anything on the board.

## 2. Alternative 3 (single-field tracking) — historical, as expected

The page's rejected alternative describes OpenArms' single-`readiness` model.
OpenArms is deprecated per operator directive 2026-12-21 (verbatim sacrosanct,
source note in frontmatter of this decision page). The two-field model the
decision champions (`readiness` + `progress`) is in fact what the live hub
board uses — every task and module carries both fields — so the rejected
alternative is now purely historical record. No drift; the decision aged
correctly.

## 3. Rules 4/5 (upward propagation) — declared, NOT coded, drift measured

This is the one place where live ground truth diverges from the doctrine:

- **Rule 4** (`epic_readiness = mean(child readiness)`, never manual) has no
  code carrier in this hub. `tools/gateway.py query --backlog` prints stored
  frontmatter values verbatim; nothing recomputes them. Measured gaps:
  - milestone-v2/**E011** (Standards Exemplification): epic `80/80` vs
    children mean **92/0** (16 tasks, 0 done) — the epic claims progress its
    children do not have.
  - pre-milestone/**E009**: epic `15/0` vs children mean **96/38**.
  - pre-milestone/**E011** (Routing Integration): epic `10/0` vs children
    mean **92/0**.
  - An **id collision** compounds this: two distinct epics are both "E011"
    (milestone-v2 Standards Exemplification vs pre-milestone Routing
    Integration), and task `epic:` parent references are ambiguous across
    them — mean-propagation would be ill-defined even if coded.
- **Rule 5** (status flows upward automatically) is likewise convention-only;
  no orchestrator `_evaluate_parents()` equivalent exists on this host (the
  April page's carrier attribution — OpenFleet orchestrator / OpenArms agent
  post-task update — is historical).
- The 2026-04-16 "Rule Implementation Status" table in
  [[backlog-hierarchy-rules|Backlog Hierarchy Rules]] describes the
  **OpenArms repo's** 14 CJS scripts. That repo is deprecated; the hub never
  grew an equivalent enforcement layer. The adoption-order cost curve in that
  table remains valid guidance for any future carrier work.

**Lane boundary:** correcting epic frontmatter numbers or re-parenting tasks
is backlog-state mutation and operator-owned — surfaced here, not fixed.

## 4. Rules 1/2 (review ceiling) — convention unexercised on the board

Three MODULE containers carry `status: done` today
(`e008-m002-k2-6-q2-gguf-download-and-verify`,
`e010-m001-64gb-ram-install-and-verify`,
`e010-m002-dev-sdd-mount-procedure`). Rule 2 caps modules at `review` with
human confirmation required for `done`. Either those closures passed informal
human review or the ceiling is unenforced. Same "declarations-aspirational
until infrastructure verifies" pattern as the 2026-12-27 sibling probes.
Operator-review item; no lane action.

## 5. Verdict

All four interpretive decisions on the page **HOLD**; the hierarchy vocabulary
is fully live and the two-field tracking model won. The staleness was in the
page's *dates and provenance*, not its content: origin-project attributions
are now historical (OpenArms deprecated 2026-12-21; OpenFleet retired
2026-12-26 per sister-projects), and Rules 4/5/ceiling remain advisory in the
hub exactly as the page's own "What Gets Coded, What Stays Advisory" section
predicted for Tier-2 adopters. The hub is a Tier-1 doctrine source whose
board obeys the levels but not yet the propagation math.