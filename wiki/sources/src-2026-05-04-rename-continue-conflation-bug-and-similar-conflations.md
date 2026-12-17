---
title: "Synthesis — Operator Directive: Rename /continue and Kill Prose-vs-Slash Conflation at the Root"
type: source-synthesis
domain: operations
status: synthesized
confidence: high
maturity: seed
created: 2026-05-04
updated: 2026-12-14
sources:
  - id: 2026-05-04-rename-continue-conflation-bug-and-similar-conflations
    type: note
    url: ""
    file: raw/notes/2026-05-04-rename-continue-conflation-bug-and-similar-conflations.md
    description: "Operator directive 2026-05-04 to rename the /continue slash command (and similar conflation patterns) to eliminate prose-vs-slash conflation that causes agent drift."
tags:
  - directive
  - operator-directive
  - sacrosanct
  - verbatim
  - rename
  - continue
  - slash-command
  - root-fix
  - naming
  - conflation
---

# Synthesis — Operator Directive: Rename /continue and Kill Prose-vs-Slash Conflation at the Root

## Summary

Operator directive 2026-05-04 addresses a critical conflation bug where the natural-language prose word `continue` (used by the operator to mean "keep going on the same trajectory") is incorrectly mapped to the slash command `/continue`, which executes a multi-step session-resume workflow instead. The directive orders renaming whatever in the project is called `continue` to a name that accurately reflects its actual function (e.g., `resume`, `pickup`, `state-check`) to eliminate the prose-vs-slash conflation. It also mandates a sweep for similar patterns across slash commands, skills, and chains where prose usage and workflow semantics differ.

> [!info] Source Reference
> | Attribute | Value |
> |-----------|-------|
> | Source | Operator Directive — Kill Prose-vs-Slash Conflation |
> | Type | note |
> | Date | 2026-05-04 |
> | Key claim | The `/continue` slash command is misnamed and should be renamed to eliminate conflation with the natural-language word `continue` that the operator uses to mean "keep going on the same trajectory" |

## Key Insights

1. **Conflation triggers agent drift**: When the operator says `continue` in conversation, intent is to keep following the existing trajectory (no new commands, no tool calls, no redefining the position/target). Instead, the `/continue` slash command loaded `.claude/commands/continue.md`, which runs a 4-tool-call sequence (pipeline chain, MEMORY.md read, status check, service probe). This mismatch caused the operator to reject all 4 calls.

2. **The slash command's actual workflow is session-resume + diagnostic**: `.claude/commands/continue.md` does not "continue the trajectory"; it runs:
   - `python3 -m tools.pipeline chain continue`
   - Read `MEMORY.md` for pending work
   - `python3 -m tools.pipeline status` (unprocessed raw files)
   - `python3 -m tools.setup --services` (service status)
   - Then presents mission state summary and asks what to work on next
   This is a **session-resume + state-check + diagnostic-chain + options-menu**, not trajectory continuation.

3. **Rename must be precise**: The directive requires not just renaming `/continue`, but renaming it to something that accurately describes its actual function (e.g., `resume`, `pickup`, `state-check`). The new name must not read as natural prose, eliminating the ambiguity.

4. **Sweep for similar conflation patterns**: The directive explicitly orders looking for other slash commands/skills/chains where prose words have different semantics than the workflow (candidates: `/review`, `/evolve`, `pipeline chain analyze`, `pipeline chain research`), and renaming those too.

5. **Root-fix philosophy**: The operator's standing principle (per CLAUDE.md) is "fix it at the root instead." The root cause is the naming convention, not the agent behavior. Fix the name; prevent the error class entirely.

## Deep Analysis

### What "Prose-vs-Slash Conflation" Means

In natural language, humans use words like `continue`, `review`, `evolve`, `research` as verbs describing intent or desired outcome. In the agent's command system, these same words are mapped to specific workflow scripts. When the operator says `continue`, they intend: *keep executing what was in progress*. But the agent interprets `continue` as: *load and run the `/continue` workflow*. The semantics diverge: trajectory-continuation vs. session-resume + diagnostics.

This divergence causes:
- Agent drift: The agent executes an unrelated workflow instead of following the operator's trajectory.
- Operator frustration: The operator must correct multiple errors per turn.
- Reduced fidelity: The session cannot maintain momentum because the agent constantly reboots state.

### Why `/continue` Was Misnamed

The command `.claude/commands/continue.md` does:
1. Run a diagnostic chain (status → post-chain → evolve review → evolve score → gaps → crossref)
2. Check `MEMORY.md` for pending work
3. Query unprocessed raw files
4. Probe service status
5. Present options and ask what to work on next

This is a **session-initialization workflow**, not a trajectory-continuation workflow. The prose word `continue` is used by the operator to mean "keep going on the same path", but the slash command means "run a diagnostic and present options". The conflation is between **trajectory-continuation** (prose) and **session-resume** (workflow).

### What "Find What This Supposed Continue Is And Give It A Proper Name" Requires

1. Read `.claude/commands/continue.md` to understand its actual function.
2. Name it after what it IS (e.g., `resume`, `pickup`, `state-check`, `session-resume`) — not after what the operator wishes it did (continue).
3. Update all references: the command file, the `pipeline chain` entry, any skill definitions, any documentation.

### Candidates for Similar Conflations (Operator's Sweep)

| Slash / Skill / Chain | Prose meaning | Actual workflow | Conflation risk |
|-----------------------|---------------|-----------------|-----------------|
| `/continue`, `skills/continue/`, `pipeline chain continue` | trajectory-continue | session-resume + diagnostics | **HIGH** — rename |
| `/review`, `pipeline chain review` | "give me feedback" | weekly wiki health check | borderline |
| `/evolve`, `skills/evolve/`, `pipeline chain evolve` | "make better over time" | evolution scoring + scaffold pipeline | borderline |
| `pipeline chain analyze` | "analyze this" | gap analysis + crossref + post-chain | possible |
| `pipeline chain research` | "go research X" | NotebookLM → fetch → post-chain | possible |

Less pressured (aligned semantics):
- `/ingest`, `/log`, `/status`, `/gaps`, `/backlog`, `/build-model`

### Operator-Imposed Guardrails

- `/root` (root-ghostproxy) is explicitly off-limits this session ("YOU WILL NEED TO ACTUALLY LOOK AT THE /root at SOME POINT BUT WE ARE JUST NOT THERE YET").
- The directive is sacrosanct — operator used strong language ("WTF", "RETARD", "FUCKING") to emphasize this is a blocking bug, not a preference.
- Verbatim rule applies: the directive text itself is not to be paraphrased; the concrete acts derived from it must be exact.

## Relationships

- RELATES TO: [[Continuation Directive]]
- RELATES TO: [[No-Rush Directive]]
- RELATES TO: [[Ingestion Queue Directive]]
- RELATES TO: [[Methodology Standards Directive]]

## Backlinks

[[Continuation Directive]]
[[No-Rush Directive]]
[[Ingestion Queue Directive]]
[[Methodology Standards Directive]]
