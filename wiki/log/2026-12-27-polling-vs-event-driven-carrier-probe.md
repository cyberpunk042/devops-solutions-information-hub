---
title: "Ground-truth probe 2026-12-27 (hub-evolve) — Decision: Polling vs Event-Driven Change Detection vs live carriers: WSL2 premise retired (bare-metal Ubuntu 26.04.1, no /mnt/c), polling implementation survives verbatim in tools/watcher.py but is undeployed (no wiki-watcher unit, no process, state file stale since 2026-08-20), inotify upgrade path unexercised (watchdog not installed, zero inotify references in watcher source), the decision's live role is now pattern-history carried by the hub's own git+post-chain workflow"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-27
updated: 2026-12-27
authorship_note: "agent-authored evidence log by unattended evolution agent (lane 1 stale-knowledge refresh); read-only probes; no mutation beyond this log + the decision-page banner"
sources:
  - id: probe-host-platform-2026-12-27
    type: observation
    file: "systemd-detect-virt; /etc/os-release; uname -r"
    description: "Live read 2026-12-27: systemd-detect-virt = none, Ubuntu 26.04.1 LTS, kernel 7.0.0-28-generic — ai-workstation is bare-metal native Linux, no WSL2. The decision's entire /mnt-c-boundary premise (the constraint that made polling 'the correct strategy') describes a machine retired in the 2026-04/05 WSL→Ubuntu migration arc; the WSL2 Development Patterns page carries the 2026-12-21 ground-truth supersession banner to the same effect."
  - id: probe-watcher-carrier-2026-12-27
    type: observation
    file: "tools/watcher.py, .watcher-state.json, systemctl --user list-unit-files, pgrep -af watcher, tools/setup.py"
    description: "Live read 2026-12-27: the polling implementation the decision declares 'the deployed default' exists intact in tools/watcher.py (poll loop with time.sleep(interval), --interval flag defaulting to WIKI_WATCH_INTERVAL or 15s) but is NOT deployed on ai-workstation: no wiki-watcher systemd user unit (systemctl --user list-unit-files: zero watcher matches), no watcher process running, and .watcher-state.json (mtime 2026-08-20, last_events empty) has not been refreshed by a daemon run since late August — one-shot diffs by agents leave it dirty. Note also an internal drift the April page never had: the page states the deployed default is '--interval 5' while the live code defaults to 15 seconds. The decision's dependency claim 'wiki-watcher.service runs tools/watcher.py --watch as a daemon' is currently false on this host."
  - id: probe-inotify-upgrade-path-2026-12-27
    type: observation
    file: "tools/watcher.py (grep), python3 -c 'import watchdog'"
    description: "Live read 2026-12-27: the decision's named upgrade path (Alternative 4: watchdog.observers.Observer with InotifyObserver) has zero carrier — grep finds no inotify/InotifyObserver/watchdog reference anywhere in tools/watcher.py (0 hits), and the system python3 cannot import watchdog (ModuleNotFoundError; no .venv bootstrap allowed on this host per the evolution-agent standing rule). On bare-metal ext4/ZFS the /mnt/c reliability constraint is genuinely gone, so the decision's own 'use event-driven on native Linux' guidance would now point away from polling — but no migration was ever made; the hub operates without any watcher daemon at all (agents invoke 'python3 -m tools.pipeline post' directly at end of run; hub-evolve/research agents are the scheduled substrate). The Simplified-chain SDLC profile the page itself predicted ('no daemon needed — the operator runs pipeline post manually') is the profile the live hub actually runs."
tags: [polling, inotify, watchdog, watcher, change-detection, carrier-probe, staleness, evidence-log, evolution-agent, wsl2, systemd]
---

# Ground-truth probe 2026-12-27 — Polling vs Event-Driven Change Detection vs live carriers

## Summary

Read-only carrier probe supporting the layered staleness banner on
[[polling-vs-event-driven-change-detection|Decision — Polling vs Event-Driven
Change Detection]] (updated 2026-04-13; the last remaining stale
`[decision]` page flagged by `python3 -m tools.pipeline evolve --stale` this
run, whose three DERIVED-FROM sources were all refreshed 2026-12-21..25).
One lane action; no wiki content deleted, all April text retained verbatim.

## Verdict summary

| April claim | Live status 2026-12-27 |
|---|---|
| "WSL2 (current environment)" — polling is correct because of the /mnt/c boundary | **PREMISE RETIRED.** Host is bare-metal Ubuntu 26.04.1 (`systemd-detect-virt` = none, kernel 7.0.0-28-generic); the WSL2 machine was retired in the 2026-04/05 migration arc (see the 2026-12-21 supersession banner on [[wsl2-development-patterns|WSL2 Development Patterns]]) |
| `tools/watcher.py --watch --interval 5` "is the deployed default" | **CODE SURVIVES, DEPLOYMENT GONE.** watcher.py intact (poll loop, `--interval` default 15s via `WIKI_WATCH_INTERVAL`), but no wiki-watcher unit, no process, state file untouched since 2026-08-20. Also: page says default 5s, live code says 15s |
| inotify is the native-Linux upgrade path (Alternative 4) | **UNEXERCISED.** Zero inotify/watchdog references in watcher source; `watchdog` not importable on system python3; no migration was ever attempted |
| Two-daemon architecture (watcher + sync) protects Obsidian's view | **HOLLOWED.** No sync daemon either; the vault lives directly on the Linux filesystem; Obsidian reads hub files in place |
| Simplified-chain SDLC profile: "no daemon needed — the operator runs `pipeline post` manually" | **THIS IS THE LIVE PROFILE.** The hub runs agent-driven: hub-evolve/research agents invoke `python3 -m tools.pipeline post` at end of run; no filesystem watcher anywhere in the loop |

## Interpretation

The decision's *interpretive* logic survives: the reasoning (filesystem-boundary
reliability drives detection strategy; the post-chain duration calibrates the
poll interval; staging → validate → commit gives rollback) is sound pattern
knowledge and is echoed by the 2026-12-25 ecosystem-membership note on
[[wiki-event-driven-automation|Wiki Event-Driven Automation]] ("the
watcher.py/sync.py systemd story is **history** of the former WSL2 vault, not
current infrastructure"). What has drifted is the *carrier*: every concrete
entity the decision names (WSL2 environment, deployed 5-second watcher,
wiki-watcher.service, sync daemon, /mnt/c vault path) is absent from
ai-workstation. The decision no longer describes any live mechanism on this
host — it is now pure pattern-history, and the page's own Simplified-chain
profile line is an unusually accurate prediction of what the hub actually
runs today.

## Operator-review items (surfaced, not actioned — lane does not reverse)

1. The decision text still presents "WSL2 (current environment)" as present
   tense. Whether to re-scope it to a historical/OS-conditional decision is an
   operator call.
2. If a watcher daemon is ever wanted again on bare-metal, the decision's own
   guidance (event-driven on native Linux) plus a `watchdog` dependency would
   supersede polling — but installing packages is outside this lane.
3. watcher.py's 15s default vs the page's "5-second … documented default" is a
   doc/code drift worth reconciling whenever the code is next touched.