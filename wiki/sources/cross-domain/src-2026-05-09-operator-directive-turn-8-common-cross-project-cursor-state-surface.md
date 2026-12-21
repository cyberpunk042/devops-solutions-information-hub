---
title: "Synthesis — Operator Directive (2026-05-09, turn 8): Common Cross-Project User Surface — gitignored auto-regenerated state folder for /view · /questions · vision · status · tracking · trace · progress · focus · mission; per-system not cross-system; aligned via root-ghostproxy-propagated global commands"
aliases:
  - "Synthesis — Operator Directive 2026-05-09 Turn 8 Common Cross-Project Surface"
  - "Operator Directive — Common Cross-Project State Surface (.cursor/)"
type: source-synthesis
domain: cross-domain
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-21
updated: 2026-12-21
sources:
  - id: operator-directive-2026-05-09-turn-8
    type: directive
    file: raw/notes/2026-05-09-operator-directive-common-cross-project-cursor-surface-folder-for-view-questions-vision-focus-trace-with-auto-regeneration-from-assistants.md
    title: "Operator directive (turn 8): common cross-project user surface — gitignored state folder for /view + /questions + vision + status + tracking + trace + progress + focus + mission; auto-regenerated; per-system temp; overlaps with root-ghostproxy cursor files; full /view slash-command definition pasted by operator as authoritative reference"
    description: "Sacrosanct verbatim operator directive of 2026-05-09 (turn 8 of the E024 arc) establishing a COMMON CROSS-PROJECT USER SURFACE: one convention, many projects — a gitignored, per-system, auto-regenerated state folder that lets the operator see 'where we are' (vision · status · tracking · current trace · progress · focus · mission) through the root-propagated /view and /questions slash commands, readable by any agent mode (Claude Code · OpenClaw · Multica · operator directly). The raw note decomposes the directive into seven clauses (A–G), draws an explicit territory-boundary table (what /opt may author vs. what is root-propagated and off-limits: the /view and /questions command implementations), an 8-step action plan, a no-conflate guard family, and a forward chain (builds on the turn-7 lifecycle-management directive; extends .assistant/ with a sibling .cursor/ runtime cache)."
    ingested: 2026-05-09
tags:
  - operator-directive
  - sacrosanct
  - verbatim
  - common-cross-project-surface
  - cursor-files-pattern
  - gitignored-state-folder
  - per-system-runtime-cache
  - view-questions-slash-commands
  - vision-status-tracking-trace-progress-focus-mission
  - auto-regenerated-by-assistants
  - root-ghostproxy-propagation-alignment
  - multi-consumer-tool-agnostic
  - e024
  - source-synthesis
relationships:
  - verb: FORMALIZES
    targets:
      - "[[cursor-state-folder-standards-common-cross-project-runtime-state-surface|Standards — Cursor State Folder (.cursor/) Common Cross-Project Runtime State Surface]]"
  - verb: BUILDS ON
    targets:
      - "[[src-2026-05-09-operator-correction-turn-6-profiles-plural-per-project-focused-assistant-jobs|Synthesis — Operator Correction (2026-05-09, turn 6): PROFILES Plural per Project]]"
  - verb: RELATES TO
    targets:
      - "[[per-project-assistant-profile-standards|Standards — Per-Project Assistant Profile]]"
      - "[[model-per-project-assistant-profile|Model — Per-Project Assistant Profile]]"
      - "[[profile-integration-into-the-knowledge-cross-reference-topology-with-existing-wiki-layers|Concept — Profile Integration into the Knowledge Cross-Reference Topology]]"
      - "[[e024-per-project-assistant-configurations-to-capture-programmatic-credit-and-enable-ecosystem-spawn|Epic — E024 Per-Project Assistant Configurations]]"
---

# Synthesis — Operator Directive (2026-05-09, turn 8): Common Cross-Project User Surface

## Summary

This raw note logs the sacrosanct verbatim operator directive of 2026-05-09 (turn 8 of the E024 per-project-assistant arc): establish a **common user surface across projects** so the operator can always see "where we are" — a snapshot of the project's operating state (vision · status · tracking · current trace · progress · focus · mission) consumable through the operator's existing `/view` and `/questions` slash commands. The load-bearing design properties, all operator-stated:

> "This folder can possibly be a gitignored folder so that we are aware its a temp folder that we dont necessarily manage directly and that its more about managing for on one system, not accross multiple computer. This also avoid git conflict. this overlap a bit or connect ratther with the cursor files of the root-ghostproxy."

Seven clauses are decomposed in the note: **(A)** one structure, many projects — a common convention anchored on vision/status/tracking/trace/progress/focus/mission; **(B)** `/view` and `/questions` are the operator's OWN slash commands (the full `/view` definition was pasted into the session as the authoritative reference) and are root-propagated — NOT this project's authoring scope; **(C)** the folder's content is "regenerated / updates sometimes even automatically" — kept fresh by an assistant Profile or CRON job, not by hand; **(D)** gitignored + per-system — a runtime cache, not cross-machine state, and gitignoring avoids conflicts; **(E)** alignment with root-ghostproxy — the global commands come FROM root-ghostproxy and propagate to all projects, and this project's job is ensuring the state folder + content exist for the propagated commands to consume; **(F)** multi-consumer — "all Agent mode and AI Assistant mode and platform driven agent can know and agrees on this", so the format must be tool-agnostic (markdown/json); **(G)** the surface scope is the project's whole operating state, broader than just wiki + PM backlog.

The note also carries an explicit **territory-boundary table** (this project authors the `.cursor/` folder structure, the state files, the regeneration tool, the gitignore entry, and the standards doc; root-ghostproxy owns the `/view` and `/questions` command implementations and cross-project propagation), an 8-step action plan, a no-conflate guard family, and the forward chain (builds on the turn-7 lifecycle-management directive; extends `.assistant/` with a sibling `.cursor/` runtime cache).

> [!info] Source reference card
>
> | Field | Value |
> |---|---|
> | **Source type** | Raw note — sacrosanct verbatim operator directive (turn 8) |
> | **Raw file** | `raw/notes/2026-05-09-operator-directive-common-cross-project-cursor-surface-folder-for-view-questions-vision-focus-trace-with-auto-regeneration-from-assistants.md` (101 lines, read in full before synthesis) |
> | **Session arc** | 2026-05-09 E024 per-project-assistant-profiles arc, turn 8 (after the turn 4/5/6 correction chain) |
> | **Artifact produced** | `.cursor/` state folder + `tools/state.py` regenerator + the Cursor State Folder Standards spine page |
> | **Key anchors** | vision · status · tracking · current trace · progress · focus · mission |
> | **Boundary rule** | Folder + regenerator + standards = in scope; `/view` + `/questions` implementations = root-propagated, out of scope |

## Key Insights

- **A state cache is the interoperability layer between operator commands and projects.** The directive's core move: `/view` and `/questions` (root-propagated, command-center renders) need a predictable place to read from; the gitignored state folder IS that contract. The commands consume; the folder provides; the sources (`wiki/` + `git` + `raw/notes/`) remain the truth the folder is rebuilt from.

> [!tip] Cache, not database
> The single most important property is that `.cursor/` is disposable. Because every file is regenerable from tracked project sources, deleting it loses nothing — which is exactly why it can be gitignored (per-system, no conflicts) and auto-maintained (no operator discipline required). State surfaces that must be hand-maintained die; regenerable ones persist.

- **Per-system, explicitly not cross-machine.** The operator's stated rationale is conflict avoidance: the same project opened on multiple computers rebuilds its own cache. This rules out any design that treats the state folder as shared or synced state.

- **Auto-regeneration is a cron/Profile job, not a separate assistant.** The note's guard: "Auto-regeneration is a CRON job — not a separate Profile (small mechanical work)" — the regenerator READS existing wiki + git + backlog sources and writes only to `.cursor/`; no new data sources, no side effects outside the cache. This is the Profile-consumption model from turn 6 (one focused job, tool-agnostic) applied to a mechanical task.

- **The territory-boundary table is the governance content.** Turn 8 is the first directive in the arc that names, in advance, what the implementing project may and may not author: the state folder, its files, the regenerator, the gitignore entry, and the standards doc are in scope; the `/view` and `/questions` command implementations and cross-project propagation logic are root-ghostproxy's. Writing the boundary into the raw note BEFORE acting is the same absorb-don't-reshape discipline as the turn 4/5/6 corrections — the operator's words ("this overlap a bit or connect ratther with the cursor files of the root-ghostproxy") are processed as a scope statement, not an invitation to author the commands.

- **Multi-consumer alignment forces tool-agnostic format.** "All Agent mode and AI Assistant mode and platform driven agent can know and agrees on this" — markdown content + JSON metadata + source pointers in every snapshot + staleness stamps, so Claude Code, OpenClaw, Multica, or the operator directly can all consume the same files with no proprietary parsing.

## Deep Analysis

### Position in the 2026-05-09 arc

The E024 arc of 2026-05-09 ran a correction chain (turn 4: do not conflate/corrupt/redefine Profile; turn 5: per-project authoring boundary; turn 6: Profiles plural, one focused job each) before turn 8 turned the corrected Profile pattern outward: if a project has many focused assistant Profiles that run concurrently, the operator needs ONE place to see what all of them are doing — and needs it through commands that already exist (`/view`, `/questions`) rather than new bespoke UIs. Turn 8 is therefore the arc's first consumer-facing deliverable: the Profiles produce work; the state surface renders the work's state; the root-propagated commands read the surface.

### The cache pattern generalized

The `.cursor/` design is an instance of a general pattern: **pre-rendered, gitignored, auto-regenerated state caches as the interchange format between producer agents and consumer surfaces.** The producer side (regenerator cron job) is project-local and side-effect-free; the consumer side (slash commands, any agent) reads a stable file shape. Staleness is handled by metadata stamps plus a documented fallback to live synthesis from sources — the cache may be wrong, but it can always be detected as wrong and rebuilt. This is the same doctrine the [[src-2026-05-09-operator-correction-turn-6-profiles-plural-per-project-focused-assistant-jobs|turn-6 synthesis]] established for Profiles (stable spec, variable consumer) applied to runtime state instead of assistant definitions.

### What the standards page formalized

The directive's implementation landed as [[cursor-state-folder-standards-common-cross-project-runtime-state-surface|Standards — Cursor State Folder]], which fixes the required file shape (`README.md`, `_meta.json`, `view-snapshot.md`, `questions-snapshot.md`, `vision.md`, `focus.md`, `trace.md`, `snapshots/`), the `tools/state.py` regeneration subcommands, the two opt-in CRON jobs (`regenerate-cursor-state` every 30min; `daily-vision-refresh` daily 06:00), the gitignore discipline, and the root-ghostproxy alignment expectation. This synthesis registers the raw directive as the standards page's source of record — previously the raw note was cited only from the standards page's `sources:` block and had no `wiki/sources` synthesis of its own.

> [!question] Open questions
> - Does the cross-project convention actually hold — did other projects adopt the same `.cursor/` file shape, or did each diverge? (Requires: survey of sister-project repos.)
> - How does root-ghostproxy's formalization of the cursor-files convention interact with this project's regenerator when the two evolve independently? (Requires: root-ghostproxy convention doc.)

## Relationships

- FORMALIZES: [[cursor-state-folder-standards-common-cross-project-runtime-state-surface|Standards — Cursor State Folder (.cursor/)]] — the spine standard this directive birthed; this page is its source-of-record synthesis.
- BUILDS ON: [[src-2026-05-09-operator-correction-turn-6-profiles-plural-per-project-focused-assistant-jobs|Synthesis — Operator Correction (2026-05-09, turn 6): PROFILES Plural per Project]] — same session arc; turn 8's auto-regeneration model consumes the turn-6 Profile doctrine (focused jobs, tool-agnostic spec). The raw note also names a turn-7 lifecycle-management directive ("script spawns live assistant with multi-surface cron and command equivalents") as its immediate predecessor; no `wiki/sources` synthesis for turn 7 exists in this vault.
- RELATES TO: [[per-project-assistant-profile-standards|Standards — Per-Project Assistant Profile]] and [[model-per-project-assistant-profile|Model — Per-Project Assistant Profile]] — the state folder is what the Profiles' output is rendered into for operator consumption; [[profile-integration-into-the-knowledge-cross-reference-topology-with-existing-wiki-layers|Concept — Profile Integration into the Knowledge Cross-Reference Topology]] — where Profiles sit in the wiki layer model; [[e024-per-project-assistant-configurations-to-capture-programmatic-credit-and-enable-ecosystem-spawn|Epic — E024]] — the epic this directive serves.

## Provenance

- Raw note captured 2026-05-09 during the E024 per-project-assistant-profiles session arc (turn 8 of the same session as the turn 4/5/6 corrections).
- Synthesized 2026-12-21 by the unattended research pipeline from the full 101-line raw note (read in full before writing).
- This synthesis registers the raw directive as a `wiki/sources` page; the note was previously cited only from the Cursor State Folder Standards page's `sources:` block.

## Backlinks

[[Standards — Cursor State Folder (.cursor/)]]
[[Synthesis — Operator Correction (2026-05-09, turn 6): PROFILES Plural per Project]]
[[Standards — Per-Project Assistant Profile]]
