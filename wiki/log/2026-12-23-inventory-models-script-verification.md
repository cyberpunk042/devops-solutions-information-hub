---
title: "T043 Verification Run Log — tools/inventory_models.sh"
type: note
domain: knowledge-systems
note_type: completion
status: synthesized
confidence: high
created: 2026-12-23
updated: 2026-12-23
sources:
  - id: t043-author-inventory-models-script
    type: wiki
    file: wiki/backlog/tasks/T043-author-inventory-models-script.md
  - id: e010-m004-model-weights-inventory
    type: wiki
    file: wiki/backlog/modules/e010-m004-model-weights-inventory.md
tags: [note, completion, t043, e010, inventory, shellcheck, verification, models, evolution-agent]
---

# T043 Verification Run Log — inventory_models.sh

## Summary

On 2026-12-23 the evolution-agent authored `tools/inventory_models.sh` per the canonical
body in `e010-m004-model-weights-inventory.md` Step 1 and verified all T043 Done-When
criteria live with system `python3` (host has no `.venv`; environments never bootstrapped).

## Verification evidence (2026-12-23, ai-workstation)

| Criterion | Result |
|-----------|--------|
| Script exists + executable | `tools/inventory_models.sh`, mode 755 |
| shellcheck | PASS, zero findings |
| Empty root (`/tmp/fake-models-empty/`) | `_No models found_` stub, exit 0, wall time 0.016s (<10s requirement) |
| 2 fake subdirs with `.source.url`/`.sha256-verified` companions | Valid 2-row markdown table; both companion fields picked up (`https://huggingface.co/unsloth/Kimi-K2.6-GGUF` / `2026-12-20`), missing companions render `—` |
| `.inventory.json` valid JSON | `jq .` parses; 2 entries with name/dir/size_bytes/size_human/file_count/mtime/source_url/checksum_date |
| Missing root (`/mnt/models` absent on this box) | stderr diagnostic + exit 0 (degrade-clean path) |

## Deviations from the module's canonical snippet (faithful, documented)

1. `rglob` loop variable `_` renamed to `p` for readability.
2. Empty-root stub interpolates the actual root path instead of the hardcoded
   `/mnt/models` string (a non-default root must not emit a misleading message).
3. Markdown header printed only when entries exist — the canonical snippet printed the
   header unconditionally, which yields a headerless dangling separator line on empty roots.

## Status of the wider module

`/mnt/models` is not yet mounted on this host (verified 2026-12-23) — the first real-data
run belongs to E010-M002 completion. T044 (model-weights-manifest page) remains open.

## Relationships

- VERIFIES: [[T043-author-inventory-models-script|T043 — Author tools/inventory_models.sh]]
- PART OF: [[e010-m004-model-weights-inventory|E010-M004 — Model Weights Inventory Tool and Manifest]]

## Backlinks

[[T043 — Author tools/inventory_models.sh]]
[[E010-M004 — Model Weights Inventory Tool and Manifest]]
