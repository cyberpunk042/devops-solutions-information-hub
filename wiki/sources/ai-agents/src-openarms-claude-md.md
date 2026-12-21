---
title: "Synthesis — OpenArms CLAUDE.md — Duplicate Capture Confirming the Canonical AGENTS.md Contract (Delta = 2 Lines)"
aliases:
  - "Synthesis — OpenArms CLAUDE.md Repository Guidelines"
  - "OpenArms CLAUDE.md Source Synthesis"
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-19
updated: 2026-12-19
sources:
  - id: openarms-claude-md
    type: documentation
    url: https://github.com/openarms/openarms
    file: raw/articles/openarms-claude.md
    description: "OpenArms repo-root CLAUDE.md (293 lines, captured 2026-04-08 from /home/jfortin/openarms/CLAUDE.md). Verified via diff to be a line-for-line duplicate of the repo-root AGENTS.md capture (raw/articles/openarms-agents.md) except for the title and Source lines — direct evidence that the CLAUDE.md symlink convention (every AGENTS.md ships with a CLAUDE.md pointing at it) holds in the OpenArms repo. Content is the same operating contract: project structure, architecture boundaries (plugin SDK, channels, providers, gateway protocol), Mintlify docs conventions, verification-gate vocabulary, coding style, testing guardrails, multi-agent safety, and platform ops."
    author: openarms maintainers
    published: 2026-04-08
    ingested: 2026-04-08
tags:
  - openarms
  - claude-md
  - agents-md
  - agent-configuration
  - duplicate-capture
  - symlink-convention
  - progressive-disclosure
relationships:
  - verb: RELATES TO
    targets:
      - "OpenArms — Personal AI Assistant Across 25+ Channels"
      - "OpenArms Methodology — Staged Development, Auto-Loop, and LLM Wiki as Task Queue"
      - "Concept — The Declarative Agent Programming Spectrum"
  - verb: DUPLICATES
    targets:
      - "Synthesis — OpenArms AGENTS.md — Repository Guidelines as Agent Operating Contract: Architecture Boundaries, Verification Gates, Multi-Agent Safety, and Platform Ops"
  - verb: REINFORCES
    targets:
      - "CLAUDE.md Structural Patterns for Agent Compliance"
---

# Synthesis — OpenArms CLAUDE.md — Duplicate Capture Confirming the Canonical AGENTS.md Contract

## Summary

This raw capture is the OpenArms repo-root `CLAUDE.md` (293 lines, ingested 2026-04-08 from `/home/jfortin/openarms/CLAUDE.md`). Before synthesizing it as a new page, the file was diffed against the already-synthesized companion capture `raw/articles/openarms-agents.md`: **the two files are identical except for line 1 (the title, `# openarms — CLAUDE.md` vs `# openarms — AGENTS.md`) and line 3 (the Source path)**. The content — project structure and module organization, the architecture-boundary rules (plugin SDK as the only public cross-package contract, channel/provider/gateway-protocol boundaries), Mintlify docs and zh-CN i18n pipelines, the tiered verification-gate vocabulary (local dev gate / landing gate / CI gate, Default vs Fast-commit modes), coding-style rules, Vitest testing guardrails, the multi-agent git-safety block, and platform ops runbooks (exe.dev VM, macOS menubar gateway, iOS/Android device checks) — is fully covered by the existing synthesis page [[src-openarms-agents-md|Synthesis — OpenArms AGENTS.md — Repository Guidelines as Agent Operating Contract]]. A second full synthesis would be >95% concept overlap, which the wiki-agent quality gates forbid; the right action is a thin provenance page, not a duplicate deep page.

> [!info] Reference Card
>
> | Property | Value |
> |---|---|
> | Artifact | Repo-root `CLAUDE.md` (captured as a regular file; the repo's own rule mandates `AGENTS.md` files ship with a `CLAUDE.md` symlink) |
> | Length | 293 lines — same as the AGENTS.md capture |
> | Diff vs `openarms-agents.md` | 2 lines (title + Source path); body byte-identical |
> | Canonical synthesis | [[src-openarms-agents-md\|src-openarms-agents-md.md]] |
> | Verification | `diff raw/articles/openarms-claude.md raw/articles/openarms-agents.md` (run 2026-12-19, this synthesis) |

## Key Insights

### 1. The duplicate is itself evidence of the symlink convention working

The OpenArms contract states: "When adding a new `AGENTS.md` anywhere in the repo, also add a `CLAUDE.md` symlink pointing to it." The captured `CLAUDE.md` resolving to content identical to `AGENTS.md` is exactly the expected behavior of that rule — tooling that reads `CLAUDE.md` (Claude Code) and tooling that reads `AGENTS.md` (tool-agnostic agents) get the same operating contract from one source of truth. For the hub's own dual-file layout (CLAUDE.md as the "Claude Code delta" over a shared AGENTS.md), this is the opposite pattern worth noting: OpenArms makes the delta file a symlink to the canonical file rather than maintaining two divergent documents.

> [!tip] Most transferable idea: keep one canonical brain file and make per-tool entry points symlinks (or generated pointers) to it — never hand-maintain two copies of the same operating contract. Divergence between `CLAUDE.md` and `AGENTS.md` is a latent bug class; OpenArms designs it out.

### 2. Capture-hygiene lesson for the hub

Both files were ingested as separate raw sources on the same day, and only one got a synthesis page — leaving `raw/articles/openarms-claude.md` listed as "unsynthesized" in pipeline diffs and tempting future runs into a duplicate page. This synthesis closes that gap at minimal cost and records the dedup decision, so a future run checking raw-vs-wiki coverage sees a synthesis for both captures. The `sources.file` provenance field on this page points at the CLAUDE.md capture, so coverage tooling keyed on frontmatter `file:` references will match it.

## Relationships

- DUPLICATES [[src-openarms-agents-md|Synthesis — OpenArms AGENTS.md — Repository Guidelines as Agent Operating Contract: Architecture Boundaries, Verification Gates, Multi-Agent Safety, and Platform Ops]] — same 293-line contract, verified byte-identical apart from title/Source lines; that page carries the full synthesis.
- RELATES TO [[src-openarms-readme|OpenArms — Personal AI Assistant Across 25+ Channels]] — the product surface this developer contract governs.
- RELATES TO [[src-openarms-methodology-scan|OpenArms Methodology — Staged Development, Auto-Loop, and LLM Wiki as Task Queue]] — methodology layer vs repo-engineering layer.
- RELATES TO [[declarative-agent-programming-spectrum-five-layers-spec-skill-context-hook-harness-unified-and-integration-matrix-across-tools|Concept — The Declarative Agent Programming Spectrum]] — Layer-0 Agents Brain Files artifact.
- REINFORCES [[claude-md-structural-patterns|CLAUDE.md Structural Patterns for Agent Compliance]] — the single-canonical-file + symlink pattern is the structural answer to multi-tool context divergence.

## Open Questions

> [!question] Should the hub dedupe identical raw captures at ingest time? (Requires: a pipeline lint/`pipeline gaps` rule)
> Two identical-content files (different titles) were ingested as separate sources. A content-hash duplicate check during ingest (or in `pipeline gaps`) would flag byte-identical captures automatically instead of relying on a synthesis-time diff.