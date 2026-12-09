---
title: "Source — OpenArms AGENTS.md — Repository Guidelines and Architecture"
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
maturity: seed
created: 2026-12-07
updated: 2026-12-07
sources:
  - id: openarms-agents
    type: documentation
    url: /home/jfortin/openarms/AGENTS.md
    author: openarms
    note: OpenArms repository guidelines, architecture boundaries, and development practices
tags:
  - openarms
  - repository-guidelines
  - architecture-boundaries
  - plugin-system
  - typescript
  - testing-guidelines
  - commit-pr-guidelines
  - security
  - cli
  - multi-agent-safety
---

# Source — OpenArms AGENTS.md — Repository Guidelines and Architecture

## Summary

OpenArms is a personal AI assistant designed to run real tasks on real computers with strong security, multi-platform support, and privacy. This `AGENTS.md` file defines the repository guidelines, project structure, architecture boundaries, development commands, coding standards, and safety practices for contributors and AI agents working on the codebase. Key patterns include strict plugin boundaries via the Plugin SDK, progressive disclosure through local boundary guides, and multi-agent safety guardrails to prevent state collisions.

## Key Insights

### 1. Plugin SDK as Public Boundary Contract

The Plugin SDK (`src/plugin-sdk/*`) is the **only** public cross-package contract. Extensions must cross into core only through `openarms/plugin-sdk/*`, manifest metadata, and documented runtime helpers. This prevents deep-importing core internals from extensions and ensures backwards-compatible seam evolution. The SDK includes entry points (`plugin-entry.ts`, `provider-entry.ts`, `channel-contract.ts`) that define typed hooks for each extension type.

### 2. Progressive Disclosure via Local Boundary Guides

The repo uses local boundary guides for progressive disclosure:
- bundled-plugin-tree `AGENTS.md`
- `src/plugin-sdk/AGENTS.md`
- `src/channels/AGENTS.md`
- `src/plugins/AGENTS.md`
- `src/gateway/protocol/AGENTS.md`

Each guide explains the scope, public surface, and definition files for that boundary. This keeps the main `AGENTS.md` concise while providing deep context when needed.

### 3. Multi-Agent Safety via Explicit Conventions

When multiple agents work on the same repo, explicit safety conventions prevent collisions:
- No implicit `git stash` creation or removal
- `git pull --rebase` only on explicit "push" instruction
- Scope commits to your changes only
- Group related changes in single commits when possible
- Report only your edits; note other files present only if relevant

These rules prevent cross-agent state corruption in shared worktrees.

### 4. Verification Gates with Clear Definitions

The repo defines precise terminology for verification:
- **Gate** = verification command or command set that must be green
- **Local dev gate** = fast default loop, usually `pnpm check`
- **Landing gate** = broader bar before pushing `main`, usually `pnpm check`, `pnpm test`, `pnpm build`
- **CI gate** = whatever the relevant workflow enforces

This enables operators to choose appropriate verification scope without compromising quality.

### 5. Strict TypeScript Typing Rules

The repo enforces strict typing practices:
- Never add `@ts-nocheck` or inline lint suppressions by default
- Do not disable `no-explicit-any`; prefer real types, `unknown`, or narrow adapters
- Prefer discriminated unions when parameter shape changes runtime behavior
- Prefer `Result<T, E>`-style outcomes for recoverable runtime decisions
- Avoid magic strings for branching; use closed code unions instead

### 6. Test Performance Guardrails

Tests must be fast and isolated:
- Use per-instance stubs over prototype mutation
- Avoid `vi.resetModules()` in `beforeEach` loops for heavy modules
- Keep expensive runtime work behind dedicated `*.runtime.ts` boundaries
- Do not eagerly load heavy modules at module top level if functions can import on demand
- Keep Vitest on `forks` only; do not introduce other pool modes

### 7. Release and Changelog Discipline

Release workflows are explicit and guarded:
- Use `$openarms-release-maintainer` skill for release naming and version coordination
- Changelog: user-facing changes only; no internal/meta notes
- Changelog placement: append new entries to end of target section
- Changelog attribution: use at most one contributor mention per line
- Pure test additions/fixes generally do not need changelog entries unless they alter user-facing behavior

## Project Structure

| Package | Responsibility |
|---------|---------------|
| `src/` | CLI wiring, commands, web provider, infra, media pipeline |
| `src/cli` | CLI command implementations |
| `src/commands` | Command definitions and handlers |
| `src/provider-web.ts` | Web provider implementation |
| `src/infra` | Infrastructure code |
| `src/media` | Media pipeline |
| `tests/` | Colocated `*.test.ts` |
| `docs/` | Images, queue, Pi config; built output in `dist/` |
| `.agents/skills/` | Agent skills for specific workflows (e.g., `openarms-release-maintainer`, `openarms-pr-maintainer`) |

## Architecture Boundaries

### Plugin/Extension Boundary
- Public docs: `docs/plugins/building-plugins.md`, `docs/plugins/architecture.md`, `docs/plugins/sdk-overview.md`, `docs/plugins/sdk-entrypoints.md`, `docs/plugins/sdk-runtime.md`, `docs/plugins/manifest.md`, `docs/plugins/sdk-channel-plugins.md`, `docs/plugins/sdk-provider-plugins.md`
- Definition files: `src/plugin-sdk/plugin-entry.ts`, `src/plugin-sdk/core.ts`, `src/plugin-sdk/provider-entry.ts`, `src/plugin-sdk/channel-contract.ts`, `scripts/lib/plugin-sdk-entrypoints.json`, `package.json`
- Rule: Extensions must cross into core only through `openarms/plugin-sdk/*`, manifest metadata, and documented runtime helpers. Do not import `src/**` from extension production code.

### Channel Boundary
- Public docs: `docs/plugins/sdk-channel-plugins.md`, `docs/plugins/architecture.md`
- Definition files: `src/channels/plugins/types.plugin.ts`, `src/channels/plugins/types.core.ts`, `src/channels/plugins/types.adapters.ts`, `src/plugin-sdk/core.ts`, `src/plugin-sdk/channel-contract.ts`
- Rule: `src/channels/**` is core implementation. If plugin authors need a new seam, add it to the Plugin SDK instead of telling them to import channel internals.

### Provider/Model Boundary
- Public docs: `docs/plugins/sdk-provider-plugins.md`, `docs/concepts/model-providers.md`, `docs/plugins/architecture.md`
- Definition files: `src/plugins/types.ts`, `src/plugin-sdk/provider-entry.ts`, `src/plugin-sdk/provider-auth.ts`, `src/plugin-sdk/provider-catalog-shared.ts`, `src/plugin-sdk/provider-model-shared.ts`
- Rule: Core owns the generic inference loop; provider plugins own provider-specific behavior through registration and typed hooks.

### Gateway Protocol Boundary
- Public docs: `docs/gateway/protocol.md`, `docs/gateway/bridge-protocol.md`, `docs/concepts/architecture.md`
- Definition files: `src/gateway/protocol/schema.ts`, `src/gateway/protocol/schema/*.ts`, `src/gateway/protocol/index.ts`
- Rule: Protocol changes are contract changes. Prefer additive evolution; incompatible changes require explicit versioning, docs, and client/codegen follow-through.

## Build, Test, and Development Commands

| Command | Purpose |
|---------|---------|
| `pnpm install` | Install dependencies (preferred PM from lockfile/README) |
| `bun <file.ts>` / `bunx <tool>` | TypeScript execution (scripts, dev, tests) |
| `pnpm build` | Type-check and build |
| `pnpm tsgo` | TypeScript checks |
| `pnpm check` | Lint/format/check (local dev gate) |
| `pnpm format` | Format check (oxfmt --check) |
| `pnpm format:fix` | Format fix (oxfmt --write) |
| `pnpm test` | Run tests (Vitest) |
| `pnpm test:coverage` | Run tests with coverage |
| `pnpm test:live` | Live tests (real keys) |
| `pnpm test:docker:live-models` | Docker live model tests |
| `pnpm test:docker:live-gateway` | Docker live gateway tests |

## Coding Style & Naming Conventions

| Aspect | Rule |
|--------|------|
| Language | TypeScript (ESM), strict typing |
| Formatting/Linting | Oxlint and Oxfmt |
| `any` type | Never add `@ts-nocheck`; prefer real types, `unknown`, or narrow adapters |
| String enums | Prefer `zod` or existing schema helpers for external boundaries |
| Discriminated unions | Prefer when parameter shape changes runtime behavior |
| Human-readable strings | Keep for logs, CLI output, UI; don't use as source of truth for internal branching |
| File length | Keep under ~500 LOC; split/refactor when needed |
| Naming | Use **OpenArms** for product/app/docs; use `openarms` for CLI, packages, paths, config keys |
| English | American spelling and grammar |

## Release / Advisory Workflows

| Skill | Purpose |
|-------|---------|
| `$openarms-release-maintainer` | Release naming, version coordination, release auth, changelog-backed release-note workflows |
| `$openarms-ghsa-maintainer` | GHSA advisory inspection, patch/publish flow, private-fork checks, GHSA API validation |

## Testing Guidelines

| Aspect | Rule |
|--------|------|
| Framework | Vitest with V8 coverage thresholds (70% lines/branches/functions/statements) |
| Naming | Match source names with `*.test.ts`; e2e in `*.e2e.test.ts` |
| Coverage | Prefer per-instance stubs over prototype mutation |
| Test performance | Keep expensive runtime work behind `*.runtime.ts` boundaries |
| Vitest pool | `forks` only; do not introduce other pool modes |
| Live tests | `OPENARMS_LIVE_TEST=1 pnpm test:live` (OpenArms-only) or `LIVE=1 pnpm test:live` |
| Baseline files | Agents MUST NOT modify baseline, inventory, ignore, snapshot, or expected-failure files without explicit approval |

## Commit & Pull Request Guidelines

| Aspect | Rule |
|--------|------|
| Commit messages | Concise, action-oriented (e.g., `CLI: add verbose flag to send`) |
| Grouping | Group related changes; avoid bundling unrelated refactors |
| PR template | `.github/pull_request_template.md` (canonical) |
| `/landpr` | Lives in global Codex prompts (`~/.codex/prompts/landpr.md`) |
| Commit creation | Use `scripts/committer "<msg>" <file...>`; avoid manual `git add`/`git commit` |

## Security & Configuration Tips

| Aspect | Rule |
|--------|------|
| Credentials | Web provider stores at `~/.openarms/credentials/` |
| Sessions | Pi sessions live under `~/.openarms/sessions/` by default |
| Environment variables | See `~/.profile` |
| Phone numbers | Never commit or publish real phone numbers, videos, or live configuration values |
| Release flow | Use private maintainer release docs for actual runbook |

## Multi-Agent Safety

| Scenario | Rule |
|----------|------|
| `git stash` | Do NOT create/remove/modify unless explicitly requested |
| `git pull --rebase` | Only on explicit "push" instruction (never discard other agents' work) |
| Commits | Scope to your changes only; use `--no-verify` only when equivalent checks have already run locally |
| Branches | Do NOT switch branches unless explicitly requested |
| `git worktree` | Do NOT create/remove/modify unless explicitly requested |
| Reports | Focus on your edits; avoid guard-rail disclaimers unless truly blocked |

## Relationships

- **BUILDS ON**: [[openarms-vision|Source — OpenArms Vision: AI That Actually Does Things]] — AGENTS.md extends the vision with detailed repository guidelines and architectural boundaries
- **RELATES TO**: [[openarms-lesson-harness-turncount-misnamed|Source — OpenArms Lesson — Harness Turncount Misnamed]] — Contains operational lessons learned during development
- **RELATES TO**: [[openarms-first-agent-run-findings|Source — OpenArms First Agent Run Findings]] — Captures early agent execution insights

## Backlinks

[[openarms-vision|Source — OpenArms Vision: AI That Actually Does Things]]
[[openarms-lesson-harness-turncount-misnamed|Source — OpenArms Lesson — Harness Turncount Misnamed]]
[[openarms-first-agent-run-findings|Source — OpenArms First Agent Run Findings]]
