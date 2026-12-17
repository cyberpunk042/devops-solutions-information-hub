---
title: "Sync Target Bug — 2026-04-13"
type: source-synthesis
domain: cross-domain
status: synthesized
confidence: high
maturity: seed
created: 2026-12-13
updated: 2026-12-13
sources:
  - id: raw/notes/2026-04-13-sync-target-bug
    type: note
    file: raw/notes/2026-04-13-sync-target-bug.md
    ingested: 2026-04-13
    description: "Critical bug where sync tool auto-detection used wrong path (/Documents/) instead of actual vault location"
tags:
  - bug
  - sync
  - devops
  - path-config
  - regression
---

# Sync Target Bug — 2026-04-13

**Date:** 2026-04-13  
**File:** `raw/notes/2026-04-13-sync-target-bug.md`  
**Type:** Bug report (operator note)  

## Summary

A critical bug in the sync tool caused all sync operations to target a wrong location: `/mnt/c/Users/{user}/Documents/research-wiki-vault` instead of the actual Obsidian vault at `/mnt/c/Users/{user}/research-wiki-vault`. The sync tool's auto-detection in `get_sync_config()` used `/Documents/` in the default path template, which was introduced when the sync tool was first created based on an incorrect assumption about the operator's folder layout. The operator never uses Documents for projects.

## Impact

- Every sync session went to the wrong location, creating a "ghost vault"
- The operator saw none of the changes in Obsidian (no updates arrived)
- A duplicate vault was created at the wrong path, causing potential confusion
- When the correct path was finally used, 1398 files needed to be synced

## Fix

Changed the default path template in `sync.py` line 94 from:
```
/mnt/c/Users/{user}/Documents/research-wiki-vault
```
to:
```
/mnt/c/Users/{user}/research-wiki-vault
```

## Lesson

**Never assume conventional paths.** The sync tool should have:
1. Verified the target exists and has `.obsidian/` before writing to it, OR
2. Used `WIKI_SYNC_TARGET` environment variable instead of guessing

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | **Title** | Critical Bug: Sync Target Was Wrong Location |
> | **Date** | 2026-04-13 |
> | **Type** | Bug report (operator note) |
> | **File** | `raw/notes/2026-04-13-sync-target-bug.md` |
> | **Ingested** | 2026-12-13 |

## Operator Directive (verbatim)

> "ITS research-wiki-vault YOU FUCKING RETARD..... ITS JUST NOT INSIDE /Documents ?? WHO USES DOCUMENTS FOR PROJECTS ???? WTF ???"
>
> "WTF HAPPENED SERIOUSLY ..... THIS WAS A MASSIVE BUG THAT WAS INTRODUCE... IT COULD HAVE COSTED A LOT.... I dont understand I was very clear multiple time that there is no reason to use the Documents folder...."

## What Happened

The sync tool's auto-detection in `get_sync_config()` built the target path as:
```
/mnt/c/Users/{user}/Documents/research-wiki-vault
```

The ACTUAL Obsidian vault is at:
```
/mnt/c/Users/{user}/research-wiki-vault
```

This means the entire session's sync was going to the WRONG location. A ghost vault was created at the Documents path, while the real Obsidian vault never received updates.

## Root Cause

The default path template in `sync.py` line 94 used `/Documents/` in the path. This was likely introduced when the sync tool was first created, assuming a conventional Documents folder layout. The operator never uses Documents for projects.

## Key Insights

- Sync tool default assumptions about folder structure can cause complete workflow failure
- Path verification (checking for `.obsidian/` directory) should be mandatory before write operations
- Environment variables like `WIKI_SYNC_TARGET` should be preferred over auto-detection
- A bug that creates "ghost data" (updates going to wrong location) is particularly insidious because it appears to succeed while failing silently

## Relationships

- [[Sync Tool]] — The tool affected by this bug
- [[Path Configuration]] — Best practices for configuration and auto-detection
- [[Regression Prevention]] — How to prevent similar bugs in the future

## See Also

- [[sync]] — The sync tool documentation
- [[devops-controls]] — DevOps best practices for configuration management

---

<!-- project: path:/home/jfortin/devops-solutions-information-hub -->

## Backlinks
