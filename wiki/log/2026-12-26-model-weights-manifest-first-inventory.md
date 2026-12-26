---
title: "First Real Model-Weights Inventory + model-weights-manifest Page (T044)"
type: note
domain: knowledge-systems
note_type: completion
status: synthesized
confidence: high
created: 2026-12-26
updated: 2026-12-26
sources:
  - id: live-inventory-probe-2026-12-26
    type: observation
    project: devops-solutions-information-hub
    path: /mnt/vault/models + zfs list tank/models + du -sb sweep (read-only)
    description: "First real-data run of the E010-M004 inventory logic against the live vault: 23 model dirs, 992.9 GiB enumerated; tank/models 968G used / 830G avail; no .source.url/.sha256-verified companions anywhere; vault root root-owned 755."
  - id: e010-m004-model-weights-inventory
    type: wiki
    file: wiki/backlog/modules/e010-m004-model-weights-inventory.md
  - id: t043-author-inventory-models-script
    type: wiki
    file: wiki/backlog/tasks/T043-author-inventory-models-script.md
  - id: k2-6-q2-download-complete-2026-04-23
    type: wiki
    file: wiki/log/2026-04-23-k2-6-q2-download-complete.md
tags: [note, completion, t044, t043, e010, inventory, manifest, tank-models, zfs, evolution-agent]
---

# First Real Model-Weights Inventory + manifest page (T044)

## Summary

On 2026-12-26 the evolution-agent ran the E010-M004 inventory logic for the first
time against real data — the live model vault `/mnt/vault/models` (ZFS `tank/models`)
— and authored `wiki/spine/references/model-weights-manifest.md` from the result,
closing T044's page-creation obligation against ground truth rather than the
WSL-era `/mnt/models` path the module spec assumed.

## What was run (read-only)

- `zfs list` → `tank/models` 968G used / 830G avail, single-vdev pool, mounted
  `/mnt/vault/models`.
- The inventory python block from `tools/inventory_models.sh` (du -sb per entry,
  companion-file pickup) executed against `/mnt/vault/models`: **23 entries,
  992.9 GiB total**, per-entry table pasted into the manifest page.
- `/mnt/models` confirmed absent on this host (WSL-era path = history).

## Findings surfaced (operator-review items, none applied)

1. **PermissionError on JSON output.** The vault root is root-owned (755), so the
   script's `$ROOT/.inventory.json` write fails for the operator user. The real-data
   run therefore invoked the python block directly. Durable fix (chown on vault root
   or an `OUT_JSON` override) is a host mutation — out of the evolution lane.
2. **No companion files exist.** Zero `.source.url` / `.sha256-verified` files under
   any of the 23 entries; Source/Verified columns are `—`. Manifest instructs seeding
   them at future download time.
3. **K2.6 Q2 is not on the live vault.** The T044 "initial K2.6 Q2 entry" premise is
   WSL-era history (downloaded 2026-04-22/23 to `/mnt/models/kimi-k2-6-q2/`,
   318 GB, 8/8 SHA256-verified — shard manifest retained verbatim in
   [[2026-04-23-k2-6-q2-download-complete|that log]]). The manifest page records it
   as history with a recovery procedure retargeted to `/mnt/vault/models`.
4. **Script default root** remains `/mnt/models`; on this host always pass
   `/mnt/vault/models` explicitly. Changing the default is a script edit left to
   operator review.

## Status of the module

T044 page obligation met: `wiki/spine/references/model-weights-manifest.md` exists,
cross-references E008 M002, and carries the recovery plan. T043/T044 task-status
promotion stays with operator review (maturity promotion is not this agent's lane).
The module's remaining open checkbox (all child tasks at status: done) is therefore
intentionally left open.

## Relationships

- RECORDS: [[model-weights-manifest|Model Weights Manifest (/mnt/vault/models)]]
- COMPLETES (page obligation): [[T043-author-inventory-models-script|T043]] → feeds [[e010-m004-model-weights-inventory|E010-M004]]
- VERIFIES-AGAINST: [[operator-workstation-storage-tiering|Operator Workstation — Storage Tiering]]
- PRIOR LOG: [[2026-12-23-inventory-models-script-verification|T043 verification run log (2026-12-23)]]

## Backlinks

[[model-weights-manifest|Model Weights Manifest (/mnt/vault/models)]]
[[Operator Workstation — Storage Tiering]]
[[T043 verification run log (2026-12-23)]]
