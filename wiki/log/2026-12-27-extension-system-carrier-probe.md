---
title: "Ground-truth probe 2026-12-27 — Extension System Operational Decisions vs live carriers"
type: note
domain: knowledge-systems
note_type: completion
status: synthesized
confidence: high
created: 2026-12-27
updated: 2026-12-27
sources:
  - id: probe-extension-system-2026-12-27
    type: observation
    project: devops-solutions-information-hub
    path: read-only sweep — ~/.claude (skills/synced, hooks, settings.json), hub .claude/ (hooks, rules, commands, settings.json), wiki/config/sister-projects.yaml, agentskills.io (web_fetch 2026-12-27)
    description: "Read-only carrier probe for the April extension-system decision: skill versioning, skill composition, R01/R04 Python hooks, compliance reframing."
  - id: extension-system-operational-decisions
    type: wiki
    file: wiki/decisions/02_validated/tools/extension-system-operational-decisions.md
tags: [probe, decision-carrier, skills, hooks, versioning, composition, evolution-agent]
---

# Ground-truth probe 2026-12-27 — Extension System Operational Decisions vs live carriers

## Summary

Read-only probe of the four April decisions in
[[extension-system-operational-decisions|Decision — Extension System Operational
Decisions]] against live carriers on ai-workstation. Verdict: composition decision
LIVE and unchanged; hooks decision PARTIALLY carried (rich hook machinery, but the
specific R01/R04 safety.py/review-gate.py pair never landed); versioning convention
declared-but-unexercised (zero Changelog sections in hub skills) with the
"wait for agentskills.io" wait now partially resolved (spec confirmed live);
compliance reframe stands with one real graduation example. Ecosystem-scale premise
drifted downward, not upward (3 of 7 registry entries non-deprecated vs "4 projects"
April assumption).

## Decision 1 — Skill versioning (CHANGELOG convention; revisit at 20+ skills)

- Hub skills (`skills/`): 5 (checkin, distill, model-builder, notebooklm, wiki-agent)
  — **zero** carry a `## Changelog` section (grep 2026-12-27). The convention was
  declared in April and never exercised: same "declarations aspirational until
  infrastructure verifies" pattern the 2026-12-27 sibling probes found.
- User-level skills `~/.claude/skills/synced/`: 16 manifest-synced skills
  (manifest.json with per-skill `updatedAt` + global `lastUpdated`) — an external
  sync mechanism already carries versioning metadata, which strengthens the
  decision's "don't invent a wiki-specific solution" rationale.
- "Wait for agentskills.io": spec confirmed live (web_fetch agentskills.io,
  2026-12-27 — https://agentskills.io/home): open SKILL.md folder format
  (name/description metadata + bundled resources). No package-manager-style
  registry/semver layer observed in the fetched overview — the wait stands.

## Decision 2 — Skill composition via shared CLIs

- **LIVE and verbatim-true.** `skills/wiki-agent/skill.md` invokes
  `python3 -m tools.pipeline post` / `evolve --score` / `chain distill` — the exact
  shared-tooling composition pattern the decision describes. No formal skill-to-
  skill references exist anywhere (none needed). Decision holds.

## Decision 3 — R01/R04 as Python hooks (safety.py + review-gate.py)

- **Machinery LIVE, the named pair NEVER LANDED.** `~/.claude/hooks/` does not
  exist; no `safety.py` or `review-gate.py` anywhere under `~/.claude`. However the
  hub's own project-level hook layer is rich (8 hooks in `.claude/hooks/`, wired in
  `.claude/settings.json`): PreToolUse ×3 (WebFetch corpus-check, Bash truncation
  guard, Write/Edit blocker-check), SessionStart ×2, PostCompact ×2, Stop ×1.
  `pre-bash.sh` (78 lines, exit-2 block + REASON bypass) is the pattern carrier —
  but it blocks reflexive truncation, **not** `rm -rf`/force-push/reset --hard (R01's
  blocklist). Dangerous-git-operation protection lives at the convention level only
  (`.claude/rules/work-mode.md`: "Git operations that could lose work (reset --hard,
  stash drop, clean -f, force-push to main)" listed as operator-confirmation items).
  R04 (review-before-merge gate) has no hook carrier at all. Verdict: implementation
  intent unexecuted; enforcement of the two named rules remains Level-0 doctrine.

## Decision 4 — Compliance is binary per rule, not a percentage

- Interpretation unchanged; no counter-evidence. One real graduation example found:
  `pre-bash.sh`'s header cites "CLAUDE.md Hard Rule 1, .claude/rules/work-mode.md" —
  a Level-0 rule actually promoted into a Level-2 blocking hook, exactly the
  reframe's predicted mechanism.

## Ecosystem-scale premise drift

- April premise: "4 projects, ~10 skills … revisit at 20+ skills shared across 10+
  projects." Ground truth 2026-12-27 (`wiki/config/sister-projects.yaml`): 7 entries,
  4 carrying deprecated/deprecated-historical status (openarms 2026-12-21, openfleet
  + aicp 2026-12-26, openclaw historical) → 3 non-deprecated members
  (devops-control-plane, root-modules, selfdef). The revisit trigger has NOT fired
  on the shared-across-projects leg (21 skills exist in total — 5 hub + 16 synced —
  but none are project-shared); the ecosystem shrank rather than grew.

## Probe method (read-only)

ls/grep sweeps of `~/.claude` (skills, hooks, settings.json), hub `.claude/`
(hooks, rules, commands, settings.json hooks block), `wiki/config/sister-projects.yaml`
status parse, skill.md changelog grep; agentskills.io fetched via web_fetch
2026-12-27. No mutation of any probed surface.