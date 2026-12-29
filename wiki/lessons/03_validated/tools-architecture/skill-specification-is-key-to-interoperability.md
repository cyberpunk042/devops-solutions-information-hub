---
title: Skill Specification Is the Key to Ecosystem Interoperability
aliases:
  - "Skill Specification Is the Key to Ecosystem Interoperability"
type: lesson
domain: cross-domain
layer: 4
status: synthesized
confidence: high
maturity: growing
created: 2026-04-08
updated: 2026-12-29
last_reviewed: 2026-12-29
derived_from:
  - "Synthesis: kepano/obsidian-skills"
  - "Obsidian Skills Ecosystem"
sources:
  - id: src-kepano-obsidian-skills
    type: documentation
    url: https://github.com/kepano/obsidian-skills
    title: kepano/obsidian-skills
sources_added:
  - id: probe-skill-specification-carrier-2026-12-29
    type: observation
    file: wiki/log/2026-12-29-skill-specification-carrier-probe.md
    title: "Ground-truth probe 2026-12-29 — carrier-status refresh (obsidianmd upstream re-measured: 60,172 stars, v1.2.4, marketplace-wide incl. OpenClaw/ClawHub; host OpenClaw+Claude skill dirs verified as SKILL.md consumers)"
    ingested: 2026-12-29
tags: [skills, interoperability, specification, obsidian, agent-skills, portability, standards]
---

# Skill Specification Is the Key to Ecosystem Interoperability

> [!warning] Carrier-status note — 2026-12-29 (stale-knowledge refresh, layered)
> Flagged stale by `pipeline evolve --stale`: DERIVED-FROM source 'Obsidian
> Skills Ecosystem' moved (updated 2026-12-23 via its own dated banner — repo
> moved kepano/ → obsidianmd/ org, skill set grew 5→7, distribution went
> marketplace-wide). Re-verified against live ground truth (evidence log
> [[2026-12-29-skill-specification-carrier-probe|probe 2026-12-29]]):
> **the lesson HOLDS and is strengthened.** (a) The spec gravity well widened:
> upstream obsidianmd/obsidian-skills (60,172 stars, release 1.2.4, not
> archived, re-measured 2026-12-29) documents first-party installs across
> Claude, ChatGPT/Codex, Cursor, Copilot, Hermes, Kiro, **OpenClaw (ClawHub
> plugin `@obsidian/obsidian`)**, and OpenCode — from inside the spec-conformant
> repo itself (`.claude-plugin/`, `.cursor-plugin/`, `plugins/` at root);
> marketplaces add an Obsidian channel rather than Obsidian building
> channel-specific formats — exactly the causation predicted. (b) This host is
> itself a conforming consumer: OpenClaw 2026.9.1 ships 50+ bundled SKILL.md
> skills; four custom workspace skills are SKILL.md-format; ~/.claude/skills/
> synced holds 16 more (including a `skill-creator` — the same skill name
> independently present in both ecosystems). The April applicability bullet's
> named projects (openfleet/AICP/DSPD) are historical context — openfleet
> dormant-but-public, OpenArms deprecated per operator directive 2026-12-21
> (verbatim, sacrosanct: *"it still talk about openarms but that is deprecated,
> an old idea no longer needed"*) — the prescription (publish SKILL.md for
> inherited compatibility) is project-agnostic and stands. All April text
> retained verbatim (adding ≠ discarding); no maturity promotion.

## Summary

When a skill definition format is rooted in an open specification rather than a proprietary platform, skills become portable artifacts that any conforming agent can load. Kepano's adoption of the agentskills.io SKILL.md format for the official Obsidian skills set a de facto standard that the entire Obsidian skill ecosystem now follows — enabling pablo-mano's community CLI skill to work across 8+ agent platforms by simply pasting SKILL.md content into any system prompt.

## Context

This lesson applies whenever a tool ecosystem is deciding how to structure its AI agent skill layer. The triggering situation is the emergence of competing skill implementations for the same tool (in this case, Obsidian) — each with different scope and depth. Without a shared format, skills would be platform-locked and the community's depth would be wasted on incompatible implementations. The Obsidian case occurred in 2025-2026 as Claude Code, Codex CLI, OpenCode, and other agents became capable of vault interactions.

## Insight

> [!success] Open Spec Creates a Gravity Well
> Kepano's adoption of the agentskills.io SKILL.md format for official Obsidian skills set a de facto standard. Community contributors who want maximum distribution follow the spec; tools that implement the spec gain access to the entire growing library of skills. One format works across 8+ agent platforms.

The SKILL.md format became a universal packaging contract for compressed agent knowledge. Because Kepano — the creator of Obsidian and therefore the authoritative source — chose the agentskills.io open specification rather than building Obsidian-specific plugin infrastructure, every subsequent community contributor inherited cross-agent portability for free. This is the lesson: an official specification adoption creates a gravity well. Community contributors who want maximum distribution follow the spec; tools that implement the spec gain access to the entire growing library of skills.

The corollary is equally important: skill portability enables depth stratification without fragmentation. The three-layer ecosystem that emerged (kepano's specification-level skills, axton's generation-level visual skills, pablo-mano's operation-level CLI skill) works precisely because all three layers share the same SKILL.md container. If each layer had invented its own format, users would need to configure three different systems. Instead, the shared format means a user can compose all three by installing SKILL.md files into a single `.claude/` or `~/.codex/skills` directory — no integration overhead.

## Evidence

The Obsidian Skills Ecosystem page documents the convergence explicitly: "All three repositories use SKILL.md as the skill definition format." Pablo-mano's README demonstrates the format's portability by showing that SKILL.md content "can be pasted into any agent's system prompt or custom instructions field, making it a de facto universal format for agent knowledge." The coverage spans 8 named agent platforms: Claude Code, Cursor, Cortex Code, Copilot, Windsurf, Nanoclaw, Openclaw, and any system-prompt-configurable agent.

The specification-level vs. generation-level vs. operation-level stratification is visible in the capability matrix documented in the Obsidian Skills Ecosystem: kepano's `json-canvas` skill teaches the Canvas file format; axton's `obsidian-canvas-creator` generates Canvas files from natural language. Both coexist because the SKILL.md format has no constraint on what level of abstraction a skill operates at — it is a container, not a prescriptive API.

The overlap resolution mechanism also confirms the lesson: both kepano and pablo-mano have CLI skills, but they serve different purposes (specification vs. 130+ command operational depth). The Obsidian Skills Ecosystem answered question on skill conflicts states: "The conflict management mechanism is trigger description differentiation — if two skills have distinct enough description fields, the model routes to the correct one for each task." This works because the SKILL.md format includes a description field that the model can use for routing — a feature of the shared format, not something each tool had to invent.

## Applicability

This lesson applies directly to:

- **Any tool building an AI agent integration layer**: Adopt an open skill specification rather than building proprietary plugin APIs. The one-time cost of spec compliance returns compounding distribution gains as the skill ecosystem grows.
- **Devops ecosystem skill design** (openfleet, AICP, DSPD): If AICP or OpenFleet publish SKILL.md files describing their agent APIs, they inherit compatibility with every Claude Code, Codex CLI, and OpenCode user without building separate integrations.
- **This wiki's skill system**: The `skills/` directory already uses SKILL.md format. This lesson confirms that format choice was correct and that wiki skills should be published as agentskills.io-conformant files for maximum portability.
- **Team knowledge distribution**: Any team encoding operational knowledge in SKILL.md format can deploy that knowledge to any conforming agent platform without rewriting.

> [!warning] Self-Check — Am I About to Make This Mistake?
>
> 1. Am I applying this lesson to my current context?
> 2. Do I have evidence that this applies HERE, or am I assuming?
> 3. What would change if this lesson didn't apply to my situation?
> 4. Have I checked the boundaries — where does this lesson NOT apply?

### How This Connects — Navigate From Here

> [!abstract] From This Lesson → Related Knowledge
>
> | Direction | Go To |
> |-----------|-------|
> | **What principle governs this?** | [[right-process-for-right-context-the-goldilocks-imperative|Principle — Right Process for Right Context — The Goldilocks Imperative]] |
> | **How does enforcement apply?** | [[infrastructure-over-instructions-for-process-enforcement|Principle — Infrastructure Over Instructions for Process Enforcement]] |
> | **How does structure help?** | [[structured-context-governs-agent-behavior-more-than-content|Principle — Structured Context Governs Agent Behavior More Than Content]] |
> | **What is my identity profile?** | [[project-self-identification-protocol|Project Self-Identification Protocol — The Goldilocks Framework]] |
> | **Where does this fit in the system?** | [[methodology-system-map|Methodology System Map]] — find any component |

## Relationships

- DERIVED FROM: [[src-kepano-obsidian-skills|Synthesis — kepano-obsidian-skills]]
- DERIVED FROM: [[obsidian-skills-ecosystem|Obsidian Skills Ecosystem]]
- BUILDS ON: [[skills-architecture-patterns|Skills Architecture Patterns]]
- RELATES TO: [[claude-code-skills|Claude Code Skills]]
- RELATES TO: [[notebooklm-skills|NotebookLM Skills]]
- ENABLES: [[obsidian-skills-ecosystem|Obsidian Skills Ecosystem]]
- FEEDS INTO: [[llm-wiki-pattern|LLM Wiki Pattern]]
- EVIDENCED BY: [[2026-12-29-skill-specification-carrier-probe|Ground-truth probe 2026-12-29 — Skill Specification carrier status]]

## Backlinks

[[src-kepano-obsidian-skills|Synthesis — kepano-obsidian-skills]]
[[obsidian-skills-ecosystem|Obsidian Skills Ecosystem]]
[[skills-architecture-patterns|Skills Architecture Patterns]]
[[claude-code-skills|Claude Code Skills]]
[[notebooklm-skills|NotebookLM Skills]]
[[llm-wiki-pattern|LLM Wiki Pattern]]
[[Ground-truth probe 2026-12-29 — Skill Specification carrier status]]
[[model-skills-commands-hooks|Model — Skills, Commands, and Hooks]]
