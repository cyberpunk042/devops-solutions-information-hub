---
title: "Synthesis — M083 DFlash Speculative-Decoding Contract Materialized on sovereign-os (gated wrapper + task-type gating + operator overrides), serving plane still OFF on ai-workstation (verified 2026-12-25)"
aliases:
  - "Synthesis — M083 DFlash Contract (2026-12)"
  - "M083 DFlash Speculative-Decoding Contract"
  - "dflash-wrap.sh — Task-Type-Gated Speculative Decoding Wrapper"
  - "Synthesis — M083 DFlash Contract Materialized on sovereign-os"
type: source-synthesis
layer: 1
domain: ai-models
status: synthesized
confidence: high
maturity: seed
created: 2026-12-25
updated: 2026-12-26
sources:
  - id: sovereign-os-m083-milestone
    type: file
    file: "/home/jfortin/sovereign-os/backlog/milestones/M083-dflash-speculative-decoding-fast-path.md"
    description: "Milestone file (read-only inspection 2026-12-25): M083 'DFlash speculative decoding fast-path (task-type-gated 3× decode acceleration)', epics E0798-E0807, modules M01395-M01411; closes 2026-06 catalog audit gap #2; codified in docs/sdd/026-dflash-speculative-decoding.md."
  - id: sovereign-os-m083-contract-yaml
    type: file
    file: "/home/jfortin/sovereign-os/config/inference/m083-dflash-speculative-decoding.yaml"
    description: "Materialized contract (read-only 2026-12-25): verbatim operator text (dump 1119), gated-wrapper shape, override knobs, per-backend bindings (vllm/llama_cpp/transformers), paper cross-ref arXiv:2602.06036."
  - id: sovereign-os-dflash-wrap-script
    type: file
    file: "/home/jfortin/sovereign-os/scripts/inference/dflash-wrap.sh"
    description: "Gated argv-prefix wrapper (read-only 2026-12-25): DFLASH_ENABLE_OVERRIDE / DFLASH_DISABLE_OVERRIDE (DISABLE wins), DFLASH_PATH default /opt/dflash, graceful degradation when the z-lab/dflash clone is absent (warn + vanilla decoding, never a hard failure), vLLM binding --speculative-config '{\"method\":\"dflash\",...}'."
  - id: sovereign-os-start-oracle-core-dflash-hook
    type: file
    file: "/home/jfortin/sovereign-os/scripts/inference/start-oracle-core.sh"
    description: "Read-only 2026-12-25: ORACLE_DFLASH_DRAFT env knob (default empty, e.g. 'z-lab/Nemotron-3-Nano-Omni-DFlash when published') threaded into VllmBackend.for_oracle_core(dflash_draft_model=...); the systemd unit description itself reads 'vLLM + DFlash on Blackwell (host-resident)'."
  - id: sovereign-os-m083-contract-test
    type: file
    file: "/home/jfortin/sovereign-os/tests/lint/test_m083_dflash_speculative_decoding.py"
    description: "Contract test locking the YAML to spec (present on disk 2026-12-25)."
  - id: hub-backlog-analyst-2026-12-25
    type: wiki
    file: "wiki/log/ops/backlog-2026-12-25.md"
    description: "Hub-side analyst report: M083 likely-delivered on disk (wrapper + config + contract test) but zero '## M083' headings in SHIPPED.md — runtime delivery recorded only under M009; confirm-and-record question pending operator."
  - id: hub-host-probe-2026-12-25
    type: observation
    file: "/etc/sovereign-os/inference-oracle-core.env"
    description: "Live read-only probes 2026-12-25 ~22:5x UTC: /opt/dflash absent; live oracle process (pid 5713, vLLM, Qwen4-35B-A3B-NVFP4 :8083, ctx 524288) shows no --speculative-config in argv; ORACLE_DFLASH_DRAFT unset — serving plane has no speculative decoding active."
tags:
  - ai-models
  - speculative-decoding
  - dflash
  - block-diffusion
  - sovereign-os
  - m083
  - deployment-state
  - source-synthesis
relationships:
  - verb: RELATES TO
    targets:
      - "[[concept-speculative-decoding-block-diffusion|Concept — Speculative Decoding via Block Diffusion]]"
      - "[[src-google-tpu-dflash-diffusion-style-speculative-decoding-3x-speedup-2026-05-04|Synthesis — Google TPU + UCSD DFlash (2026-05-04): 3.13× avg / 6× peak on TPU v5p]]"
      - "[[reference-sovereign-os-current-model-profile-2026-12|Reference — Sovereign-OS Current Models & Active Profile (2026-12)]]"
      - "[[src-sain-01-sovereign-node-spec|Synthesis — SAIN-01 Sovereign AI Node Master Specification]]"
---

# Synthesis — M083 DFlash Contract Materialized; Serving Plane Still OFF (2026-12-25)

## Summary

The sovereign-os **M083 milestone — "DFlash speculative decoding fast-path
(task-type-gated 3× decode acceleration)" — is materialized on disk as real,
contract-locked code**, verified read-only on ai-workstation 2026-12-25: the
gated wrapper `scripts/inference/dflash-wrap.sh`, the spec YAML
`config/inference/m083-dflash-speculative-decoding.yaml` (epics E0798-E0807,
modules M01395-M01411), the contract test
`tests/lint/test_m083_dflash_speculative_decoding.py`, and the
`ORACLE_DFLASH_DRAFT` knob wired through `scripts/inference/start-oracle-core.sh`
into `VllmBackend.for_oracle_core(dflash_draft_model=...)` — the systemd unit
description even reads "Oracle Core — vLLM + DFlash on Blackwell (host-resident)".

**But the serving plane has no speculative decoding active.** Live probes
2026-12-25: `/opt/dflash` (the wrapper's default `DFLASH_PATH`) does not exist;
`ORACLE_DFLASH_DRAFT` is unset (the start script's own comment names
"z-lab/Nemotron-3-Nano-Omni-DFlash when published" as the future value); and
the live oracle process (pid 5713, vLLM serving Qwen4-35B-A3B-NVFP4 on :8083,
max_model_len 524288) carries **no `--speculative-config`** in its argv. So
M083 is best described as **delivered-as-plumbing, dormant-as-technique** —
which is exactly the state the design anticipated (E0804 graceful degradation:
absent install → vanilla decoding + clearly-tagged downshift, never a hard
failure).

## Key Insights

- **The wrapper gates BEFORE the backend sees argv (E0801).** `dflash-wrap.sh`
  is an argv-prefix wrapper: it evaluates the task-type gate and override
  knobs first, then appends backend-specific flags —
  vLLM gets `--speculative-config '{"method":"dflash","path":...}'`,
  llama.cpp gets `--draft-model ${DFLASH_PATH}/draft.gguf`, transformers gets a
  PYTHONPATH + generation-strategy env binding (E0803). Gating before argv
  means the backend never learns about DFlash unless the gate opened.
- **The task-type gate operationalizes the entropy gradient.** The contract's
  operator text (verbatim, sacrosanct) is: *"with code task on model that fit
  in memory like any functional model in general it can work 3 times faster,
  does not work on creative tasks in general but interesting topic and place of
  introspection and knowledge"* (dump 1119). The materialized contract records
  `task_type_gain: {speedup: "3x on code (+math per paper)", does_not_work_on:
  "creative tasks"}` and cross-references arXiv:2602.06036 — the same
  math > code > conversation acceptance-rate pattern the hub's concept page
  explains mechanistically ([[concept-speculative-decoding-block-diffusion]]).
  The router task-type signal (E0806, `classify_task_type` +
  `X-Sovereign-Task-Type` header) is the runtime feed for that gate.
- **Operator overrides with a deterministic precedence (E0802).**
  `DFLASH_ENABLE_OVERRIDE=1` force-enables for any task type;
  `DFLASH_DISABLE_OVERRIDE=1` force-disables; **DISABLE wins when both are
  set**. The wrapper logs its `DECISION_REASON` either way — the E0800
  introspection mandate ("the integration must surface its decision to the
  operator") made structural, not aspirational.
- **Delivery-vs-recording gap (hub-side, operator-owned).** The hub's
  sovereign-os backlog analyst has carried M083 as the top "likely-delivered —
  please confirm & record" item since 2026-12-23: wrapper + config + contract
  test are on disk, but SHIPPED.md has **zero `## M083` headings** — runtime
  delivery is recorded only under the M009 section. Whether M083 "reached
  prod" (as plumbing) and should get a first-class SHIPPED.md section is an
  operator decision; this page records the evidence, not the promotion.
- **Dormancy is the designed steady state, not a failure.** With no draft
  checkpoint published for the box's current targets (Qwen4 NVFP4 oracle has no
  DFlash draft; the start script itself waits "when published"), the graceful
  degradation path is the correct operating mode: the fast path is wired,
  observable, and one env var + a `git clone` away from live. Bonsai 2.5's
  built-in MTP draft head remains the *other* speculative-decoding path on this
  box's horizon (downloaded, not serving) — see
  [[concept-speculative-decoding-block-diffusion|block-diffusion concept page]]
  and [[reference-sovereign-os-current-model-profile-2026-12|live profile
  page]].

## Relationship to the May-2026 knowledge

The hub already carried DFlash's *research* layer since 2026-05-08
([[src-google-tpu-dflash-diffusion-style-speculative-decoding-3x-speedup-2026-05-04|Google TPU DFlash synthesis]]:
3.13× avg / 6× peak on TPU v5p; 2.29× E2E vs 1.30× EAGLE-3 on Llama-3.1-8B)
and the mechanism layer since 2026-05-15 (block-diffusion drafting,
bidirectional attention, acceptance-rate/entropy story). M083 is the
**deployment-contract layer**: the point where the operator's verbatim
"3× on code, not creative" observation became a lint-locked YAML contract, a
gated wrapper, override knobs, and observability on the actual serving box.
The chain research → mechanism → contract is now complete in this hub; what
remains open is purely empirical (E0807: benchmark the 3× claim on the
operator's real code+math workload — requires a published draft checkpoint for
the live targets).

## How This Connects — Navigate From Here

| Direction | Go To |
|-----------|-------|
| Mechanism layer (how block-diffusion drafting works) | [[concept-speculative-decoding-block-diffusion\|Speculative Decoding via Block Diffusion]] |
| Research layer (TPU numbers, EAGLE-3 comparison) | [[src-google-tpu-dflash-diffusion-style-speculative-decoding-3x-speedup-2026-05-04\|Google TPU DFlash synthesis]] |
| Live serving ground truth | [[reference-sovereign-os-current-model-profile-2026-12\|Sovereign-OS Current Models & Active Profile]] |
| Where the operator's DFlash addition entered the spec | [[src-sain-01-sovereign-node-spec\|SAIN-01 Sovereign Node Spec]] |

## Relationships

- COMPLEMENTS: [[concept-speculative-decoding-block-diffusion|Speculative Decoding via Block Diffusion]] (mechanism layer this contract operationalizes)
- GROUNDS: [[src-sain-01-sovereign-node-spec|SAIN-01 Sovereign Node Spec]] (the operator's DFlash addition, Block 7 postscript)
- RELATED TO: [[reference-sovereign-os-current-model-profile-2026-12|Sovereign-OS Current Models & Active Profile]] (serving-plane state: DFlash OFF, MTP path pending)
- RELATED TO: [[src-google-tpu-dflash-diffusion-style-speculative-decoding-3x-speedup-2026-05-04|Google TPU DFlash synthesis]] (research-layer evidence for the same technique)

## Backlinks

[[concept-speculative-decoding-block-diffusion|Speculative Decoding via Block Diffusion]]
[[src-sain-01-sovereign-node-spec|SAIN-01 Sovereign Node Spec]]
[[Sovereign-OS Current Models & Active Profile]]
[[src-google-tpu-dflash-diffusion-style-speculative-decoding-3x-speedup-2026-05-04|Google TPU DFlash synthesis]]
