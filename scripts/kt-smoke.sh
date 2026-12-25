#!/usr/bin/env bash
# kt-smoke.sh — single-prompt benchmark harness for local KTransformers K2.6.
#
# Scaffolded 2026-12-25 by the unattended evolution agent per
# e008-m003-first-light-benchmark.md Step 1 (canonical body) and T033 Done-When.
# Times one local inference run and reports:
#   {load_time, first_token_time, completion_tokens, total_time, tok_per_s}
#
# Status: SCAFFOLD. The local KTransformers stack is NOT yet installed on
# ai-workstation (T030 verified 2026-12-24: no CUDA toolkit present), so this
# script cannot yet produce real numbers. Validation against live inference
# belongs to E008 M001+M002 completion.
#
# Usage: ./scripts/kt-smoke.sh [prompt] [max_tokens] [optimization_yaml]
# Env:   KT_MODEL_PATH (default /mnt/models/kimi-k2-6-q2/UD-Q2_K_XL)
#        KT_VENV       (default /home/jfortin/ktransformers-env)

set -euo pipefail

MODEL="${KT_MODEL_PATH:-/mnt/models/kimi-k2-6-q2/UD-Q2_K_XL}"
PROMPT="${1:-Write a short poem about disk I/O in free verse.}"
MAX_TOK="${2:-200}"
OPT_CONFIG="${3:-optimizations/kimi-k2.6.yaml}"
VENV="${KT_VENV:-/home/jfortin/ktransformers-env}"
LOG="/tmp/kt-smoke-$(date +%s).log"

if [[ ! -f "$VENV/bin/activate" ]]; then
  echo "kt-smoke: venv not found at $VENV (T031 not completed)" >&2
  exit 1
fi

# shellcheck disable=SC1091
source "$VENV/bin/activate"

START_S=$(date +%s.%N)
set +e
python -m ktransformers.local_chat \
  --model-path "$MODEL" \
  --gguf-path "$MODEL" \
  --optimize-config-path "$OPT_CONFIG" \
  --prompt "$PROMPT" \
  --max-new-tokens "$MAX_TOK" \
  --report-stats 2>&1 | tee "$LOG"
RC=${PIPESTATUS[0]}
set -e

END_S=$(date +%s.%N)
TOTAL=$(awk -v a="$START_S" -v b="$END_S" 'BEGIN { printf "%.2f", b - a }')

if [[ $RC -ne 0 ]]; then
  echo "kt-smoke: ktransformers invocation failed (rc=$RC); log: $LOG" >&2
  exit "$RC"
fi

# Parse --report-stats output when present; fall back to elapsed-only stats.
LOAD_TIME=$(grep -oE 'load[_ ]time[^0-9]*[0-9]+\.?[0-9]*' "$LOG" | grep -oE '[0-9]+\.?[0-9]*' | tail -1 || true)
FIRST_TOK=$(grep -oE '(first[_ ]token|ttft)[^0-9]*[0-9]+\.?[0-9]*' "$LOG" | grep -oE '[0-9]+\.?[0-9]*' | tail -1 || true)
COMPLETION_TOK=$(grep -oE '(completion[_ ]tokens|generated tokens)[^0-9]*[0-9]+' "$LOG" | grep -oE '[0-9]+' | tail -1 || true)

TOK_PER_S=""
if [[ -n "${COMPLETION_TOK:-}" && "$COMPLETION_TOK" -gt 0 ]]; then
  TOK_PER_S=$(awk -v t="$COMPLETION_TOK" -v s="$TOTAL" 'BEGIN { if (s > 0) printf "%.2f", t / s; else printf "n/a" }')
fi

echo "--------------------------------------------------------------"
echo "kt-smoke stats: {load_time: ${LOAD_TIME:-n/a}, first_token_time: ${FIRST_TOK:-n/a}, completion_tokens: ${COMPLETION_TOK:-n/a}, total_time: ${TOTAL}s, tok_per_s: ${TOK_PER_S:-n/a}}"
echo "log: $LOG"