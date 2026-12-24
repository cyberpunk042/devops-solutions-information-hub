---
title: "T030 — CUDA Toolchain Verification (KTransformers prerequisite) — executed 2026-12-24"
type: note
note_type: completion
layer: 0
domain: hardware
status: draft
confidence: high
maturity: seed
created: 2026-12-24
updated: 2026-12-24
sources:
  - id: t030-task
    type: wiki
    file: wiki/backlog/tasks/T030-verify-cuda-toolchain.md
    title: "T030 — Verify CUDA Toolchain + GPU Driver Compatibility"
  - id: e008-m001-module
    type: wiki
    file: wiki/backlog/modules/e008-m001-ktransformers-install-and-config.md
  - id: host-probe
    type: online-docs
    url: file://ai-workstation/live-probe
    title: "Live host probes: nvidia-smi -L, nvcc --version, dpkg cuda packages (2026-12-24, unattended evolution run)"
tags: [note, cuda, ktransformers, e008, verification, gpu, wsl2-superseded]
---

# T030 — CUDA Toolchain Verification — Log Stub Started 2026-12-24

> [!info] Why this stub exists — 2026-12-24 (evolution-agent, unattended lane-3
> backlog advancement). T030's Done-When says: "Results captured in
> `wiki/log/2026-04-23-ktransformers-install.md` (even if M001 isn't started yet —
> start the log stub)". The task's original target date (2026-04-23) is long past and
> the host environment has materially changed since the task was authored — the same
> date-shift pattern documented on T029/T051's log deliverables. This page is the
> log stub, authored at the real date.

## Summary

T030 verification commands were executed read-only on the live host
(`ai-workstation`) on 2026-12-24. Result: **the KTransformers prerequisite is NOT
met on this host, and several task premises are superseded by ground truth.**

## Probe results (verbatim, 2026-12-24)

| Check | Command | Result |
|---|---|---|
| nvcc on PATH | `nvcc --version` | **command not found** — no CUDA toolkit compiler on PATH |
| Toolkit install root | `ls /usr/local/ \| grep -i cuda`, `ls -d /usr/local/cuda*` | **no `/usr/local/cuda*` directory** |
| Toolkit packages | `dpkg -l \| grep -iE "cuda-toolkit\|cuda-nvcc\|nvidia-cuda"` | **no matches** |
| CUDA_HOME | `echo $CUDA_HOME` | **empty** |
| Driver | `nvidia-smi` (header) | **NVIDIA-SMI 580.196.07**, Driver 580.196.07, reports CUDA Version 13.0 |
| GPUs | `nvidia-smi -L` | GPU0 **NVIDIA RTX PRO 6000 Blackwell Max-Q Workstation Edition** (97887 MiB), GPU1 **NVIDIA GeForce RTX 5090**; **GPU at 0000:06:00.0 raises "Unable to determine the device handle … Unknown Error"** in both `nvidia-smi` invocations |

## Done-When assessment

- [ ] `nvcc --version` reports CUDA >= 12.1 — **FAILS** (no toolkit installed)
- [x] `nvidia-smi` prints GPU details + driver version — passes (with the device-handle error above; the two listed GPUs respond)
- [ ] `nvcc` and `nvidia-smi` version compatibility — **not assessable** (nvcc absent)
- [ ] `echo $CUDA_HOME` returns a valid path — **FAILS** (empty)
- [x] Results captured in the install log — this page satisfies the stub requirement

**Verdict: T030 verification executed; prerequisite NOT met.** A CUDA >= 12.x
toolkit install (or a from-source KTransformers build plan that compiles against a
newly installed toolkit) must happen before T031/T032. Installing the toolkit is an
operator decision and outside the evolution agent's write lane (read-only host
probing only).

## Ground-truth drift vs the task as authored (2026-04-22)

1. **Not WSL2.** The task says "inside WSL2" and points at "NVIDIA's WSL CUDA
   guide". Host is a bare-metal Debian/Ubuntu-family box: `Linux ai-workstation
   7.0.0-28-generic`, no `/usr/lib/wsl`. The WSL-specific remediation path in the
   task is superseded; the fix is a native CUDA toolkit install instead.
2. **GPU fleet changed.** KTransformers on this box would target the RTX PRO 6000
   Blackwell (GPU0) / RTX 5090 (GPU1), not the WSL-era single-GPU setup the module
   assumed. E008's disk-offload premise (`/dev/sdd`, K2.6 Q2) should be re-verified
   against current reality before any install is attempted.
3. **Driver/CUDA capability is modern.** Driver 580.196.07 reports CUDA 13.0
   capability — comfortably above the >= 12.1 bar; only the toolkit itself is
   missing.
4. **GPU2/fence-adjacent device fault.** The `0000:06:00.0` device-handle error is
   pre-existing and untouched by this run (evolution-agent scope excludes GPU/fence
   investigation); flagged here only because `nvidia-smi` output carries it and a
   future install attempt will see it.

## What the next agent/operator should do

1. Decide whether E008/M001 (local KTransformers frontier tier) is still wanted
   given the 2026-05+ hardware fleet and the sovereign-os gateway stack.
2. If yes: install a CUDA toolkit >= 12.x natively (NVIDIA repo package), re-run
   this verification, then proceed to T031 — but do NOT bootstrap the venv via the
   agent's own rules if run unattended again (rule 3: environments are operator-side
   on this hub's lanes; module T031 owns it).
3. Re-check `/dev/sdd` and RAM prerequisites from E010 before promising K2.6 Q2
   benchmarks.

## Relationships

- VERIFIES PREREQUISITE OF: [[T030-verify-cuda-toolchain|T030 — Verify CUDA Toolchain]]
- PART OF: [[e008-m001-ktransformers-install-and-config|E008 M001 — KTransformers Install and CUDA Config]]
- FEEDS: [[T031-create-ktransformers-venv|T031 — Create KTransformers venv]]

## Backlinks

[[T030 — Verify CUDA Toolchain]]
[[e008-m001-ktransformers-install-and-config|E008 M001 — KTransformers Install and CUDA Config]]
[[T031 — Create KTransformers venv]]
