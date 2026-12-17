---
title: "SAIN-01 Sovereign Node Master Specification — Verbatim Other-Conversation Transposition"
aliases:
  - "SAIN-01: Sovereign AI Node Master Architectural Specification"
  - "Sovereign Node: SAIN-01 Hardware + OS + Security + Orchestration"
type: source-synthesis
domain: sovereign-os
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-12
updated: 2026-12-12
sources:
  - id: doc-2026-05-15-sain-01-master-spec-other-conversation-transposition
    type: dump
    file: raw/dumps/2026-05-15-sain-01-master-spec-other-conversation-transposition.md
    description: "Verbatim transcript of an architectural-specification conversation between operator and another Claude session about SAIN-01 (Sovereign AI Node). Contains hardware build, kernel optimization, ZFS storage, Tetragon eBPF security, and the Trinity Framework (Pulse/Weaver/Auditor). Operator flagged hallucinations and context gaps — L0 sacrosanct; corrections applied at synthesis."
    authors:
      - Claude Opus (other session)
      - operator (prompter and additions)
    published: 2026-05-15
    ingested: 2026-05-15
    institutions:
      - SAIN-01 / sovereign-os project
tags:
  - sain-01
  - sovereign-os
  - hardware-specification
  - amd-zen5
  - avx-512
  - zfs
  - tetragon
  - eBPF
  - vfio
  - podman
  - bitnet
  - dflash
  - source-synthesis
---

# SAIN-01 Sovereign Node Master Specification

## Summary

This source-synthesis documents the **SAIN-01 (Sovereign AI Node)** master architectural specification transposed from a prior Claude conversation. The node is a bare-metal Debian 13 (Trixie) workstation built around a **Ryzen 9 9900X + RTX PRO 6000 Blackwell (96GB) + RTX 3090 (24GB)** topology, with a custom kernel compiled for **Zen 5 native `-march=znver5`**, **ZFS tiered storage**, **Tetragon eBPF perimeter enforcement**, and a **Dual-CCD core-isolation strategy**. Three foundational modules — **The Pulse (Vector Core)**, **The Weaver (Orchestration)**, and **The Auditor (Security)** — are physically realized via AVX-512, Podman sandboxing, and kernel-level eBPF, respectively. The specification includes detailed instructions for kernel compilation, storage layout, network segregation, and load-balancing profiles (Ultra-Sovereign Efficiency, High-Concurrency Agent Burst, Deep Context Synthesis). Operator flagged hallucinations (e.g., `CONFIG_MNATIVE_AMD`, `vllm-vulkan`, `BitNet-b1.58-13B`) are documented in the paired directive log and corrected at L1 synthesis; the L0 dump remains sacrosanct. Verified additions include DFlash (block-diffusion speculative decoding) and two HF model candidates (`inclusionAI/Ling-2.6-flash`, `nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16`).

## Key Insights

### 1. Hardware-Software Co-Design via AVX-512 and Dual-CCD Isolation

The SAIN-01 architecture exploits **AMD Zen 5's single-cycle AVX-512 datapath** to execute 1-bit ternary models (BitNet b1.58) at CPU-level speeds, bypassing PCIe bottlenecks entirely. The **dual-CCD core isolation** (Pulse on CCD 0, Weaver/Auditor on CCD 1) eliminates Infinity Fabric latency, enabling "Magician grade" efficiency by matching software SRP to hardware topology.

### 2. ZFS Transactional Integrity for Multi-Agent State Fabric

Critical context files (`CLAUDE.md`, `SOUL.md`, `AGENTS.md`, `IDENTITY.md`) are mapped to `tank/context` with `sync=always` to guarantee **atomic writes** without filesystem lag or concurrent-write race conditions. Standard Linux filesystems use lazy write caching, which would introduce dangerous race windows in a high-concurrency agent fleet.

### 3. Kernel-Level Enforcement with Tetragon eBPF

Security is implemented via **Tetragon (eBPF)** listening directly to `sys_execve` ring buffers, issuing hardware-level `SIGKILL` for unauthorized syscalls. This native kernel enforcement outperforms user-space sandboxing and provides immutable audit trails in ZFS-locked `security_audit.log`.

### 4. Load-Balancing by Workload Type

Three distinct profiles optimize resource allocation:
- **Ultra-Sovereign Efficiency**: CPU-only 1-bit inference for background tasks (minimal power draw).
- **High-Concurrency Agent Burst**: Asymmetric GPU/CPU distribution for parallel code analysis.
- **Deep Context Synthesis**: Unified GPU memory spanning both cards for reading entire codebases.

### 5. Verified Material vs. Hallucinations

Operator flagged several hallucinations (e.g., `CONFIG_MNATIVE_AMD`, `vllm-vulkan`, `BitNet-b1.58-13B`). The dump preserves L0 verbatim; corrections are applied at L1 synthesis. Verified facts include DFlash (6× acceleration on math/code), `inclusionAI/Ling-2.6-flash` (107B params), and `nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16` (33B, fits in 96GB VRAM).

### 6. Physical Audit Before Execution

A mandatory boot-time **friction-audit** validates PCIe lane geometry (x8/x8), ZFS pool health, and AVX-512 availability. If any check fails, the node enters lock-state until manually cleared, preventing silent degradation of the "Magician" symmetry.

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | **Title** | SAIN-01 Sovereign Node Master Specification — Verbatim Other-Conversation Transposition |
> | **Type** | Dump (L0 verbatim — never synthesized in place) |
> | **Paired directive** | `raw/notes/2026-05-15-user-directive-sain01-info-hub-ingestion.md` |
> | **Date** | 2026-05-15 |
> | **Institution** | SAIN-01 / sovereign-os project |

## Key Hardware Architecture

### 1. Core Components

| Component | Specification | Rationale |
|-----------|---------------|-----------|
| **CPU** | AMD Ryzen 9 9900X | Single-cycle **AVX-512** (512-bit data path) for orchestration throughput |
| **Motherboard** | ASUS ProArt X870E-Creator | Dual PCIe 5.0 lanes; IOMMU topology support for VFIO isolation |
| **GPU Primary** | RTX PRO 6000 Blackwell (96GB) | Primary inference engine; massive VRAM for large-scale model residence |
| **GPU Secondary** | RTX 3090 (24GB) | Sandbox isolation; speculative decoding or security agent offloading |
| **Memory** | 256GB DDR5 (Initial: 128GB) | High-capacity system context for ZFS ARC and GGUF offloading |
| **Networking** | Marvell AQC113C 10GbE | Native high-speed model ingestion from local storage |

### 2. PCIe & Storage Topology

- **Lane Symmetry**: Slot 1 (Blackwell) and Slot 2 (3090) must operate in **x8/x8** mode.
- **Critical Constraint**: The **M.2_2 slot must remain empty**. Occupying M.2_2 triggers bifurcation that drops Slot 2 to x4, compromising the "Magician" symmetry.
- **Storage**: 2x PCIe 5.0 NVMe in **ZFS RAID 0** for maximum sequential throughput (target: 31.5 GB/s).

### 3. Dual-CCD Core Isolation Strategy

The Ryzen 9 9900X uses a dual-CCD design. To avoid Infinity Fabric latency, execution is partitioned:

| Execution Layer | Physical Core Allocation | Thread Mask | Hardware Responsibility |
|-----------------|--------------------------|-------------|-------------------------|
| **The Pulse Core** | Cores 0–5 (CCD 0) | `0-11` (`0xfff`) | Dedicated AVX-512 vector processing, 1-bit `bitnet.cpp` matrix lookups |
| **The Weaver & Auditor** | Cores 6–9 (CCD 1) | `12-19` (`0xff000`) | State engine, Tetragon streams, network I/O |
| **System Host / OS Base** | Cores 10–11 (CCD 1) | `20-23` (`0xf00000`) | Kernel interrupts, network drivers, ZFS compression |

## Sovereign Forge (Build Pipeline)

### 1. Layer 1: The Bootstrap Forge (Kernel)

- **Target**: Linux Kernel 6.12+ (for Blackwell/Zen 5 native support)
- **Optimization**: Compiled with **GCC 14** using `-march=znver5 -O3`
- **Process**: Conducted entirely in a **64GB tmpfs (RAM Disk)** to maximize compilation speed and protect NVMe longevity
- **Drivers**: Strict inclusion of `atlantic` (10GbE), `mt7925` (WiFi 7), and `nvidia-open-kernel-dkms`

### 2. Layer 2: The Sovereign Artifact (ISO)

- **Identity**: System identified as `Sovereign-Node` in `/etc/os-release`
- **Verbatim Branding**: `/etc/motd` must contain: *"We want quality over quantity and honesty over cheats and lies. We do not want hacks, quick fixes, and shortcuts."*
- **Configurations**: Pre-baked ZFS modules and NVIDIA 560+ driver stack

## Storage Architecture (The Vault)

| Dataset | Recordsize | Compression | Redundancy | Purpose |
|---------|------------|-------------|------------|---------|
| `tank/models` | **1M** | `lz4` | Redundant Metadata | Optimized for 100GB+ weight files |
| `tank/context` | **16k** | `zstd-9` | `copies=2` | Stores `[SOUL.md]`, `[IDENTITY.md]` |
| `tank/agents` | **128k** | `zstd-3` | Standard | Stateful local storage for agent fleets |

**Critical ZFS Tuning**:
- `tank/context` uses `sync=always` to guarantee atomic state writes
- ZFS ARC limit clamped to **128GB** of the system's 256GB to preserve GPU memory headroom

## Security & Isolation (The Perimeter)

### 1. Tetragon Policy (Native Enforcement)

- **Mechanism**: Direct monitoring of `sys_execve` and `sys_network`
- **Enforcement**: Unauthorized system calls within an AI agent's container trigger an immediate **SIGKILL** by the kernel
- **Isolation**: The **RTX 3090** is bound to `vfio-pci` at boot, rendering it invisible to the host OS

### 2. Friction Audit

Mandatory boot-time script (`sovereign-guard.service`) verifies:
1. PCIe Link Speed/Width (Must be x8 Gen 5/4)
2. ZFS Pool Health
3. AVX-512 bit-path availability

## Operational Logic (The Vibe Manager)

- **Primary Reasoning**: Hosted on the 96GB Blackwell (Direct Host)
- **Speculative Decoding**: Smaller draft models run on the 24GB 3090 (VFIO Sandbox)
- **State Persistence**: The 9900X manages the "Vibe" by updating state files in the `tank/context` ZFS dataset

## The Trinity Framework

### Module 1: The Pulse (The Vector Core)

- **Original Concept**: Low-level, high-performance assembly kernel using **MASM** and raw **WebAssembly (Wasm)** primitives for bit-plane transposition
- **Physical Manifestation**: Single-cycle AVX-512 execution path on Zen 5, enabling 1-bit/ternary execution architectures (`bitnet.cpp`) at hardware speeds
- **Runtime**: Pinned to CCD 0 (cores 0–11), executing via `bitnet.cpp` with `taskset -c 0-11`

### Module 2: The Weaver (The Sandboxed Fabric)

- **Original Concept**: Lightweight orchestration engine using **Wasm-based sandboxing** for dynamic agent isolation
- **Physical Manifestation**: **Rootless Podman Container Architecture** and **Asymmetric Load-Balancing Profiles**
- **Runtime**: Pinned to CCD 1 (cores 12–19), driving synchronous, lockless file transactions onto `tank/context`

### Module 3: The Auditor (The Immutable Gatekeeper)

- **Original Concept**: Uncompromised security, logging, and validation framework (automated circuit breaker)
- **Physical Manifestation**: **Tetragon (eBPF)** tracking inside the custom Linux kernel; listening to `sys_execve` ring buffer streams
- **Runtime**: Immediate hardware-level `SIGKILL` on unauthorized syscall attempts

## Load-Balancing Profiles to Try

### Profile 1: Ultra-Sovereign Efficiency Mode (CPU Focused)

- **Conductor Configuration**: Pinned to CPU cores `0-7`. Executes `BitNet-b1.58-3B` through `bitnet.cpp`.
- **GPU State**: GPUs placed into low-power compute sleep states via `nvidia-smi -pm 1`
- **Runtime Command**:
  ```bash
  taskset -c 0-7 bitnet-cli -m ./models/bitnet_b1_58_3b/ggml-model-i2.gguf \
    -p "Evaluate state transition from CLAUDE.md" \
    --threads 8 --memory-f32
  ```

### Profile 2: High-Concurrency Agent Burst Mode (Asymmetric Load Balancing)

- **Execution Profile Mapping**:
  - `conductor_01`: CPU cores 0–11, `bitnet.cpp`, `BitNet-b1.58-13B`
  - `translator_01`: GPU 0 (CUDA), vRAM limit 22.5GB, `vllm-vulkan`, `Qwen-32B-Ternary-Quant`
  - `deep_reasoner_01`: GPU 1 (CUDA), vRAM limit 94.5GB, `llama.cpp`, `DeepSeek-R1-Distill-Llama-70B-FP16`

### Profile 3: Deep Context Synthesis Mode (Unified Memory Span)

- **Load Balancing Strategy**: Chains the dual GPUs into a unified execution space via unified memory architectures
- **Runtime Command**:
  ```bash
  podman run --device nvidia.com/gpu=all -v /mnt/vault/models:/models:ro \
    vllm/vllm-openai:latest \
    --model /models/DeepSeek-V3-Quant \
    --tensor-parallel-size 2 \
    --pipeline-parallel-size 1 \
    --gpu-memory-utilization 0.95 \
    --kv-cache-dtype fp8
  ```

## Verified Additions (Operator Block 6)

### DFlash

- **Paper**: [arXiv:2602.06036](https://arxiv.org/abs/2602.06036) — "DFlash: Block Diffusion for Flash Speculative Decoding" (Z-Lab, Feb 2026)
- **Repo**: [github.com/z-lab/dflash](https://github.com/z-lab/dflash)
- **Performance**: 6× lossless acceleration, 2.5× over EAGLE-3; Math500: 8.02ms → 1.40ms/token; HumanEval: 3.5×+
- **Limitation**: Highest gains on math/code; conversational tasks see only moderate improvement

### HF Model Candidates for Blackwell 96GB

1. **inclusionAI/Ling-2.6-flash**: 107B params, `bailing_hybrid` architecture, MIT license. At BF16 = ~214GB → does NOT fit at full precision; needs Q4 or MoE-active-only inference.
2. **nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16**: 33B params, NemotronH_Nano_Omni_Reasoning_V3 architecture, multimodal (any-to-any), license "other". At BF16 = ~66GB → fits comfortably with KV cache headroom.

## Hallucinations Flagged for Correction at L1 Synthesis

Identified during pre-ingest review (documented in paired directive log; L0 sacrosanct):

| Flagged Item | Verified Correction |
|--------------|---------------------|
| `bwarw tools-compiler` | Not a real Debian package |
| `CONFIG_MNATIVE_AMD` | Not a real Linux kernel config symbol |
| `CONFIG_AQC111` | Wrong symbol; AQC113C uses `CONFIG_ATLANTIC` |
| `WASMTIME_COMPARE_OPTIONS` | Not a real wasmtime environment variable |
| `vllm-vulkan` | Not a real vLLM backend (vLLM is CUDA-first) |
| `BitNet-b1.58-13B` | Confirmed hallucination; Microsoft's actual releases are b1.58-2B + 3B |
| `Qwen-32B-Ternary-Quant` | Not a canonical model ID |
| `DeepSeek-R1-Distill-Llama-70B-FP16` | Distill exists but standard packaging is BF16, not FP16 |

## Bootstrap Verification Checklist

Before activation, verify:
1. `avx512_vnni`, `avx512_bf16` Present (`grep ... /proc/cpuinfo`)
2. Dual Slots Running at Link Speed Gen 4/5 x8 (`lspci -vvv`)
3. ZFS ARC Restricted to `137438953472` Max Bytes (`arcstat -s c`)
4. NVIDIA 560+ Open Kernel Modules Operating (`modinfo nvidia`)
5. Tetragon Local Unix Socket Active (`ls -la /var/run/tetragon/tetragon.events`)
6. Interface `enp5s0` Operational at Jumbo MTU 9000 (`ip link show`)

## Relationships

- **ENABLES** [[sovereign-os]] — SAIN-01 is the physical realization of the sovereign-os vision
- **ENABLES** [[agent-guard]] — Tetragon perimeter enforces agent-guard policies at kernel level
- **RELATES TO** [[bitnet-b158-ternary-llm]] — BitNet b1.58 foundation for The Pulse
- **RELATES TO** [[dflash-block-diffusion-spec-dec]] — DFlash for speculative decoding
- **RELATES TO** [[zen5-avx512-single-cycle]] — AVX-512 microarchitecture details
- **RELATES TO** [[zfs-tiered-storage-llm-inference]] — ZFS dataset stratification
- **RELATES TO** [[vfio-gpu-isolation-amd-iommu]] — GPU isolation via VFIO/IOMMU
- **RELATES TO** [[dual-ccd-cache-partitioning-9900x]] — Core isolation strategy