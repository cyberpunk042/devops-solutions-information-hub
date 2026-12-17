---
title: "2026-05-04 — Rename /continue (and similar conflations) — kill prose-vs-slash conflation at the root"
type: note
domain: cross-domain
note_type: directive
status: synthesized
confidence: high
created: 2026-05-04
updated: 2026-12-14
sources:
  - id: operator-2026-05-04-continue-rename
    type: directive
    project: research-wiki
    path: raw/notes/2026-05-04-rename-continue-conflation-bug-and-similar-conflations.md
tags: [operator-directive, verbatim, sacrosanct, conflation, rename, continue, slash-command, root-fix, naming]
---

# 2026-05-04 — Rename /continue to kill the prose-vs-slash conflation, and find similar conflations

## Summary

Operator mandated renaming the `/continue` slash command to eliminate semantic confusion with natural-prose "continue" usage, and perform a sweep for similar conflations where prose words and workflow semantics differ. The `/continue` command actually runs session-resume + state-check + diagnostic-chain + options-menu—not trajectory continuation—so it must be renamed to something like `resume` or `pickup`.

## Operator Directive

> [!warning] Critical Directive
> "WHEN I SAY CONTINUE YOU SHOULD CONTINUE NOT DRIFT, NOT EXECTE A COMMAND, NOT EXECUTE A TOOLCALL... YOU JUST FUCKING CONTINUE... YOU DO NOT REINVENT THE FUCKING POSITION WE ARE AND THE TARGET.. I DEFINE THOSE... I AND ONLY I.. WTF..."
>
> "THERE IS NO CONTINUE COMMAND.. FIND WHAT THIS SUPPOSED CONTINUE IS AND GIVE IT A PROPER NAME AND FIX TEH OTEHR CONFLATION LIKE THIS ONE.... YOU WILL NEED TO ACTUALLY LOOK AT THE /root at SOME POINT BUT WE ARE JUST NOT THERE YET.. I TOLD YOU TO CONTINUE GATHER CONTEXT AND YOU COMPLETELY BUGGED...."

## Interpretation

The operator's prose word `continue` means "keep going on the current trajectory without redefining position or target," but the slash command `/continue` executes a completely different workflow: status → post-chain → evolve review → evolve score → gaps → crossref + memory probe + service status + mission summary. This conflation caused an agent to run 4 parallel tool calls when the operator meant "just keep gathering context," resulting in the directive to rename at the root.

The directive requires:
1. Rename the conflated workflow (currently `/continue` / `skills/continue/` / `pipeline chain continue`) to a name that reflects its actual function (e.g., `resume`, `pickup`, `state-check`).
2. Sweep for other slash commands, skills, or chains where the prose word and workflow have different semantics, and rename those too.

## Action Items

1. Read `.claude/commands/continue.md` to confirm the current workflow, then rename it to `resume.md`.
2. Rename `skills/continue/` directory and its files to `skills/resume/`.
3. Rename `pipeline chain continue` to `pipeline chain resume` in the chain definitions.
4. Update all references in the codebase to the renamed workflow.
5. Sweep the following for similar conflations and rename where semantics diverge:
   - `/review` (operator prose vs weekly wiki health check workflow)
   - `/evolve` (operator prose vs evolution scoring + scaffold pipeline)
   - `pipeline chain analyze` (operator prose vs gap analysis + crossref)
   - `pipeline chain research` (operator prose vs NotebookLM research workflow)
6. Update `wiki/config/methodology.yaml` or equivalent to reflect renamed workflows.
7. Log this directive in `MEMORY.md` for cross-session persistence.

## Relationships

