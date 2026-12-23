#!/usr/bin/env bash
# inventory_models.sh — idempotent inventory of model weights under a root dir.
#
# Enumerates each model subdirectory under ROOT (default /mnt/models):
# size (bytes + human), file count, last-modified, optional source URL
# (from a companion .source.url file) and optional checksum date
# (from a .sha256-verified file).
#
# Emits a markdown table to stdout and writes JSON to $ROOT/.inventory.json.
# Degrades cleanly: a missing/non-directory root prints a diagnostic to stderr
# and exits 0; an empty root prints the "_No models found_" stub and exits 0.
#
# Usage: ./tools/inventory_models.sh [ROOT]
# See: wiki/backlog/modules/e010-m004-model-weights-inventory.md (Step 1)
set -euo pipefail

ROOT="${1:-/mnt/models}"
OUT_JSON="$ROOT/.inventory.json"

if [[ ! -d "$ROOT" ]]; then
  echo "Inventory root '$ROOT' does not exist or is not a directory. Is /mnt/models mounted?" >&2
  exit 0   # degrade cleanly
fi

python3 - "$ROOT" "$OUT_JSON" <<'PYEOF'
import os, sys, json, subprocess
from pathlib import Path
from datetime import datetime

root = Path(sys.argv[1])
out_json = Path(sys.argv[2])

entries = []
if root.exists():
    for child in sorted(root.iterdir()):
        if not child.is_dir() or child.name.startswith("."):
            continue
        size = int(subprocess.check_output(["du", "-sb", str(child)]).split()[0])
        file_count = sum(1 for p in child.rglob("*") if p.is_file())
        source_url = (child / ".source.url").read_text().strip() if (child / ".source.url").exists() else None
        checksum_date = (child / ".sha256-verified").read_text().strip() if (child / ".sha256-verified").exists() else None
        mtime = datetime.fromtimestamp(child.stat().st_mtime).isoformat()
        entries.append({
            "name": child.name,
            "dir": str(child),
            "size_bytes": size,
            "size_human": f"{size / 1024 / 1024 / 1024:.1f} GB",
            "file_count": file_count,
            "mtime": mtime,
            "source_url": source_url,
            "checksum_date": checksum_date,
        })

out_json.write_text(json.dumps(entries, indent=2))

# Markdown table
if entries:
    print("| Name | Dir | Size | Files | Modified | Source | Verified |")
    print("|------|-----|------|-------|----------|--------|----------|")
    for e in entries:
        src = e["source_url"] or "—"
        chk = e["checksum_date"] or "—"
        print(f"| {e['name']} | {e['dir']} | {e['size_human']} | {e['file_count']} | {e['mtime'][:10]} | {src} | {chk} |")
else:
    print(f"_No models found — {root} is empty or not yet populated._")
PYEOF