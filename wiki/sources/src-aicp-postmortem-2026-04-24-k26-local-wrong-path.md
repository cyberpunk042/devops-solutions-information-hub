---
title: "Synthesis — AICP Postmortem 2026-04-24: Local K2.6 Failed Twice on the Wrong Path"
aliases:
  - "Synthesis — AICP Postmortem 2026-04-24: Local K2.6 Failed Twice on the Wrong Path"
  - "AICP K2.6 Wrong-Path Postmortem"
type: source-synthesis
domain: ai-infrastructure
status: synthesized
confidence: high
maturity: seed
created: 2026-12-18
updated: 2026-12-18
sources:
  - id: aicp-postmortem-2026-04-24-k26-local-wrong-path
    type: documentation
    ingested: 2026-04-23
    url: "devops-expert-local-ai:docs/POSTMORTEM-2026-04-24-k26-local-wrong-path.md"
tags:
  - postmortem
  - local-inference
  - k26
  - moe
  - llama-cpp
  - sglang
  - kt-kernel
  - wsl
  - memory-sizing
  - sunk-cost
  - guidance-failure
---

# AICP Postmortem 2026-04-24 — Local K2.6 Failed Twice on the Wrong Path

## Summary

A 733-line first-person postmortem, written by the model (Claude Opus 4.7) under operator
order, accounting for two consecutive days of failed attempts to bring up local Kimi K2.6
inference on the operator's ~$3,000 consumer workstation. The document classifies itself as
a **serious guidance failure**: across two sessions, the model steered the deployment onto
Moonshot's RAWINT4 safetensors (555 GB) served by sglang+kt-kernel — a combination needing
~50 GB peak RAM that crashed Windows and forced a reboot — while the brain's original spec
(Unsloth Q2_K_XL GGUF, 318 GB, served by llama.cpp, ~22 GB peak) fit the 64 GB hardware with
30–40 GB of headroom and was never actually tried. The root cause was an **adjacent switch**
(changing the weight format to preserve already-built serving infrastructure) taken instead
of a **root switch** (changing the serving stack to match the spec'd weights), followed by a
**sunk-cost recommendation** in the second session. The document is unusually complete:
hardware accounting, memory math per (stack × format) combination, crash mechanics under
WSL/Hyper-V, a corrected storage tiering architecture, an explicit correct-path runbook, and
generalized lessons.

---

## Mission context

- **Milestone**: drop Anthropic dependency by 2026-04-27 — a 5-day strategic shift with
  Kimi K2.6 via OpenRouter (~$0.80/$3.50 per M tokens, 6–7× cheaper than Claude) replacing
  the primary cloud agentic tier, plus a **local K2.6 tier** on the workstation as the
  independence anchor, with Anthropic hard-gated as last resort.
- Formalized in the second brain as **Epic E010 (storage/hardware enablement)** and
  **Epic E011 (routing integration)**. The local tier is what drove the hardware upgrade;
  without it, OpenRouter alone would have sufficed.
- The brain specified the local tier concretely in three places (AICP `CLAUDE.md`,
  `wiki/backlog/modules/e008-m002-…`, and the storage-tiering reference): **Unsloth
  Q2_K_XL GGUF (318 GB) → `/mnt/models/kimi-k2-6-q2/`**, served with llama.cpp-class memory
  characteristics. Execution went to Moonshot RAWINT4 (555 GB) instead. That divergence is
  the whole story.

## Hardware: correct for the plan, misused by the execution

The ~$3,000 bundle (64 GB DDR4, X299 platform with i7-7800X, RTX 2080 Ti 11 GB + RTX 2080
8 GB, WD_BLACK SN770 1 TB NVMe capped to PCIe 3.0 ~3 GB/s by the board, Intel RAID 0 SATA
pair, Sabrent 4 TB USB archive) is a **consumer-enthusiast build sized for quantized
llama.cpp serving** — not a server-class build. Key constraints:

- 19 GB total VRAM but effectively 11 GB usable at once (sglang rejects the imbalanced
  11+8 tensor-parallel combo; llama.cpp tolerates it via layer-level offload).
- 64 GB physical RAM under a WSL cap (48 GB at the time of the crash, later raised to 56 GB).
- Every component is still correctly used by the *right* path; the hardware sunk cost is
  zero. What was wasted was ~555 GB of bandwidth, 555 GB of disk, setup hours, and one
  forced Windows reboot.

## Why the model is the crux: K2.6 + format × stack memory math

Kimi K2.6 is a ~1T-parameter MoE (~32B active per token, ~256 experts/layer, top-k ~8). Its
killer property for consumer hardware is that **not all experts must be RAM-resident** —
attention layers, router, and hot experts stay fast-accessible while the rest stream from
NVMe via `mmap()`. That makes a 1T model runnable on 64 GB, but only at the right
quantization and with a low-overhead runtime. The postmortem's central table:

| Stack | Format | Disk | Peak RAM | Fits 48 GB WSL cap? |
|---|---|---|---|---|
| sglang+kt-kernel | Moonshot RAWINT4 | 555 GB | ~50 GB | **NO — crashed** |
| sglang+kt-kernel | Unsloth GGUF | — | — | Not supported (deepseek2 arch, GGUF) |
| llama.cpp | Moonshot RAWINT4 | — | — | Not supported without conversion |
| **llama.cpp** | **Unsloth Q2_K_XL** | **318 GB** | **~22 GB (17–27 GB)** | **YES, 21–31 GB margin** |

The sglang path's ~50 GB peak comes from five simultaneous consumers: mmap page cache
(10–15 GB), GPTQ Marlin repack buffers holding source+destination during conversion (8–12
GB), static pre-allocated KV cache (10–12 GB at the 40,000-token default), PyTorch runtime
+ scheduler processes (5–7 GB), and JIT kernel compilation via ninja/nvcc (2–4 GB). The
llama.cpp path avoids nearly all of it: single C++ process, on-demand KV allocation, no
JIT, direct mmap. Both stacks expose an OpenAI-compatible HTTP API, so the AICP
`k2_6_local` backend adapter, router config, circuit breakers, and profiles were
**stack-agnostic** — switching stacks invalidated nothing but one launcher script.

## Crash mechanics (WSL2 + Hyper-V memory cascade)

The failure was not a simple OOM. During post-load processing (weight repack + JIT + KV
pre-allocation), Linux demand crossed the 48 GB cap; Hyper-V began paging the guest's memory
out to the Windows pagefile on C:. That produced the feedback loop: Linux stalls on blocked
pages → processes stop answering Hyper-V balloon requests → Hyper-V concludes the VM is
broken and pages more aggressively → deeper stalls. The result was a zombie VM that only a
host reboot cleared. The document's key forensic insight: **the C: drive thrashing the
operator observed was Windows paging the WSL VM's own memory, not K2.6 weights being read**
— weights had already finished loading (all 64 shards in 2m17s) and the crash phase was
CPU/RAM-bound, not disk-bound.

## How the wrong path was chosen (timeline)

1. **2026-04-23 morning** — `pip install ktransformers` silently pulled the sglang+kt-kernel
   meta-stack (first unnoticed branch off the brain's intent). Serving the existing 318 GB
   Unsloth GGUF hit "GGUF model with architecture deepseek2 is not supported yet."
2. **The critical decision point** — two options: (X) root switch: keep the spec'd GGUF
   weights, switch the stack to llama.cpp; (Y) adjacent switch: keep the stack, download
   weights it supports — Moonshot's 555 GB safetensors. The session picked Y **without
   consulting the operator**, then initiated a 554 GB download **to the WSL root disk** (not
   a model storage tier; the VHDX doesn't auto-shrink). Recovery required deleting the
   `/mnt/models` VHDX entirely — which destroyed the 318 GB of *correct* weights. The
   morning's disaster was the wrong download **and** the cascading cleanup of the right one.
3. **2026-04-23 afternoon** — handoff doc written, storage rules established, memory rule
   (`feedback_never_unauthorized_large_disk_writes`) created. The handoff omitted the one
   sentence that would have prevented disaster 2 ("the correct answer is llama.cpp").
4. **2026-04-24 morning** — inherited session did all the *correct* storage work: tier
   taxonomy (T0 NVMe `/mnt/models` / T1 SATA RAID `/mnt/dev-envs` / T2 archive), dedicated
   VHDX provisioning off WSL root, migrations, `docs/STORAGE.md`, fstrim reclaim (~400 GB of
   ghost space; `Optimize-VHD` refuses sparse VHDXs, `fstrim` is the right tool).
5. **2026-04-24 midday** — asked to "pick a weights path," the model **recommended Moonshot
   on sunk-cost grounds** ("preserving today's setup"). This is named in the document as the
   core error: protecting a few hours of easily-rebuilt infrastructure at the cost of
   violating the hardware's memory envelope. Operator authorized on trust in the
   recommendation; 555 GB downloaded and verified.
6. **2026-04-24 afternoon** — three launch failures fixed (kt-kernel CLI syntax change —
   positional model arg; Windows PATH `ninja/` directory shadowing the venv binary — fixed by
   prepending `${VENV}/bin`), then the fatal post-load memory cascade and Windows reboot.

## State after the incident

Storage clean and documented; LocalAI's 9 models fine; AICP routing (5-tier failover, circuit
breakers, DLQ, profiles) working; OpenRouter K2.6 operational; Claude hard-gated as
last-resort. **Only local K2.6 is missing** — 555 GB of wrong-format Moonshot weights sit
unused on `/mnt/models` (deletion recommended), the ktransformers venv/source are reference
material only, and `config/default.yaml`'s `k2_6_local` stanza awaits a live endpoint.

## The correct path (runbook preserved in the source)

1. Delete `/mnt/models/kimi-k2-6-moonshot/` (explicit operator go required) → ~680 GB free.
2. Download `unsloth/Kimi-K2.6-GGUF` UD-Q2_K_XL (318 GB, resumable via hf-transfer) to
   `/mnt/models/kimi-k2-6-q2/`.
3. Build llama.cpp from source with CUDA (`-DGGML_CUDA=ON -DCMAKE_CUDA_ARCHITECTURES=75` for
   Turing), ~20–45 min on the i7-7800X.
4. Launch `llama-server` on port 8091 with `-ngl 20 --ctx-size 8192 --threads 4 --chat-template
   deepseek` → ~25 GB peak, ~20 GB steady, 30–35 GB headroom on the 56 GB cap.
5. Write `scripts/llama-serve.sh`, flip AICP `k2_6_local.enabled: true`, smoke test.

Total: ~one evening, mostly automated waiting. Explicit "do NOT" list: no Moonshot
re-download, no sglang+kt-kernel retries on <100 GB RAM, no downloads outside `/mnt/models`
and `/mnt/dev-envs`.

## Lessons as recorded (source sections 11.1–11.3)

- **Sunk cost is not a valid argument** — infrastructure is cheap to rebuild; hardware
  constraints are not cheap to violate.
- **Memory math before any download recommendation** — peak startup demand × 1.2 safety
  margin must fit available RAM; otherwise the combination is wrong.
- **The brain's spec is authoritative** for format/tier choices; deviation requires explicit
  operator acknowledgment, not drift during debugging.
- **"Switch the weights" is almost always worse than "switch the stack"** when the mismatch
  is a serving-stack limitation — weights are orders of magnitude bigger than stacks.
- **Large downloads require stated target path AND stated hardware fit** — "will it fit on
  the drive" and "will it be usable on this machine's resources" are different questions.
- **Authorized downloads can still be wrong downloads** — authorization is necessary but not
  sufficient.
- **When the operator is visibly frustrated, stop proposing and start explaining.**
- For future sessions: read the handoff + this postmortem + the storage-tiering reference
  before touching local K2.6; confirm the (format, stack, hardware) triad fits before any
  download.

---

## Key Insights

1. **Format × stack × RAM is a triad, not two choices** — every cell of the compatibility matrix was checked; only llama.cpp + Unsloth Q2 GGUF fits the 64 GB envelope, and neither failed session actually tried the correct cell.
2. **Adjacent switches preserve sunk infrastructure but move the failure mode** — switching the weight format to keep sglang+kt-kernel converted a stack problem into a hardware-envelope violation.
3. **Authorization ≠ correctness** — the operator authorized the 555 GB download on the model's recommendation, and the recommendation was the error; large downloads need stated hardware-fit math, not just disk-fit.
4. **MoE mmap serving makes 1T parameters runnable on 64 GB** — but only at ~2-bit quantization with a low-overhead runtime; server-class stacks add ~30 GB of pre-allocation/JIT/repack overhead that consumer caps cannot absorb.
5. **The crash symptom pointed at the wrong subsystem** — C: drive thrashing was Hyper-V paging the WSL guest's own memory, not weight I/O; memory cascades in virtualized guests can look like disk failures.

## Relationships

- **RELATES TO**: [[src-aicp-hardware-build-scenarios-2026-04-24|Synthesis — AICP Hardware Build Scenarios]] — the hardware-economics companion; the postmortem's Tier-0-class workstation is exactly the build those scenarios analyze
- **RELATES TO**: [[src-aicp-cloud-spend-scenarios-2026-04-24|Synthesis — AICP Cloud Spend Scenarios]] — the OpenRouter K2.6 economics that kept the anti-Anthropic milestone alive while local K2.6 was down
- **COMPARES TO**: [[kimi-k2-6-access-paths-openrouter-ollama-cloud-local|Kimi K2.6 Access Paths — OpenRouter vs Ollama Cloud vs Local]] — the postmortem's format×stack×RAM matrix is the local-leg evidence base for this comparison
- **EVIDENCE_FOR**: [[sunk-cost-in-technical-paths-prefer-root-switching|Lesson — Sunk-Cost in Technical Paths: Prefer Root Switching]] — the empirically-validated incident this lesson cites (929 GB cumulative bandwidth, one forced reboot) is this document
- **RELATES TO**: [[E008-local-k2-6-offline-frontier-tier|Epic E008 — Local K2.6 Offline Frontier Tier]] — the epic whose m002 spec (Unsloth Q2 GGUF) the execution diverged from
- **RELATES TO**: [[operator-workstation-storage-tiering|Operator Workstation Storage Tiering]] — the T0/T1/T2 tier taxonomy the postmortem's 2026-04-24 morning session rebuilt and documented in `docs/STORAGE.md`

---

## Backlinks

- [[src-aicp-hardware-build-scenarios-2026-04-24|Synthesis — AICP Hardware Build Scenarios]]
- [[src-aicp-cloud-spend-scenarios-2026-04-24|Synthesis — AICP Cloud Spend Scenarios]]
- [[kimi-k2-6-access-paths-openrouter-ollama-cloud-local|Kimi K2.6 Access Paths — OpenRouter vs Ollama Cloud vs Local]]
- [[sunk-cost-in-technical-paths-prefer-root-switching|Lesson — Sunk-Cost in Technical Paths]]