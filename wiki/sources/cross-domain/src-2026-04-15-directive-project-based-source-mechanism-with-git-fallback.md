---
title: "Synthesis — Operator Directive (2026-04-15): Project-Based Source Mechanism with Git-Remote Fallback — the Directive That Forged the project+path Source Form and tools/source_resolver.py"
aliases:
  - "Synthesis — Project-Based Source Mechanism Directive"
  - "Source-Mechanism Directive (2026-04-15)"
type: source-synthesis
domain: cross-domain
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-19
updated: 2026-12-19
sources:
  - id: directive-2026-04-15-project-based-source-mechanism
    type: directive
    file: raw/notes/2026-04-15-directive-project-based-source-mechanism-with-git-fallback.md
    title: "Operator directive — project-based source mechanism with git-remote fallback (2026-04-15)"
    description: "Verbatim operator directive from mid-session 2026-04-15 (after ~10 rounds of 'continue' that produced 3 new patterns, drift fixes across multiple spine models, a no-caps lint, and 21 cross-sister live-path citations): replace absolute /home/jfortin/... paths in sources: entries with a project-based identifier (project + optional path + optional aliases), resolved through wiki/config/sister-projects.yaml, with a git-remote fallback chain (local path → gh api → raw.githubusercontent curl) when the local project is missing. Also mandates starting the session handoff document NOW and keeping it living-updated."
    ingested: 2026-04-15
tags:
  - operator-directive
  - source-mechanism
  - project-based-sources
  - git-remote-fallback
  - portability
  - sister-projects
  - source-resolver
  - handoff-mandate
  - second-brain
  - source-synthesis
relationships:
  - verb: IMPLEMENTS
    targets:
      - "[[second-brain-integration-chain|Second Brain Integration Chain]]"
  - verb: ENABLES
    targets:
      - "[[src-openarms-first-consumer-integration-feedback-2026-04-16|Synthesis — OpenArms First Consumer Integration Feedback — Three OFV Rounds That Forged the Second-Brain Adoption Chain]]"
  - verb: RELATES TO
    targets:
      - "[[src-2026-05-08-pain-points-inventory-master-aggregate|Synthesis — Master Pain-Points Inventory (2026-05-08)]]"
---

# Synthesis — Operator Directive (2026-04-15): Project-Based Source Mechanism with Git-Remote Fallback

## Summary

This raw note captures a verbatim operator directive from mid-session 2026-04-15 — delivered after ~10 rounds of "continue" during which the session had produced 3 new patterns, drift fixes across multiple spine models, a no-caps lint, and 21 cross-sister live-path citations. The operator flagged that the wiki's source mechanism (absolute paths with `/home/jfortin/...`) was **not portable** and directed a restructure with three parts:

1. **Project-based sources with optional aliases.** `sources:` entries stop hardcoding home paths and instead declare `project: <name>` + `path: <relative>` (+ optional `aliases:`), resolved through a registry (`wiki/config/sister-projects.yaml`) that is the single source of truth for where projects live. The "sisters share a parent folder" assumption is kept as **logical, never hardcoded**.
2. **Git-remote fallback when the local project is missing.** The registry carries a `remote:` block per sister (type/owner/repo/default_branch). Resolution order: local path → `gh api repos/{owner}/{repo}/contents/{path}` → `curl https://raw.githubusercontent.com/...` → structured failure receipt per the Adapters-Never-Raise pattern. "Robust" — multiple fallbacks, each clearly signalled, **no silent failures**.
3. **Handoff documents are living artifacts.** Start the handoff doc NOW at session start and update it every 2-3 substantive work units — do not wait for context pressure.

The directive was fully implemented in the same session arc: `tools/source_resolver.py` (three-backend fallback chain), the `sister-projects.yaml` registry (with `~/` home-expansion path convention), the project+path source form whitelisted in `wiki/config/wiki-schema.yaml` (with `source_project_companion_field: path` and a validator error for project-without-path), and a deprecation warning for legacy absolute-path `file:` entries. The schema's own comments mark it "Verified 2026-04-15."

## Key Insights

### 1. Portability is an architectural property of the knowledge base, not a nicety

The 21 citations added that session were each correct in isolation and collectively broken as a mechanism: they encoded one operator's home directory into the wiki's frontmatter. A fresh machine, a different operator, or a sister project that is not cloned would silently break every reference. The directive's core insight is that **cross-project reads are a resolution problem**, and resolution belongs in a registry + resolver, not in 100+ hand-written paths.

### 2. Local-first, remote-fallback is the norm — not "local only," not "remote only"

The directive explicitly rejects both extremes: local-only breaks portability; remote-only is slow and online-dependent. The fallback chain (LOCAL → GH_API → RAW → structured failure receipt) keeps the fastest, highest-fidelity path first while guaranteeing the reference survives on any machine. Every backend's outcome is signalled — the Adapters-Never-Raise pattern means a resolution failure is a receipt, never an exception and never a silent empty.

### 3. The registry owns location; source entries own meaning

`git remote` info (owner, repo, branch) lives in the registry, not in source entries — so when ownership or a repo moves, one place updates. Aliases are optional and added only when cross-referencing benefit justifies the extra field. This separation is what makes the mechanism maintainable rather than just shorter.

### 4. Handoff discipline is part of the same directive

The third verbatim instruction — "Lets also start thinking of the handoff document... we will keep the handoff up to date as we continue" — establishes handoff docs as **living during long sessions**: write now, update as work lands, don't wait for context exhaustion. The note's six-phase fix plan (log → design resolver → extend registry → implement fallback chain → migrate the ~21 absolute-path entries → keep handoff current) closes with this as a standing rule, not an afterthought.

### 5. Standing rules distilled (from the note's own distillation)

- **NO hardcoded home paths in sources.** Use `project: X, path: Y`; the registry is the single source of truth.
- **Local-first, remote-fallback** for any cross-project read.
- **Handoff docs are living** during long sessions.
- **Git remote info belongs in the registry**, not the source entry.
- **Aliases are optional** — only when they earn their keep.

### 6. The implementation landed and is verifiable in-repo

Three artifacts prove the directive was executed, not just logged: `tools/source_resolver.py` (whose module docstring quotes this directive verbatim and documents the three backends), `wiki/config/sister-projects.yaml` (registry with `~/`-expansion paths, `remote:` blocks, and per-sister wiki layouts), and `wiki/config/wiki-schema.yaml` (project+path form documented in `source_needs_one_of` / `source_project_companion_field`, plus the validator's `source_project_missing_path` error and `source_file_absolute_path_deprecated` warning). This is a rare case where a raw directive note, its implementation, and its enforcement all carry the same date stamp.

## Open Questions

> [!question] Migration completeness
> The fix plan estimated ~21 absolute-path source entries to migrate (all added in the 2026-04-15 session). The validator now warns on any remaining `/home/`-prefixed `file:` entries — whether the migration reached 100% is not asserted in the note and should be checked against current validator output before claiming closure.

> [!question] Fallback-chain fidelity on private repos
> The GH_API backend requires an authenticated `gh` CLI; the RAW backend requires a public repo. For private sisters on a machine without auth, the structured failure receipt is the only outcome — the note does not discuss caching or last-known-good resolution for that case.

## Relationships

- **IMPLEMENTS** [[second-brain-integration-chain|Second Brain Integration Chain]] — the source mechanism is the portability layer under the chain's cross-project citation steps; project+path sources are how the chain references sister-project artifacts.
- **ENABLES** [[src-openarms-first-consumer-integration-feedback-2026-04-16|Synthesis — OpenArms First Consumer Integration Feedback]] — the next-day integration session depends on cross-project source resolution (OpenArms artifacts cited from this wiki); the resolver is what makes those citations survive machine changes.
- **RELATES TO** [[src-2026-05-08-pain-points-inventory-master-aggregate|Synthesis — Master Pain-Points Inventory (2026-05-08)]] — portability failures of hand-written absolute paths are exactly the class of systemic bug the pain-point clusters track.

---

*Synthesized 2026-12-19 from `raw/notes/2026-04-15-directive-project-based-source-mechanism-with-git-fallback.md` (100 lines, read in full; implementation cross-checked in `tools/source_resolver.py`, `wiki/config/sister-projects.yaml`, `wiki/config/wiki-schema.yaml`). Source-synthesis only — no maturity promotion; lesson/pattern promotion decisions belong to human review.*