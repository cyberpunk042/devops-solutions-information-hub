---
title: "openarms — CLAUDE.md"
type: source-synthesis
domain: openarms
status: synthesized
confidence: high
created: 2026-04-08
updated: 2026-12-10
sources:
  - id: openarms-claude-2026-04-08
    type: documentation
    url: "https://github.com/openarms/openarms/blob/main/CLAUDE.md"
tags:
  - openarms
  - agent-framework
  - plugin-architecture
  - multi-channel
  - testing-guidelines
---

# openarms — CLAUDE.md

Source: [[https://github.com/openarms/openarms/blob/main/CLAUDE.md|openarms — CLAUDE.md]]

> **Ingested**: 2026-04-08  
> **Type**: documentation  
> **Repository**: https://github.com/openarms/openarms  

---

## Summary

The openarms CLAUDE.md serves as the repository guidelines and architectural contract for a multi-agent communication platform built on TypeScript and Node.js. It establishes clear boundaries for plugin development, channel integration, and provider/model separation while enforcing strict testing standards, build gates, and release workflows. The documentation defines a progressive disclosure model where core internals are hidden behind well-documented public SDK surfaces, ensuring third-party plugins can evolve without breaking changes to the ecosystem.

---

## Key Insights

- **Plugin SDK boundary**: Extensions must import only through `openarms/plugin-sdk/*` and the plugin's local `api.ts`/`runtime-api.ts` barrels; direct imports of `src/**` from extensions are prohibited and violate the core contract.

- **Channel boundary**: `src/channels/**` contains core implementation; plugin authors must use `src/plugin-sdk/channel-contract.ts` for channel plugin interfaces, never channel internals directly.

- **Provider/model boundary**: Core owns the generic inference loop; provider plugins own provider-specific behavior through registration and typed hooks. Core must not reach into provider plugin config objects; instead, generic seams like `resolveSyntheticAuth` should be added to the SDK.

- **Progressive disclosure layers**: The repo maps to four main boundary guides: bundled-plugin-tree `AGENTS.md`, `src/plugin-sdk/AGENTS.md`, `src/channels/AGENTS.md`, and `src/plugins/AGENTS.md`. Each layer documents what is allowed and what is forbidden.

- **Multi-agent safety protocol**: Agents must not create/apply/drop `git stash` entries unless explicitly requested. When pushing, use `git pull --rebase` to integrate latest changes without discarding other agents' work.

- **Testing contract**: Vitest runs only in `forks` mode (no `threads`, `vmThreads`, `vmForks`). Tests must clean up timers, env, globals, mocks, sockets, temp dirs, and module state so `--isolate=false` stays green.

- **Release gates**: When pushing to `main`, the default landing bar is `pnpm check` plus `pnpm test` near the final rebase/push point. For changes affecting build output, packaging, lazy-loading/module boundaries, or published surfaces, `pnpm build` MUST pass before pushing.

---

## Deep Analysis

### Project Structure

**Source code layout:**
- `src/cli` — CLI command wiring
- `src/commands` — Command implementations
- `src/provider-web.ts` — Web provider integration
- `src/infra` — Infrastructure components
- `src/media` — Media pipeline processing

**Tests** are colocated alongside source files as `*.test.ts`.

**Docs** live in `docs/` (images, queue, Pi config) with built output in `dist/`.

### Bundled Plugin Naming Convention

The canonical plugin id must align across:
- `openarms.plugin.json:id`
- Default workspace folder name
- Package names anchored to the same id (`@openarms/<id>` or suffixes like `-provider`, `-plugin`, `-speech`, `-sandbox`, `-media-understanding`)
- `openarms.install.npmSpec` equals the package name
- `openarms.channel.id` equals the plugin id when present

Exceptions must be explicit and covered by repo invariant tests.

### Import Boundaries

- **Extension production code** should treat `openarms/plugin-sdk/*` plus local `api.ts`/`runtime-api.ts` barrels as the public surface. Do not import core `src/**`, `src/plugin-sdk-internal/**`, or another extension's `src/**` directly.

- **Runtime deps** must live in `dependencies`; avoid `workspace:*` in `dependencies` (npm install breaks); put `openarms` in `devDependencies` or `peerDependencies` instead (runtime resolves `openarms/plugin-sdk` via jiti alias).

### Messaging Channel Boundary

All built-in and extension channels must be considered when refactoring shared logic:
- **Core channel docs**: `docs/channels/`
- **Core channel code**: `src/telegram`, `src/discord`, `src/slack`, `src/signal`, `src/imessage`, `src/web`, `src/channels`, `src/routing`
- **Bundled plugin channels**: The workspace plugin tree (e.g., Matrix, Zalo, ZaloUser, Voice Call)

When adding channels/plugins/apps/docs, update `.github/labeler.yml` and create matching GitHub labels using existing channel/plugin label colors.

### Gateway Protocol Boundary

Protocol changes are contract changes:
- Public docs: `docs/gateway/protocol.md`, `docs/gateway/bridge-protocol.md`, `docs/concepts/architecture.md`
- Definition files: `src/gateway/protocol/schema.ts`, `src/gateway/protocol/schema/*.ts`, `src/gateway/protocol/index.ts`
- Rule: Prefer additive evolution; incompatible changes require explicit versioning, docs, and client/codegen follow-through.

### Extension Test Boundary

- Keep extension-owned onboarding/config/provider coverage under the owning bundled plugin package when feasible.
- If core tests need bundled plugin behavior, consume it through public `src/plugin-sdk/<id>.ts` facades or the plugin's `api.ts`, not private extension modules.

### Docs Linking (Mintlify)

- Internal doc links in `docs/**/*.md`: root-relative, no `.md`/`.mdx` (e.g., `[Config](/configuration)`)
- For docs, UI copy, and picker lists, order services/providers **alphabetically** unless the section is explicitly describing runtime behavior.
- Section cross-references: use anchors on root-relative paths (e.g., `[Hooks](/configuration#hooks)`).
- Doc headings and anchors: avoid em dashes and apostrophes in headings because they break Mintlify anchor links.
- When the user asks for links, reply with full `https://docs.openarms.ai/...` URLs (not root-relative).
- When touching docs, end the reply with the `https://docs.openarms.ai/...` URLs referenced.

### Release / Advisory Workflows

- Use `$openarms-release-maintainer` skill at `.agents/skills/openarms-release-maintainer/SKILL.md` for release naming, version coordination, release auth, and changelog-backed release-note workflows.
- Use `$openarms-ghsa-maintainer` skill at `.agents/skills/openarms-ghsa-maintainer/SKILL.md` for GHSA advisory inspection, patch/publish flow, private-fork checks, and GHSA API validation.
- Release and publish remain explicit-approval actions even when using the skill.

### Changelog Conventions

- User-facing changes only; no internal/meta notes (version alignment, appcast reminders, release process).
- Changelog placement: in the active version block, append new entries to the end of the target section (`### Changes` or `### Fixes`); do not insert at the top.
- Changelog attribution: use at most one contributor mention per line; prefer `Thanks @author` and do not also add `by @author` on the same entry.
- Pure test additions/fixes generally do **not** need a changelog entry unless they alter user-facing behavior or the user asks for one.

---

## Open Questions

- How does the openarms plugin SDK compare to other agent framework SDKs (e.g., Anthropic's Agent SDK, Vercel's SDK) in terms of surface area and flexibility?
- Has the progressive disclosure boundary model been empirically validated against other architectural patterns in multi-agent systems?
- What is the empirical threshold at which the repo's "no deep imports" policy begins to impede developer velocity versus preventing technical debt?

---

## Relationships

- SEE ALSO: [[src-openarms-methodology-scan|openarms Methodology Scan]]
- SEE ALSO: [[src-openarms-readme|openarms README]]
- SEE ALSO: [[src-openfleet-agents|openfleet Agents]]

---

## Backlinks

[[openarms Methodology Scan]]
[[openarms README]]
[[openfleet Agents]]
