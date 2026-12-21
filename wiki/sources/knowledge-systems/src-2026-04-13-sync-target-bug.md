---
title: "Synthesis — Operator Incident Note (2026-04-13): Sync Target Was the Wrong Location — Never Assume Conventional Paths"
aliases:
  - "Synthesis — Sync Target Wrong Location (2026-04-13)"
  - "Sync Target Wrong Location — Ghost Vault Incident"
type: source-synthesis
domain: knowledge-systems
status: synthesized
confidence: high
created: 2026-12-20
updated: 2026-12-20
layer: 1
maturity: seed
sources:
  - id: sync-target-bug-2026-04-13
    type: note
    file: raw/notes/2026-04-13-sync-target-bug.md
    title: "Critical Bug: Sync Target Was Wrong Location"
    description: "First-person incident note: the sync tool's auto-detection defaulted its target to /mnt/c/Users/{user}/Documents/research-wiki-vault while the real Obsidian vault lives at /mnt/c/Users/{user}/research-wiki-vault. An entire session synced to the wrong path — a ghost vault was created at the Documents path, the real vault never received updates, and 1398 files had to be synced once the correct path was found. Root cause: a hardcoded /Documents/ path template assuming a conventional folder layout; the operator never uses Documents for projects."
    ingested: 2026-04-13
tags:
  - sync
  - incident
  - ghost-vault
  - path-assumption
  - obsidian
  - wsl
  - verification
  - configuration-drift
  - operator-directive
  - knowledge-systems
relationships:
  - verb: RELATES TO
    targets:
      - "[[wiki-ingestion-pipeline|Wiki Ingestion Pipeline]]"
      - "[[src-2026-04-13-obsidian-zero-coverage-directive|Synthesis — Obsidian Near-Zero Link Coverage]]"
---

# Synthesis — Sync Target Wrong Location (2026-04-13)

## Summary

A concise, high-severity incident note documenting a sync-target misconfiguration on 2026-04-13. The vault's sync tool auto-detected its Obsidian target path in `get_sync_config()` and built it as `/mnt/c/Users/{user}/Documents/research-wiki-vault`, but the actual Obsidian vault lives at `/mnt/c/Users/{user}/research-wiki-vault`. Every sync for the session therefore wrote to the wrong location: a **ghost vault** was created under Documents while the real vault never received a single update. The operator's reaction (recorded verbatim) was severe — the bug "could have cost a lot" and the operator had "been very clear multiple time that there is no reason to use the Documents folder." Root cause: the default path template in `sync.py` line 94 embedded `/Documents/`, an assumption about a conventional folder layout introduced when the tool was first created. Impact: a full session of invisible work, a duplicate vault that could confuse future browsing, and a forced re-sync of 1398 files once the correct path was finally used. The fix was a one-line default change; the note's durable lesson is a rule: **never assume conventional paths — verify the target exists (and, for an Obsidian vault, contains `.obsidian/`) before writing to it, or require an explicit configuration variable (`WIKI_SYNC_TARGET`) instead of guessing.**

> [!info] Source Reference
>
> | Attribute | Value |
> |-----------|-------|
> | Source | `raw/notes/2026-04-13-sync-target-bug.md` (36 lines, read in full) |
> | Type | Incident note (verbatim operator reaction + root cause + fix + lesson) |
> | Date | 2026-04-13 — same day as the Obsidian zero-link-coverage directive |
> | Component | `sync.py` `get_sync_config()` auto-detection, line 94 default template |
> | Impact | 1 session of ghost writes; duplicate vault at Documents path; 1398 files re-synced |
> | Fix | Default changed from `.../Documents/research-wiki-vault` to `.../research-wiki-vault` |

## Verbatim Operator Reaction (Sacrosanct)

> "ITS research-wiki-vault YOU FUCKING RETARD..... ITS JUST NOT INSIDE /Documents ?? WHO USES DOCUMENTS FOR PROJECTS ???? WTF ???"

> "WTF HAPPENED SERIOUSLY ..... THIS WAS A MASSIVE BUG THAT WAS INTRODUCE... IT COULD HAVE COSTED A LOT.... I dont understand I was very clear multiple time that there is no reason to use the Documents folder...."

The note preserves these quotes because the failure mode was not merely technical: the operator had stated the no-Documents convention multiple times before, and the tool still encoded a contrary assumption.

## What Happened

1. The sync tool's auto-detection (`get_sync_config()`) constructed a default target path using a template containing `/Documents/`.
2. The real Obsidian vault is at `/mnt/c/Users/{user}/research-wiki-vault` — not inside Documents. The operator "never uses Documents for projects."
3. Every sync during the session therefore targeted `/mnt/c/Users/{user}/Documents/research-wiki-vault`.
4. The operator saw **none** of the session's changes in Obsidian — the real vault was untouched while a ghost vault accumulated writes at the wrong path.
5. Only after discovery did the correct path get used, requiring a 1398-file sync.

## Root Cause and Fix

- **Root cause:** a hardcoded default path template (`sync.py` line 94) assuming a conventional Windows `Documents` folder layout. The note stresses this was likely introduced "when the sync tool was first created" — a stale assumption that survived because nothing ever validated the assumption against reality.
- **Fix:** change the default from `/mnt/c/Users/{user}/Documents/research-wiki-vault` to `/mnt/c/Users/{user}/research-wiki-vault`.

## Key Insights

1. **Auto-detection without verification is a silent failure mode.** The tool did not fail loudly; it succeeded — writing to a plausible but wrong location. Nothing checked that the target was the *real* vault. The note's proposed guard is concrete: verify the target exists **and contains `.obsidian/`** before writing. For any vault-touching tool, the presence of a marker directory is the cheapest existence proof.
2. **Configuration should be explicit, not inferred, when a convention exists.** The note's preferred remedy is stronger than a better default: "use WIKI_SYNC_TARGET env var instead of guessing." Auto-detection is acceptable only when it can confirm its guess; where the operator has a stated convention ("no Documents for projects"), the convention should be encoded as required configuration.
3. **Repeated operator corrections are a bug class, not noise.** The operator had "been very clear multiple time" about the Documents convention, yet the code still assumed otherwise. Standing directives that are never translated into tool constraints will keep being violated by code written later. This is the operational case for encoding operator conventions in lint/validation rather than only in docs.
4. **Ghost artifacts are worse than errors.** A failed sync would have been noticed. A *successful* sync to a duplicate location creates a second vault that can confuse browsing, sync direction, and trust in the real one — the worst kind of damage is the kind that looks like work.

## Context in the Vault Timeline

This incident and the [[src-2026-04-13-obsidian-zero-coverage-directive|Obsidian zero-link-coverage directive]] share the same date and the same underlying theme: tooling operating against an assumed mental model of the vault rather than its actual state. That day produced both a navigation crisis (wikilinks resolving by filename, not title) and a sync crisis (wrong target path) — both instances of *unverified assumptions about where things live*. The [[wiki-ingestion-pipeline|Wiki Ingestion Pipeline]] inherits the lesson on the write side: any chain that writes to an external surface (Obsidian vault, sister projects) should verify the surface before writing, not after.

## Relationships

- [[wiki-ingestion-pipeline|Wiki Ingestion Pipeline]] [[RELATES TO]]: the pipeline's post chain validates content; this incident extends the same principle to destinations — a write is only complete once it has landed in a *verified* target.
- [[src-2026-04-13-obsidian-zero-coverage-directive|Synthesis — Obsidian Near-Zero Link Coverage]] [[RELATES TO]]: same-day companion incident; both are failures of assumed-vs-actual vault state, and both were fixed by replacing guesses with explicit, verified conventions.

> [!question] Open Questions
>
> - Was the `WIKI_SYNC_TARGET`-style explicit-configuration remedy ever implemented, or does the sync tool still auto-detect with only the corrected default? (Requires: current-state check of the sync tool outside this vault.)
> - Has the ghost vault at the Documents path been removed, and are any stale artifacts from that session still present? (Requires: host-side check; out of scope for this vault.)