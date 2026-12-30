---
title: "Ground-truth probe 2026-12-30 (hub-evolve, lane 1) — aicp-fallback-chain standard re-verified against live git-remote HEAD 50f47ac: breaker code matches design; shipped config drifted (k2_6_local threshold 1→3, rlm_local added, failover chains are per-profile)"
type: note
domain: log
layer: 2
status: synthesized
confidence: high
created: 2026-12-30
updated: 2026-12-30
authorship_note: "agent-authored evidence log by unattended evolution agent (lane 1 stale-knowledge refresh). Read-only probes only: shallow clone of github.com/cyberpunk042/devops-expert-local-ai into /tmp (deleted after), direct file reads. No mutation of aicp or any other repo; hub-only edits."
sources:
  - id: probe-aicp-fallback-chain-2026-12-30
    type: observation
    file: "read-only probes 2026-12-30: git clone --depth 1 https://github.com/cyberpunk042/devops-expert-local-ai.git (HEAD 50f47ac112ec31bf7fd589e4c47d611933a1e617, commit date 2026-04-27); aicp/core/circuit_breaker.py; aicp/core/controller.py; config/default.yaml; config/profiles/*.yaml"
    description: "Findings recorded below."
tags: [evidence-log, ground-truth, aicp, fallback-chain, circuit-breaker, e011-m004, rlm-local, k2-6, "2026-12-30", evolution-agent]
---

# Ground-truth probe — aicp-fallback-chain standard vs live aicp repo (2026-12-30)

## Summary

Lane-1 stale-knowledge refresh: `wiki/spine/standards/aicp-fallback-chain.md`
(authored 2026-12-23) carries a ground-truth banner saying the AICP working
copy `~/devops-expert-local-ai` is absent on this host and directing
re-verification against the git-remote sister project. This probe performed
that re-verification. Method: `git clone --depth 1` of
`https://github.com/cyberpunk042/devops-expert-local-ai.git` into `/tmp`
(HTTPS; SSH failed host-key verification — worth noting for future probes),
then direct reads. The clone was deleted after the probe.

**Repo state:** HEAD `50f47ac` ("feat(backends): add rlm_local backend for
Recursive Language Model and update default configurations"), commit date
**2026-04-27** — the repo has had no commits since the E011 design window
closed. So the standard's sources are recent relative to the repo, but the
repo already moved past parts of the design.

## Findings

### Code — MATCHES the standard

- `aicp/core/circuit_breaker.py`: `State` enum CLOSED/OPEN/HALF_OPEN;
  `CircuitBreakerOpen` exception; thread-safe per-backend breaker with
  `failure_threshold`, `recovery_timeout`, `half_open_max` (defaults 3/30/1) —
  exactly as the standard's state-transition table describes.
- `build_breakers(backend_names, config)` exists and reads
  `config["circuit_breaker"]` with `per_backend` deep-merge overrides —
  **E011-M004 Step 1 / T023 / T024 shipped as specified** (docstring cites
  "Per-backend overrides (E011-m004)").
- `aicp/core/controller.py` wires `failover_chain` from router config and
  walks it on primary failure (line ~452-496), matching the ordered-list
  fall-through semantics.
- `profiles.py` validates `router.failover_chain` is a list of strings.

### Config — DRIFTED from the standard on three points

1. **`k2_6_local` failure_threshold is 3, not 1.** Shipped
   `config/default.yaml` per_backend: `k2_6_local: {failure_threshold: 3,
   recovery_timeout: 15}` with comment "llama.cpp cold-start can appear to
   fail; retry before opening". The standard's design table said 1 ("one fail
   = broken"). The standard already documented k2_6_local as pre-filtered by
   `is_available()`, so tolerance at the breaker was a reasonable late
   correction — layered inline, design rationale retained.
2. **`rlm_local` backend added** (HEAD commit's namesake):
   `{failure_threshold: 3, recovery_timeout: 15}` — "llama.cpp restarts;
   allow some hiccup tolerance". Absent from the standard's 5-tier design
   table (which predated it); added to the threshold table as a dated
   2026-12-30 addition.
3. **Failover chains are per-profile, not one global 5-tier chain.**
   `config/profiles/` ships 9 profiles with varied `failover_chain` order:
   - `default`, `thorough`, `dual-gpu`: `[local, fleet, k2_6_openrouter, openrouter, claude]`
   - `quality`: `[local, k2_6_openrouter, openrouter, claude]`
   - `personal`: `[local, ollama_cloud, k2_6_openrouter, openrouter, claude]`
   - `fast`, `code-review`: `[local, openrouter, claude]`
   - `offline`, `fleet-light`: `[local, fleet]`
   - `fleet` is a special aggregated backend (not in the design table);
     `ollama_cloud` appears only in `personal`.
   - **`k2_6_local` is deliberately OUT of default chains** — commented
     "sovereignty-fallback ONLY, not a routing tier"; measured 0.045–0.10
     tok/s on Tier 0 (X299 + DDR4-2666 + WSL + PCIe 3.0, 2026-04-24),
     opt-in via `--backend k2_6_local`. The standard's tier-2 row
     ("one fail = broken") is superseded by this framing: the tier exists for
     sovereignty, not availability.

### Also verified

- `default.yaml` per_backend entries otherwise match the design table
  (global 3/30, local 2/10, k2_6_openrouter 3/30, openrouter 3/30, claude 5/120).
- `k2_6_openrouter` is pinned to `moonshotai/kimi-k2.6`, max_tokens 8192,
  timeout 300, enabled — matching the standard's tier-3 role.

## Disposition

Layered 2026-12-30 dated banners onto `wiki/spine/standards/aicp-fallback-chain.md`:
re-verification banner in the header block, inline corrections at the tier
table, threshold table, and cascade note, `VERIFIED BY` relationship +
backlink to this log, frontmatter source added, `updated: 2026-12-30`. No
design content deleted (adding ≠ discarding). The standard's Done-When and
maturity tier are untouched — human review owns promotion (hub rule 4).

## Relationships

- VERIFIES: [[aicp-fallback-chain|AICP Fallback Chain — The 5-Tier Backend Cascade Standard]]
- RELATES TO: [[T026-document-aicp-fallback-chain-standard|T026 — Document AICP Fallback Chain as Standard Page]]
- RELATES TO: [[e011-m004-circuit-breakers-and-fallback-chain|E011 M004 — Circuit Breakers and Fallback Chain]]

## Backlinks

[[aicp-fallback-chain|AICP Fallback Chain — The 5-Tier Backend Cascade Standard]]
[[T026-document-aicp-fallback-chain-standard|T026 — Document AICP Fallback Chain as Standard Page]]
[[E011 M004 — Circuit Breakers and Fallback Chain]]
