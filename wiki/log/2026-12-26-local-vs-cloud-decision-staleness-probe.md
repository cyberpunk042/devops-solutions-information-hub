---
title: Evidence Log — Local-vs-Cloud Decision Page Staleness Probe (2026-12-26)
aliases:
  - "Evidence Log — Local-vs-Cloud Decision Page Staleness Probe (2026-12-26)"
type: note
domain: ai-models
status: verified
confidence: high
created: 2026-12-26
updated: 2026-12-26
sources:
  - id: evolve-stale-analyze-probe
    type: observation
    file: tools/evolve.py
    description: "python3 -m tools.evolve stale --analyze 2026-12-26/27: this decision page (updated 2026-04-13) flagged with body-changed sources AICP (2026-12-21), Local LLM Quantization (2026-12-25), Knowledge Evolution Pipeline (2026-12-26)"
  - id: aicp-endpoint-probe
    type: observation
    project: sovereign-os
    path: "curl 127.0.0.1:8090 + ss -tlnp (read-only, ai-workstation)"
    description: "Probe 2026-12-27 ~02:4x UTC: :8090 answers but is the sovereign-os master-dashboard service (GET /health = 60-service panel catalog); POST /v1/chat/completions rejected — first 'read-only surface — mutation verbs stay CLI-only (operator §17 sovereignty boundary)', second 'unknown endpoint /v1/chat/completions' with available list /catalog /collisions /control-systems /discover /feature-coverage /health /router… No LocalAI backend endpoint found listening on ai-workstation"
  - id: localai-absence-probe
    type: observation
    project: aicp
    path: "pgrep -af -i localai; ls ~/AICP ~/aicp (read-only, ai-workstation)"
    description: "pgrep -i localai → no process; ~/AICP and ~/aicp absent from ai-workstation; AICP repo itself not on this box (cf. 2026-12-25 OpenFleet-absence probes)"
  - id: serving-plane-probe
    type: observation
    project: sovereign-os
    path: "curl gateway /v1/models :8080-:8085 (read-only, ai-workstation)"
    description: ":8081 BitNet GGUF (llama-server, ollama-compatible surface), :8082 gpu-logic (Qwen4-35B-A3B-UD-Q4_K_XL), :8083 gpu-oracle (Qwen4-35B-A3B-NVFP4, vLLM), :8084 gpu-embed / :8085 gpu-rerank (BGE); :8080 router-engine aggregates BitNet + gpu-logic + gpu-oracle and answers POST chat/completions with HTTP 200 (model gpu-oracle)"
  - id: evolve-backend-factory
    type: observation
    file: tools/evolve.py
    description: "Read of get_backend()/OpenAIBackend: local backend default endpoint http://localhost:8080/v1, default model 'gpt-4'; --backend openai|local|llm targets the live :8080 router-engine (model arg should be a real served alias, e.g. gpu-oracle)"
  - id: model-vault-listing
    type: observation
    project: sovereign-os
    path: "/mnt/vault/models (read-only, ai-workstation)"
    description: "ls: 23 entries — no Gemma family, no hermes, no LocalAI 9-model roster; serving set per serving-plane-probe"
  - id: hardware-pending-probe-2026-12-26
    type: wiki
    file: wiki/log/2026-12-26-hardware-pending-vs-live-fleet-probe.md
    description: "Same-day fleet probe: 3-card fleet (RTX PRO 6000 Blackwell Max-Q 96 GB + RTX 5090 32 GB + RTX 4090 24 GB); active profile qwen4-nvfp4-dual-candidate"
tags: [evidence-log, staleness-probe, aicp, localai, routing, read-only, evolution-agent]
---

# Evidence Log — Local-vs-Cloud Decision Page Staleness Probe (2026-12-26)

## Summary

Read-only probe establishing that the April-2026 mechanism of
`wiki/decisions/02_validated/tools/local-model-vs-cloud-api-for-routine-operations.md`
(AICP complexity-scoring router over LocalAI) no longer exists as described on
ai-workstation: no AICP repo, no LocalAI process, and the `--backend aicp` default
endpoint (:8090) now lands on the sovereign-os master-dashboard read-only service
which rejects chat/completions — while the decision's *principle* (route mechanical
work locally, reasoning-heavy work to a capable model, keep the review gate) is
carried by the live sovereign-os serving plane (:8080-:8085). Evidence for the
layered 2026-12-26 staleness banner on that decision page. Read-only probes; no
mutation outside the hub vault.

## Probe 1 — staleness flag (2026-12-27 ~02:4x UTC)

- `python3 -m tools.evolve stale --analyze`: this decision page (`updated: 2026-04-13`)
  is flagged with body-changed sources — AICP (updated 2026-12-21, 8 lines),
  Local LLM Quantization (updated 2026-12-25, 9 lines), Knowledge Evolution Pipeline
  (updated 2026-12-26, 23 lines).

## Probe 2 — the AICP/LocalAI mechanism is not live on this box

- `pgrep -af -i localai` → no process. `ls ~/AICP ~/aicp` → both absent. The AICP
  project itself is not on ai-workstation (consistent with the 2026-12-25
  OpenFleet-absence probes and the operator directive 2026-12-21, verbatim,
  sacrosanct: *"it still talk about openarms but that is deprecated, an old idea
  no longer needed"*).
- `tools/evolve.py` `AICPBackend` defaults `WIKI_AICP_ENDPOINT` to
  `http://localhost:8090`. Probe: `:8090` answers `/health` — but with the
  sovereign-os **master-dashboard** panel catalog (60 services), and refuses
  `POST /v1/chat/completions`:
  `{"error": "read-only surface — mutation verbs stay CLI-only (operator §17
  sovereignty boundary)...", "allowed": ["GET","HEAD"]}` and, on a second call,
  `{"error": "unknown endpoint: '/v1/chat/completions'"}`. The AICP LLM endpoint
  the decision assumed (LocalAI behind AICP on :8090) is not there.

## Probe 3 — what actually serves local inference (live carrier of the principle)

- Gateway serving plane (all answering `/v1/models`):
  - `:8081` BitNet b1.58-2B GGUF via llama-server (mechanical tier; ollama-compatible surface)
  - `:8082` `gpu-logic` = Qwen4-35B-A3B-UD-Q4_K_XL (llama.cpp)
  - `:8083` `gpu-oracle` = Qwen4-35B-A3B-NVFP4 (vLLM, 524288 ctx)
  - `:8084`/`:8085` BGE-m3 embed / bge-reranker-v2-m3
  - `:8080` router-engine aggregating BitNet + gpu-logic + gpu-oracle;
    `POST /v1/chat/completions` (model `gpu-oracle`) → HTTP 200.
- Active runtime profile: `qwen4-nvfp4-dual-candidate` (/etc/sovereign-os/active-runtime-profile);
  31 orchestration profiles; sovereign-os HEAD d9872b29 — matching the same-day
  hardware-pending probe. `/mnt/vault/models` holds 23 entries; **no Gemma family,
  no hermes, no 9-model LocalAI roster** — the page's Gemma4/hermes/LocalAI-VRAM
  (8GB→19GB) framing is April-era project memory, not box state.

## Probe 4 — the hub's own local backend still works, against the new carrier

- `tools/evolve.py` `get_backend("openai"|"local"|"llm")` → `OpenAIBackend`, default
  endpoint `http://localhost:8080/v1` (default model `gpt-4` — should be overridden
  to a real served alias such as `gpu-oracle`). That endpoint answers 200 today
  (Probe 3). So `pipeline evolve --auto --backend openai` delegates to the live local
  plane; `--backend aicp` falls through to the same OpenAIBackend only because
  AICPBackend's own call fails — an accidental, non-deterministic path (the
  decision's Alternative-3 complaint in a different costume).

## Verdict inputs for the page banner

- Decision **principle** (local for validated/mechanical, capable model for
  silent-error synthesis, review gate before maturity promotion): carried — the
  serving plane makes the split physical (BitNet/gpu-logic vs gpu-oracle vs
  Claude-code harness), and the hub's post-chain validators remain the
  deterministic gate.
- Decision **mechanism** (AICP complexity-scoring router, LocalAI profiles,
  :8090 endpoint, thorough/fleet-light profiles): historical — no live carrier on
  ai-workstation as of this probe.