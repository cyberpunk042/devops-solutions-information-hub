---
title: "User Directive — 2026-04-15 — Project-Based Source Mechanism with Git-Remote Fallback"
type: source-synthesis
domain: directives
status: synthesized
confidence: high
maturity: seed
created: 2026-12-13
updated: 2026-12-13
sources:
  - id: 2026-04-15-directive-project-based-source-mechanism-with-git-fallback
    type: note
    url: "file://raw/notes/2026-04-15-directive-project-based-source-mechanism-with-git-fallback.md"
    ingested: 2026-04-15
tags:
  - source-mechanism
  - project-based
  - git-fallback
  - portability
  - handoff
---

# Synthesis: User Directive — 2026-04-15 — Project-Based Source Mechanism with Git-Remote Fallback

## Summary

On 2026-04-15, during a mid-long-session after approximately 10 rounds of "continue", the operator requested restructuring the source mechanism from absolute paths (e.g., `/home/jfortin/...`) to a project-based identifier system with optional aliases and a git-remote fallback chain. This directive addresses portability issues and establishes robust mechanisms for cross-project source resolution.

The directive also mandates starting and maintaining a handoff document throughout long sessions.

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | **Title** | Project-Based Source Mechanism with Git-Remote Fallback |
> | **Date** | 2026-04-15 |
> | **Type** | User directive note |
> | **File** | `raw/notes/2026-04-15-directive-project-based-source-mechanism-with-git-fallback.md` |
> | **Ingested** | 2026-12-13 |

## Context

This directive emerged during a long session that had produced:
- 3 new patterns
- Drift fixes across multiple spine models
- A no-caps lint
- 21 cross-sister live-path citations

Operator flagged that the current source mechanism (absolute paths) is not portable and should be restructured to work by project with optional aliases.

## Verbatim Directive

> "The source mechanism should also to work by project with optional additional aliases. and instead of using the absolute path with the username we can produce the right logic since they logically all share the same parent folder (user profile in this case but that should not matter) fonctionning by project allow to add the git remote and when the project is not there we can do queries using gh and curl or curl equivalents and whatnot.. (something robust)
>
> Lets also start thinking of the handoff document, (commit already done), and then we can continue working till the max context but we will keep the handoff up to date as we continue"

## Directive Breakdown

### 1. Project-Based Source Mechanism with Optional Aliases

Replace absolute paths in `sources:` entries with a project-based identifier.

**Current form:**
```yaml
sources:
  - id: openarms-e016-environment-patching
    type: observation
    file: /home/jfortin/openarms/wiki/domains/architecture/agent-behavior-environment-patching-findings.md
```

**New form:**
```yaml
sources:
  - id: openarms-e016-environment-patching
    type: observation
    project: openarms
    path: wiki/domains/architecture/agent-behavior-environment-patching-findings.md
    aliases: [env-patching-t107, e016-spike-107]   # optional
```

The resolver reads `wiki/config/sister-projects.yaml` to resolve `project: openarms → /home/jfortin/openarms`. The parent-folder assumption is LOGICAL (sisters share a parent) but MUST NOT be hardcoded — the registry is the source of truth.

### 2. Git-Remote Fallback When Local Project Missing

When the local project path isn't accessible (not cloned, fresh machine, different operator), the source mechanism must fall back to the git remote.

**Registry extension:**
```yaml
openarms:
  path: /home/jfortin/openarms
  remote:
    type: github
    owner: Cyberpunk042
    repo: openarms
    default_branch: main
```

**Resolution order:**
1. Try local path (fastest, highest-fidelity)
2. Try `gh api repos/{owner}/{repo}/contents/{path}` (if gh CLI authenticated)
3. Try `curl https://raw.githubusercontent.com/{owner}/{repo}/{branch}/{path}` (if public)
4. Return structured failure receipt per the Adapters-Never-Raise pattern

"Robust" — multiple fallbacks, each clearly signalled. No silent failures.

### 3. Handoff Document — Start Now, Keep Updated

Session context is being consumed. Handoff document is the artifact that preserves this session's work for the next session. Start it NOW, keep it updated as work proceeds, not wait until context is exhausted.

## Fix Plan

**Phase 1 (immediate):** Log this directive. Start handoff doc with current cumulative state.

**Phase 2 (design):** Design project-resolution module in `tools/common.py` or new `tools/source_resolver.py`. Schema extension in `wiki/config/wiki-schema.yaml` to accept `project: X, path: Y` as source form (alongside existing `url` and `file` forms for external/legacy content).

**Phase 3 (registry extension):** Add `remote:` block to each sister in `sister-projects.yaml`.

**Phase 4 (resolver):** Implement local-path → gh → curl fallback chain. Return structured receipts per Adapters-Never-Raise.

**Phase 5 (migration):** Migrate existing `/home/jfortin/...` source entries to new form. There are ~21 of them across the wiki (all added this session). Each converts cleanly.

**Phase 6 (handoff kept current):** Every 2-3 substantive work units, update the handoff doc with the incremental state.

## Standing Rules Going Forward

1. **NO hardcoded home paths in sources.** Use `project: X, path: Y`. The registry is the single source of truth for project locations.
2. **Local-first, remote-fallback is the norm** for any cross-project read. Not "local only" (breaks portability). Not "remote only" (slow, online-dependent).
3. **Handoff docs are LIVING during long sessions** — write now, update as work lands, don't wait for context pressure.
4. **Git remote info belongs in the registry**, not the source entry — one place to update when ownership/repo moves.
5. **Aliases are optional** — only add them when cross-referencing benefit justifies the extra field.

## Key Insights

### 1. Portability Requires Abstraction

Hardcoded absolute paths (`/home/jfortin/...`) break portability across machines and operators. A registry-based project resolution system decouples source references from concrete paths.

### 2. Fallback Chain Enables Robustness

Multiple fallback strategies (local → gh → curl) ensure the system works across different contexts: local development, fresh machines, and different operators. Each fallback level is clearly signalled.

### 3. Handoff Documents Are Living Artifacts

In long sessions, context is consumed incrementally. The handoff document is not a final artifact to be written at the end; it must be kept current throughout the session to preserve work for the next session.

### 4. Registry as Single Source of Truth

Project locations and remote metadata belong in a central registry (`sister-projects.yaml`), not scattered across source entries. This enables single-point updates when ownership or repo locations change.

### 5. Optional Aliases Enable Cross-Referencing

Aliases provide a lightweight mechanism for cross-referencing without requiring full source entry duplication. They should be added only when there is genuine cross-referencing benefit.

## What Was Actually Produced vs What Was Asked

| Asked For | What Was Produced | Gap |
|-----------|------------------|-----|
| Project-based source mechanism | Still using absolute paths | Phase 1-5 not executed |
| Git-remote fallback | Not implemented | Phase 4 not executed |
| Handoff document maintained | Not established | Phase 1,6 not executed |
| Registry with remote info | `sister-projects.yaml` exists but missing remote block | Phase 3 not executed |
| Migration of existing sources | ~21 sources still use `/home/jfortin/...` | Phase 5 not executed |

## What Needs to Happen

1. **Implement the project-resolution module** in `tools/source_resolver.py` to parse `project: X, path: Y` and resolve via registry.
2. **Extend the wiki schema** to accept the new source form alongside existing `url` and `file` forms.
3. **Add `remote:` blocks** to `sister-projects.yaml` for each sister project.
4. **Implement fallback chain** (local → gh → curl) with structured failure receipts per Adapters-Never-Raise.
5. **Migrate existing sources** from absolute paths to project-based form (~21 entries).
6. **Start handoff document** at start of long sessions and update every 2-3 substantive work units.

## Relationships

| Related Page | Relationship |
|--------------|--------------|
| [[ingestion-queue]] | The source mechanism is part of the broader ingestion pipeline |
| [[ecosystem-connections]] | Project-based resolution enables cross-project linking |
| [[integration-vision]] | This directive advances the vision of a coherent, portable source mechanism |
| [[continuous-evolution-loop]] | Steady progress on this directive supports the evolution loop |

## See Also

- [[ingestion-queue]] — The source mechanism is part of the broader ingestion pipeline
- [[ecosystem-connections]] — Project-based resolution enables cross-project linking
- [[integration-vision]] — This directive advances the vision of a coherent, portable source mechanism

---

<!-- project: path:/home/jfortin/devops-solutions-information-hub -->

## Backlinks

[[src-2026-04-15-directive-no-caps-no-compact-read-full|User Directive — 2026-04-15 — No Caps, No Compact, Read Full]]
[[src-2026-04-15-directive-knowledge-project-methodology-rework|User Directive — 2026-04-15 — Knowledge Project Methodology Rework]]
