---
title: "Ground-truth probe 2026-12-30 (hub-evolve) — Four-Project Ecosystem: WSL2/dual-machine claims and the OpenArms row are frozen-unverifiable; the live anchors are sovereign-os + selfdef on native Debian"
aliases:
  - "Four-Project Ecosystem carrier probe 2026-12-30"
type: note
domain: log
status: active
confidence: high
created: 2026-12-30
updated: 2026-12-30
sources:
  - id: host-probe-2026-12-30
    type: file
    file: wiki/domains/devops/four-project-ecosystem.md
    title: Read-only host + repo probe backing the layered refresh banner on the Four-Project Ecosystem page
last_reviewed: 2026-12-30
tags: [log, probe, evidence, ecosystem, four-project-ecosystem, hub-evolve]
---

# Ground-truth probe 2026-12-30 — Four-Project Ecosystem carrier status

## Summary

Read-only evidence log for the layered dated banner added to
[[four-project-ecosystem|Four-Project Ecosystem]] (hub-evolve lane 1,
stale-knowledge refresh): the page's WSL2/dual-machine framing and OpenArms
row are frozen historical state — the live host is native Debian
(ai-workstation) anchored on sovereign-os + selfdef, and none of the original
four projects has a local clone. All probes were run on **ai-workstation**
(the live host) on 2026-12-30 ~03:45-04:00 America/Toronto. Nothing was
mutated outside the hub vault.

## Probes and results

| Probe (read-only) | Result | Bearing on the page |
|---|---|---|
| `hostname` / `uname -a` | `ai-workstation`, Linux 7.0.0-28-generic x86_64 GNU/Linux | Native Linux kernel — no WSL |
| `ls /usr/lib/wsl` | absent | The "all projects run in WSL2 on a single machine" claim describes a **different (historical) machine**; false as stated for the live host |
| `ls ~` for sister-project clones | `~/openarms`, `~/openfleet`, `~/devops-expert-local-ai` (AICP), `~/devops-control-plane` all **ABSENT** | The page's four-project cast has no local clone on this host |
| `ls ~/sovereign-os` + git log | present, HEAD `d9872b29` 2026-12-21 ("sudoers draft: allowlist converge.sh --only…") | Live anchor #1 — moved since the page's framing |
| `ls ~/selfdef` + git log | present, HEAD `520b94dc` 2026-07-19 (merge of PR #236) | Live anchor #2 — matches the 2026-12-23 canonical-index ground truth |
| `cat /etc/sovereign-os/active-runtime-profile` | `muse-glimmer-qwen4-dual` | Serving plane rotated again since the 2026-12-28 lane-1 refresh commit note (38f672a); consistent with the registry narrative page |
| `ls ~/sovereign-os/profiles/orchestration/` | profile set incl. `muse-glimmer-qwen4-dual.yaml`, `codernext-qwen4-dual.yaml`, `oracle-deepseek.yaml`, … | Orchestration profile family is active and growing; page has no notion of it |
| Cross-check `wiki/config/sister-projects.yaml` | openarms/openfleet/aicp `status: deprecated` (2026-12-21/26 annotations); devops-control-plane deliberately NOT deprecated (2026-12-27 probe: GitHub repo public + active, only the local clone absent) | The registry already carries the correct live membership state; the page lagged it |

## Verdict

- **Thesis HOLDS historically, FAILS as live state.** The WSL2 single-machine
  framing, the dual-machine (Alpha + Bravo) aspiration, and the OpenArms
  "personal AI, 20+ channels" row all describe the April-era ecosystem. The
  live host runs native Debian with sovereign-os + selfdef as the anchors —
  exactly the membership change already recorded in
  [[ecosystem/_index|Ecosystem index]] (2026-12-21 warning banner) and
  [[two-ultimate-solutions-canonical-index|Two ultimate solutions — canonical
  architecture index]] (2026-12-23 ground-truth refresh). The Four-Project
  Ecosystem page had the OpenArms deprecation banner but still presented the
  WSL2/dual-machine/OpenFleet/AICP cast as current fact.
- **Remedy applied in-lane:** layered dated banner on the page (adding ≠
  discarding — all historical text retained verbatim below the banner); no
  deletion, no maturity promotion.
- **Deviation surfaced, not fabricated:** devops-control-plane is NOT marked
  deprecated anywhere in the hub (no operator directive; 2026-12-27 probe
  found the GitHub repo active). The banner says "clone absent on this host"
  rather than "retired", per the registry's own annotation.

## Relationships

- EVIDENCES: [[four-project-ecosystem|Four-Project Ecosystem]]
- RELATES TO: [[ecosystem/_index|Ecosystem index]]
- RELATES TO: [[two-ultimate-solutions-canonical-index|Two ultimate solutions — canonical architecture index]]
- RELATES TO: [[openarms — Identity Profile|OpenArms — Identity Profile]]

## Backlinks

[[four-project-ecosystem|Four-Project Ecosystem]]
[[Ecosystem index]]
[[Two ultimate solutions — canonical architecture index]]
[[identity-profile|OpenArms — Identity Profile]]
