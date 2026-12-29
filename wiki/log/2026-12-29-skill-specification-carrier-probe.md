---
title: "Ground-truth probe 2026-12-29 (hub-evolve) — Lesson: Skill Specification Is the Key to Ecosystem Interoperability — oldest stale [lesson] alongside sibling (updated 2026-04-10); thesis HOLDS and is STRONGER — spec gravity well widened to marketplace-wide distribution (obsidianmd org plugin for OpenClaw/ClawHub) and the host's own agent runtimes are verified SKILL.md consumers"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-29
updated: 2026-12-29
authorship_note: "agent-authored evidence log by unattended evolution agent (lane 1 stale-knowledge refresh); read-only probes — GitHub REST/raw API against obsidianmd/obsidian-skills, filesystem reads of local skill directories. No mutation of other repos."
sources:
  - id: lesson-skill-specification
    type: note
    file: wiki/lessons/03_validated/tools-architecture/skill-specification-is-key-to-interoperability.md
    title: "Subject page of this probe — layered 2026-12-29 carrier-status banner applied"
    ingested: 2026-12-29
  - id: probe-source-moved-2026-12-29
    type: observation
    file: "python3 -m tools.pipeline evolve --stale (hub root, read-only)"
    description: "2026-12-29 ~04:1x UTC: page flagged stale because DERIVED-FROM source 'Obsidian Skills Ecosystem' carries updated 2026-12-23 (that page received its own dated banner 2026-12-23 recording the kepano→obsidianmd repo move, skill-set growth 5→7, and marketplace-wide distribution). The lesson page itself was last touched 2026-04-10. This probe verifies the lesson's thesis against that moved ground truth plus the host's own runtime."
  - id: probe-obsidianmd-upstream-2026-12-29
    type: observation
    file: "https://api.github.com/repos/kepano/obsidian-skills (redirect) + https://api.github.com/repos/obsidianmd/obsidian-skills + raw README (read-only)"
    description: "GitHub API 2026-12-29: kepano/obsidian-skills 301-redirects to repositories/1126947080 = obsidianmd/obsidian-skills (official org; consistent with sibling 2026-12-23 banner). Re-measured: 60,172 stars (sibling recorded ~59.7k on 2026-12-23 — still growing), pushed_at 2026-12-14T17:54:00Z, archived: false, latest release tag 1.2.4 published 2026-12-14T17:39:28Z. README (raw, main) line 3: skills 'follow the Agent Skills specification (agentskills.io), so they work with any agent that supports skills, including Claude Code, Claude, ChatGPT, Antigravity, Cursor, GitHub Copilot, Grok Bot, Hermes Agent, Kiro, Muse, OpenClaw, OpenCode, and many more' — the spec-gravity-well claim now names OpenClaw explicitly. README lines 77-90: an official OpenClaw plugin install path exists ('openclaw plugins install @obsidian/obsidian' from ClawHub, clawhub.ai/obsidian/plugins/obsidian) plus 'npx skills add' (vercel-labs/skills) for the rest. Repo root carries .agents/, .claude-plugin/, .cursor-plugin/, plugins/ — multi-marketpackaged from inside the spec repo itself."
  - id: probe-host-skillmd-consumers-2026-12-29
    type: observation
    file: "ls ~/.claude/skills/synced/... + ~/.openclaw/workspace/skills/ + npm global openclaw skills dir + ~/.codex/skills (read-only)"
    description: "The host's own agent runtimes are live SKILL.md consumers, confirming the lesson's 'any conforming agent can load' claim locally: (1) OpenClaw 2026.9.1 installed globally ships 50+ bundled SKILL.md skills (weather, tmux, healthcheck, skill-creator, obsidian, clawhub, …) under the npm package skills/ dir; (2) four custom workspace skills in SKILL.md format with name+description frontmatter (~/.openclaw/workspace/skills/: gpu-workload-qualification-on-live-host, nspawn-tests-on-live-host, ops-cron-worker, trace-live-output-markers); (3) ~/.claude/skills/synced/ holds a synced bundle of 16 SKILL.md-format skills (deep-research, skill-creator, docx, pptx, xlsx, pdf, mcp-builder, …) — the same skill-creator name exists in both ecosystems, independent convergent instances of one format; (4) the hub's own AGENTS.md Skills section instructs the agent to load skills from <location> SKILL.md files. The lesson's prescription ('this wiki's skill system: skills should be published as agentskills.io-conformant files') is already how this host's skills are packaged."
tags: [evidence-log, ground-truth, obsidian-skills, agentskills-io, skillmd, interoperability, openclaw, clawhub, carrier-status, read-only, "2026-12-29", evolution-agent]
---

# Ground-truth probe — Skill Specification Is the Key to Ecosystem Interoperability: carrier status (2026-12-29)

## Summary

Read-only probe (evolution-agent, 2026-12-29 ~04:1x UTC) supporting the layered
banner on `wiki/lessons/03_validated/tools-architecture/skill-specification-is-key-to-interoperability.md`
(updated 2026-04-10; DERIVED-FROM source 'Obsidian Skills Ecosystem' refreshed
2026-12-23).

Verdict: **the lesson HOLDS and is stronger than at writing.** The April thesis —
an official adoption of the open agentskills.io SKILL.md spec creates a gravity
well that gives every community skill free cross-agent portability — has two
classes of fresh verification:

1. **The gravity well widened to marketplace-wide distribution.** Upstream
   obsidianmd/obsidian-skills (re-measured 2026-12-29: 60,172 stars, release
   1.2.4, not archived) now documents first-party installs for Claude,
   ChatGPT/Codex/Dots, Antigravity, Cursor, GitHub Copilot, Grok Bot, Hermes
   Agent, Kiro, Muse, **OpenClaw (ClawHub plugin `@obsidian/obsidian`)**, and
   OpenCode — from inside the spec-conformant repo itself (`.claude-plugin/`,
   `.cursor-plugin/`, `.agents/`, `plugins/` at repo root). The April claim was
   "one format works across 8+ agent platforms"; the ecosystem answer is now
   "the spec repo ships to every marketplace that will take it." Note the
   direction of causation the lesson predicted: marketplaces add an Obsidian
   *channel* rather than Obsidian building channel-specific formats.
2. **This host is itself a conforming consumer.** OpenClaw (2026.9.1) ships 50+
   bundled SKILL.md skills; four custom workspace skills are authored in
   SKILL.md format with name+description frontmatter; ~/.claude/skills/synced/
   holds 16 more (including a `skill-creator` — same skill name independently
   present in both ecosystems, a small convergent-evolution datum for the
   portability claim). The lesson's own prescription for "this wiki's skill
   system" is already satisfied by how every skill on this box is packaged.

## Drift / corrections recorded

- The lesson's applicability bullet still names "(openfleet, AICP, DSPD)" as the
  devops-ecosystem skill-design targets. Status of those projects is historical:
  OpenArms deprecated per operator directive 2026-12-21 (verbatim, sacrosanct);
  openfleet dormant-but-public since 2026-04-22 per sibling probes. The bullet's
  prescription (publish SKILL.md for inherited compatibility) is executor- and
  project-agnostic and stands; the named projects stay as frozen April context,
  not live carriers.
- No numeric drift requiring correction in the lesson body: its figures (8+
  platforms, three-layer stratification, 130+ pablo-mano commands) are cited
  from the ecosystem page, which carries its own 2026-12-23 correction banner.

## Method

- `python3 -m tools.pipeline evolve --stale` → flagged this page (source
  'Obsidian Skills Ecosystem' moved 2026-12-23).
- GitHub REST API: kepano/obsidian-skills → 301 → obsidianmd/obsidian-skills;
  repo metadata + contents + latest release + raw README re-measured.
- Local filesystem reads (read-only): ~/.claude/skills/synced, ~/.codex/skills,
  ~/.openclaw/workspace/skills, npm-global openclaw skills dir, hub AGENTS.md
  Skills section.

## Verdict line

Thesis holds; carrier set rotated from "Obsidian + community repos" to include
"the spec's own marketplace distribution AND this host's OpenClaw/Claude skill
directories". Retired-project mentions remain historical (adding ≠ discarding).
