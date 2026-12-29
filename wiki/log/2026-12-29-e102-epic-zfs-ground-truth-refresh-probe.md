---
title: "Ground-truth probe 2026-12-29 (hub-evolve) — E102 ZFS epic refresh: the ai-workstation tank pool already realizes the dataset layout the 2026-05-16 epic described as future work (single-vdev, not the spec'd RAID 0 pair); layered dated status banner applied to the epic; OpenZFS 2.4.1 verified; scrub 2026-12-27 clean"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-29
updated: 2026-12-29
authorship_note: "agent-authored evidence log by unattended evolution agent (lane 1 stale-knowledge refresh). Read-only probes only: zpool status, zfs list/get, dpkg, uname. No mutation outside this log + the E102 epic banner."
sources:
  - id: probe-zfs-live-2026-12-29
    type: observation
    file: "read-only: zpool status tank; zfs list -o name,used,avail,recordsize,compression,sync,copies,redundant_metadata; dpkg -l libzfs; uname -r; cat /etc/os-release"
    description: "Live read 2026-12-29 ~17:4x UTC on ai-workstation: pool tank ONLINE, single vdev nvme1n1 (NOT the spec'd 2× PCIe 5.0 RAID 0 pair); scrub repaired 0B with 0 errors on 2026-12-27 02:14; OpenZFS 2.4.1-1ubuntu5.1 (satisfies the epic's ≥2.2 O_DIRECT pin); host is Ubuntu 26.04.1 LTS, kernel 7.0.0-28-generic (NOT the E101 Debian 13 Trixie + custom znver5 kernel the epic assumed). Dataset properties live: tank/models 984G used, 1M/lz4/redundant_metadata=most; tank/context 16K/zstd-9/copies=2/sync=always; tank/agents 128K/zstd-3; plus tank/archive (1M/lz4, 1021M) which the SAIN-01 three-dataset design does not include."
  - id: concept-zfs-page-prior-banner
    type: wiki
    file: "wiki/domains/devops/concept-zfs-tiered-storage-llm-inference.md"
    description: "The concept page already carries a 2026-12-24 live-host verification banner (evolution-agent) documenting the same single-vdev + tank/archive facts; this probe re-confirms them five days later and extends the finding to the E102 epic page, which was still dated 2026-05-16 and presented the pool as purely future work."
tags: [evidence-log, ground-truth, zfs, e102, sain-01, storage, refresh, read-only, "2026-12-29", evolution-agent]
---

# Ground-truth probe — E102 ZFS epic refresh (2026-12-29)

## Summary

The E102 epic (`wiki/backlog/epics/milestone-sain01/e102-zfs-storage-layout.md`,
`updated: 2026-05-16`) describes the tiered `tank` dataset layout entirely as
future work on the SAIN-01 node. Ground truth: **the ai-workstation `tank` pool
already realizes the dataset layout today** — every tuning property the epic
lists as a Done-When checkpoint is live on the box. Layered dated status banner
applied to the epic; no checklist items changed (progress/verification of the
SAIN-01 node build stays with the operator).

## Findings (all read-only, 2026-12-29)

1. **Layout is live, not hypothetical.** `zfs list`: `tank/models` (984G used,
   recordsize 1M, lz4, redundant_metadata=most), `tank/context` (16K, zstd-9,
   copies=2, sync=always), `tank/agents` (128K, zstd-3) — exactly the epic's
   three tuned datasets, mounted under `/mnt/vault/`. A fourth dataset
   `tank/archive` (1M, lz4, 1021M) exists in practice beyond the three-dataset
   spec — same finding as the concept page's 2026-12-24 banner.
2. **Pool topology differs from spec.** Single vdev `nvme1n1` (Samsung 990
   EVO Plus), not the spec'd 2× PCIe 5.0 NVMe RAID 0 (~31.5 GB/s target). The
   epic's throughput-baseline checkpoint cannot be met on current hardware as
   spec'd; that is a hardware-provisioning fact for the SAIN-01 node, not a
   hub-verifiable completion.
3. **Version pin satisfied.** OpenZFS 2.4.1-1ubuntu5.1 ≥ the epic's ≥2.2
   `O_DIRECT` pin. Scrub 2026-12-27 02:14: 0 errors.
4. **Host context differs from epic assumptions.** ai-workstation runs Ubuntu
   26.04.1 LTS on kernel 7.0.0-28-generic — the E101 custom Debian 13 Trixie +
   znver5 kernel build has not happened here; the epic's OS-build dependencies
   remain open. The ZFS layout was adopted on the current host directly.
5. **ARC clamp not verified.** No read performed of `zfs_arc_max` state; the
   banner does not claim it.

## Change made

Banner only, on `e102-zfs-storage-layout.md`: dated `status-note` info banner +
frontmatter `updated: 2026-12-29` + new source entry pointing at this log. No
checklist boxes ticked, no progress/readiness numbers changed, no content
deleted (adding ≠ discarding).