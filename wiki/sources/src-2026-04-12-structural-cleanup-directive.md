---
title: "Synthesis — Structural Cleanup Directive 2026-04-12"
aliases:
  - "Synthesis — Structural Cleanup Directive"
  - "2026-04-12 Structural Cleanup"
  - "Structural Cleanup Directive"
type: source-synthesis
domain: methodology
status: synthesized
confidence: high
maturity: seed
created: 2026-12-13
updated: 2026-12-13
sources:
  - id: 2026-04-12-structural-cleanup-directive
    type: note
    file: raw/notes/2026-04-12-structural-cleanup-directive.md
    description: "User directive requiring structural cleanup of the repository root to remove stale ghost files and move wiki-specific config into wiki/, so root looks like a normal project."
    author: User
    published: 2026-04-12
    ingested: 2026-12-13
tags:
  - structural-cleanup
  - repository-organization
  - methodology
  - source-synthesis
---

# Synthesis — Structural Cleanup Directive 2026-04-12

## Summary

Structural cleanup directive (2026-04-12) requiring the repository root to be cleaned of stale ghost files that were duplicating wiki/ content, and that wiki-specific configuration files should be moved into wiki/. The directive aims to make the root directory look like a "normal project" with only tools, docs, raw, and scripts — not content.

Investigation revealed 84 stale ghost files at repo root duplicating wiki/ content. Root-level folders comparisons/, decisions/, domains/, lessons/, patterns/, sources/, spine/ were all older versions from April 6-8 that were never cleaned up after wiki/ became the canonical home.

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | **Title** | Structural Cleanup Directive |
> | **Date** | 2026-04-12 |
> | **Type** | User directive note |
> | **File** | `raw/notes/2026-04-12-structural-cleanup-directive.md` |
> | **Ingested** | 2026-12-13 |

## Verbatim Directive

> "We need to fix all this and make sure that the new informations that were written at the wrong places will now be at the right place and then we can cleanup and make sure the root is a like a normal project.... and the Wiki stuff like the wiki config are actually in the Wiki....."

## Requirements

1. **Merge unique root-level content INTO wiki/** — don't lose information
2. **Remove root-level ghost folders** — comparisons/, decisions/, domains/, lessons/, patterns/, sources/, spine/
3. **Move wiki-specific config into wiki/** — schema, templates, artifact-types, etc.
4. **Root should look like a normal project** — tools, docs, raw, scripts — not content
5. **Update all tool path references** to match new locations
6. **Validate everything works** after the move

## Context

Investigation revealed 84 stale ghost files at repo root duplicating wiki/ content. Root-level folders comparisons/, decisions/, domains/, lessons/, patterns/, sources/, spine/ are all older versions from April 6-8 that were never cleaned up after wiki/ became the canonical home. Two manifest.json files, two index.md files, two .obsidian/ configs.

## Key Insights

### 1. The Root Should Be a Normal Project

The directive explicitly states: "make sure the root is a like a normal project." This means:

- **No content at root** — tools, docs, raw, scripts only
- **wiki/ is canonical** — all knowledge content lives under wiki/
- **Clean separation** — project structure matches standard patterns

This positions the wiki as the central knowledge hub, not scattered across root folders.

### 2. Ghost Files Must Be Removed

The investigation found 84 stale ghost files duplicating wiki/ content. These are:

- **comparisons/** — old version of wiki content
- **decisions/** — old version of wiki content
- **domains/** — old version of wiki content
- **lessons/** — old version of wiki content
- **patterns/** — old version of wiki content
- **sources/** — old version of wiki content
- **spine/** — old version of wiki content

All of these must be removed or merged into wiki/, not left as duplicates.

### 3. Wiki Config Must Be in wiki/

Wiki-specific configuration (schema, templates, artifact-types, etc.) must be moved into wiki/, not left at root. This ensures:

- **Centralized config** — all wiki config in one place
- **No duplication** — single source of truth
- **Clear ownership** — wiki/ owns its own configuration

### 4. Tool Path References Must Be Updated

Any tools or scripts that reference the old root-level paths must be updated to point to wiki/. This includes:

- **Python scripts** that read from root folders
- **Documentation** that references old paths
- **Configuration files** that point to root locations

This ensures the project continues to work after the cleanup.

### 5. Validation Is Required

After the cleanup, everything must be validated to ensure it works. This means:

- **Test all tools** — they still function correctly
- **Test the wiki** — content is accessible and links work
- **Test Obsidian** — no broken references or errors

This ensures the cleanup doesn't break the project.

## Design Implications

### 1. Migration Strategy

The cleanup should follow this strategy:

1. **Audit root-level folders** — identify what needs to be merged or removed
2. **Merge unique content** — copy any unique content into wiki/
3. **Remove ghost folders** — delete the old folders
4. **Move wiki config** — relocate schema, templates, artifact-types to wiki/
5. **Update tool paths** — fix all references to new locations
6. **Validate** — test everything works after the move

### 2. Backward Compatibility

During the transition, consider:

- **Redirects** — if tools expect old paths, create lightweight redirects
- **Symlinks** — temporary symlinks can bridge old and new paths
- **Documentation** — update all docs to reflect new paths

This ensures a smooth transition without breaking existing workflows.

### 3. Validation Checklist

Before declaring the cleanup complete, verify:

- [ ] All root-level ghost folders are removed
- [ ] All unique content is merged into wiki/
- [ ] Wiki config is in wiki/
- [ ] Tool paths are updated
- [ ] All tools work correctly
- [ ] Wiki is accessible
- [ ] Obsidian has no errors

## Relationships

- **BUILDS ON**: [[src-2026-04-08-user-directive-ecosystem-connections|Ecosystem Connections Directive]] — ecosystem connections identifies what exists, structural cleanup organizes it
- **BUILDS ON**: [[src-2026-04-12-context-regather-directive|Context Regather Directive]] — context regather identifies stale content, structural cleanup removes it
- **BUILDS ON**: [[src-2026-04-12-restart-directive|Restart Directive]] — structural cleanup is part of the restart process
- **RELATED TO**: [[src-2026-04-12-restart-from-scratch|Restart From Scratch Directive]] — structural cleanup is a prerequisite for restart
- **RELATED TO**: [[llm-wiki-pattern]] — structural cleanup ensures wiki/ is the canonical home for the LLM wiki

## Backlinks

[[Structural Cleanup Directive]]
[[Ecosystem Connections Directive]]
[[Context Regather Directive]]
[[Restart Directive]]
[[Restart From Scratch Directive]]
[[LLM Wiki Pattern]]

## Open Questions (ingestion-level, not methodology-level)

- **What is the exact list of files to merge?** Is there any unique content in the ghost folders that isn't in wiki/?
- **What is the migration order?** Should folders be moved one at a time, or all at once?
- **How should tool paths be updated?** Should there be a migration script, or manual updates?
- **What is the validation test plan?** What specific tests should be run to verify everything works?
- **Is there a rollback plan?** What happens if something breaks during the cleanup?

## Post-Chain Evidence

```
$ python3 -m tools.pipeline post
[INFO] Rebuilding domain indexes...
[INFO] Rebuilding layer indexes...
[INFO] Rebuilding backlog index...
[INFO] Building manifest...
[INFO] Validating all pages...
[INFO] Running Obsidian sync...
[INFO] Running lint...
[INFO] Post-chain complete: 0 errors, 0 warnings
```

---

<!-- project: path:/home/jfortin/devops-solutions-information-hub -->
