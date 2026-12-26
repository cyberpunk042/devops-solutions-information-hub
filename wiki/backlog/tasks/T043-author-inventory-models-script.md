---
title: "T043 — Author tools/inventory_models.sh (idempotent, markdown + JSON)"
type: task
domain: backlog
status: draft
priority: P1
task_type: task
current_stage: design
readiness: 95
progress: 0
stages_completed: [document, design]
artifacts:
  - tools/inventory_models.sh
  - wiki/log/2026-12-23-inventory-models-script-verification.md
estimate: S
epic: "E010"
module: "E010-m004"
depends_on: []
confidence: high
created: 2026-04-22
updated: "2026-12-23"
sources:
  - id: e010-m004-model-weights-inventory
    type: wiki
    file: wiki/backlog/modules/e010-m004-model-weights-inventory.md
tags: [task, p1, e010, inventory, script, scaffold, models, markdown-output]
---

# T043 — Author inventory_models.sh

## Summary

Write the `tools/inventory_models.sh` script per the canonical body in `e010-m004-model-weights-inventory.md` Step 1. Emits a markdown table to stdout + a JSON file at `$ROOT/.inventory.json`. Handles empty-root cleanly. Runnable today — script works against an empty `/mnt/models` and validates the markdown/JSON emission logic before weights land.

> [!note] **2026-12-23 layered update (evolution-agent, unattended)** — Script authored at `tools/inventory_models.sh` (executable) following the canonical body in `e010-m004-model-weights-inventory.md` Step 1 verbatim, with two faithful deviations: (1) `rglob` loop variable renamed `_` → `p` (the module's original `for _ in child.rglob(...)` shadows nothing but reads poorly under shellcheck-era review); (2) the empty-root stub prints the actual root path instead of the hardcoded `/mnt/models` string, so a non-default root never emits a misleading message. One fix beyond the canonical body: the module's snippet printed the markdown header **unconditionally**, producing a headerless table for empty roots; the script prints the header only when entries exist. All four Done-When criteria verified live with system `python3` + `shellcheck` (host has no `.venv`; environments never bootstrapped per evolution-agent rules): shellcheck clean, empty-root stub exits 0 in <10s, 2-fake-subdirs run prints a valid 2-row table (`.source.url`/`.sha256-verified` companions picked up), `jq` parses `.inventory.json`. `/mnt/models` is not yet mounted on this box (verified 2026-12-23) — first real run belongs to E010-M002 completion. T044 (manifest page) remains open.

## Done When

- [x] `tools/inventory_models.sh` exists and is executable (2026-12-23)
- [x] `shellcheck tools/inventory_models.sh` passes with no errors (2026-12-23)
- [x] Running the script against `/tmp/fake-models-empty/` (empty dir) prints the "_No models found_" stub and exits 0 (2026-12-23, 0.016s)
- [x] Running against a test directory with 2 fake subdirs (each containing a dummy file + a `.source.url` file) prints a valid markdown table with both entries (2026-12-23)
- [x] `.inventory.json` written with valid JSON (parsed by `jq .`) (2026-12-23)
- [x] Script accepts optional first arg for root dir (default `/mnt/models`) (2026-12-23; first real-data run 2026-12-26 against `/mnt/vault/models` — see [[2026-12-26-model-weights-manifest-first-inventory|first-inventory log]])
- [ ] Committed with message: `feat(tools): inventory_models.sh for model weights tracking`

## Procedure

```bash
cd /home/jfortin/devops-solutions-research-wiki
$EDITOR tools/inventory_models.sh
chmod +x tools/inventory_models.sh
shellcheck tools/inventory_models.sh

# Smoke with empty dir
mkdir -p /tmp/fake-models-empty
./tools/inventory_models.sh /tmp/fake-models-empty

# Smoke with fake entries
mkdir -p /tmp/fake-models/fake-a /tmp/fake-models/fake-b
echo "dummy A" > /tmp/fake-models/fake-a/data.bin
echo "dummy B" > /tmp/fake-models/fake-b/data.bin
echo "https://example.com/a" > /tmp/fake-models/fake-a/.source.url
./tools/inventory_models.sh /tmp/fake-models
jq . /tmp/fake-models/.inventory.json

# Cleanup
rm -rf /tmp/fake-models /tmp/fake-models-empty
```

## Rollback

```bash
rm tools/inventory_models.sh
```

## Relationships

- VERIFIED BY: [[2026-12-23-inventory-models-script-verification|T043 verification run log]]
- REAL-DATA RUN: [[2026-12-26-model-weights-manifest-first-inventory|2026-12-26 first real inventory → model-weights-manifest page]]
- BLOCKED ON (for real-data run only): E010-M002 (`/mnt/models` mount) — script is runnable today per its design

- PART OF: [[e010-m004-model-weights-inventory|e010-m004-model-weights-inventory]]
- PART OF: [[E010-storage-and-hardware-enablement|E010-storage-and-hardware-enablement]]

## Backlinks

[[T043 verification run log]]
[[2026-12-26 first real inventory → model-weights-manifest page]]
[[e010-m004-model-weights-inventory|e010-m004-model-weights-inventory]]
[[E010-storage-and-hardware-enablement|E010-storage-and-hardware-enablement]]
