---
title: Decision — Extension System Operational Decisions
aliases:
  - "Decision — Extension System Operational Decisions"
  - "Decision: Extension System Operational Decisions"
type: decision
domain: ai-agents
layer: 6
status: synthesized
confidence: medium
maturity: growing
derived_from:
  - "Claude Code Skills"
  - "Hooks Lifecycle Architecture"
  - "Harness Engineering"
reversibility: easy
created: 2026-04-10
updated: 2026-12-27
last_reviewed: 2026-12-27
sources:
  - id: probe-extension-system-2026-12-27
    type: wiki
    file: wiki/log/2026-12-27-extension-system-carrier-probe.md
    title: "Ground-truth probe 2026-12-27 — composition LIVE; R01/R04 pair never landed (rich hook machinery exists without them); Changelog convention declared-but-unexercised; agentskills.io spec confirmed live"
    ingested: 2026-12-27
tags: [skills, hooks, versioning, composition, harness, python-hooks, design-decisions]
---

# Decision — Extension System Operational Decisions

> [!warning] Staleness review banner — 2026-12-27 (evolution-agent, layered not destructive)
> Probe evidence: [[2026-12-27-extension-system-carrier-probe|carrier probe 2026-12-27]].
> 1. **Composition via shared CLIs — LIVE.** `skills/wiki-agent/skill.md` still
>    composes by invoking `python3 -m tools.pipeline` — the decision's own cited
>    pattern, verbatim-true eight months later.
> 2. **R01/R04 Python hooks — machinery LIVE, named pair NEVER LANDED.** No
>    `safety.py`/`review-gate.py` exist; `~/.claude/hooks/` is absent. But the hub
>    carries 8 project-level hooks wired in `.claude/settings.json` (incl.
>    `pre-bash.sh`, exit-2 block + REASON bypass) — the implementation *pattern* the
>    decision named is proven; the two named safety rules are still Level-0
>    convention (`.claude/rules/work-mode.md` lists dangerous git ops for operator
>    confirmation), not Level-2 enforcement. Implementation intent unexecuted.
> 3. **CHANGELOG versioning — declared but never exercised.** Zero `## Changelog`
>    sections across the 5 hub skills; the 16 user-level synced skills carry
>    `updatedAt` metadata via manifest.json — an external sync layer already does
>    versioning, strengthening the "don't invent a wiki-specific solution" rationale.
>    The "wait for agentskills.io" wait is partially resolved: the spec is confirmed
>    live (https://agentskills.io/home, fetched 2026-12-27 — open SKILL.md folder
>    format; no package-manager/semver layer observed). The 20+-skills revisit
>    trigger has NOT fired on its shared-across-projects leg.
> 4. **Compliance reframe stands**, with one real graduation example: `pre-bash.sh`
>    cites "CLAUDE.md Hard Rule 1" and enforces it at hook level — the exact
>    Level-0→Level-2 promotion the reframe predicts.
> Ecosystem-scale premise drifted DOWN, not up: sister-projects.yaml's 7 entries now
> carry 4 deprecated/historical (openarms 2026-12-21, openfleet + aicp 2026-12-26)
> leaving 3 non-deprecated — the April "4 projects, grow to 10+" assumption missed
> in the opposite direction. All April text below retained verbatim (adding ≠
> discarding).

## Summary

Four open questions about the Claude Code extension system — skill versioning, skill composition, and whether this ecosystem should implement harness-style Python hooks. Cross-referencing the Skills Architecture Patterns comparison, the Hooks Lifecycle Architecture, and the Harness Engineering guardrail rule catalog.

> [!success] Resolved decisions
>
> | Question | Decision | Confidence |
> |----------|----------|------------|
> | Skill versioning mechanism | No formal versioning yet. Convention: CHANGELOG section in SKILL.md. | Medium — ecosystem too small for semver overhead |
> | Skill-to-skill composition | Not formally supported. De facto composition via shared CLIs. Sufficient for now. | High — validated across 3 ecosystems |
> | Should this ecosystem implement R01-R04 as Python hooks? | Yes — start with R01 (block rm -rf, force push) and R04 (require review before merge). | High — highest-leverage, lowest-effort |
> | CLAUDE.md compliance threshold | Not measurable as a percentage. Compliance is binary per rule, probabilistic per session. | Medium — reframe from threshold to rule-count |

## Decision

**Skill versioning: CHANGELOG section, not semver.** At the current ecosystem scale (4 projects, ~10 skills), full semver is overhead without value. A `## Changelog` section in each SKILL.md documents what changed and when. When the ecosystem grows to 20+ skills shared across 10+ projects, revisit with package-manager-style versioning. The agentskills.io specification may provide this — wait for the ecosystem to converge rather than inventing a wiki-specific solution.

**Skill composition: shared CLIs, not formal references.** The Skills Architecture Patterns comparison confirms: "Composition (skills referencing skills) remains largely unsolved across all ecosystems." The de facto pattern — higher-level skills invoke the same CLI tools that lower-level skills use — achieves composition without formal skill-to-skill references. The wiki's own skills demonstrate this: `wiki-agent` and `evolve` both invoke `tools/pipeline.py` commands. They compose through shared tooling, not through skill-to-skill imports.

> [!tip] Start with 2 Python hooks from Harness Engineering
> R01 (block dangerous operations: `rm -rf`, `git push --force`, `git reset --hard`) and R04 (require review step completed before merge/release) are the highest-leverage, lowest-effort hooks to implement. Both are `command` handler type — a Python script that reads the tool call JSON, checks against a blocklist or state file, and returns `{"decision": "block"}` if violated. Implementation: `~/.claude/hooks/safety.py` for R01, `~/.claude/hooks/review-gate.py` for R04.

**CLAUDE.md compliance is binary per rule, not a percentage.** The question "is there a measurable compliance threshold?" is reframed: each CLAUDE.md rule is either followed or not in a given instance. Across a session, compliance is probabilistic — the model may follow 95% of rules 100% of the time and 5% of rules 60% of the time. The correct metric is not "overall compliance %" but "which specific rules have low compliance?" Those rules should graduate from CLAUDE.md (Level 0, ~60% compliance) to hooks (Level 2, ~98% compliance).

## Alternatives

### Alternative: Formal skill package manager

> [!warning] Deferred — ecosystem too small
> A skill registry with dependency resolution, version locking, and update notifications would be valuable at scale. The agentskills.io ecosystem may provide this. At 4 projects and ~10 skills, the overhead exceeds the benefit. Revisit at 20+ skills.

## Rationale

All decisions favor waiting for ecosystem convergence over building custom solutions. Skill versioning: wait for agentskills.io. Composition: the CLI-sharing pattern works. Hooks: start with the two highest-leverage rules. Compliance: reframe the question to identify which rules need stronger enforcement.

## Reversibility

All easy. CHANGELOG sections are additive. CLI-based composition doesn't preclude formal composition later. Python hooks can be added or removed per-project. Compliance metrics can be refined as data accumulates.

## Dependencies

- [[claude-code-skills|Claude Code Skills]] — resolves 2 of its open questions
- [[harness-engineering|Harness Engineering]] — resolves 2 of its open questions
- [[claude-code-best-practices|Claude Code Best Practices]] — resolves the compliance threshold question

> [!info] SDLC Profile Context
> This decision was calibrated for a 4-project ecosystem with ~10 skills and no formal skill registry. At different profile levels:
> - **Simplified chain:** Skills and hooks are unnecessary — the operator runs commands directly. CLAUDE.md compliance is the only enforcement layer, and versioning is not a concern with a single project.
> - **Full chain:** Skill versioning needs semver with automated compatibility checks across 20+ projects. Skill composition needs formal dependency graphs. All R01-R13 guardrail rules should be Python hooks with blocking enforcement, not just R01 and R04.
> See [[sdlc-customization-framework|SDLC Customization Framework]] for profile details.

### How This Connects — Navigate From Here

> [!abstract] From This Page → Related Knowledge
>
> | Direction | Go To |
> |-----------|-------|
> | **What skills architecture does this reference?** | [[claude-code-skills|Claude Code Skills]] |
> | **What hooks architecture does this build on?** | [[hooks-lifecycle-architecture|Hooks Lifecycle Architecture]] |
> | **Related decision: hooks design** | [[hooks-design-decisions|Decision — Hooks Design Decisions]] |
> | **What guardrail rules apply?** | [[harness-engineering|Harness Engineering]] |
> | **Where does this fit?** | [[methodology-system-map|Methodology System Map]] |

## Relationships

- DERIVED FROM: [[claude-code-skills|Claude Code Skills]]
- DERIVED FROM: [[harness-engineering|Harness Engineering]]
- BUILDS ON: [[hooks-lifecycle-architecture|Hooks Lifecycle Architecture]]
- RELATES TO: [[claude-code-best-practices|Claude Code Best Practices]]
- RELATES TO: [[skills-architecture-patterns|Skills Architecture Patterns]]
- RELATES TO: [[hooks-design-decisions|Decision — Hooks Design Decisions]]
- EVIDENCED BY: [[2026-12-27-extension-system-carrier-probe|Ground-truth probe 2026-12-27 — extension system decisions vs live carriers]]

## Backlinks

[[claude-code-skills|Claude Code Skills]]
[[harness-engineering|Harness Engineering]]
[[hooks-lifecycle-architecture|Hooks Lifecycle Architecture]]
[[claude-code-best-practices|Claude Code Best Practices]]
[[skills-architecture-patterns|Skills Architecture Patterns]]
[[hooks-design-decisions|Decision — Hooks Design Decisions]]
[[Ground-truth probe 2026-12-27 — extension system decisions vs live carriers]]
