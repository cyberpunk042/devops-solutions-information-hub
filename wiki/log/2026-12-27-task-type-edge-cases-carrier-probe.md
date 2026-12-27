---
title: "Ground-truth probe 2026-12-27 (hub-evolve) — Decision: Task Type Edge Cases vs live carriers: spike-type separation LIVE via research model's forbidden_outputs; semi-autonomous gating LIVE in methodology.yaml but the wiki's only blocked task (T001) has no blocked_by note; the Plane/wiki parallel-board duality is now ONE-SIDED (OpenFleet retired 2026-12-26, no Plane process/repo on ai-workstation)"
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
    file: "wiki/config/methodology.yaml (models:, model_selection:, modes: blocks)"
    description: "Live read 2026-12-27: the research model (line ~150) is 'Investigation without implementation. Produces understanding.' — stages [document, design], readiness_cap 50 ('50% is completion for research'), and BOTH stages carry forbidden: [code-file, test-file] with gates (wiki-page-exists / design-doc-exists, options-compared). There is NO spike model and no compound spike+implement type anywhere in the config (grep 'spike' returns zero hits in methodology.yaml; the only repo-wide hit is tools/gateway.py:500 help text 'Research / spike | research | document → design (caps at 50%)' — the CLI already maps the April word 'spike' onto today's research type). model_selection.by_task_type maps research → research model; composition_rules pair research: [feature-development, refactor] ('research leads to build or restructure'), i.e. the knowledge→implementation separation the decision mandates is config-encoded. modes: carries semi-autonomous ('Stops after each task for human review', human_review: true) — the gating mechanism the decision chose."
  - id: probe-backlog-2026-12-27
    type: observation
    file: "wiki/backlog/ (tasks/, index.md, operator-decision-queue.md)"
    description: "Read-only scan 2026-12-27: 36 backlog task pages, ALL task_type: task (zero task_type: spike pages have ever been materialized). Exactly ONE task is status: blocked — T001-test-openai-backend.md (created/updated 2026-04-09) — and its frontmatter carries status + a 'blocked' tag but NO blocked_by note describing what input is needed, so the decision's async-gating convention (blocked status + blocked_by describing needed input + session-artifact handoff) is only half-carried on the one live instance. The blocked_by frontmatter field itself is schema-documented (wiki-backlog-pattern.md: 'depends_on / blocked_by — Dependency graph for task selection'; backlog-hierarchy-rules.md: blocked_by + blocked_since + resolution fields with impediment-type escalation doctrine) but has never been populated on a live task. T001's premise ('requires 19GB VRAM hardware upgrade (pending)') is stale — the fleet has been 3-card with a resident RTX 4090 since the 2026-12-26 hardware probe — surfaced as operator-review staleness, not a lane action."
  - id: probe-plane-openfleet-2026-12-27
    type: observation
    file: "wiki/config/sister-projects.yaml + host probes"
    description: "Read-only probes 2026-12-27: no Plane process running (pgrep -i 'plane|openfleet' empty), no Plane service in systemctl, no plane/sync entry in crontab, ~/openfleet repo ABSENT from ai-workstation (direct ls). sister-projects.yaml already carries the layered 2026-12-26 OpenFleet DEPRECATION annotation ('OpenFleet is retired as an ecosystem member', auto_connect flipped true→false). So the decision's 'Keep Plane and wiki backlog in parallel — OpenFleet validates this architecture' is now ONE-SIDED: the wiki-backlog pole is live (36 tasks, frontmatter state machine), the human-PM pole has no carrier on this host. The decision's own principle (wiki answers 'what should the agent do next?') survives intact; the dual-board rationale needs operator review, not silent rewrite."
tags: [evidence-log, ground-truth, task-types, edge-cases, methodology-yaml, backlog, read-only, "2026-12-27", evolution-agent]
---

# Ground-truth probe — Task Type Edge Cases vs live carriers (2026-12-27)

## Summary

Read-only probe supporting the 2026-12-27 layered refresh of
[[task-type-edge-cases|Decision — Task Type Edge Cases]] (frozen
`updated: 2026-04-13`, empty `sources:`), flagged by
`pipeline evolve --stale` this run (sources 'Task Type Artifact Matrix'
2026-12-22, 'Stage-Gate Methodology' 2026-12-22, 'Methodology Framework'
2026-12-22 all moved). The decision's four resolutions are interpretively
sound and two of them are live-carried by config; the third (parallel
boards) has lost its other pole to the OpenFleet retirement.

## Findings

1. **Spike-type separation: LIVE, and stronger than the page knew.**
   The decision's "spike produces knowledge; implementation is a separate
   deliverable" is config-encoded: the live `research` model in
   `wiki/config/methodology.yaml` forbids `[code-file, test-file]` in BOTH
   its stages, caps at readiness 50, and
   `composition_rules` formally chain `research: [feature-development,
   refactor]` — "research leads to build or restructure". The April word
   "spike" survives only in `tools/gateway.py` help text, which already
   aliases it to `research`. No spike+implement compound type exists (the
   decision's rejected alternative was never built — the rejection holds).

2. **No spike tasks have ever materialized.** All 36 live backlog tasks are
   `task_type: task`. The separation rule has had zero type-mutation
   pressure in practice — consistent with the decision, but untested at
   scale (no task has ever changed type mid-execution on this wiki).

3. **Async human gating: mechanism LIVE, convention half-carried.**
   `modes:` carries `semi-autonomous` (human_review: true) — the decision's
   chosen mechanism exists verbatim. But the wiki's only blocked task (T001,
   2026-04-09) has `status: blocked` with NO `blocked_by` note describing
   the needed input, so the full convention (blocked + blocked_by + session
   artifact) has never been exercised end-to-end. The deferred
   `fleet_request_input` MCP tool remains unbuilt (as the decision predicted)
   — no MCP gating tool exists in the hub or on the host.

4. **Parallel boards: now one-sided.** No Plane process, no Plane service,
   no crontab sync, and `~/openfleet` is absent (the 2026-12-26
   sister-projects.yaml deprecation annotation is accurate). The wiki-backlog
   pole carries the whole system. The decision's separation-of-concerns
   principle stands; its "keep both" recommendation describes an architecture
   whose second board was retired — reversal/re-authorization is operator
   review, not a lane action.

## Verdict

All four decisions HOLD interpretively. Carrier status: decision 1/2 (spike
separation) LIVE via the research model + composition rules; decision 4
(async gating) mechanism LIVE but convention unexercised (T001 missing
blocked_by); decision 3 (parallel boards) HALF-DEAD — OpenFleet retired
2026-12-26, Plane pole absent from ai-workstation. Same
declarations-aspirational / historical-carrier pattern as the 2026-12-27
sibling probes (stage-gate, methodology-framework, execution-mode).

Method: read-only host probes (pgrep, systemctl, crontab, ls) + direct file
reads + `pipeline evolve --stale`, system python3, no venv, 2026-12-27.