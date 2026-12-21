---
title: "Synthesis — Operator Directive (2026-07-19): Address root-modules Rename Follow-ups — Sister-Key + Identity-Profile Path Rename in the Second Brain"
aliases:
  - "Synthesis — root-modules Rename Follow-ups"
  - "Synthesis — 2026-07-19 Rename Directive"
  - "root-modules Rename Sister-Key + Profile Path"
type: source-synthesis
domain: cross-domain
layer: 1
status: synthesized
confidence: high
maturity: seed
created: 2026-12-20
updated: 2026-12-20
last_reviewed: 2026-12-20
sources:
  - id: 2026-07-19-rename-root-modules-sister-key-and-profile-path
    type: note
    file: raw/notes/2026-07-19-rename-root-modules-sister-key-and-profile-path.md
    title: "Operator directive — 2026-07-19 — Address root-modules rename follow-ups (sister key + profile path), verbatim + scope record"
    description: "25-line verbatim directive note: 'lets address those' — the two follow-ups flagged after PR cyberpunk042/root-modules#14 merged (root-ghostproxy → root-modules rename): the RGP_* env-var prefix rename and the second-brain-side rename of the projects.root-ghostproxy sister-projects key + project_profiles/root-ghostproxy/ identity-profile path. Includes the root rename directive verbatim, the exact scope taken in the second-brain repo (3 changes), and the deliberate NOT-touched list with rationale."
    ingested: 2026-07-19
tags:
  - operator-directive
  - root-modules
  - root-ghostproxy
  - rename
  - sister-projects
  - identity-profile
  - cross-repo
  - ecosystem
  - source-synthesis
  - verbatim
relationships:
  - verb: RECORDS
    targets:
      - "[[identity-profile|root-modules — Identity Profile]]"
      - "[[four-project-ecosystem|Four-Project Ecosystem]]"
  - verb: FOLLOWS
    targets:
      - "[[src-2026-05-16-operator-directive-proceed-with-everything-go-rgp-install|Synthesis — Operator Directive (2026-05-16): Proceed With Everything — GO root-ghostproxy Install]]"
  - verb: RELATES TO
    targets:
      - "[[project-self-identification-protocol|Project Self-Identification Protocol — The Goldilocks Framework]]"
---

# Synthesis — Operator Directive (2026-07-19): root-modules Rename Follow-ups in the Second Brain

> [!info] Source Reference
>
> | Attribute | Value |
> |-----------|-------|
> | Directive | *"lets address those"* (verbatim, sacrosanct) |
> | Date | 2026-07-19 |
> | Trigger | PR cyberpunk042/root-modules#14 merged (root-ghostproxy → root-modules repo rename) |
> | "Those" | (1) `RGP_*` env-var prefix rename; (2) second-brain-side rename of the `projects.root-ghostproxy` sister-projects key + `project_profiles/root-ghostproxy/` identity-profile path |
> | Repo acted on | research-wiki (second brain) |
> | Raw source | `raw/notes/2026-07-19-rename-root-modules-sister-key-and-profile-path.md` (25 lines) |

## Summary

This note records the operator's two-word GO — *"lets address those"* — spoken immediately after the agent reported that PR cyberpunk042/root-modules#14 had merged (the GitHub repo rename `root-ghostproxy` → `root-modules`) and flagged two follow-ups: the `RGP_*` environment-variable prefix rename, and the second-brain-side rename of the sister-projects registry key `projects.root-ghostproxy` plus the `wiki/ecosystem/project_profiles/root-ghostproxy/` identity-profile directory. The note is as much a **scope record** as a directive: it enumerates exactly what was changed in the second brain and — just as importantly — what was deliberately NOT touched and why.

The root directive that motivated the whole rename (verbatim, logged in the root-modules repo) reframes the project's identity: *"root-ghostproxy has just been renamed into root-modules. lets update the repo as such. its at first and by default a root or home folder upgrader, evolver and secondly you can install supplementary modules like the ghostproxy combo."* — i.e. "ghostproxy" is demoted from project name to the name of one installable module combo (bridge + Suricata + PolarProxy).

## Scope Taken in the Second Brain (what changed)

1. **`wiki/config/sister-projects.yaml`** — key `root-ghostproxy` → `root-modules`; `remote.repo` + `remote.url` updated to the renamed GitHub repo; **`root-ghostproxy` retained in `aliases`** so every existing reference by the old name keeps resolving. Additive, not discarding.
2. **`wiki/ecosystem/project_profiles/root-ghostproxy/` → `.../root-modules/`** via `git mv` (history preserved), with live name references inside `identity-profile.md` updated and a rename note added at the top of the profile.
3. **Live tooling/comment references** to the old name updated: `tools/cross_project_task.py` + `cross_project_note.py` example strings, hook pattern-attribution comments, and a `.gitignore` comment.

All three changes are verified live on disk: the registry key, the alias, and the renamed profile directory all exist as described.

## Deliberately NOT Touched (flagged, with rationale)

> [!warning] Historical and runtime surfaces were intentionally left alone
>
> - **`raw/notes/`, `wiki/log/`, `docs/SESSION-*`** — sacrosanct/historical; verbatim records keep the name they were written under.
> - **Knowledge pages** (lessons/patterns/sources/domains/spine) citing root-ghostproxy — historical citations; rewriting them would falsify what was known at the time.
> - **`wiki/backlog/`** pre-milestone epic + module mirror pages named `root-ghostproxy-*` — historical backlog artifacts.
> - **`.assistant/root-ghostproxy-rollout.*` profiles** — runtime configs possibly referenced BY NAME by cron/openclaw on operator hosts; renaming them is an operator decision, flagged not executed.
> - **`wiki/manifest.json`** — pipeline-generated, never hand-edited; the `pipeline post` gate is the canonical regeneration path.

## Key Insights

> [!tip] A rename is a scope decision, not a find-and-replace
>
> The note's durable contribution is the explicit three-way split: **live structured config** (rename + alias), **historical records** (never rewrite), and **runtime-referenced names** (flag for the operator). Each bucket gets a different treatment, and the reasoning for each is recorded — so a future reader can tell a deliberate preservation from an oversight.

- **Additive aliases beat hard cutover.** Keeping `root-ghostproxy` in the registry's `aliases` list means the old name keeps resolving through the gateway/source-resolver while every live reference migrates — zero breakage during transition.
- **`git mv` for directories** keeps the profile's history intact while the live path changes.
- **Historical citations are evidence, not noise.** Lessons/patterns/sources that quote the old name document the ecosystem as it was; they are kept verbatim by policy (same sacrosanct-source rule as `raw/notes/`).
- **Generated files are never hand-edited.** `manifest.json` is flagged for pipeline regeneration rather than manual repair — the `pipeline post` gate owns it.

## Relationships

- **RECORDS** → [[identity-profile|root-modules — Identity Profile]] (the directory this directive renamed) and [[four-project-ecosystem|Four-Project Ecosystem]] (the registry context).
- **FOLLOWS** → [[src-2026-05-16-operator-directive-proceed-with-everything-go-rgp-install|Synthesis — 2026-05-16 GO root-ghostproxy Install]] — the same project's arc, two months earlier, under its old name.
- **RELATES TO** → [[project-self-identification-protocol|Project Self-Identification Protocol — The Goldilocks Framework]] (project identity is a first-class, name-bearing artifact in this wiki).

---

*Synthesized 2026-12-20 from `raw/notes/2026-07-19-rename-root-modules-sister-key-and-profile-path.md` (25 lines, read in full). Source-synthesis only — no maturity promotion; lesson/pattern/decision promotion belongs to human review. Note: an earlier synthesis of this raw file (created 2026-12-14, domain "governance") was removed in commit 2caee80 (2026-12-18 vault cleanup) and never re-integrated; this page restores the synthesis with the current domain taxonomy.*