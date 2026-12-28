---
title: "Ground-truth probe 2026-12-28 (hub-evolve) — Lesson: Obsidian as Knowledge Infrastructure Not Just Note-Taking — thesis HOLDS; all three capability pillars re-probed live (desktop v1.16.2 current, first-party CLI matured, git-native version control); the WSL/sync.py carrier named in Applicability is retired history (bare-metal Ubuntu, /mnt/c absent, sync never run, no Windows hop), and the write-through-LLM discipline now has its strongest carrier yet: unattended OpenClaw agent lanes"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-28
updated: 2026-12-28
authorship_note: "agent-authored evidence log by unattended evolution agent (lane 1 stale-knowledge refresh); read-only probes; no mutation beyond this log + the lesson-page banner"
sources:
  - id: probe-obsidian-desktop-2026-12-28
    type: observation
    file: "/usr/bin/obsidian, ~/.config/obsidian/obsidian.json, ~/.config/obsidian/obsidian-1.16.2.asar, .obsidian/ (vault config)"
    description: "Live read 2026-12-28: /usr/bin/obsidian loads obsidian-1.16.2.asar (upstream-current per the 2026-12-24 ground-truth refresh on [[obsidian-knowledge-vault|Obsidian Knowledge Vault]]: GitHub obsidianmd/obsidian-releases latestVersion=1.16.2, tag 2026-12-21/22). ~/.config/obsidian/ registers this hub vault as the open vault. Vault-local .obsidian/ contains only core config (app/appearance/core-plugins/graph/workspace.json) — no plugin directory, i.e. no Git plugin and no community plugins on this host."
  - id: probe-obsidian-cli-2026-12-28
    type: observation
    file: "command -v obsidian, hub wiki pages, ~/.claude.json mcpServers"
    description: "Live read 2026-12-28: the CLI capability pillar is live and has since the lesson froze MATURED INTO FIRST-PARTY PRODUCT — /usr/bin/obsidian is the official desktop/CLI binary (v1.16.2), and the hub's own [[obsidian-cli|Obsidian CLI]] page (refreshed 2026-12-23) documents the v1.15.0–v1.16.2 CLI delta walk (append/prepend-to-heading, script-visible output, top-level await in eval, faster large-vault search) against official docs. The April 'enable the CLI in Settings > General' bridge is superseded in substance. No registered MCP consumer on this host (~/.claude.json mcpServers = {}) — consistent with the sibling MCP probe 2026-12-28 and [[cli-tools-beat-mcp-for-token-efficiency|CLI Tools Beat MCP for Token Efficiency]]."
  - id: probe-sync-carrier-2026-12-28
    type: observation
    file: "systemd-detect-virt, /mnt/c, tools/sync.py --status"
    description: "Live read 2026-12-28: systemd-detect-virt = none, /mnt/c absent — ai-workstation is bare-metal Linux with no Windows hop. tools/sync.py --status: 'Target: NOT SET, Last sync: never' — the cross-platform WSL↔Windows sync daemon named in the lesson's first Applicability bullet has no carrier here; version control is plain git at the repo level (the vault IS the repo). The lesson's devops-solutions-research-wiki Applicability bullet describes the 2026-04 WSL2-era topology, retired in the migration arc (see the 2026-12-24 banner on [[obsidian-knowledge-vault|Obsidian Knowledge Vault]] and the 2026-12-27 [[polling-vs-event-driven-change-detection|polling-vs-event-driven probe]]); the code survives, the topology is history."
  - id: probe-write-discipline-carrier-2026-12-28
    type: observation
    file: "ops/prompts/evolution-agent.md, ops/prompts/ research-agent prompt, wiki commit history, tools/obsidian.py, tools/pipeline.py"
    description: "Live read 2026-12-28: the lesson's self-check #2 (all writes flow through the LLM pipeline; Obsidian is the read interface) is enforced by infrastructure on this host — scheduled OpenClaw agent lanes (hub-evolve, research) mutate the vault exclusively via file writes gated by the 0-error post-chain (indexes → manifest → validate → obsidian → lint), and hub convention treats the 9 frontmatter fields + generated Backlinks sections as pipeline-owned. tools/obsidian.py exists in the hub toolchain. This is the same executor-rotation finding as the 2026-12-25/26/28 sibling probes: the prescriptions are executor-agnostic; the executor changed from interactive Claude Code to unattended agents behind a validation gate."
tags: [obsidian, knowledge-infrastructure, cli, git-sync, wsl2, carrier-probe, staleness, evidence-log, evolution-agent, second-brain, llm-wiki]
---

# Ground-truth probe 2026-12-28 — Obsidian as Knowledge Infrastructure vs live carriers

## Summary

Read-only carrier probe supporting the layered staleness banner on
[[obsidian-as-knowledge-infrastructure|Lesson — Obsidian as Knowledge Infrastructure
Not Just Note-Taking]] (updated 2026-04-13; flagged by `python3 -m tools.pipeline
evolve --stale` because both DERIVED-FROM sources moved — [[obsidian-knowledge-vault|Obsidian
Knowledge Vault]] 2026-12-24, [[llm-wiki-pattern|LLM Wiki Pattern]] 2026-12-25).
One lane action; no wiki content deleted, all April text retained verbatim.

## Verdict summary

| April claim | Live status 2026-12-28 |
|---|---|
| Obsidian = programmable knowledge infrastructure (graph + CLI + version control), not an editor | **THESIS HOLDS.** Graph view is live on this vault (`.obsidian/graph.json`, `workspace.json`); the hub graph is the navigation surface (1,434+ pages, generated Backlinks sections). Version control is git-native (the vault IS the git repo) |
| "Git plugin for free version control and sync" | **PILLAR INTACT IN SUBSTANCE, RE-CARRIERED.** No Obsidian Git plugin on this host (`.obsidian/` has no plugin directory) — plain `git` + the post-chain replaces it; the lesson's point (free VCS + sync with no backend) survives, the plugin carrier is historical on this box |
| "Obsidian CLI for LLM agent integration without a GUI" (Skills installed via `npx` teach Claude Code) | **LIVE AND MATURED.** `/usr/bin/obsidian` v1.16.2 (upstream-current per 2026-12-24 refresh); first-party CLI deltas documented on [[obsidian-cli|Obsidian CLI]] (2026-12-23). No MCP consumer registered (~/.claude.json mcpServers empty) — CLI path is the live integration path, consistent with [[cli-tools-beat-mcp-for-token-efficiency|CLI Tools Beat MCP for Token Efficiency]] |
| Applicability: devops-solutions-research-wiki syncs WSL↔Windows so Obsidian-on-Windows is the visual interface | **CARRIER RETIRED.** Bare-metal Linux (systemd-detect-virt = none, no /mnt/c); `tools/sync.py --status`: Target NOT SET, Last sync never. Vault lives directly on the Linux filesystem; Obsidian reads it in place. Same finding as the 2026-12-27 polling probe and the 2026-12-24 vault-page banner |
| "openfleet / AICP knowledge bases" as live sister carriers | **ECOSYSTEM MEMBERSHIP STALE.** OpenFleet dormant upstream + absent locally, OpenArms deprecated (operator directive 2026-12-21, sacrosanct verbatim: *"it still talk about openarms but that is deprecated, an old idea no longer needed"*) — per the 2026-12-25 ecosystem-membership banners on [[llm-wiki-pattern|LLM Wiki Pattern]] and siblings |
| Writes flow through the LLM pipeline; Obsidian is the read lens | **STRONGEST CARRIER YET.** Writes are now made by unattended scheduled OpenClaw agent lanes gated by the 0-error post-chain (the same automation thesis proven in [[wiki-maintenance-problem-solved-by-llm-automation|Lesson — The Wiki Maintenance Problem Is Solved by LLM Automation]], probed same-day). Executor rotated (interactive Claude Code → agent lanes); prescriptions executor-agnostic |

## Interpretation

The lesson's three-pillar argument (graph feedback loop, CLI write path, git version
control) re-probes as structurally intact on this host, with two named carriers
retired and one strengthened: the sync/WSL topology is history, the Obsidian Git
plugin is replaced by repo-native git, and the "LLM writes, human reads" discipline
now runs unattended behind a validation gate. The convergence insight — Obsidian as
the human interface layer on an LLM-maintained structured file system — is unchanged
and arguably better instantiated than in April, when it required an interactive
human session to operate. No numeric figures in the lesson cite live state except
the ecosystem membership, which is annotated per the standing 2026-12-25 directive
banners rather than rewritten.

## Related

- Banner carrier: [[obsidian-as-knowledge-infrastructure|Lesson — Obsidian as Knowledge Infrastructure Not Just Note-Taking]]
- Sources re-probed: [[obsidian-knowledge-vault|Obsidian Knowledge Vault]] (2026-12-24), [[llm-wiki-pattern|LLM Wiki Pattern]] (2026-12-25)
- Sibling probes same day: [[2026-12-27-polling-vs-event-driven-carrier-probe|Polling vs Event-Driven probe]], [[2026-12-28-orchestration-hub-connectivity-carrier-probe|Orchestration hub connectivity probe]]
- Ecosystem-membership context: [[obsidian-cli|Obsidian CLI]], [[cli-tools-beat-mcp-for-token-efficiency|CLI Tools Beat MCP for Token Efficiency]], [[wiki-maintenance-problem-solved-by-llm-automation|Wiki Maintenance Problem lesson]]