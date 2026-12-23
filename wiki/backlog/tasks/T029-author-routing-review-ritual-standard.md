---
title: "T029 — Author Routing Review Ritual Standard"
type: task
domain: backlog
status: draft
priority: P1
task_type: task
current_stage: design
readiness: 90
progress: 0
stages_completed: [document, design]
artifacts:
  - wiki/spine/standards/routing-review-ritual.md
estimate: S
epic: "E011"
module: "E011-m005"
depends_on:
  - "T028"
confidence: high
created: 2026-04-22
updated: 2026-12-23
sources:
  - id: e011-m005-routing-metric-and-review-ritual
    type: wiki
    file: wiki/backlog/modules/e011-m005-routing-metric-and-review-ritual.md
tags: [task, p1, e011, aicp, standard, ritual, weekly-review, observability]
---

# T029 — Author Routing Review Ritual

> [!info] Progress banner — 2026-12-23 (autonomous evolution run)
> Artifact authored: `wiki/spine/standards/routing-review-ritual.md` (full
> ritual standard — cadence, inputs, 6-item checklist, 5-row red-flag table,
> tuning targets, escalation rule) plus the log-template stub
> `wiki/log/2026-12-23-routing-integration-first-week-STUB.md` (the module
> spec's `2026-04-29` target date was never reachable — the AICP working copy
> is absent from this host; see the ground-truth banner on the standard).
> Frontmatter deviation, annotated not silent: the Done-When asked for
> `type: standard, domain: reliability, status: growing` — `standard` is not a
> value in the `type` enum and `reliability` has no domain precedent; written
> as `concept / cross-domain / layer: spine` per the spine-standards precedent
> (`aicp-fallback-chain`, T026). Dependency T028 (`aicp routing-report` CLI)
> is still draft — the standard's Inputs section carries a degrade path (raw
> JSONL/Prometheus reads) until it lands. Checkbox flips below are left for
> operator review; status stays draft.

## Summary

Create `wiki/spine/standards/routing-review-ritual.md` per the outline in `e011-m005` Step 3. Weekly cadence, inputs, checklist, red-flag thresholds, escalation steps. Solo-operator friendly.

## Done When

- [x] `wiki/spine/standards/routing-review-ritual.md` exists with full frontmatter (2026-12-23 — as `type: concept, domain: cross-domain, layer: spine, status: draft`; see deviation banner above)
- [x] Page length ≥150 lines (2026-12-23)
- [x] Cadence section specifies weekly rhythm + trigger conditions (2026-12-23)
- [x] Inputs section lists `aicp routing-report --window 7d`, OpenRouter dashboard URL, breaker-open log grep (2026-12-23 — plus degrade paths pending T028)
- [x] Checklist has ≥5 items covering traffic distribution, cost, reliability, quality (2026-12-23 — 6 items)
- [x] Red-flag thresholds table has ≥4 rows (2026-12-23 — 5 rows)
- [x] Escalation section defines when to open a follow-up epic (2026-12-23)
- [x] Log template stub created (2026-12-23 — `wiki/log/2026-12-23-routing-integration-first-week-STUB.md`; date-shifted from 2026-04-29 per ground-truth banner)
- [x] `python3 -m tools.pipeline post` passes after commit (verified this run — 0 errors)

## Procedure

```bash
cd /home/jfortin/devops-solutions-research-wiki
python3 -m tools.pipeline scaffold standard "routing-review-ritual"
# OR create manually — see e011-m005 Step 3 for canonical outline

$EDITOR wiki/spine/standards/routing-review-ritual.md

# Create stub log template (fill after first review)
$EDITOR wiki/log/2026-04-29-routing-integration-first-week.md

python3 -m tools.pipeline post
```

## Rollback

```bash
cd /home/jfortin/devops-solutions-research-wiki
rm wiki/spine/standards/routing-review-ritual.md
rm -f wiki/log/2026-04-29-routing-integration-first-week.md
python3 -m tools.pipeline post
```

## Relationships

- PART OF: [[e011-m005-routing-metric-and-review-ritual|e011-m005-routing-metric-and-review-ritual]]
- PART OF: [[E011-routing-integration-aicp-tiers|E011-routing-integration-aicp-tiers]]
- DEPENDS ON: [[T028-add-routing-report-cli-command|T028-add-routing-report-cli-command]]

## Backlinks

[[e011-m005-routing-metric-and-review-ritual|e011-m005-routing-metric-and-review-ritual]]
[[E011-routing-integration-aicp-tiers|E011-routing-integration-aicp-tiers]]
[[T028-add-routing-report-cli-command|T028-add-routing-report-cli-command]]
[[aicp-fallback-chain|AICP Fallback Chain — The 5-Tier Backend Cascade Standard]]
[[routing-review-ritual|AICP Routing Review Ritual — Weekly Routing-Split Review Standard]]
[[2026-12-23-routing-integration-first-week-STUB|Routing Integration First-Week Review Log — STUB (fill on first weekly ritual run)]]
