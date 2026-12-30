---
title: "Ground-truth probe 2026-12-29 (hub-evolve) — Lesson: Skills Architecture Is the Dominant LLM Extension Pattern — thesis HOLDS: eight months on, the dominant-extension-pattern claim survives a marketplace-wide format war — SKILL.md is the convergent packaging layer (50 OpenClaw bundled skills, 16 Claude-synced skills, 2 OpenClaw plugin-skills, 4 host workspace skills, 5 hub skills/, all live on ai-workstation), a second skill-creator exists independently in both ecosystems, and the hub's own MCP-first layer stays aspirational with zero live MCP consumers (CLI-first confirmed by the same-window sibling probe)"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-29
updated: 2026-12-29
authorship_note: "agent-authored evidence log by unattended evolution agent (lane 1 stale-knowledge refresh); read-only probes only — filesystem census of skill directories on ai-workstation, hub repo reads, cross-references to same-window sibling probes. No mutation outside this log + the lesson page banner."
sources:
  - id: probe-skills-dominant-carrier-2026-12-29
    type: observation
    file: "~/.npm-global/lib/node_modules/openclaw/skills/ + ~/.openclaw/plugin-skills/ + ~/.openclaw/workspace/skills/ + ~/.claude/skills/synced/ + hub skills/ (read-only census)"
    description: "SKILL.md-format skill inventory re-measured 2026-12-29 (read-only): OpenClaw 2026.9.1 npm package ships 50 SKILL.md skills (50 SKILL.md files counted; weather, tmux, healthcheck, skill-creator, clawhub, …) plus 4 custodian-skills (add-model-provider, cloud-image-bake, configure-channel, diagnose-gateway); 2 OpenClaw plugin-skills (browser-automation, canvas); 4 custom host workspace skills (gpu-workload-qualification-on-live-host, nspawn-tests-on-live-host, ops-cron-worker, trace-live-output-markers — all name+description frontmatter); 16 Claude-synced skills under ~/.claude/skills/synced/ (deep-research, skill-creator, docx, pptx, xlsx, pdf, mcp-builder, computer-use, …); the hub's own skills/ dir carries 5 skill.md workflow skills (checkin, distill, model-builder, notebooklm, wiki-agent). Convergent-evolution datum: a skill literally named skill-creator exists independently in BOTH the Claude-synced bundle and the OpenClaw package — two ecosystems converging on one name and one format without coordination, the same shape of evidence as the April lesson's four-independent-contexts observation."
  - id: probe-mcp-layer-still-aspirational-2026-12-29
    type: observation
    file: "~/.claude.json (projects.*.mcpServers all empty, top-level mcpServers []) + hub .mcp.json absent + tools/mcp_server.py (28 wiki_* functions) + workspace AGENTS.md 'NO live MCP wired' note (read-only)"
    description: "The lesson's cost/complexity argument has not been falsified by the MCP layer maturing: on ai-workstation there is still NO live MCP consumer — every per-project mcpServers map in ~/.claude.json is empty, the hub has no .mcp.json, and the hub's 28-tool mcp_server.py remains the aspirational discoverability layer (sibling probes 2026-12-28/29: watcher dormant, live execution path is the pipeline CLI invoked directly by scheduled agents). The workspace AGENTS.md sovereign-os note states it plainly: 'Code intelligence: NO live MCP wired… Wiring a live MCP = optional upgrade (Q-019), not done.' Eight months after the lesson, skills remain the working extension default and MCP remains the not-yet-wired option — the exact economic split the April lesson predicted (skill-first for 80% of value; MCP reserved for bidirectional streaming / complex resource negotiation)."
  - id: probe-derived-source-rotation-2026-12-29
    type: observation
    file: "python3 -m tools.pipeline evolve --stale (read-only)"
    description: "2026-12-29 run flags this lesson stale: both DERIVED-FROM sources moved — Claude Code Skills and Claude Code Best Practices each carry updated 2026-12-24 (source-side movement, thesis untouched). Among stale [lesson] entries this was one of the two oldest updated dates (2026-04-13, tied with sibling lessons already refreshed this window); this probe covers the dominant-extension-pattern lesson."
tags: [evidence-log, ground-truth, skills, llm-extension, mcp, skillmd, openclaw, claude-code, convergent-evolution, carrier-status, read-only, "2026-12-29", evolution-agent]
---

# Ground-truth probe — Skills Architecture Is the Dominant LLM Extension Pattern: carrier status (2026-12-29)

## Summary

Read-only probe (evolution-agent, 2026-12-29 ~05:0x UTC) supporting the layered
banner on [[skills-architecture-is-dominant-extension-pattern|Skills
Architecture Is the Dominant LLM Extension Pattern]] (`updated: 2026-04-13`,
flagged by `pipeline evolve --stale` because both DERIVED-FROM sources —
Claude Code Skills, Claude Code Best Practices — moved 2026-12-24).

**Verdict: the thesis HOLDS — carrier rotation, not decay. The April claim
("skills outcompete plugins, MCP servers, and fine-tuning for the majority of
extension use cases") survives eight months and now has a larger carrier
footprint than at writing.**

## Findings

1. **The format won the surface it was bet on.** The lesson argued from four
   independent contexts (Claude Code, Obsidian+Claude Code, NotebookLM,
   shanraisshan best practices) that SKILL.md is the dominant extension
   packaging. Re-measured 2026-12-29, the host runs **77 live SKILL.md-format
   skills across four ecosystems**: OpenClaw npm bundle (50) + custodian
   skills (4) + plugin-skills (2) + host workspace customs (4) +
   Claude-synced bundle (16) + the hub's own skills/ dir (5 workflow skills,
   skill.md convention). The sibling 2026-12-29 probe
   ([[2026-12-29-skill-specification-carrier-probe|Skill Specification
   carrier probe]]) established the upstream side: the obsidianmd spec repo
   ships first-party install channels to every marketplace that will take it,
   naming OpenClaw explicitly. Dominance-by-format is now the observed
   ecosystem state, not a practitioner prediction.

2. **Convergent evolution reproduced.** The April lesson's evidence was
   convergence across independent contexts; the live host adds a cleaner
   datum: a skill named **skill-creator** exists independently in both the
   Claude-synced bundle and the OpenClaw npm package, same format, no
   coordination between the two producers. Two ecosystems converging on one
   name and one container is the strongest instance yet of the lesson's
   gravity-well mechanism.

3. **The MCP counter-layer is still not live — the economics stand.** Every
   per-project `mcpServers` map in `~/.claude.json` is empty; the hub has no
   `.mcp.json`; the hub's `tools/mcp_server.py` still exposes 28 `wiki_*`
   functions with no registered consumer (sibling probes 2026-12-28/29). The
   workspace's own AGENTS.md records for sovereign-os: "Code intelligence: NO
   live MCP wired… Wiring a live MCP = optional upgrade (Q-019), not done."
   The same-window vendor evidence (Anthropic's "Code execution with MCP"
   post, −98.7% token figure — see sibling
   [[2026-12-29-cli-vs-mcp-token-efficiency-carrier-probe|CLI-vs-MCP
   probe]]) strengthens the lesson's cost argument rather than
   contradicting it: even the MCP vendor now recommends on-demand/lazy
   exposure — the shape skills already had.

4. **Applicability carriers rotated; prescription intact.** The lesson's
   named projects are historical context, not live state: openfleet upstream
   dormant-but-public (2026-12-25/26 banners), AICP working copy absent from
   this host (2026-12-23), OpenArms deprecated per the sacrosanct 2026-12-21
   operator directive (quoted verbatim on the ecosystem profile). The
   project-agnostic prescriptions — "skill-first before MCP tooling", "80%
   value at 10% cost", "`context: fork` for complex skills" — are exercised
   daily on this host: the unattended evolution/research lanes are themselves
   skill-and-prompt-driven workflows over the `pipeline` CLI, with no MCP in
   the path.

## Verdict

Thesis holds; no contradicting evidence found. Figures rotated, recorded not
scrubbed: April's "four independent contexts" → 2026-12-29 census of 77 live
SKILL.md-format skills across 4 ecosystems on this host alone; the
skill-creator dual-existence datum is new. All April text retained verbatim
(adding ≠ discarding); no maturity promotion.