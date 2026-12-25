---
title: ACTIVE ALERT
type: note
domain: operations
status: active
confidence: high
created: 2026-12-25T16:17:52-0500
updated: 2026-12-25T16:17:52-0500
sources: []
tags: [ops, alert, sovereign]
---

# 🚨 ACTIVE ALERT — 2026-12-25T16:17:52-0500

> [!danger] 1 condition(s) tripped. This monitor does NOT act automatically — operator action required.

## Summary
1 health condition(s) tripped at 2026-12-25T16:17:52-0500. This read-only monitor never remediates; the operator-run checks below are proposals only.

- gpu-oracle is ADVERTISED but did NOT answer a trivial 1-token completion (no response within 20s (timeout/connection refused)). The alias resolves but the model behind it is not serving usable inference — the assistant and all agent-turn automations (research/backlog/upkeep) will fail or stall on it. DETECT-ONLY: inspect the oracle unit; do NOT blindly restart (any restart needs a healthy driver — see the NVML note above).

## Proposed (operator-run) checks
- `curl 127.0.0.1:8080/health` — confirm router tier
- `nvidia-smi` — confirm GPU state
- `curl 127.0.0.1:8787/v1/models` — confirm gatewayd + gpu-oracle
- `curl 127.0.0.1:8145/api/d-28/snapshot` — confirm fence posture (expect policy_present/ring_present = false)
- `systemctl status sovereign-oracle-core sovereign-router sovereign-gatewayd` — inspect, do not blindly restart

_See the daily log: [[health-2026-12-25]]_
