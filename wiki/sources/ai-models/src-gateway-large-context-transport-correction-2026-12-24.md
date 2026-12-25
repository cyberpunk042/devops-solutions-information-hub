---
title: "Synthesis — Gateway Large-Context Transport Correction (sovereign-gatewayd, 2026-12-24): 1 MiB → 32 MiB on generation routes; HTTP 413 as a long-context failure mode"
aliases:
  - "Synthesis — Gateway Large-Context Transport Correction (2026-12-24)"
  - "Gateway 32 MiB Generation-Body Limit"
  - "HTTP 413 as a long-context failure mode"
type: source-synthesis
layer: 1
domain: ai-models
status: synthesized
confidence: high
maturity: seed
created: 2026-12-25
updated: 2026-12-25
sources:
  - id: sovereign-os-eval-gateway-large-context-2026-12-24
    type: file
    file: "/home/jfortin/sovereign-os/docs/evaluations/gateway-large-context-2026-12-24.md"
    description: "Repo evaluation doc (untracked WIP as of 2026-12-25): the 413 incident, the route-specific body-limit change, validation matrix, and the live-vs-patch deployment evidence."
  - id: sovereign-os-gatewayd-source-wip
    type: file
    file: "/home/jfortin/sovereign-os/crates/sovereign-gatewayd/src/http.rs"
    description: "Read-only source inspection 2026-12-25: MAX_BODY_BYTES (1 MiB) retained for Cortex/NDJSON; new request_body_limit() grants 32 MiB to POST /v1/chat/completions and /v1/messages only; payload_too_large(limit) reports the applicable limit."
  - id: hub-host-probe-2026-12-25
    type: observation
    file: "/etc/sovereign-os/active-runtime-profile"
    description: "Live probes 2026-12-25 04:4x UTC (read-only): production gateway on 127.0.0.1:8787 answered a 1,500,070-byte POST /v1/chat/completions with HTTP 200; the same oversized POST to /v1/embeddings was refused with 413 'request body exceeds the 1048576-byte limit'; /usr/local/bin/sovereign-gatewayd is byte-identical (cmp) to the repo's target/release build (rebuilt 2026-12-24 08:52) — deployment verified on the production port."
tags:
  - gateway
  - sovereign-os
  - http-413
  - long-context
  - transport
  - body-limit
  - deployment-verification
  - source-synthesis
relationships:
  - verb: RELATES TO
    targets:
      - "[[reference-sovereign-os-current-model-profile-2026-12|Reference — Sovereign-OS Current Models & Active Profile (2026-12)]]"
      - "[[concept-long-context-evaluation-benchmarks|Concept — Long-Context Evaluation Benchmarks]]"
      - "[[sovereign-os|sovereign-os — Identity Profile]]"
---

# Synthesis — Gateway Large-Context Transport Correction (2026-12-24)

## Summary

A real failure mode on the sovereign-os serving plane — and the first concrete
instance of a general long-context lesson for this hub: **a long context can be
refused by the transport layer, not the model.** On 2026-12-24 the
senior-devops conversation `b58af6ad` hit `sovereign-gatewayd`'s 1 MiB HTTP
request-body cap (`MAX_BODY_BYTES = 1 << 20`) while its *recorded* context was
only 271,323 of 524,288 tokens — the gateway answered HTTP 413 interleaved with
connection resets. The cause is arithmetic, not misconfiguration: a
chat/completions request carries the full history, tool schemas, and escaped
tool output, so the wire body grows far faster than the token count suggests;
1.1 MB of request payload already accompanies a ~495K-token fixture.

## Key Insights

1. **The transport layer is a context boundary.** The model's 524K window was
   never the binding constraint — the wire was. Effective long-context capacity
   is min(model, admission, transport), and only the first two are usually
   documented.
2. **Body limits should be per-route, not global.** Rendered prompts
   (chat/completions, messages) legitimately carry multi-MiB payloads; Cortex
   APIs, NDJSON, and embeddings do not. Widening only the generation routes
   keeps the pre-allocation memory guard at 1 MiB everywhere else.
3. **Reject before allocating, and say which limit.** The 413 guard fires on
   Content-Length before any buffer is sized, and the patched reply now reports
   the applicable per-route limit — the difference between a diagnosable error
   and a mystery reset.
4. **Verify deployment by probe, not by doc.** The repo evaluation said
   "deployment pending"; the hub's live probes (oversized POST per route +
   binary cmp) established the patched build is on the production port.

## Deep Analysis

The fix (repo WIP authored 2026-12-24, per
`docs/evaluations/gateway-large-context-2026-12-24.md` + `http.rs` diff, read
read-only 2026-12-25): a route-specific limit via `request_body_limit()` —
**POST `/v1/chat/completions` and `/v1/messages` accept up to 32 MiB**; every
other route (Cortex APIs, NDJSON, embeddings) keeps the 1 MiB cap. Rejection
still happens *before* body allocation (the memory-exhaustion guard is intact)
and the 413 now reports the applicable limit. Validation in-repo: 17 transport
tests + 140 lib tests passed, release build green, and a release gateway on an
isolated port 18787 passed a 495,232-token / 1,123,286-byte fixture against the
live Oracle (three correct verification codes, 28.21 s).

**Deployment state — verified live, not inferred (hub probe 2026-12-25):**
the evaluation doc records "deployment pending" (the authoring agent's terminal
had NoNewPrivs). That has since changed and this page records the verified
end-state: `/usr/local/bin/sovereign-gatewayd` (installed 2026-12-24 08:53,
pid 4309 since the 09:02 boot) is **byte-identical** to the rebuilt release
binary, and a live 1.5 MB POST to the production gateway's
`/v1/chat/completions` on :8787 returns **200**, while the same oversized POST
to `/v1/embeddings` returns **413 with the 1 MiB limit message**. The
route-specific limit is live on the production port; non-generation routes are
correctly still capped.

> [!tip] The hub-level lesson (durable, project-agnostic)
> When a large-context session fails with 413/reset errors while the model's
> context window is nowhere near full, suspect the **HTTP transport layer**
> first: request-body caps, proxy `client_max_body_size`, and gateway limits all
> sit between the client and the KV cache. Probe with a synthetic oversized body
> per route (generation vs embeddings vs NDJSON) — limits are often
> per-route, and the fix should widen only the routes that legitimately carry
> rendered prompts, keeping the pre-allocation rejection guard everywhere.
> This is the transport-plane sibling of the evaluation-plane lesson on
> [[concept-long-context-evaluation-benchmarks|Long-Context Evaluation
> Benchmarks]]: effective context is bounded at *every* layer — model,
> admission, and wire.

## Evidence card

| Item | Value | Source |
|---|---|---|
| Failing session | `b58af6ad` (senior-devops), 271,323/524,288 ctx tokens, HTTP 413 + resets | `docs/evaluations/gateway-large-context-2026-12-24.md` |
| Old cap | `MAX_BODY_BYTES = 1 << 20` (1,048,576 B), refused pre-allocation | `crates/sovereign-gatewayd/src/http.rs` (committed baseline) |
| New cap | 32 MiB on POST `/v1/chat/completions` + `/v1/messages` only; 1 MiB elsewhere | `request_body_limit()` in WIP `http.rs` |
| In-repo tests | transports http_ 17 passed; lib 140 passed; release build OK | eval doc |
| Isolated-port proof | port 18787 → live Oracle: 495,232 tokens / 1,123,286 B, 3/3 codes, 28.21 s | eval doc (`/tmp/qwen4-context-i1vr_duh/result.json`) |
| Production deploy | `/usr/local/bin/sovereign-gatewayd` == `target/release/sovereign-gatewayd` (cmp), pid 4309 since 2026-12-24 09:02 | hub host probe 2026-12-25 |
| Live route behavior | 1.5 MB chat POST → 200; 1.5 MB embeddings POST → 413 "1048576-byte limit" | hub host probe 2026-12-25 |

## Caveats

- The gatewayd source changes are still **uncommitted WIP** in `~/sovereign-os`
  as of 2026-12-25 (same dirty tree the 2026-12-24 upkeep run documented). The
  *deployed binary* matches the patched build, but repo hygiene (commit + the
  Layer-1 lint chain) is sovereign-os operator/dev territory — out of this hub's
  write lane; surfaced, not acted on.
- The 495K-token isolated-port fixture was recorded at patch time; re-qualification
  on the production port is implied by the 2026-12-25 live probes but a formal
  production-port context probe run is not yet recorded in-repo.

## Relationships

- GROUNDS: [[the serving-plane note in [[reference-sovereign-os-current-model-profile-2026-12|Sovereign-OS current models & active profile (2026-12)]] (transport layer of the same qwen4 dual tier).]]
- SIBLING (evaluation plane) of [[concept-long-context-evaluation-benchmarks|Long-Context Evaluation Benchmarks]] — both bound "effective context" below claimed context.
- ANCHORS on [[sovereign-os|sovereign-os — Identity Profile]].

## Backlinks

[[reference-sovereign-os-current-model-profile-2026-12|Sovereign-OS current models & active profile (2026-12)]]
