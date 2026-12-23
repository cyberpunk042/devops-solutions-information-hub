---
title: "AICP Routing Review Ritual — Weekly Routing-Split Review Standard"
aliases:
  - "AICP Routing Review Ritual"
  - "Routing Review Ritual"
  - "routing-review-ritual"
type: concept
domain: cross-domain
layer: spine
status: draft
confidence: high
maturity: seed
created: 2026-12-23
updated: 2026-12-23
sources:
  - id: e011-m005-routing-metric-and-review-ritual
    type: wiki
    file: wiki/backlog/modules/e011-m005-routing-metric-and-review-ritual.md
    title: "E011 M005 — Routing-Split Metric and Weekly Review Ritual (module spec, 2026-04-22)"
  - id: e011-routing-integration-aicp-tiers
    type: wiki
    file: wiki/backlog/epics/pre-milestone/E011-routing-integration-aicp-tiers.md
    title: "E011 — Routing Integration (AICP Tiers Updated for K2.6 + Local Stack)"
  - id: t029-author-routing-review-ritual-standard
    type: wiki
    file: wiki/backlog/tasks/T029-author-routing-review-ritual-standard.md
    title: "T029 — Author Routing Review Ritual Standard (authoring task)"
  - id: aicp-fallback-chain
    type: wiki
    file: wiki/spine/standards/aicp-fallback-chain.md
    title: "AICP Fallback Chain — The 5-Tier Backend Cascade Standard (companion standard)"
tags: [standard, spine, aicp, routing, ritual, weekly-review, observability, metrics, circuit-breaker, cost, reliability, tier-tuning]
---

# AICP Routing Review Ritual — Weekly Routing-Split Review Standard

> [!warning] Ground-truth note — 2026-12-23
> The AICP working copy (`~/devops-expert-local-ai`) is **not present on
> ai-workstation** as of 2026-12-23 (same verification as
> [[aicp-fallback-chain|the fallback-chain standard]]). This ritual documents the
> review practice **as designed and specified** in
> [[e011-m005-routing-metric-and-review-ritual|E011 M005]] (2026-04-22), resolved
> against the aicp sister-project registry (git-remote fallback per
> `wiki/config/sister-projects.yaml`). The `aicp routing-report` CLI it leans on
> is task [[T028-add-routing-report-cli-command|T028]] and was still `draft` at
> authoring time — until T028 lands and is verified against the live repo, the
> ritual's Inputs section degrades gracefully to the raw JSONL/Prometheus reads
> listed alongside each command. Re-verify thresholds and command names against
> the live repo before treating any of this as runtime-current. The live
> sovereign-os inference plane has its own routing story — see
> [[reference-sovereign-os-current-model-profile-2026-12|Sovereign-OS current
> models & active profile (2026-12)]] — this ritual governs the AICP
> orchestration layer, not the sovereign-os gateway tiers.

## Summary

The routing review ritual is the **weekly cadence that closes the routing
feedback loop**: telemetry the AICP router emits (routing-split JSONL events,
aggregate metrics, Prometheus counters, per-backend circuit-breaker opens) is
collected into one table and reviewed against expected tier shares, cost
budgets, and reliability thresholds — producing either "nothing to tune" or a
concrete config adjustment (`router.complexity_thresholds`, per-backend breaker
config, backend timeouts) or an escalation to a follow-up epic. It is the
observability half of [[aicp-fallback-chain|the fallback-chain standard]]: the
chain defines where requests *land* when a tier fails; this ritual catches the
case where nothing hard-fails but the traffic split drifts (too expensive, too
Anthropic-heavy, a tier silently starving). Solo-operator friendly — the ritual
is designed so a single person with no dashboard team can run it in ~15 minutes
with copy-paste commands.

## Key Insights

1. **The ritual exists because tier drift is silent.** A router that keeps
   working "fine" can still be quietly burning budget (traffic migrating to the
   expensive tail of the cascade) or starving a tier (a band so narrow a
   K2.6-backend tier never receives real load). Only a periodic comparison of
   *observed* routing split vs *expected* band catches this; no per-request
   mechanism does.

2. **One table, one hour, one decision.** The ritual's whole input is the
   `aicp routing-report --window 7d` table (backend | requests | share % |
   tokens | cost | avg latency | breaker opens). If the review needs more than
   that table plus two grep reads, the ritual has grown a second job and should
   be split — not extended.

3. **Thresholds are tripwires, not verdicts.** Each red-flag row says "investigate",
   never "reconfigure". A threshold breach is a prompt to read the JSONL log and
   the complexity scorer, not permission to move bands on a hunch. Tier-threshold
   changes are config edits with their own before/after evidence, made in a
   *later* review if the signal persists.

4. **Three-consecutive-weeks is the escalation unit.** One bad week is noise
   (a provider incident, a burst of hard tasks). The escalation rule — cost
   drift >20% or quality degradation for three consecutive weeks — is what
   separates noise from a routing strategy that needs an epic of its own.

5. **Cadence must survive the solo operator.** Every scheduled ritual without a
   second person decays. The mitigation is that the ritual is cheap (15 min),
   self-anchoring (the stub-log convention leaves the next tick's page half-
   written), and explicitly tied to the weekly planning block — not "when there
   is time".

## Deep Analysis

### Cadence

**Weekly.** Every Monday 9:00 (or at the start of the operator's weekly planning
block — the anchor is the planning block, Monday is the default instantiation).

Trigger conditions that pull a review *out of cadence* (off-cycle review):

- Any circuit breaker reported OPEN in production use and not immediately
  explained (the chain did its job; the ritual asks why).
- A billing/cost alert from any provider (OpenRouter, Anthropic, local-power
  accounting aside).
- A quality complaint traceable to a specific model tier (e.g., "the refactor
  tasks all came back shallow" — that is a routing-split question, not a prompt
  question).
- Any change to `router.complexity_thresholds`, backend config, or the fallback
  chain itself — schedule the review within 7 days of the change so the new
  split gets its first read with full attention.

### Inputs

| Input | Command / location | Notes |
|-------|--------------------|-------|
| Routing-split rollup | `aicp routing-report --window 7d` (table) or `--format json` | Primary input; from [[T028-add-routing-report-cli-command|T028]]. Degrade path until T028 lands: scan the JSONL event log directly — `jq -s 'group_by(.backend) | map({backend: .[0].backend, n: length})' "${AICP_LOG_FILE:-$HOME/.aicp/events.jsonl}"` |
| Cost dashboard | OpenRouter web UI (activity/credits page) | Cross-checks the rollup's cost column against billed truth |
| Breaker opens | `grep -c "breaker.*OPEN" "${AICP_LOG_FILE:-$HOME/.aicp/events.jsonl}"` | Per-backend detail: drop the `-c` and read the lines; M004 event shape |
| Prometheus counters | `curl -s http://localhost:9101/metrics \| grep backend=` | When the endpoint is up; same data as the JSONL path, different failure modes |
| Aggregate metrics | `python3 -c "from aicp.core.metrics import aggregate; print(aggregate(count=1000))"` | Sanity check that `by_backend` includes `k2_6_openrouter` / `k2_6_local` keys (M005 Step 1) |

### Review checklist

Work the checklist in order; each item is a yes/no with evidence attached in
the log page.

1. [ ] **Traffic distribution vs expected bands** — does `k2_6_openrouter`
   share match the expected band (>60% of agentic/coding traffic)? Does any
   tier expected to carry real load show <5%?
2. [ ] **Cost trend** — is total weekly cost inside the daily/weekly budget?
   Compare rollup cost column against the OpenRouter dashboard.
3. [ ] **Reliability** — did any breaker open more than the red-flag threshold
   this week (table below)? Any breaker left OPEN at review time?
4. [ ] **Latency** — is `k2_6_local` avg latency inside its band (red-flag
   >60s)? Any tier whose latency silently doubled?
5. [ ] **Quality routing check** — any tasks routed to `claude`
   (Anthropic-direct, most expensive) that should have landed on K2.6? Read the
   handful of `claude`-backend rows from the JSONL and classify each as
   legitimately-hard vs scorer-misfire.
6. [ ] **Coverage check (weekly-only)** — every backend in the config actually
   appears in `by_backend`; a configured-but-never-used backend is either dead
   (remove it) or mis-banded (tune it). Silent backends are the failure mode
   this item exists to catch.

### Red-flag thresholds

| Signal | Threshold | Action |
|--------|-----------|--------|
| `claude` share | >5% of total requests | Investigate complexity scorer — why so high? Do not re-band on one week |
| `k2_6_openrouter` share | <40% of agentic/coding traffic | Scorer tuning; bands may need widening |
| `breaker_opens(k2_6_openrouter)` | >10 per week | Network stability issue or OpenRouter degradation — check provider status before touching config |
| `avg_latency(k2_6_local)` | >60s | KTransformers tuning (see E008 M003) — thread count, mmap, warm state |
| Weekly total cost | >120% of budget, or >20% drift week-over-week for 3 consecutive weeks | Escalation (below) |

### What to tune

Only after a threshold breach is *confirmed* (not a one-week blip):

- `router.complexity_thresholds` — widen/narrow the K2.6 bands so the scorer's
  split matches reality. Edit, then re-read next week's split as evidence.
- `circuit_breaker.per_backend.<name>` — reliability tuning (thresholds,
  recovery windows) per [[T023-add-per-backend-circuit-breaker-config|T023]] /
  [[T024-extend-build-breakers-for-per-backend-overrides|T024]].
- `backends.<name>.timeout` — latency tolerance per backend; a timeout that
  fires before the tier's honest p99 is a config bug, not a provider problem.

Every tune is a dated config change with the triggering week's table pasted
into the log — the ritual's output is evidence, not vibes.

### Escalation

Open a **follow-up epic** when:

- Three consecutive weekly reviews show cost drift >20% against budget, or
- Quality degradation is attributable to routing (not prompts, not models
  changing upstream) across three consecutive reviews, or
- A single review finds a structural fault — e.g., a tier permanently starved
  by scorer bands, or breaker flapping that config tuning cannot settle.

The epic page links the three log pages that triggered it. Do not escalate on
one bad week; do not let a fourth consecutive bad week pass without escalating.

### The log page

Each review writes `wiki/log/YYYY-MM-DD-routing-review.md` (the first-review
stub convention in
[[2026-12-23-routing-integration-first-week-STUB|2026-12-23 Routing Integration
First-Week Log — STUB]] shows the shape; the module spec originally targeted
`wiki/log/2026-04-29-routing-integration-first-week.md`, a date that was never
reachable — see the ground-truth banner above). Minimum content: the 7d table pasted verbatim,
checklist answers with evidence, thresholds table with this week's numbers, and
a one-line verdict — `no tune` / `tune: <what>` / `escalate: <why>`. Leaving
next week's stub half-written (title + pasted table) is the intended
self-anchoring mechanism.

## Relationships

- PART OF: [[e011-m005-routing-metric-and-review-ritual|E011 M005 — Routing-Split Metric and Weekly Review Ritual]]
- PART OF: [[E011-routing-integration-aicp-tiers|E011 — Routing Integration (AICP Tiers Updated for K2.6 + Local Stack)]]
- DERIVED FROM: [[T029-author-routing-review-ritual-standard|T029 — Author Routing Review Ritual Standard]]
- DEPENDS ON: [[T028-add-routing-report-cli-command|T028 — Add aicp routing-report CLI Command (7d Rollup)]]
- COMPLEMENTS: [[aicp-fallback-chain|AICP Fallback Chain — The 5-Tier Backend Cascade Standard]]
- RELATES TO: [[T023-add-per-backend-circuit-breaker-config|T023 — Per-Backend circuit_breaker Config]]
- RELATES TO: [[T024-extend-build-breakers-for-per-backend-overrides|T024 — Extend build_breakers() for per_backend Overrides]]
- RELATES TO: [[reference-sovereign-os-current-model-profile-2026-12|Sovereign-OS current models & active profile (2026-12)]]
- RELATES TO: [[aicp|AICP]]

## Backlinks

[[e011-m005-routing-metric-and-review-ritual|E011 M005 — Routing-Split Metric and Weekly Review Ritual]]
[[E011-routing-integration-aicp-tiers|E011 — Routing Integration (AICP Tiers Updated for K2.6 + Local Stack)]]
[[T029-author-routing-review-ritual-standard|T029 — Author Routing Review Ritual Standard]]
[[T028 — Add aicp routing-report CLI Command (7d Rollup)]]
[[aicp-fallback-chain|AICP Fallback Chain — The 5-Tier Backend Cascade Standard]]
[[T023 — Per-Backend circuit_breaker Config]]
[[T024 — Extend build_breakers() for per_backend Overrides]]
[[reference-sovereign-os-current-model-profile-2026-12|Sovereign-OS current models & active profile (2026-12)]]
[[aicp|AICP]]
[[2026-12-23-routing-integration-first-week-STUB|Routing Integration First-Week Review Log — STUB (fill on first weekly ritual run)]]
