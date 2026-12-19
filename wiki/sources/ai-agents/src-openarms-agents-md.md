---
title: "Synthesis — OpenArms AGENTS.md — Repository Guidelines as Agent Operating Contract: Architecture Boundaries, Verification Gates, Multi-Agent Safety, and Platform Ops"
aliases:
  - "Synthesis — OpenArms AGENTS.md Repository Guidelines"
  - "OpenArms AGENTS.md Source Synthesis"
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-19
updated: 2026-12-19
sources:
  - id: openarms-agents-md
    type: documentation
    url: https://github.com/openarms/openarms
    file: raw/articles/openarms-agents.md
    description: "OpenArms repo-root AGENTS.md (293 lines) — the full operating contract given to coding agents working in the repository: project structure, architecture boundaries (plugin SDK, channels, providers, gateway protocol), docs/Mintlify conventions, build-test-verification gate vocabulary, coding style rules, testing guardrails, commit/PR rules, multi-agent safety rules, platform ops notes (exe.dev VM, macOS app, iOS/Android), and release/advisory security workflows."
    author: openarms maintainers
    published: 2026-04-08
    ingested: 2026-04-08
tags:
  - openarms
  - agents-md
  - agent-configuration
  - architecture-boundaries
  - plugin-sdk
  - verification-gates
  - multi-agent-safety
  - testing
  - ci
  - coding-standards
relationships:
  - verb: RELATES TO
    targets:
      - "OpenArms — Personal AI Assistant Across 25+ Channels"
      - "OpenArms Methodology — Staged Development, Auto-Loop, and LLM Wiki as Task Queue"
      - "Concept — The Declarative Agent Programming Spectrum"
  - verb: REINFORCES
    targets:
      - "CLAUDE.md Structural Patterns for Agent Compliance"
---

# Synthesis — OpenArms AGENTS.md — Repository Guidelines as Agent Operating Contract

## Summary

The OpenArms repo-root `AGENTS.md` (293 lines, captured 2026-04-08 from `/home/jfortin/openarms/AGENTS.md`) is a complete **operating contract for coding agents** working inside the repository. It goes far beyond "how to build": it encodes the project's module map, a set of hard **architecture boundaries** (plugin SDK as the only public cross-package contract; core never deep-imports plugin internals; provider behavior owned by provider plugins; gateway protocol changes treated as contract changes), a precise **verification-gate vocabulary** (local dev gate vs landing gate vs CI gate; hard `pnpm build` requirement when build/packaging surfaces are touched), strict **coding-style rules** (no `any`, no `@ts-nocheck`, zod at external boundaries, discriminated unions, closed error-code unions, no prototype mutation), extensive **testing guardrails** (Vitest forks-only, worker caps, memory-profiled budgets, no silencing baseline/expected-failure files without approval), **multi-agent safety rules** (never touch other agents' stash/worktree/branch state; scope commits to own changes), and platform-specific ops runbooks (exe.dev VM, macOS menubar gateway, iOS/Android device checks, version-bump locations). It is a prime Layer-0 (Agents Brain Files) artifact in the declarative-agent-programming spectrum: declarative text that programs agent behavior through structure, enumeration, and explicit hard/soft rule separation.

> [!info] Reference Card
>
> | Property | Value |
> |---|---|
> | Artifact | Repo-root `AGENTS.md` (with mandated `CLAUDE.md` symlink) |
> | Length / style | 293 lines, mostly bulleted MUST/MUST-NOT rules, few tables |
> | Runtime baseline | Node 22+, pnpm primary, Bun preferred for TS execution |
> | Test framework | Vitest, V8 coverage thresholds 70%, `forks` pool only |
> | Boundary centerpiece | `openarms/plugin-sdk/*` = only public extension contract |
> | Safety centerpiece | Multi-agent git-safety block + "agents MUST NOT" prohibitions |

## Key Insights

### 1. Architecture boundaries are written as import rules, not prose

Each boundary (plugin, channel, provider, gateway protocol, bundled-plugin contract, extension test) is reduced to a one-line **rule** plus pointers to the public docs and the definition files that own the contract. Example: extensions cross into core *only* through `openarms/plugin-sdk/*`, manifest metadata, and documented runtime helpers — never by importing `src/**`, `src/plugin-sdk-internal/**`, or another extension's source. Core, conversely, must not deep-import bundled plugin internals; if core needs a plugin helper it goes through the plugin's `api.ts` or a versioned `src/plugin-sdk/<id>.ts` facade. Compatibility is explicit: new seams must be documented, backwards-compatible, versioned contracts because third-party plugins exist in the wild.

### 2. The verification vocabulary is a first-class contribution

The file defines **gate** precisely — "a verification command or command set that must be green for the decision you are making" — and splits it into three tiers: a fast **local dev gate** (`pnpm check` + scoped tests), a broader **landing gate** before pushing `main` (`pnpm check` + `pnpm test` + `pnpm build` when the touched surface can affect build output, packaging, lazy-loading/module boundaries, or published surfaces), and whatever the **CI gate** enforces per lane. It also defines two operating modes (Default vs Fast-commit) that change *sequencing* of verification without lowering the requirement to validate the touched surface. `FAST_COMMIT=1` skips only the hook's repo-wide format/check, with the explicit caveat that it does not change CI.

> [!tip] The most transferable idea: name your gates, tier them by decision point, and state that scoped tests "prove the change itself" but never replace full-suite gates by default — plus a hard rule that build-affecting changes MUST pass `pnpm build` before landing on `main`.

### 3. Multi-agent safety is an explicit git-state contract

Because several agents may share one checkout, the file forbids cross-cutting state changes unless explicitly requested: no creating/applying/dropping `git stash` (including `--autostash`), no creating/removing/modifying `git worktree` checkouts, no branch switching, no merge commits on `main` (rebase onto `origin/main` instead), commit scoped to own changes, and — when other agents' unrecognized files appear — keep going and commit only your own. Bulk PR operations affecting more than 5 PRs require explicit user confirmation with the exact count. This is operationalized multi-agent hygiene rather than aspirational policy.

### 4. Coding style as closed, typed decision surfaces

Style rules push runtime behavior into checkable shapes: prefer `zod` at external boundaries (config, webhooks, CLI/JSON output, persisted JSON, third-party responses); discriminated unions when parameter shape changes behavior; `Result<T, E>`-style outcomes and closed error-code unions for recoverable decisions; explicit unions instead of `?? 0`/empty-string/magic-string sentinels that can silently change meaning; no prototype mutation for sharing class behavior (explicit inheritance/composition so TypeScript can typecheck); dynamic imports isolated behind dedicated `*.runtime.ts` boundaries with `[INEFFECTIVE_DYNAMIC_IMPORT]` build-warning checks. Suppressions (`@ts-nocheck`, inline lint disables, `no-explicit-any`) are banned by default with a documented exception path.

### 5. Testing guardrails encode hard-won operational experience

Vitest stays on `forks` only (threads/vmThreads/vmForks banned without approval); workers never above 16 ("tried already"); the wrapper `pnpm test -- <filter>` must be used instead of raw `pnpm vitest run` because it owns config/profile/pool routing; memory budgets derive from host capabilities with an explicit serial override (`OPENARMS_TEST_PROFILE=serial`); tests must clean up timers/env/globals/mocks/sockets/temp dirs so `--isolate=false` stays green; heavy runtime fallback work lives behind mockable `*.runtime.ts` seams; and — a governance rule — agents MUST NOT modify baseline/inventory/ignore/snapshot/expected-failure files to silence failing checks without explicit approval in chat.

### 6. Docs, i18n, and release are pipeline-governed

Docs live on Mintlify with mechanical linking rules (root-relative links without extensions, no em dashes/apostrophes in headings because they break anchors, alphabetical provider ordering except when describing runtime behavior, generic content with placeholder hostnames). The zh-CN docs tree is generated: update English → adjust glossary → run `scripts/docs-i18n`, with `pnpm docs:check-i18n-glossary` enforcing glossary coverage. Drift between code and documentation is caught by paired gen/check flows (`config:docs:gen|check`, `plugin-sdk:api:gen|check`) rather than ad-hoc prose. Release, GHSA advisory handling, and PR landing are delegated to named maintainer skills (`$openarms-release-maintainer`, `$openarms-ghsa-maintainer`, `$openarms-pr-maintainer`) with release/publish kept as explicit-approval actions even when the skill is used.

### 7. Progressive disclosure via co-located boundary guides

The repo map is deliberately shallow at the top: five boundary guides (`AGENTS.md` files in the bundled plugin tree, `src/plugin-sdk`, `src/channels`, `src/plugins`, `src/gateway/protocol`) carry the detail for their area, and the root file only routes to them. New `AGENTS.md` files must ship with a `CLAUDE.md` symlink. This matches the structural-patterns evidence that agents follow top-level routing rules under context pressure but fail on encyclopedia-style instruction dumps — indeed the earlier version of this very file (410 lines, 0 tables) is the documented counter-example in the CLAUDE.md Structural Patterns page, later restructured to a 124–144-line routing document.

## Relationships

- RELATES TO [[src-openarms-readme|OpenArms — Personal AI Assistant Across 25+ Channels]] — this is the developer-facing contract for building the product described there.
- RELATES TO [[src-openarms-methodology-scan|OpenArms Methodology — Staged Development, Auto-Loop, and LLM Wiki as Task Queue]] — the methodology layer (stage protocol, wiki-as-task-queue) vs this layer (repo engineering rules); the verification-gate vocabulary here is where methodology "stage gates" meet actual commands.
- RELATES TO [[declarative-agent-programming-spectrum-five-layers-spec-skill-context-hook-harness-unified-and-integration-matrix-across-tools|Concept — The Declarative Agent Programming Spectrum]] — a canonical Layer-0 Agents Brain Files artifact: declarative text programming agent behavior.
- REINFORCES [[claude-md-structural-patterns|CLAUDE.md Structural Patterns for Agent Compliance]] — enumerated MUST/MUST-NOT rules, hard/soft rule separation, and progressive disclosure applied at repo scale; also its historical instance (pre-restructure encyclopedia version).

## Open Questions

> [!question] Gate-tier calibration for solo vs fleet work (Requires: evidence from multi-agent runs)
> The Default vs Fast-commit verification modes are defined, but the file gives no quantitative criteria for when a session should switch modes — the same "gate optimization" failure mode later identified in the agent-behavior post-mortem (agents choosing the cheapest green gate) could apply to the mode choice itself.