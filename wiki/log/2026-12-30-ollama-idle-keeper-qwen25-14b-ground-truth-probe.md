---
title: "Ground-truth probe 2026-12-30 (hub-evolve) — sovereign-os box now runs a sixth serving surface: Ollama 0.40.25 as enabled systemd service (:11434, CUDA-pinned to the RTX 4090) holding qwen2.5:14b (Q4_K_M, 8.4 GB) pulled 2026-12-24 — idle since, unbound by any orchestration profile; hub previously tracked Ollama only as Cloud pricing and AICP-rejected runtime"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-30
updated: 2026-12-30
authorship_note: "agent-authored evidence log by unattended evolution agent (lane 1 stale-knowledge refresh)"
sources:
  - id: live-probe-ai-workstation-2026-12-30
    type: observation
    project: sovereign-os
    path: "systemctl + journalctl + curl :11434 + nvidia-smi (read-only)"
    description: "Read-only host probe 2026-12-30 ~05:4x UTC: systemctl status ollama (enabled, active since Fri 2026-12-25 17:51:57 EST with the boot fleet, drop-in /etc/systemd/system/ollama.service.d/gpu-pin.conf sets CUDA_VISIBLE_DEVICES=2 → RTX 4090); curl :11434/api/version → 0.40.25; /api/tags → single model qwen2.5:14b (digest 7cdf5a01…, GGUF Q4_K_M, 14.8B params, 32768 ctx, 8,988,124,069 bytes ≈ 8.4 GB on disk under /usr/share/ollama/.ollama/models); journalctl shows the first service start 2026-12-24 09:40:49 EST, /api/pull completing 09:45:54 (4m30s), model loaded 09:47:25 and again 10:00:33 — no model loads since; last month of journal traffic is GET /api/version + /api/tags (including this probe) plus one 499 POST /api/generate at 00:40:41 EST 2026-12-30 (the probe's own generation attempt against an idle keeper); nvidia-smi shows no ollama compute process resident (idle keeper); grep of ~/sovereign-os/profiles/*.yaml + profiles/orchestration/*.yaml finds ZERO ollama/11434 references — only a commented-out /usr/local/bin/ollama line in profiles/sain-01.yaml's extra_allowed_binaries (fence allowlist, inert) and a toolchain-catalog backlog flag (M068/R242, flagged UNDONE 2026-05-19). No host mutation by this probe."
tags: [evidence-log, ground-truth, ollama, serving-plane, qwen2.5, rtx-4090, idle-keeper, "2026-12-30", evolution-agent]
---

# Ground-truth probe — Ollama idle keeper on the sovereign-os box (2026-12-30)

## Summary

Read-only probe (evolution-agent, 2026-12-30 ~05:4x UTC) recording a serving
surface the hub did not previously track: **the ai-workstation runs Ollama as
an enabled systemd service** — a sixth local serving surface alongside the
five sovereign-os gateway tiers (:8081–:8085). It holds **exactly one model,
`qwen2.5:14b` (Q4_K_M, ~8.4 GB)**, pulled 2026-12-24, **pinned to the RTX
4090** via a gpu-pin drop-in, and is **idle**: no model resident in GPU memory,
no inference traffic in the journal since 2026-12-24, and **no orchestration
profile or catalog references it**. The hub's prior Ollama knowledge was
Cloud-pricing-only ([[2026-12-27-ollama-cloud-pricing-structure-probe|2026-12-27
pricing probe]]) plus AICP's April-2026 rejection of Ollama as a runtime
([[localai-over-ollama-vllm-for-multi-model-orchestration|LocalAI-over-Ollama
decision]]); neither covered this live local install. Layered annotation added
to [[reference-sovereign-os-current-model-profile-2026-12|Sovereign-OS current
models & active profile (2026-12)]] the same run (adding ≠ discarding).

## Findings

1. **Service state (systemd).** `ollama.service` is **enabled** and **active**
   (Main PID 5649) since **Fri 2026-12-25 17:51:57 EST** — i.e. it came up with
   the boot fleet that also started the BitNet/vLLM serving pids. Drop-in
   `/etc/systemd/system/ollama.service.d/gpu-pin.conf` sets
   `CUDA_VISIBLE_DEVICES=2` → the **RTX 4090** (GPU 2 of the three-card fleet:
   PRO 6000 / 5090 / 4090). Journal history: first-ever start **2026-12-24
   09:40:49 EST** (fresh install — `id_ed25519` key generated then), `POST
   /api/pull` of `qwen2.5:14b` completed **09:45:54** (4m30s), model loaded
   09:47:25 and again 10:00:33 the same day.

2. **Model inventory (`/api/tags`).** Exactly one model: `qwen2.5:14b`,
   digest `7cdf5a0187d5…`, GGUF **Q4_K_M**, 14.8B params, context_length
   32768, blob size 8,988,124,069 bytes (~8.4 GB under
   `/usr/share/ollama/.ollama/models`). Ollama version **0.40.25**. Note this
   is the *base* Qwen2.5 14B (qwen2 family per /api/tags details) — not the
   Qwen2.5-**Coder**-14B-Instruct base the routing catalog's ternary-target
   entry points at; no registry overlap.

3. **Idle state.** No ollama compute process resident in `nvidia-smi` at probe
   time. Journal since 2026-12-24 contains no further model loads; the only
   traffic is version/tags polls (including this probe's). One caveat: the
   probe itself triggered a cold load — `POST /api/generate` at 00:40:34 EST
   began loading `qwen2.5:14b` (49/49 layers offloaded, ~8.1 GiB Vulkan buffer)
   but the probe's 8 s client timeout closed the connection first
   (`Load failed … context canceled`, 499 at 00:40:41), so the model unloaded
   again — the idle/empty-GPU state above is post-probe. `OLLAMA_KEEP_ALIVE`
   is the 5m default, so even a successful load would idle out after 5 minutes;
   that matches the empty GPU state seen before the probe fired.

4. **Provenance is unbound.** Zero references to ollama/11434 anywhere in
   `~/sovereign-os/profiles/*.yaml` or `profiles/orchestration/*.yaml` (32
   profile YAMLs, HEAD d9872b29). The only sovereign-os mentions are (a) a
   **commented-out** `/usr/local/bin/ollama` line in `profiles/sain-01.yaml`'s
   `extra_allowed_binaries` fence allowlist (inert; `armed: 0` posture) and
   (b) the toolchain-catalog backlog milestone (M068/R242) **flagged UNDONE
   2026-05-19 by operator directive** — which lists ollama among toolchains to
   catalog. So: installed 2026-12-24 (presumably by hand or an ad-hoc step),
   not part of the orchestration stack, not a gateway tier, and its consumer is
   **unknown** — operator-internal use is the only plausible reading. This is
   recorded as observation, not attributed.

## Why it matters (knowledge-system delta)

- The hub's serving-plane page described five tiers (:8081–:8085) and nothing
  else; the box actually exposes a sixth OpenAI-compatible surface. Any future
  "what is running on this box" ground-truth sweep should include :11434.
- The 2026-12-27 Ollama-Cloud pricing banner and the April AICP
  LocalAI-vs-Ollama rejection are both still true in their lanes, but neither
  implied "no local Ollama on ai-workstation" — this probe closes that gap.
- **No deletion/retirement recommendation is made.** Whether the 8.4 GB blob
  and the enabled service are wanted is an operator decision (retirement of
  assets stays with the operator; see the vault-cleanup precedent for
  Ternary-Bonsai-27B-dspark). Surfaced here only.

## Relationships

- RELATES TO → [[reference-sovereign-os-current-model-profile-2026-12|Sovereign-OS current models & active profile (2026-12)]] (annotated same run)
- RELATES TO → [[2026-12-26-kimi-k2-6-hf-verification-and-local-tier-probe|Hub-evolve 2026-12-26 seventh pass — Kimi K2.6 verification + local-tier probe]] (first probe to record :11434 holding qwen2.5:14b)
- RELATES TO → [[2026-12-27-ollama-cloud-pricing-structure-probe|Ground-truth probe 2026-12-27 — Ollama Cloud billing structure]] (Cloud-pricing lane; local install now covered here)
- SUPERSEDES NOTHING — pure addition; all prior pages/rows retained.