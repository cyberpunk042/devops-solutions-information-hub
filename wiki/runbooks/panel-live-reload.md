---
title: "Operator runbook — panel live-reload (no-restart panel iteration, dev + installed box)"
type: reference
domain: ai-agents
layer: 2
status: draft
confidence: high
maturity: seed
created: 2026-12-28
updated: 2026-12-28
sources:
  - id: sovereign-os-sdd-203
    type: internal
    project: sovereign-os
    path: docs/sdd/203-live-reload-dev-panels.md
    note: "SDD-203 live-reload for the dev operator panels — status complete, last updated 2026-07-11 (commit cccf127d)"
  - id: sovereign-os-reload-run
    type: internal
    project: sovereign-os
    path: scripts/operator/lib/reload-run.py
    note: "Self-re-exec launcher (same PID, os.execv, no kill)"
  - id: sovereign-os-livereload-broker
    type: internal
    project: sovereign-os
    path: scripts/operator/livereload-broker.py
    note: "One fleet-wide file-watcher, SSE fan-out on loopback :8136"
  - id: hub-ground-truth-2026-12-28
    type: verification
    project: devops-solutions-information-hub
    path: wiki/runbooks/panel-live-reload.md
    note: "Live-host verification 2026-12-28: sovereign-livereload-broker.service enabled+active; 62 systemd livereload drop-ins present; active-runtime-profile=muse-glimmer-qwen4-dual"
tags: [runbook, panel, live-reload, livereload, sdd-203, reload-run, livereload-broker, make-panel, systemd-drop-in, operator-dashboard, sovereign-os]
---

# Operator runbook — panel live-reload (no-restart panel iteration)

## Summary

How the sovereign-os operator panels pick up edits **without** `Ctrl-C` + re-run under
`make panel`, and without `systemctl restart` on the installed box. Anchored to
**SDD-203** (`docs/sdd/203-live-reload-dev-panels.md`, status complete; commit
`cccf127d`). Three decoupled parts: a **self-re-exec launcher**
(`scripts/operator/lib/reload-run.py`), a **single fleet-wide SSE broker**
(`scripts/operator/livereload-broker.py`, loopback `:8136`), and an **in-panel refresh
toast** shipped inside the SDD-067 app-shell block. On by default on both surfaces;
opt out with `SOVEREIGN_OS_LIVERELOAD=0` (dev) / `bake.livereload:false` (locked image).

## When to use this

- You edited a panel's HTML/CSS/JS and the page looks stale → almost always a **pure
  browser refresh** (daemons read webapp bytes fresh per request; no service touch).
- You edited a script a panel shells (`science.py`, `power-status.py`, …) → also a pure
  refresh; the daemon re-runs the script on every request.
- You edited a daemon's **own** `-api.py` source → no manual restart needed: the drop-in
  wiring makes the process re-exec itself in place (same PID) on the next save.
- The refresh toast never appears in a browser tab → broker/client diagnosis below.
- You want live-reload OFF for a session or on a locked build → toggles below.

## The three kinds of change (SDD-203 §2)

| What changed | Running process needs | Restart? |
|---|---|---|
| panel `webapp/<slug>/` HTML/CSS/JS | nothing — read fresh next request | **no** — browser refresh only |
| a script the daemon shells | nothing — re-run next request | **no** — browser refresh only |
| the daemon's OWN `-api.py` | new code in-process | yes — but **in place, no kill** (self re-exec) |

## Diagnosis

1. **Is the broker alive?** ⚡ YOU RUN:
   `systemctl is-active sovereign-livereload-broker.service && curl -s 127.0.0.1:8136/healthz`
   — expect `active` + `{"ok":true}`. *(Verified active on this host 2026-12-28.)*
2. **Is a panel daemon wired through the launcher?** ⚡ YOU RUN:
   `cat /etc/systemd/system/<unit>.service.d/livereload.conf` — expect
   `Environment=SOVEREIGN_OS_LIVERELOAD=1` and an `ExecStart=… reload-run.py <daemon>.py`
   override. 62 drop-ins existed on this host as of 2026-12-28. Shipped unit files stay
   byte-identical; the override lives only in the generated drop-in.
3. **Toast absent but broker healthy?** The in-panel client is **loopback-gated** — it
   no-ops unless the page host is `127.0.0.1`/`localhost`, and gives up quietly after a
   few failed connects. Browsing panels from another machine shows no toast **by design**
   (SDD-203 §5, non-goal: remote/LAN live-reload).
4. **Wrong panel toasting / no panel toasting?** The broker is "never for nothing": each
   panel is notified only for paths it depends on (its own `webapp/<slug>/`, shared chrome
   `webapp/_shared/`, its daemon source, its shelled scripts/config — parsed once at
   broker startup). If a daemon's dependencies changed shape after broker start, restart
   the broker so it re-parses.

## Recovery procedure

- **Broker down (installed box):** ⚡ YOU RUN: `sudo systemctl restart sovereign-livereload-broker.service`
  — read-only watcher; restarting it drops no daemon.
- **A daemon won't pick up its own `.py` edit:** check it actually has the drop-in (step 2);
  a locked build (`bake.livereload:false`) intentionally generates none. If missing and
  this box is meant to have live-reload, the fix is the provisioning wiring
  (`scripts/build/provision-bake.sh` §5c / `scripts/install/install-gui-dashboards.sh` §3c),
  not a manual unit edit.
- **Re-exec looks stuck:** the launcher keeps a non-daemon watcher that outlives a crashed
  daemon (e.g. a syntax error) and re-execs on the next save — so fix the syntax error and
  save; no kill is needed. With `SOVEREIGN_OS_LIVERELOAD=0` it is a transparent pass-through.
- **Dev (`make panel`):** broker starts first, then daemons launch through `reload-run.py`;
  cleanup kills the broker with the fleet and `takeover_port` reclaims `:8136` next run.

## Operator decision tree

- Static-asset edit → refresh the page. Done. No reload "for nothing".
- Daemon-source edit → save; same-PID re-exec happens automatically; systemd never sees a
  restart (`os.execv` preserves MainPID).
- Need it off → `SOVEREIGN_OS_LIVERELOAD=0` per-session, or `bake.livereload:false` at
  bake time (broker + drop-ins omitted; in-panel client falls inert).
- Need panels over LAN → deliberate separate operator decision (per-unit `…_BIND` override);
  deliberately out of SDD-203 scope.

## Relationships

### Cross-references

- SDD-203 §3.1–3.5 (launcher, broker, in-panel client, `make panel` wiring, systemd
  drop-ins), §4 (verification), §5 (non-goals) in `sovereign-os docs/sdd/`.
- SDD-067 — app-shell block + `sync-app-shell.py` (the toast client's distribution surface).
- SDD-100 — parallel-session conflict avoidance (200-band) that placed this SDD.
- Sister surface: [network-degraded](network-degraded.md) — the operator-dashboard family
  whose panels this reload path serves.

### Ground truth (verified 2026-12-28, read-only)

- `systemctl is-enabled/is-active sovereign-livereload-broker.service` → enabled/active.
- 62 `livereload.conf` drop-ins in `/etc/systemd/system/*.service.d/`; e.g.
  `sovereign-brain-api.service.d/livereload.conf` sets
  `Environment=SOVEREIGN_OS_LIVERELOAD=1` + `ExecStart=… reload-run.py …/brain-api.py`.
- Operator directive carried verbatim in SDD-203 §0 (sacrosanct): *"couldn't there be a
  live-reload feature now that I think about it that is enabled by default ? so that I
  dont have to redo make panel everytime. one way that doesn't even need to kill anything
  if possible ? aren't those static assets ? in the page if a panel has updated there
  could be a notification at the bottom center and offer to refresh the page. and we dont
  reload something for nothing I guess but the reload include the services / apis behind.
  no matter how complex and long we can take the time. no rush, do this right and
  performant"*