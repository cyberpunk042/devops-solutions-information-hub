---
title: ACTIVE ALERT
type: note
domain: operations
status: active
confidence: high
created: 2026-12-25T17:52:06-0500
updated: 2026-12-25T17:52:06-0500
sources: []
tags: [ops, alert, sovereign]
---

# 🚨 ACTIVE ALERT — 2026-12-25T17:52:06-0500

> [!danger] 2 condition(s) tripped. This monitor does NOT act automatically — operator action required.

## Summary
2 health condition(s) tripped at 2026-12-25T17:52:06-0500. This read-only monitor never remediates; the operator-run checks below are proposals only.

- Embeddings tier (127.0.0.1:8084) unhealthy: HTTP 000000.
- gpu-oracle model NOT advertised by gatewayd — chat tier may be down.

## Proposed (operator-run) checks
- `curl 127.0.0.1:8080/health` — confirm router tier
- `nvidia-smi` — confirm GPU state
- `curl 127.0.0.1:8787/v1/models` — confirm gatewayd + gpu-oracle
- `curl 127.0.0.1:8145/api/d-28/snapshot` — confirm fence posture (expect policy_present/ring_present = false)
- `systemctl status sovereign-oracle-core sovereign-router sovereign-gatewayd` — inspect, do not blindly restart

_See the daily log: [[health-2026-12-25]]_
