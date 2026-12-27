---
title: "Ground-truth probe 2026-12-26 (hub-evolve) — Obsidian/NotebookLM decision-page staleness: no WSL2, no sync daemon, NotebookLM uninstalled, Obsidian opens the hub vault directly"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-26
updated: 2026-12-26
authorship_note: "agent-authored evidence log by unattended evolution agent (lane 1 stale-knowledge refresh support)"
sources:
  - id: live-probe-ai-workstation-2026-12-26
    type: observation
    project: devops-solutions-information-hub
    path: "systemctl + pgrep + ls + ~/.config/obsidian/obsidian.json + tools.pipeline integrations (read-only)"
    description: "Read-only host probe 2026-12-26 ~03:3x UTC on ai-workstation (native Debian, not WSL2)."
tags: [evidence-log, ground-truth, obsidian, notebooklm, sync, "2026-12-26", evolution-agent]
---

# Ground-truth probe — Obsidian/NotebookLM decision-page staleness (2026-12-26)

## Summary

Read-only probe supporting the layered staleness banner on
[[obsidian-vs-notebooklm-as-knowledge-interface|Decision — Obsidian vs NotebookLM
as Knowledge Interface]] (frozen at `updated: 2026-04-13`, written in the WSL2
era). The decision's *principle* (complementary interfaces over one source of
truth) survives; its *mechanisms* are largely historical on this host.

## Findings (all read-only, ai-workstation, 2026-12-26)

1. **Not WSL2.** No `/mnt/c` — ai-workstation is native Debian; the
   WSL↔Windows vault-sync topology the page describes no longer exists on this
   box. Operator directive 2026-06-10 (repo docs): single-OS workflow, no
   dual-boot.
2. **`wiki-sync.service` does not exist.** `systemctl list-units --all` has no
   wiki-sync unit (system or user); no `tools.sync` process running. The
   "continuous sync daemon" cadence on the page is not live here.
3. **Obsidian opens the vault in place.** `/usr/bin/obsidian` installed;
   `~/.config/obsidian/obsidian.json` registers exactly one vault, open=true:
   `path: /home/jfortin/devops-solutions-information-hub` — i.e. the hub repo
   itself IS the Obsidian vault. No Windows-side copy, no sync copy needed.
   `tools.pipeline integrations`: obsidian installed=YES, responsive=NO (app
   not running headless — expected on this box).
4. **NotebookLM not installed.** `pipeline integrations`: notebooklm
   installed=NO (install hint `uv pip install notebooklm-py[browser]`). The
   `wiki_mirror_to_notebooklm` MCP tool exists in `tools/mcp_server.py` but has
   no live carrier on this host.
5. **Export profiles point at absent siblings.** `wiki/config/export-profiles.yaml`
   targets `../openfleet/docs/...` (LightRAG) and AICP LocalAI collections;
   `~/OpenFleet`, `~/AICP` confirmed absent (re-confirming the 2026-12-26
   probes a134e08/accb787).
6. **Context for the decision's own review trigger:** the page reserved
   reversal for "1M context becomes standard" — not a 2026-12-26 trigger; no
   reversal action taken.

## Method

system python3, system python3 -m tools.pipeline integrations, systemctl/pgrep/
ls/cat (read-only), ~/.config/obsidian/obsidian.json inspection. No venv.
2026-12-26. No mutation performed beyond this evidence log.