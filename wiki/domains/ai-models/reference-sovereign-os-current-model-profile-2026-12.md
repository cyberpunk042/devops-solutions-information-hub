---
title: "Sovereign-OS current models & active profile (2026-12)"
aliases:
  - "Sovereign-OS current models & active profile (2026-12)"
type: reference
layer: 2
maturity: seed
domain: ai-models
status: synthesized
confidence: high
created: 2026-12-21
updated: 2026-12-30
sources:
  - id: probe-serving-plane-stability-2026-12-30
    type: observation
    file: wiki/log/2026-12-30-serving-plane-muse-glimmer-stability-probe-2.md
    description: "Read-only probe 2026-12-30 ~11:39 UTC: muse-glimmer-qwen4-dual switch stable — same pids 3308370/3308791/3315057 as the 2026-12-29 row, GPU memory resident (90.9 GB oracle / 29.2 GB logic), vault 24 entries, 32 orchestration YAMLs, HEAD d9872b29, ollama 0.40.25 idle-resident."
  - id: probe-ollama-idle-keeper-2026-12-30
    type: observation
    file: wiki/log/2026-12-30-ollama-idle-keeper-qwen25-14b-ground-truth-probe.md
    description: "Read-only probe 2026-12-30 ~05:4x UTC: a SIXTH local serving surface the page did not previously track — ollama.service (enabled, pid 5649, up with the 2026-12-25 boot fleet; drop-in gpu-pin.conf → CUDA_VISIBLE_DEVICES=2, the RTX 4090) serving Ollama 0.40.25 on :11434 with exactly one model, qwen2.5:14b (Q4_K_M, ~8.4 GB, pulled 2026-12-24 09:45 EST). Idle: no model resident in GPU memory at probe time, no inference loads in the journal since 2026-12-24, and zero references to ollama/11434 in any orchestration profile YAML (only a commented-out allowlist line in profiles/sain-01.yaml + the M068/R242 toolchain-catalog backlog flag). Consumer unknown; no retirement recommendation made."
  - id: probe-muse-glimmer-stability-2026-12-29
    type: observation
    file: wiki/log/2026-12-29-serving-plane-muse-glimmer-stability-probe.md
    description: "Read-only probe 2026-12-30 00:24 UTC (2026-12-29 evening EST): muse-glimmer-qwen4-dual stable 16 h after switch (same pids 3308370/3308791/3315057); new vault entry Muse-Glimmer-1.5-30B-NVFP4 (24 entries); default-profile pointer file names muse-glimmer-qwen4-dual; profile YAML cites OpenClaw-tested-through-408,292-input-tokens on Logic."
  - id: probe-serving-plane-switch-2026-12-28
    type: observation
    file: wiki/log/2026-12-28-serving-plane-switch-muse-glimmer-probe.md
    description: "Read-only probe 2026-12-28 ~09:40 EST: serving plane SWITCHED — /etc/sovereign-os/active-runtime-profile now muse-glimmer-qwen4-dual; logic :8082 = Muse-Glimmer-1.5-30B-NVFP4 (vLLM, 5090, 524288 ctx); oracle unchanged Qwen4 NVFP4; profile catalog 32 YAMLs."
  - id: probe-serving-plane-2026-12-28
    type: observation
    file: wiki/log/2026-12-28-serving-plane-profile-catalog-probe.md
    description: "Read-only probe 2026-12-28 07:1x UTC: serving plane + profile catalog + repo HEAD all unchanged (confirmation-only; boot 2026-12-25 17:51, pids 5656/5658/5660/5711/5713, active profile qwen4-nvfp4-dual-candidate, 31 orchestration YAMLs, 23 vault entries, HEAD d9872b29)."
  - id: probe-serving-plane-2026-12-27
    type: observation
    file: wiki/log/2026-12-27-serving-plane-reboot-probe.md
    description: "Read-only probe 2026-12-27 13:0x UTC: serving plane unchanged; correction — current pids 5656/5658/5660/5711/5713 date from the 2026-12-25 17:51 boot, not the 2026-12-24 09:02 boot; repo/vault/profile state unchanged."
  - id: sovereign-os-repo-live-2026-12-21
    type: observation
    project: sovereign-os
    path: profiles/orchestration/
    description: "Live read of ~/sovereign-os (main @ 9a0e64e8) + /etc/sovereign-os on ai-workstation, 2026-12-21: active-runtime-profile, inference env files, gateway /v1/models on :8081-:8085."
  - id: sovereign-os-repo-live-2026-12-24
    type: observation
    project: sovereign-os
    path: profiles/orchestration/
    description: "Live re-probe 2026-12-24 ~23:4x UTC (post-boot): /etc/sovereign-os/active-runtime-profile, gateway /v1/models on :8081-:8085, ps process identities/PIDs, vault Bonsai dirs, nvidia-smi, ~/sovereign-os HEAD d9872b29."
  - id: operator-directive-info-hub-outdated
    type: directive
    file: raw/notes/2026-12-21-operator-directive-info-hub-outdated-openarms-deprecated.md
    title: "Operator directive 2026-12-21 — refresh latest models / best profile for sovereign-os"
  - id: hub-host-probe-2026-12-25
    type: observation
    file: "/etc/sovereign-os/active-runtime-profile"
    description: "Read-only re-probe 2026-12-25 04:4x UTC: active profile, gateway /v1/models :8081-:8085, ps identities, vault Bonsai/dspark dirs, production gateway :8787 binary + route-limit probes."
  - id: probe-gemma4-family-2026-12-26
    type: observation
    file: wiki/log/2026-12-26-gemma4-family-upstream-and-candidate-staging-probe.md
    description: "Read-only probe 2026-12-26 ~19:2x UTC: HF-API live Gemma-4 family verification (google/gemma-4-{E2B,E4B,12B,31B}-it + litert-community E2B LiteRT artifact), gemma4-dual-agent-candidate profile staging state, serving-plane re-verification, vault absence of Gemma4 weights."
  - id: probe-bitnet-gguf-2026-12-26
    type: observation
    file: wiki/log/2026-12-26-bitnet-gguf-repo-and-serving-plane-probe.md
    description: "Read-only probe 2026-12-26 ~19:5x UTC: HF-API re-verification of microsoft/bitnet-b1.58-2B-4T{,-gguf}, pulse serving-artifact confirmation, serving plane + fleet unchanged."
tags: [ai-models, sovereign-os, sain-01, model-routing, qwen4, gpt-oss, nemotron, bitnet, bge, runtime-profile, live-ground-truth]
---

# Sovereign-OS current models & active profile (2026-12)

## Summary

> [!note] Re-verification 2026-12-30 (evolution-agent, on the box)
> The muse-glimmer switch is **stable and unchanged** from the 2026-12-29
> stability row: same serving processes (pids 3308370 pulse / 3308791 oracle /
> 3315057 logic, all 2026-12-28), GPU memory still resident on both new
> generation cards (nvidia-smi: 90936 MiB oracle + 29198 MiB logic + embed/rerank
> pair + ~84 MiB ollama idle-resident); vault still 24 entries; profile catalog
> still 32 YAMLs (26 tracked + 6 untracked); ~/sovereign-os HEAD still d9872b29;
> boot generation still 2026-12-25 17:51. Ollama :11434 still answers 0.40.25
> (idle keeper, unchanged). Evidence:
> [[2026-12-30-serving-plane-muse-glimmer-stability-probe-2|Ground-truth probe
> 2026-12-30 — serving plane + vault + profile catalog]] (adding ≠ discarding;
> prior rows kept).

> [!note] Addition 2026-12-30 (evolution-agent, on the box) — sixth serving
> surface: Ollama idle keeper
> The box runs a **sixth local inference surface outside the :8081–:8085
> gateway**: `ollama.service` (enabled; pid 5649, up with the 2026-12-25 boot
> fleet) serving **Ollama 0.40.25 on :11434**, GPU-pinned via drop-in
> `gpu-pin.conf` (`CUDA_VISIBLE_DEVICES=2` → the RTX 4090), holding exactly one
> model — **`qwen2.5:14b`** (GGUF Q4_K_M, ~8.4 GB, pulled 2026-12-24 09:45
> EST). It is **idle**: no model resident in GPU memory at probe time, no
> journal inference loads since 2026-12-24, and **no orchestration profile or
> gateway tier references it** (only a commented-out fence-allowlist line in
> `profiles/sain-01.yaml` and the M068/R242 toolchain-catalog backlog flag).
> Consumer unknown — recorded as observation only; no retirement recommendation
> (asset retirement stays with the operator). Evidence:
> [[2026-12-30-ollama-idle-keeper-qwen25-14b-ground-truth-probe|Ground-truth
> probe 2026-12-30 — Ollama idle keeper]] (adding ≠ discarding; everything
> below retained).

> [!note] Re-verification 2026-12-29 (evolution-agent, on the box)
> The 2026-12-28 muse-glimmer switch is **stable and now formalized**: same
> serving pids (3308370 pulse / 3308791 oracle Qwen4 NVFP4 / 3315057 logic
> Muse-Glimmer-1.5-30B-NVFP4, all from 2026-12-28 08:35–08:37) 16 h later;
> `default-profile` pointer file in `profiles/orchestration/` (created
> 2026-12-29 08:49 EST, untracked) explicitly names `muse-glimmer-qwen4-dual`;
> vault gained `Muse-Glimmer-1.5-30B-NVFP4` (24 entries, was 23; the old
> `Ternary-Bonsai-27B-dspark` 59 GB dir is still on disk, retirement still
> queued); no Gemma4 dir yet. Profile-YAML upgrade: the muse-glimmer profile
> description states **"OpenClaw tested through 408,292 input tokens on
> Logic"** — partial context qualification done, readiness still *candidate*
> (hardware qualification broader than that 408K test still pending). Evidence:
> [[2026-12-29-serving-plane-muse-glimmer-stability-probe|Ground-truth probe
> 2026-12-29 — muse-glimmer stability]] (adding ≠ discarding; prior rows kept).

> [!warning] Serving-plane update — 2026-12-28 (evolution-agent probe ~09:40 EST)
> The active runtime profile has **switched again**: `/etc/sovereign-os/
> active-runtime-profile` now reads **`muse-glimmer-qwen4-dual`** (was
> `qwen4-nvfp4-dual-candidate`). The box is live on the new candidate profile
> as of ~08:35 EST 2026-12-28: **oracle :8083 = Qwen4-35B-A3B-NVFP4 vLLM
> 524288 ctx (unchanged)**; **logic :8082 = Muse-Glimmer-1.5-30B-NVFP4 vLLM
> 524288 ctx on the RTX 5090** (replacing Qwen4 GGUF; `--tool-call-parser
> muse_glimmer`, fp8 KV). Pulse BitNet + BGE embed/rerank unchanged. Profile
> readiness=candidate — its own YAML says "Muse hardware testing pending".
> Muse-Glimmer-1.5-30B-NVFP4 is HF-verified (meta-models, sha 10be8b0a,
> apache-2.0, created 2026-12-10) and cataloged (`muse-glimmer-1.5-30b-nvfp4`).
> Evidence: [[2026-12-28-serving-plane-switch-muse-glimmer-probe|Ground-truth
> probe 2026-12-28 — serving plane switched]]. Everything below the banners is
> the preserved prior-generation record (adding ≠ discarding).

Ground-truth snapshot (2026-12-21) of the sovereign-os local inference plane:
the active runtime profile is **`qwen4-nvfp4-dual-candidate`** (Qwen4 NVFP4
Oracle at 512K on the RTX PRO 6000 + Qwen4-35B-A3B GGUF Logic at 128K,
readiness=candidate). ~~while the actually-serving tiers run gpt-oss-120b
(oracle), Nemotron-3-Nano-Omni-30B (logic)~~ **Corrected 2026-12-21 (late
re-verification): the actually-running GPU tiers are Qwen4 on both — NVFP4
vLLM oracle :8083 + GGUF llama.cpp logic :8082 — i.e. the box is live on the
candidate profile; the gpt-oss/Nemotron names came from stale static IaC env
files, not from running processes.** Also serving: BitNet b1.58 (pulse/CPU),
and BGE-M3 + reranker (embed/rerank on the 4090 eGPU). The profile catalog has
grown to 31 orchestration profiles (2026-12-26: +gemma4-dual-agent-candidate,
staged-not-activated) across the qwen4/qwen38/qwythos/deepseek/GLM/gemma4
families — all post-dating the hub's 2026-07-02 handwritten routing catalog,
whose doctrine (task × hardware tier) stands but whose concrete entries are
superseded for live routing. **Operator quality verdict (2026-12-21): gpt-oss-120b
and Nemotron-3-Nano-Omni-30B are bad; the good models are qwen flash next,
qwen4, and bonsai 2.5 — and since the profile switch, qwen4 IS what's serving.**

> [!info] Why this page exists
> Operator directive 2026-12-21 (verbatim): *"the second-brain /
> devops-information-hub is outdated, it still talk about openarms but that is
> deprecated, an old idea no longer needed, and also there is a bunch of
> knowledge such as the latest models / best profile for sovereign-os"*.
> The hub's model knowledge was frozen at the 2026-07-02 handwritten routing
> catalog; the live sovereign-os inference plane has moved since. This page is
> the 2026-12-21 ground-truth snapshot. It ages fast — re-verify against
> `profiles/orchestration/` + `/etc/sovereign-os/active-runtime-profile` before
> relying on it.

## Operator quality verdict (2026-12-21, verbatim)

> "gpt-oss-120b (oracle :8083), Nemotron-3-Nano-Omni-30B are bad. its the
> qwen flash next and qwen4 and bonsai 2.5 that are good"

| Verdict | Models |
|---------|--------|
| **BAD** | gpt-oss-120b (named in stale IaC oracle config; NOT actually serving since the Qwen4 profile switch), Nemotron-3-Nano-Omni-30B (same — stale logic config) |
| **GOOD** | **Qwen Flash-Next** (`Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S`, oracle candidate), **Qwen4** (`Qwen4-35B-A3B` NVFP4/GGUF, active candidate profile), **Bonsai 2.5** — verified online 2026-12-21: `prism-ml/Ternary-Bonsai-2.5-27B-GGUF`
(released 2026-11-24, Apache 2.0; base Qwen3.8-27B hybrid-attention; ternary g128,
1.76 bpw / 5.93 GB PTQ1_0; 262K context; agentic + tool-calling focus — averages
77.2 across τ²/τ³-Bench, BFCL v3/v4, AppWorld ≈ FP16's 77.7; SWE-bench Verified
75.6; MTP draft head for 1.5–1.8× decode; Q2_0 runs on stock llama.cpp).
**Provisioning 2026-12-21:** sovereign-os catalog entry `Ternary-Bonsai-2.5-27B`
(verified-real, revision 28a7093c) added; the OLD Ternary-Bonsai-27B / -dspark /
-vision catalog entries REMOVED per operator "you can replace the old bonsai,
cleanup and all"; `bonsai-27b-test` orchestration profile repointed to Bonsai
2.5 Q2_0 on the 5090 logic tier; vault download via the allowlisted
`sovereign-osctl models download` job in progress; old 59 GB
Ternary-Bonsai-27B-dspark vault directory queued for retirement. Source: HF
model card (fetched 2026-12-21) |

**Provisioning update 2026-12-22 (verified on the box):** the Bonsai 2.5 vault
download **completed** — `/mnt/vault/models/Ternary-Bonsai-2.5-27B/` now holds
`Ternary-Bonsai-2.5-27B-Q2_0.gguf` (7.7 GB), `Ternary-Bonsai-2.5-27B-Q2_0-mtp.gguf`
(the MTP draft head, 7.9 GB), and `Ternary-Bonsai-2.5-27B-mmproj-Q8_0.gguf`
(0.6 GB multimodal projector), 16 GB total, dir mtimes 2026-12-21 10:56–11:04.
Not yet serving: no bonsai process in `ps` and `:8081-:8085` all still answer
Qwen4/BitNet/BGE — `bonsai-27b-test` remains a benchmark-only profile, as
designed. The old `Ternary-Bonsai-27B-dspark` 59 GB directory is still on disk
(retirement still queued, not executed). Serving plane otherwise unchanged:
re-probed 2026-12-22 09:2x UTC — oracle `:8083` gpu-oracle Qwen4 NVFP4
(vLLM, 524288 ctx), logic `:8082` gpu-logic Qwen4 GGUF (llama-server), pulse
`:8081` BitNet b1.58, embed/rerank `:8084/:8085` BAAI bge-m3 + bge-reranker-v2-m3;
`/etc/sovereign-os/active-runtime-profile` still `qwen4-nvfp4-dual-candidate`;
three-card fleet confirmed via nvidia-smi (RTX PRO 6000 Blackwell 96 GB +
RTX 5090 32 GB + RTX 4090 24 GB). |

**Re-verification 2026-12-24 (evolution-agent, on the box — post-boot):** the host
**rebooted 2026-12-24 09:02** and all five inference tiers came back up together
(new PIDs, all started 09:02:14): oracle `:8083` gpu-oracle Qwen4 NVFP4 (vLLM,
524288 ctx, pid 5702), logic `:8082` gpu-logic Qwen4-35B-A3B-UD-Q4_K_XL GGUF
(llama-server qwen4-src build, 131072 ctx, pid 5701), pulse `:8081` BitNet b1.58
2B i2_s (llama-server, pid 5658), embed/rerank `:8084/:8085` BAAI bge-m3 +
bge-reranker-v2-m3 (vLLM, pids 5659/5662). Same models, same
`qwen4-nvfp4-dual-candidate` active profile, three-card fleet unchanged (RTX PRO
6000 Blackwell Max-Q 97887 MiB + RTX 5090 32607 MiB + RTX 4090 24564 MiB,
nvidia-smi) — the serving plane survived the reboot identical. The 2026-12-23
re-verification above stays valid as history, but its PIDs (22140/21985/21838)
are stale — use this row for current process identity. Bonsai 2.5 vault files
unchanged (Q2_0 7.7 GB + Q2_0-mtp 7.9 GB + mmproj-Q8_0 0.6 GB); still NOT
serving (zero bonsai processes); `bonsai-27b-test` remains benchmark-only. Old
`Ternary-Bonsai-27B-dspark` 59 GB dir still on disk (retirement still queued).
`profiles/orchestration/` still 30 profiles with no commits since 2026-12-21;
~/sovereign-os HEAD is now d9872b29 (sudoers converge.sh allowlist draft, not
profile-affecting).

**Re-verification 2026-12-25 (evolution-agent, on the box):** serving plane
unchanged from the 2026-12-24 row — all five tiers still the same processes
(pids 5658/5659/5662/5701/5702, started 2026-12-24 09:02), `/v1/models` on
:8081-:8085 answers BitNet / gpu-logic / gpu-oracle Qwen4 NVFP4 (524288 ctx) /
BGE-M3 / bge-reranker; `/etc/sovereign-os/active-runtime-profile` still
`qwen4-nvfp4-dual-candidate`; Bonsai 2.5 vault files unchanged and still NOT
serving; old `Ternary-Bonsai-27B-dspark` 59 GB dir still on disk (retirement
still queued); `profiles/orchestration/` still 30 YAMLs; ~/sovereign-os HEAD
still d9872b29. **New transport-plane fact (verified live):** the production
gateway on :8787 now runs the 2026-12-24 large-context rebuild — a 1.5 MB POST
to `/v1/chat/completions` returns 200 (32 MiB cap on generation routes) while
`/v1/embeddings` still refuses >1 MiB with 413; `/usr/local/bin/sovereign-gatewayd`
is byte-identical to the repo's release build. See
[[src-gateway-large-context-transport-correction-2026-12-24|Gateway large-context
transport correction (2026-12-24)]] for the full evidence card.

**Re-verification 2026-12-26 (evolution-agent, on the box + HF-API):** serving
plane unchanged from the 2026-12-24/25 rows — all five tiers still the same
processes (pids 5656/5658/5660/5711/5713, started 2026-12-24 09:02), `/v1/models`
answers BitNet / gpu-logic / gpu-oracle Qwen4 NVFP4 / BGE-M3 / bge-reranker;
`/etc/sovereign-os/active-runtime-profile` still `qwen4-nvfp4-dual-candidate`;
three-card fleet unchanged (nvidia-smi); ~/sovereign-os HEAD still d9872b29.
**One new fact:** `profiles/orchestration/` now holds **31 YAMLs** — the new
`gemma4-dual-agent-candidate` (untracked on disk, operator directive 2026-12-25
"Gemma4 profile") stages Gemma-4 31B BF16 oracle @ 256K target + 26B-A4B QAT Q4_0
logic @ 256K target, and its eval doc
(`docs/evaluations/gemma4-dual-candidate-2026-12-25.md`) states explicitly:
**"Not activated or hardware-qualified"** and "Existing profile stays active."
Gemma4 weights are **not yet on the vault** (`/mnt/vault/models` carries no
Gemma4 dir — the profile's `model_path`s point at not-yet-downloaded artifacts).
Same-day HF-API probes also confirm the live Gemma-4 upstream family
(`google/gemma-4-{E2B,E4B,12B,31B}-it` all live, 1.2M–4.4M downloads) — see the
evidence card
[[2026-12-26-gemma4-family-upstream-and-candidate-staging-probe|Gemma-4 family
upstream + candidate staging probe (2026-12-26)]]. Evidence:
wiki/log/2026-12-26-gemma4-family-upstream-and-candidate-staging-probe.md.
A later same-day pass (~19:5x UTC) re-confirmed the serving plane identical and
re-verified the BitNet GGUF upstream (`microsoft/bitnet-b1.58-2B-4T-gguf`,
sha `a1f2f1c7`, 18,831 dl — the vault pulse artifact matches the repo
file-for-file); evidence
[[2026-12-26-bitnet-gguf-repo-and-serving-plane-probe|BitNet GGUF repo +
serving-plane probe (2026-12-26)]].

**Re-verification 2026-12-27 (evolution-agent, on the box):** serving plane
unchanged from the 2026-12-24/25/26 rows — all five tiers still the same
processes, `/v1/models` answers BitNet / gpu-logic / gpu-oracle Qwen4 NVFP4
(524288 ctx) / BGE-M3 / bge-reranker; `/etc/sovereign-os/active-runtime-profile`
still `qwen4-nvfp4-dual-candidate`; three-card fleet unchanged (nvidia-smi);
~/sovereign-os HEAD still d9872b29; `profiles/orchestration/` still 31 YAMLs
(5 untracked, incl. the staged-not-activated `gemma4-dual-agent-candidate`);
vault unchanged (23 entries, no Gemma4 dir, Bonsai 2.5 files untouched,
`Ternary-Bonsai-27B-dspark` retirement still queued). **One correction:** the
pids listed in the 2026-12-26 row above (5656/5658/5660/5711/5713) are still
current, but they **started Fri 2026-12-25 17:51:5x with the host boot**
(`who -b` / `uptime -s`: 2026-12-25 17:51), not 2026-12-24 09:02 — the
"started 2026-12-24 09:02" label belongs to the previous boot generation
(the 2026-12-25 17:51 boot was already noted in the BitNet GGUF probe's
source line). Evidence:
[[2026-12-27-serving-plane-reboot-probe|Serving-plane reboot probe
(2026-12-27)]].

**Re-verification 2026-12-28 (evolution-agent, on the box):** confirmation-only
row — every observable identical to the 2026-12-27 row: same boot generation
(2026-12-25 17:51), same five serving processes (pids
5656/5658/5660/5711/5713), `/v1/models` answers BitNet / gpu-logic /
gpu-oracle Qwen4 NVFP4 (max_model_len 524288, root
`/mnt/vault/models/Qwen4-35B-A3B-NVFP4`) / BGE-M3 / bge-reranker; active
profile still `qwen4-nvfp4-dual-candidate`; three-card fleet unchanged
(nvidia-smi); ~/sovereign-os HEAD still d9872b29; `profiles/orchestration/`
still 31 YAMLs (26 tracked + 5 untracked, incl. the staged-not-activated
`gemma4-dual-agent-candidate`); vault still 23 entries (no Gemma4 dir, Bonsai
2.5 untouched, `Ternary-Bonsai-27B-dspark` retirement still queued,
operator-owned). Evidence:
[[2026-12-28-serving-plane-profile-catalog-probe|Serving-plane + profile
catalog probe (2026-12-28)]].

**Standing rule: "what is serving" ≠ "what is good."** As of the late
2026-12-21 re-verification the serving plane has already converged toward the
good models (Qwen4 both GPU tiers), but the rule stands: verify serving state
by probing processes/`/v1/models`, and never read the static env files as
reality. Do not present any serving table as a quality endorsement.

**Re-verification 2026-12-23 (evolution-agent, on the box):** serving plane
unchanged — oracle `:8083` gpu-oracle Qwen4 NVFP4 (vLLM, pid 22140, max_model_len
524288), logic `:8082` gpu-logic Qwen4-35B-A3B GGUF (llama-server pid 21985),
pulse `:8081` BitNet b1.58 2B i2_s (llama-server pid 21838, up since Dec 18),
embed/rerank `:8084/:8085` BAAI bge-m3 + bge-reranker-v2-m3 (vLLM); active profile
still `qwen4-nvfp4-dual-candidate`; three-card fleet still RTX PRO 6000 Blackwell
Max-Q 96 GB + RTX 5090 + RTX 4090 (nvidia-smi). Bonsai 2.5 vault files unchanged
(Q2_0 7.7 GB + Q2_0-mtp 7.9 GB + mmproj-Q8_0 0.6 GB); still NOT serving — zero
bonsai processes; `bonsai-27b-test` remains benchmark-only. Old
`Ternary-Bonsai-27B-dspark` 59 GB dir still on disk (retirement still queued).
**Draft-accel note:** the Bonsai 2.5 MTP draft head that sits on the 5090-capable
logic path is a real, shipping speculative-decoding path (1.5–1.8× decode on
NVIDIA GPUs, per PrismML) — see [[concept-speculative-decoding-block-diffusion]]
for the layered 2026-12-23 update; DFlash itself is still OFF (no dflash binary).

Repo-side corroboration (verified 2026-12-21): `qwen38-flash-next-256k` carries
`readiness: ready` (passed 128K/230K retrieval + OpenClaw tool checks
2026-10-06, with documented limits); `qwen4-nvfp4-dual-candidate` is
readiness=candidate; `bonsai-27b-test` is an explicit benchmark-only profile
("without substituting it for the requested Qwen coding profile").

## Active runtime profile (best current profile for sovereign-os)

> [!warning] Superseded 2026-12-28 — active profile is now
> **`muse-glimmer-qwen4-dual`** (Muse-Glimmer-1.5-30B-NVFP4 logic @ 524288
> vLLM on the 5090 + Qwen4 NVFP4 oracle @ 524288 on the PRO 6000; readiness
> candidate, hardware testing pending). The `qwen4-nvfp4-dual-candidate`
> section below is the preserved prior generation (active 2026-12-21 →
> 2026-12-28 ~08:35 EST). Profile catalog is now **32 YAMLs** (26 tracked +
> 6 untracked).

**`qwen4-nvfp4-dual-candidate`** is what `/etc/sovereign-os/active-runtime-profile`
points to on ai-workstation as of 2026-12-21:

| Allocation | Tier | Hardware | Model | Context | Engine |
|------------|------|----------|-------|---------|--------|
| Qwen4 Oracle | oracle | cuda:1 (RTX PRO 6000 96GB) | Qwen4 NVFP4 mixed-precision (ModelOpt) | 512K | vLLM (isolated 0.36.0rc1 nightly) |
| Qwen4 Logic | logic | cuda:1→llama.cpp | Qwen4-35B-A3B-UD-Q4_K_XL (GGUF) | 128K | llama.cpp |

- Readiness: **candidate** — 495K-token distinct-archive retrieval passed; broader
  coding + vision qualification pending
  (`docs/evaluations/qwen4-nvfp4-qualification-2026-12-18.md`).
- Prereqs verified 2026-12-18: pinned NVIDIA checkpoint downloaded+verified;
  Qwen4 native architecture, reasoning/tool parsers, ModelOpt mixed precision
  verified on SM120.

## Actually-serving tiers right now (gateway :8081-:8085, 2026-12-21)

> [!warning] Superseded 2026-12-28 — live tiers as of ~09:40 EST probe:
> :8081 pulse BitNet i2_s (llama-server pid 3308370) · :8082 gpu-logic
> **Muse-Glimmer-1.5-30B-NVFP4** 524288 ctx (vLLM pid 3315057, RTX 5090) ·
> :8083 gpu-oracle Qwen4-35B-A3B-NVFP4 524288 ctx (vLLM pid 3308791) ·
> :8084/:8085 BGE embed/rerank unchanged. The 2026-12-21→27 table below
> (Qwen4 GGUF logic) is preserved verbatim per adding-≠-discarding.

> [!warning] Serving-plane correction — 2026-12-21 (late re-verification)
> The first same-day snapshot of this page recorded the serving tiers as
> gpt-oss-120b (oracle :8083) + Nemotron-3-Nano-Omni-30B (logic :8082), taken
> from the static `/etc/sovereign-os/inference-*.env` IaC files. A later
> re-verification on 2026-12-21 (live `ps` + `/v1/models` probes) shows that is
> **stale config, not running state**: after the `qwen4-nvfp4-dual-candidate`
> profile switch + restart, the *actually-running* processes are Qwen4 on both
> GPU tiers (oracle vLLM pid 22140 since Dec18; logic llama-server since
> Dec18). The static env files (mtimes 2026-08-21 / 2026-09-10) still name the
> old models; the launchers read each tier's model from the active-profile YAML
> at restart, so the env-file names are drift, not reality. Original snapshot
> retained below verbatim per adding-≠-discarding.

**Correction (verified 2026-12-21 via `ps aux` + gateway `/v1/models`):**

| Port | Tier id | Actually serving (live processes) | Evidence |
|------|---------|-----------------------------------|----------|
| 8081 | pulse | BitNet b1.58 2B (ggml-model-i2_s) | llama-server pid 21838, since Dec18 |
| 8082 | gpu-logic | **Qwen4-35B-A3B-UD-Q4_K_XL (GGUF)** at 131072 ctx, alias `gpu-logic` | llama-server (qwen4-src build) pid 21985, RTX 5090 |
| 8083 | gpu-oracle | **Qwen4-35B-A3B-NVFP4** at 524288 ctx, `--tool-call-parser qwen4 --reasoning-parser qwen4` | vLLM pid 22140, RTX PRO 6000 |
| 8084 | gpu-embed | BAAI bge-m3 | vLLM pooling, 4090 eGPU |
| 8085 | gpu-rerank | bge-reranker-v2-m3 | vLLM pooling, 4090 eGPU |

This is exactly the `qwen4-nvfp4-dual-candidate` active-profile allocation
(Qwen4 NVFP4 Oracle @ 512K cuda:0 + Qwen4 GGUF Logic @ 128K cuda:1), i.e. the
"candidate" profile is what the box is actually running. The operator's
2026-12-21 quality verdict (gpt-oss/Nemotron bad; qwen4 good) therefore already
matches the live serving plane — the mismatch was in the static env files, not
in what answers requests. **Lesson: for serving state, probe processes and
`/v1/models`; treat `/etc/sovereign-os/inference-*.env` as IaC intent only.**

**Superseded first-pass table (static IaC env files, 2026-12-21 morning):**

| Port | Tier id | Serving | Note |
|------|---------|---------|------|
| ~~8081~~ | ~~pulse~~ | ~~BitNet b1.58 2B (ggml-model-i2_s)~~ | CPU conductor — still correct (llama-server pid 21838) |
| ~~8082~~ | ~~gpu-logic~~ | ~~Nemotron-3-Nano-Omni-30B-Reasoning-NVFP4 (served as `gpu-logic`)~~ | from env file LOGIC_MODEL — SUPERSEDED: actual process is Qwen4 GGUF (see correction above) |
| ~~8083~~ | ~~gpu-oracle~~ | ~~gpt-oss-120b (served as `gpu-oracle`)~~ | from inference-oracle-core.env — SUPERSEDED: actual process is Qwen4 NVFP4 vLLM (see correction above) |
| ~~8084~~ | ~~gpu-embed~~ | ~~BAAI bge-m3~~ | vLLM pooling, 4090 eGPU — still correct |
| ~~8085~~ | ~~gpu-rerank~~ | ~~bge-reranker-v2-m3~~ | vLLM pooling, 4090 eGPU — still correct |

Gateway exposes tiers by ROLE, never by card. The `as-deployed` orchestration
profile mirrors exactly this table and is the reality baseline for cockpit/D-21.

## The current profile family (31 orchestration profiles, 2026-12)

`profiles/orchestration/` in sovereign-os now spans these families (the hub's
2026-07 catalog predates all of them):

- **qwen4** — nvfp4-dual-candidate (ACTIVE), oracle-candidate, logic-candidate,
  image-companion, dual-agent — the current frontier bets.
- **qwen38** — dual-agent (+256K / long variants), flash-next, flash-next-dual,
  image-companion.
- **qwythos** — deep-context, dual-memory, local-agent, three-card.
- **deepseek** — deepseek-70b-qwen-dual, oracle-deepseek.
- **glm** — oracle-glm.
- **focus variants** — coding-focus, thinking-focus, hybrid-coding-thinking,
  full-orchestration, full-hybrid, frontier-multifile-specialist.
- **gemma4** — dual-agent-candidate (31B BF16 oracle + 26B-A4B QAT Q4_0 logic,
  both @ 256K targets; on disk since 2026-12-25, **not activated or
  hardware-qualified**, weights not yet on the vault; operator directive
  2026-12-25 "Gemma4 profile").
- **baseline** — as-deployed (live tiers), dense-4090 (2-per-card embed+rerank seed).

## What this supersedes in the hub

- [[reference-local-model-routing-catalog|Local Model Routing Catalog]] (2026-07-02):
  still valid as the *selection-matrix doctrine* (task × hardware tier, ternary-heavy),
  but its concrete entries are superseded for live routing by the sovereign-os
  profile catalog above. The handwritten catalog's ternary/BitNet emphasis lives
  on in the pulse tier + the model-catalog registry (`wiki/config/model-catalog/`).
- SAIN-01 dual-GPU layout: superseded by the three-card SDD-993 build (already
  layered into [[src-sain-01-sovereign-node-spec]]).

## Relationships

- GROUNDS [[sovereign-os — Identity Profile|sovereign-os Identity Profile]] live-inference section.
- SUPERSEDES (live routing) [[reference-local-model-routing-catalog|Local Model Routing Catalog]].
- PART OF [[two-ultimate-solutions-canonical-index|Two ultimate solutions index]].
- RELATED [[concept-speculative-decoding-block-diffusion|DFlash / block-diffusion spec-decode]] — still OFF on this box (no dflash binary); 4090 draft-accel role dormant. Note: Bonsai 2.5's built-in MTP draft head IS a shipping speculative-decoding path on this box's future logic tier (downloaded, not yet serving) — see the concept page's 2026-12-23 update.
- RELATED [[src-m083-dflash-speculative-decoding-contract-2026-12-25|Synthesis — M083 DFlash Contract Materialized (2026-12-25)]] — M083 plumbing (gated wrapper `dflash-wrap.sh`, contract YAML, contract test, `ORACLE_DFLASH_DRAFT` start-script knob) is on disk and lint-locked, but serving state verified still OFF 2026-12-25: `/opt/dflash` absent, `ORACLE_DFLASH_DRAFT` unset, live oracle vLLM argv carries no `--speculative-config` — designed dormant state per E0804 graceful degradation.
- RELATED [[2026-12-30-ollama-idle-keeper-qwen25-14b-ground-truth-probe|Ground-truth probe 2026-12-30 — Ollama idle keeper (qwen2.5:14b on the 4090, :11434)]] — sixth local serving surface outside the gateway tiers; idle, unbound by any profile.

## Backlinks

[[aicp-fallback-chain|AICP Fallback Chain — The 5-Tier Backend Cascade Standard]]
[[routing-review-ritual|AICP Routing Review Ritual — Weekly Routing-Split Review Standard]]
[[deterministic-shell-llm-core|Deterministic Shell, LLM Core]]
[[2026-12-28-serving-plane-profile-catalog-probe|Ground-truth probe 2026-12-28 (hub-evolve) — serving plane + profile catalog + repo HEAD all unchanged]]
[[local-llm-quantization|Local LLM Quantization]]
[[model-weights-manifest|Model Weights Manifest (/mnt/vault/models)]]
[[src-gateway-large-context-transport-correction-2026-12-24|Synthesis — Gateway Large-Context Transport Correction (sovereign-gatewayd, 2026-12-24): 1 MiB → 32 MiB on generation routes; HTTP 413 as a long-context failure mode]]
[[src-gpt-oss-openai-open-weight-moe|Synthesis — gpt-oss: OpenAI's Apache-2.0 Open-Weight MoE Models (20b + 120b)]]
[[src-openaigpt-oss|Synthesis — openai/gpt-oss (OpenAI open-weight models): Apache-2.0 reasoning MoEs, native MXFP4, harmony format, trained-in browser/python tools]]
