---
title: "SAIN-01 Sovereign AI Node Master Specification — Verbatim Other-Conversation Transposition"
type: source-synthesis
domain: architecture
status: synthesized
confidence: medium
created: 2026-05-15
updated: 2026-12-12
sources:
  - id: sain-01-sovereign-node-master-spec
    type: dump
    file: raw/dumps/2026-05-15-sain-01-master-spec-other-conversation-transposition.md
    description: 'Verbatim dump of SAIN-01 Sovereign AI Node Master Specification from another Claude conversation (operator paste session 2026-05-15), containing architectural blueprint for bare-metal Debian 13 workstation with dual NVIDIA GPU topology.'
    author: Another Claude Session (operator paste)
    published: 2026-05-15
    ingested: 2026-05-15
    provenance: transposition
    flags: hallucinations-flagged
tags:
  - sovereign-ai-node
  - hardware-architecture
  - zfs
  - eBPF
  - vfio
  - debian-13
---

## Summary

This wiki page synthesizes a verbatim architectural specification dump from another Claude session conversation dated 2026-05-15. The content describes the **Sovereign AI Node (SAIN-01)** — a high-standard, zero-hack implementation blueprint for a bare-metal Debian 13 workstation optimized for AI inference with dual NVIDIA GPU topology (RTX PRO 6000 Blackwell 96GB primary, RTX 3090 24GB secondary in VFIO sandbox isolation).

The specification covers hardware constraints (PCIe 5.0 x8/x8 symmetry, M.2_2 slot requirement), a three-stage build lifecycle (kernel compilation in tmpfs, ISO synthesis via live-build, storage/security deployment), storage architecture using ZFS with tiered datasets, and native eBPF security enforcement via Tetragon.

**Hallucinations note:** The operator flagged that the source contains hallucinations and ignorance of the broader project context. Per L0 sacrosanct policy, these are NOT silently corrected here. Corrections happen at L1 synthesis in `wiki/sources/`.

---

## [[wikilink:hardware-architecture|Hardware Architecture]] & Topology

### Physical Layout Constraints

| Component | Specification | Rationale |
| --- | --- | --- |
| **CPU** | AMD Ryzen 9 9900X | Single-cycle AVX-512 (512-bit data path) for orchestration throughput. |
| **Motherboard** | ASUS ProArt X870E-Creator | Dual PCIe 5.0 lanes; IOMMU topology support for VFIO isolation. |
| **GPU Primary** | RTX PRO 6000 Blackwell (96GB) | Primary inference engine; 96GB VRAM for large-scale model residence. |
| **GPU Secondary** | RTX 3090 (24GB) | Sandbox isolation; speculative decoding or security agent offloading. |
| **Memory** | 256GB DDR5 (Initial: 128GB) | High-capacity system context for ZFS ARC and GGUF offloading. |

**Critical constraint:** The **M.2_2 slot must remain empty**. Occupying M.2_2 triggers bifurcation that drops Slot 2 to x4, compromising the "Magician" symmetry.

### I/O and Bus Performance Targets

| Metric | Specification Target | Verification Command |
| --- | --- | --- |
| **GPU 1 Bus Link** | PCIe 5.0 x8 (32 GB/s) | `lspci -vvv -s <blackwell_bdf>` |
| **GPU 2 Bus Link** | PCIe 4.0/5.0 x8 (16-32 GB/s) | `lspci -vvv -s <3090_bdf>` |
| **Storage Aggregate** | ZFS RAID 0 (Striped NVMe) | `zpool performance tank` |
| **System Memory** | 256GB DDR5 | `dmidecode -t memory` |

---

## [[wikilink:sovereign-forge|Sovereign Forge]] — Build Pipeline

The system is built via a **Three-Stage Lifecycle** to ensure the OS is an artifact of the hardware, not a generic installation.

### Stage 1: The Bootstrap Forge (Kernel)

* **Target:** Linux Kernel 6.12+ (For Blackwell/Zen 5 native support).
* **Optimization:** Compiled with **GCC 14** using `-march=znver5 -O3`.
* **Process:** Conducted entirely in a **64GB tmpfs (RAM Disk)** to maximize compilation speed and protect NVMe longevity.
* **Drivers:** Strict inclusion of `atlantic` (10GbE), `mt7925` (WiFi 7), and `nvidia-open-kernel-dkms`.

### Stage 2: The Sovereign Artifact (ISO)

* **Identity:** System identified as `Sovereign-Node` in `/etc/os-release`.
* **Verbatim Branding:** `/etc/motd` must contain the operator's quality directive: *"We want quality over quantity and honesty over cheats and lies. We do not want hacks, quick fixes, and shortcuts."*
* **Configurations:** Pre-baked ZFS modules and NVIDIA 560+ driver stack.

### Stage 3: Low-Level Storage & Isolation Tweaks

Post-installation scripts and operational configuration instructions to fully extract performance out of the unified memory arrays.

---

## [[wikilink:zfs-storage|Storage Architecture]] — The Vault

ZFS on Linux (ZoL) is utilized to shard data based on access patterns and reliability requirements.

| Dataset | Recordsize | Compression | Redundancy | Purpose |
| --- | --- | --- | --- | --- |
| `tank/models` | **1M** | `lz4` | Redundant Metadata | Optimized for 100GB+ weight files. |
| `tank/context` | **16k** | `zstd-9` | `copies=2` | Stores `[SOUL.md]`, `[IDENTITY.md]`. |
| `tank/agents` | **128k** | `zstd-3` | Standard | Stateful local storage for agent fleets. |

**ZFS ARC tuning:** ARC limit explicitly clamped at **128GB** of the system's **256GB** overall space to ensure memory availability for massive model execution contexts.

---

## [[wikilink:security-perimeter|Security & Isolation]] — The Perimeter

Security is enforced at the kernel level using **eBPF** (Tetragon), rejecting "bridges" and "hacks."

### Tetragon Policy (Native Enforcement)

* **Mechanism:** Direct monitoring of `sys_execve` and `sys_network`.
* **Enforcement:** Unauthorized system calls within an AI agent's container trigger an immediate **SIGKILL** by the kernel.
* **Isolation:** The **RTX 3090** is bound to `vfio-pci` at boot, rendering it invisible to the host OS and reserved exclusively for the sandboxed agent fleet.

### Friction Audit

A mandatory boot-time script (`sovereign-guard.service`) verifies:

1. PCIe Link Speed/Width (Must be x8 Gen 5/4).
2. ZFS Pool Health.
3. AVX-512 bit-path availability.

---

## [[wikilink:operational-logic|Operational Logic]] — The Vibe Manager

The orchestration layer treats the **120GB total VRAM** as a tiered execution fabric.

* **Primary Reasoning:** Hosted on the 96GB Blackwell (Direct Host).
* **Speculative Decoding:** Smaller draft models run on the 24GB 3090 (VFIO Sandbox).
* **State Persistence:** The 9900X manages the "Vibe" by updating state files in the `tank/context` ZFS dataset, ensuring atomic writes and data integrity.

---

## Implementation Ledger — Next Steps

1. **Forge Initialization:** Execute the `tmpfs` kernel build with `znver5` flags.
2. **ISO Synthesis:** Generate the `live-build` artifact with verbatim identity injection.
3. **Physical Audit:** Verify the empty M.2_2 slot and x8/x8 lane negotiation.
4. **Security Deployment:** Load the Tetragon `TracingPolicy` to perimeter-fence the agents.

---

## Source Provenance

* **Queued:** 2026-05-15
* **Origin:** Transposed from another Claude conversation (operator paste session 2026-05-15)
* **Type:** Dump (L0 verbatim — never synthesized in place)
* **Paired-directive:** `raw/notes/2026-05-15-user-directive-sain01-info-hub-ingestion.md`

The operator explicitly flagged that the content contains **hallucinations** and **ignorance of the broader project context**, but also contains real architectural threads — future custom OS, hardware build, 1-bit notion, 512-bit advantages.

---

## Key Insights

### Architecture Highlights

1. **PCIe 5.0 Symmetry Requirement**: The design mandates x8/x8 lane configuration between Slot 1 (Blackwell) and Slot 2 (3090). The M.2_2 slot must remain empty to avoid bifurcation that degrades Slot 2 to x4.

2. **Three-Stage Build Lifecycle**: Kernel compilation in tmpfs (64GB RAM disk) → ISO synthesis via live-build → ZFS/eBPF deployment. This ensures zero-hack implementation aligned with hardware capabilities.

3. **Tiered VRAM Fabric**: 120GB total VRAM is managed as a tiered execution fabric — primary reasoning on 96GB Blackwell, speculative decoding on 24GB 3090 (VFIO sandbox).

4. **Native eBPF Perimeter**: Security enforcement at kernel level via Tetragon monitors `sys_execve` and `sys_network`, triggering immediate SIGKILL for unauthorized calls within AI agent containers.

### Operational Constraints

1. **ZFS ARC Limit**: Explicitly clamped at 128GB of 256GB system memory to preserve context space for massive model execution layers.

2. **VFIO Isolation**: RTX 3090 bound to `vfio-pci` at boot, rendering it invisible to host OS and reserved exclusively for sandboxed agent fleet.

3. **Friction Audit**: Mandatory boot-time verification of PCIe lane width, ZFS pool health, and AVX-512 bit-path availability.

## Relationships

### Synthesizes

- [[src-2026-05-15-sain-01-master-spec-other-conversation-transposition]]

### Related Pages

- [[sain01-info-hub-ingestion]] — paired operator directive log with hallucination flags
- [[hardware-architecture]] — broader hardware architecture discussions
- [[sovereign-forge]] — build pipeline documentation
- [[zfs-storage]] — ZFS storage architecture
- [[security-perimeter]] — eBPF/Tetragon security enforcement
- [[operational-logic]] — VRAM tiering and Vibe manager
- [[arxiv:2602.06036]] — DFlash paper reference

### References

- `raw/notes/2026-05-15-user-directive-sain01-info-hub-ingestion.md` — hallucination flags and verification details
- `scripts/sovereign-forge/` — deployment scripts (when present)
- `docs/architecture/sain-01/` — implementation track (when created)

---

## Cross-references (verified at L0 ingest time)

* **DFlash:** paper [[arxiv:2602.06036]] — "DFlash: Block Diffusion for Flash Speculative Decoding" (Z-Lab, Feb 2026).
* **inclusionAI/Ling-2.6-flash:** confirmed real on HF Hub — 107,494M params, bailing_hybrid architecture, MIT license.
* **nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16:** confirmed real on HF Hub — 33,015M params, NemotronH_Nano_Omni_Reasoning_V3 architecture, multimodal (any-to-any), license "other".

Detailed verification + hallucination flags for the dump's main body live in the paired operator-directive log (`raw/notes/2026-05-15-user-directive-sain01-info-hub-ingestion.md`), not here.

---

## End of Synthesis

This synthesis preserves the verbatim structure and content of the original L0 dump while adding organization and contextual frontmatter for wiki ingestion. Per operator directive, L0 remains sacrosanct — any corrections or hallucination flags are handled in separate documentation, not this page.
