---
title: "AICP Fallback Chain — The 5-Tier Backend Cascade Standard"
aliases:
  - "AICP Fallback Chain"
  - "5-Tier Backend Cascade"
  - "aicp-fallback-chain"
type: concept
domain: cross-domain
layer: spine
status: draft
confidence: high
maturity: seed
created: 2026-12-23
updated: 2026-12-30
sources:
  - id: aicp-ground-truth-probe-2026-12-30
    type: log
    file: wiki/log/2026-12-30-aicp-fallback-chain-live-repo-reverification.md
    title: "Ground-truth re-verification against live aicp git-remote HEAD 50f47ac (2026-04-27): breaker code matches design; config drifted (k2_6_local threshold 1->3, new rlm_local backend, profile-varied failover chains)"
    ingested: 2026-12-30
  - id: e011-m004-circuit-breakers-and-fallback-chain
    type: wiki
    file: wiki/backlog/modules/e011-m004-circuit-breakers-and-fallback-chain.md
    title: "E011 M004 — Circuit Breakers and Fallback Chain (module spec, 2026-04-22)"
  - id: e011-routing-integration-aicp-tiers
    type: wiki
    file: wiki/backlog/epics/pre-milestone/E011-routing-integration-aicp-tiers.md
    title: "E011 — Routing Integration (AICP Tiers Updated for K2.6 + Local Stack)"
  - id: aicp-circuit-breaker
    type: project
    project: aicp
    path: aicp/core/circuit_breaker.py
    title: "AICP CircuitBreaker class (CLOSED/OPEN/HALF_OPEN)"
  - id: aicp-controller
    type: project
    project: aicp
    path: aicp/core/controller.py
    title: "AICP Controller (breaker wiring, backend selection)"
  - id: t026-document-aicp-fallback-chain-standard
    type: wiki
    file: wiki/backlog/tasks/T026-document-aicp-fallback-chain-standard.md
    title: "T026 — Document AICP Fallback Chain as Standard Page (authoring task)"
tags: [standard, spine, aicp, fallback-chain, circuit-breaker, failover, reliability, routing, k2-6, openrouter, local-inference, tier-cascade]
---

# AICP Fallback Chain — The 5-Tier Backend Cascade Standard

> [!warning] Ground-truth note — 2026-12-23
> The AICP working copy (`~/devops-expert-local-ai`) is **not present on
> ai-workstation** as of 2026-12-23 (verified by direct `ls`). This standard
> documents the cascade **as designed and specified** in [[E011-routing-integration-aicp-tiers|E011]]
> / [[e011-m004-circuit-breakers-and-fallback-chain|E011 M004]] (2026-04-22),
> resolved against the aicp sister-project registry (git-remote fallback per
> `wiki/config/sister-projects.yaml`). Re-verify thresholds and the
> `build_breakers()` wiring against the live repo before treating any runtime
> behavior as current. The live sovereign-os inference plane has its own
> routing story — see
> [[reference-sovereign-os-current-model-profile-2026-12|Sovereign-OS current
> models & active profile (2026-12)]] — this standard governs the AICP
> orchestration layer, not the sovereign-os gateway tiers.
>
> [!success] Live re-verification — 2026-12-30 (hub-evolve, lane-1 stale-knowledge refresh)
> Re-checked against the live aicp git-remote (shallow clone of
> `github.com/cyberpunk042/devops-expert-local-ai`, HEAD `50f47ac`, dated
> 2026-04-27 — the repo's last commit): **the breaker code matches this
> standard** (CLOSED/OPEN/HALF_OPEN, `build_breakers()` with `per_backend`
> deep-merge overrides — E011-M004/T024 shipped as specified), but **the config
> drifted since authoring** on three points, corrected inline below with dated
> banners (nothing superseded — adding ≠ discarding): (1) `k2_6_local`
> failure_threshold is **3, not 1** ("llama.cpp cold-start can appear to fail;
> retry before opening"); (2) a **`rlm_local`** backend (Recursive Language
> Model, added in HEAD) carries its own breaker entry (threshold 3 / 15 s);
> (3) the failover chain is **profile-varied**, not one 5-tier chain — 9
> shipped profiles in `config/profiles/`, and `k2_6_local` is
> sovereignty-fallback-only (0.045–0.10 tok/s measured on Tier 0 hardware,
> 2026-04-24), deliberately OUT of the default chain. Evidence log:
> [[2026-12-30-aicp-fallback-chain-live-repo-reverification|live-repo re-verification log]].

## Summary

The AICP fallback chain is the **ordered backend cascade** the router walks when
the complexity-scored backend is unavailable or its circuit breaker is OPEN.
The standard cascade is five tiers — `local` → `k2_6_local` →
`k2_6_openrouter` → `openrouter` → `claude` — with **per-backend breaker
thresholds** tuned to each tier's failure semantics (local fails fast and
recovers fast; the paid online tiers absorb transient hiccups; Anthropic-direct
is the loose-threshold last resort). Every tier transition is a **mechanical,
logged event** (`{"route": "failover:<next>", "reason": "<prev> OPEN"}`), never
a model judgment — the chain is the reliability implementation of the vault's
governing principle, Infrastructure > Instructions. Failure is data, not
exceptions: adapters never raise; they return structured health results the
router consumes.

## Key Insights

1. **The chain is an ordered list, not a graph.** Failover walks `failover_chain`
   in order; a tier only falls through when ITS breaker is OPEN or
   `is_available()` returns False. No skipping, no load-balancing across tiers —
   predictability is the point.
2. **Thresholds are tier-semantics, not global policy.** A refused TCP connection
   on a local KTransformers server is a definitive answer (threshold 1); a
   transient 5xx from OpenRouter is probably noise (threshold 3); Anthropic-direct
   opens rarely because everything else has already failed (threshold 5).
3. **OPEN means "stop asking, start probing."** An OPEN breaker rejects calls
   instantly (no network cost) and transitions to HALF_OPEN after
   `recovery_timeout` to admit a single probe request. Success → CLOSED; failure
   → OPEN again.
4. **Fallback events must be observable.** Every fall-through writes a JSONL
   event with the reason; breaker-open counts are first-class input to the
   weekly [[T029-author-routing-review-ritual-standard|routing review ritual]].
5. **The chain degrades toward cost, then toward availability.** The early tiers
   are cheap-but-fragile (local), the late tiers expensive-but-solid (online).
   Falling through the chain always trades money for availability, never the
   reverse.

## Deep Analysis

### The 5 tiers

| # | Backend | Role | Expected latency | Cost ratio | Failure semantics |
|---|---------|------|------------------|-----------|-------------------|
| 1 | `local` | LocalAI routine ops (Think/Edit light) | ~1–5 s | $0 | Process up/down; fast fail, fast recovery |
| 2 | `k2_6_local` | KTransformers local K2.6 (batch-frontier) | ~30–120 s | $0 | TCP-refused if not warm — ~~one fail = broken~~ **2026-12-30 correction: live config sets threshold 3** (llama.cpp cold-start tolerance) and this tier is sovereignty-fallback-only, out of default chains |
| 3 | `k2_6_openrouter` | K2.6 via OpenRouter — **default for agentic/coding** | ~5–30 s | ~1/20th of Opus | Transient network hiccups common |
| 4 | `openrouter` | Classic Opus/GPT via OpenRouter | ~5–30 s | High | Same transport as tier 3, different upstream |
| 5 | `claude` | Anthropic-direct — hard-gated last resort | ~5–30 s | Highest | Open prematurely only when everything else failed |

The ordering encodes the operator's 2026-04-22 directive (verbatim, from
[[E011-routing-integration-aicp-tiers|E011]]): *"I don't want to have to deal
with Anthropic and Claude and Opus in the future."* Claude stays in the chain
only as the final availability floor, not as a default.

### The cascade

```mermaid
flowchart TD
    R[Router: complexity score + mode] --> C3{k2_6_openrouter<br/>breaker CLOSED?}
    C3 -- yes --> K3[k2_6_openrouter<br/>K2.6 via OpenRouter]
    C3 -- "OPEN / unavailable" --> C2{k2_6_local<br/>breaker CLOSED?<br/>is_available()?}
    C2 -- yes --> K2[k2_6_local<br/>KTransformers local]
    C2 -- "OPEN / not warm" --> C4[openrouter<br/>classic Opus/GPT]
    K3 -. "3 consecutive failures" .-> O1[breaker OPEN]
    K2 -. "1 failure (TCP refused)" .-> O2[breaker OPEN]
    O1 --> C4
    O2 --> C3
    C4 -- "OPEN / unavailable" --> C5[claude<br/>Anthropic-direct]
    C5 -. "5 consecutive failures" .-> O3[breaker OPEN — alert operator]
```

> Note: the drawn path reflects the agentic/coding default band (tier 3 first).
> The full `failover_chain` order is the tier-1→5 list above; lighter bands
> enter at `local` and fall through the same way.

> [!note] 2026-12-30 live-repo correction: chains are **per-profile**, not global.
> Live `config/profiles/` (HEAD `50f47ac`) ships 9 profiles with varied
> `failover_chain` orderings — e.g. `default`/`thorough`/`dual-gpu`:
> `[local, fleet, k2_6_openrouter, openrouter, claude]`; `fast`/`code-review`:
> `[local, openrouter, claude]`; `offline`/`fleet-light`: `[local, fleet]`.
> `fleet` is a special aggregated backend absent from the design table above.
> `k2_6_local` is sovereignty-fallback-only (measured 0.045–0.10 tok/s on
> Tier 0, 2026-04-24) and is deliberately NOT in the default chain — opt-in
> via `--backend k2_6_local`.

### Breaker states and transitions

| State | Meaning | Entry condition | Exit |
|-------|---------|-----------------|------|
| **CLOSED** | Serving normally; failures counted in a sliding window | Startup, or successful HALF_OPEN probe | `failure_threshold` consecutive failures → OPEN |
| **OPEN** | Rejecting instantly; zero network cost to callers | Threshold reached | `recovery_timeout` elapses → HALF_OPEN |
| **HALF_OPEN** | Admits `half_open_max` (1) probe request(s) | Recovery timeout | Probe success → CLOSED; probe failure → OPEN |

### Threshold rationale (per-backend, from E011 M004 Step 1)

| Backend | `failure_threshold` | `recovery_timeout` | Why |
|---------|--------------------:|-------------------:|-----|
| global default | 3 | 30 s | Fallback for any tier without an override |

> [!note] 2026-12-30 live-config correction: the table below records the
> E011-M004 **design** values. The shipped `config/default.yaml` (HEAD
> `50f47ac`) now differs in two cells: `k2_6_local` failure_threshold is **3**
> (design said 1 — "llama.cpp cold-start can appear to fail; retry before
> opening"), and `rlm_local` (3 / 15 s) was added after design. Design
> rationale is retained; live config is authoritative for runtime behavior.
| `local` | 2 | 10 s | Local should recover fast; fail fast |
| `k2_6_local` | 1 | 15 s | `is_available()` TCP probe already filtered; one fail = broken, and warm-up is cheap to re-attempt |
| `rlm_local` | 3 | 15 s | **2026-12-30 addition (live config):** Recursive Language Model backend added in HEAD `50f47ac`; llama.cpp restarts tolerated |
| `k2_6_openrouter` | 3 | 30 s | Transient network hiccups common on the paid route |
| `openrouter` | 3 | 30 s | Same transport, same tolerance |
| `claude` | 5 | 120 s | Last-resort; avoid opening prematurely — it must stay reachable |

Rationale in one line per the module spec: **tight for local** (failures are
instant and definitive), **moderate for online** (absorb noise), **loose for
the last resort** (opening claude means the box has nothing left).

### What does OPEN mean operationally?

An OPEN breaker is **not an error — it is a routing fact.** Callers see the
fall-through event, not an exception. Operationally, OPEN on tier N means:

- Tier N is presumed down; the router stops spending time (and money) on it.
- The event log carries the reason, so the weekly review can count opens per
  backend and catch chronic degradation early.
- Recovery is automatic (HALF_OPEN probe) — operators do not manually reset
  breakers; manual intervention for local inference failures would defeat the
  $0-local target (see
  [[infrastructure-must-be-reproducible-not-manual|Infrastructure Must Be
  Reproducible, Not Manual]]).

### Operator playbook

1. **`k2_6_openrouter` opens repeatedly (>3×/week).** Check OpenRouter status
   page + your account quota/balance; `grep -c "breaker.*OPEN"
   $AICP_LOG_FILE` for the count; inspect the failure burst in the JSONL log
   for 429 vs 5xx vs timeout. Chronic 429 → budget/profile problem, not
   reliability. Chronic 5xx → upstream degradation; the chain is doing its job.
2. **`k2_6_local` opens on every cold start.** Expected when KTransformers is
   not warm — the breaker is measuring truth, not malfunctioning. Verify the
   server is actually down (`is_available()` TCP probe) before tuning the
   threshold; a 15 s recovery re-probes quickly once the server warms.
3. **`claude` opens.** This means tiers 1–4 ALL failed — treat as a box-level
   incident (network, DNS, auth, or OpenRouter-wide outage). Do not tune the
   threshold; investigate the upstream cause.
4. **Everything falls through to `openrouter` (tier 4) instead of tier 3.**
   Tier 3's breaker may be stuck HALF_OPEN→OPEN cycling; check its probe
   results in the log. If K2.6-on-OpenRouter is chronically slower than the
   classic route, that is a pricing/quality question for the routing review,
   not a breaker bug.
5. **Suspected stale breaker state after config change.** Breaker state is
   runtime-only; a config change to thresholds requires restarting the AICP
   controller to take effect (`build_breakers()` reads config at build time).

### Boundaries of this standard

- **Streaming semantics:** a stream that delivered >1 chunk counts as success
  even if it terminates early (E011 M004 impediment resolution) — partial
  delivery is not a breaker failure.
- **This standard does not cover the sovereign-os gateway tiers** (:8081–:8085
  serving plane), which have their own profile/routing machinery.
- **Mode coupling:** permission-mode backend coupling
  ([[concept-authority-partition-permission-modes-and-active-state|AI
  Authority-Partition Patterns]]) decides which tier a session *starts* on;
  this chain decides where it *lands* when that tier fails. Both layers apply.

## Relationships

- PART OF: [[E011-routing-integration-aicp-tiers|E011 — Routing Integration (AICP Tiers Updated for K2.6 + Local Stack)]]
- PART OF: [[e011-m004-circuit-breakers-and-fallback-chain|E011 M004 — Circuit Breakers and Fallback Chain]]
- DERIVED FROM: [[T026-document-aicp-fallback-chain-standard|T026 — Document AICP Fallback Chain as Standard Page]]
- VERIFIED BY: [[2026-12-30-aicp-fallback-chain-live-repo-reverification|Live aicp git-remote re-verification (2026-12-30)]]
- RELATES TO: [[T023-add-per-backend-circuit-breaker-config|T023 — Per-Backend circuit_breaker Config]]
- RELATES TO: [[T024-extend-build-breakers-for-per-backend-overrides|T024 — Extend build_breakers() for per_backend Overrides]]
- FEEDS INTO: [[e011-m005-routing-metric-and-review-ritual|E011 M005 — Routing-Split Metric and Weekly Review Ritual]]
- COMPLEMENTS: [[T029-author-routing-review-ritual-standard|T029 — Author Routing Review Ritual Standard]]
- RELATES TO: [[concept-authority-partition-permission-modes-and-active-state|AI Authority-Partition Patterns — Permission Tiers + Hook-Readable Active State]]
- RELATES TO: [[reference-sovereign-os-current-model-profile-2026-12|Sovereign-OS current models & active profile (2026-12)]]
- RELATES TO: [[aicp|AICP]]

## Backlinks

[[E011-routing-integration-aicp-tiers|E011 — Routing Integration (AICP Tiers Updated for K2.6 + Local Stack)]]
[[E011 M004 — Circuit Breakers and Fallback Chain]]
[[T026-document-aicp-fallback-chain-standard|T026 — Document AICP Fallback Chain as Standard Page]]
[[Live aicp git-remote re-verification (2026-12-30)]]
[[T023 — Per-Backend circuit_breaker Config]]
[[T024 — Extend build_breakers() for per_backend Overrides]]
[[e011-m005-routing-metric-and-review-ritual|E011 M005 — Routing-Split Metric and Weekly Review Ritual]]
[[T029-author-routing-review-ritual-standard|T029 — Author Routing Review Ritual Standard]]
[[concept-authority-partition-permission-modes-and-active-state|AI Authority-Partition Patterns — Permission Tiers + Hook-Readable Active State]]
[[reference-sovereign-os-current-model-profile-2026-12|Sovereign-OS current models & active profile (2026-12)]]
[[aicp|AICP]]
[[routing-review-ritual|AICP Routing Review Ritual — Weekly Routing-Split Review Standard]]
[[2026-12-30-aicp-fallback-chain-live-repo-reverification|Ground-truth probe 2026-12-30 (hub-evolve, lane 1) — aicp-fallback-chain standard re-verified against live git-remote HEAD 50f47ac: breaker code matches design; shipped config drifted (k2_6_local threshold 1→3, rlm_local added, failover chains are per-profile)]]
