---
title: "Synthesis — vercel-labs/opensrc: Give Coding Agents Access to Any Package's Source Code (npm · PyPI · crates.io · GitHub)"
aliases:
  - "Synthesis — vercel-labs/opensrc"
  - "opensrc Source Synthesis"
type: source-synthesis
domain: tools-and-platforms
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-18
updated: 2026-12-18
sources:
  - id: vercel-labsopensrc
    type: documentation
    url: https://github.com/vercel-labs/opensrc
    file: raw/articles/vercel-labsopensrc.md
    ingested: 2026-04-14
    description: "Deep fetch of vercel-labs/opensrc: README + AGENTS.md + CHANGELOG (0.1.0 → 0.7.1) + skills/opensrc/SKILL.md. Remaining captured files (pnpm-lock.yaml, package.json, tsconfig.json) are build metadata with no knowledge content. Note: the raw capture does NOT include packages/opensrc/README.md (the full CLI reference referenced by the root README)."
tags:
  - opensrc
  - vercel-labs
  - dependency-source
  - coding-agents
  - cli
  - rust
  - npm
  - pypi
  - crates-io
  - agent-skills
  - context-engineering
  - source-code-access
relationships:
  - verb: RELATES TO
    targets:
      - claude-code-best-practices
  - verb: RELATES TO
    targets:
      - claude-code-context-management
  - verb: RELATES TO
    targets:
      - harness-engineering
  - verb: PARALLELS
    targets:
      - obsidian-skills-ecosystem
---

# Synthesis — vercel-labs/opensrc: Give Coding Agents Access to Any Package's Source Code (npm · PyPI · crates.io · GitHub)

## Summary

**opensrc** is a Vercel Labs tool that gives coding agents direct access to any dependency's source code, so an agent can read implementations instead of only types, docs, and signatures. A single command — `opensrc path <pkg>` — fetches the package source at the correct version (auto-detected from lockfiles for npm; explicit or latest for PyPI/crates.io; branch/tag/commit-pinnable for GitHub/GitLab repos) and prints the absolute cached path to stdout, designed for subshell composition: `rg "parse" $(opensrc path zod)`. Source is cached globally at `~/.opensrc/` and shared across all projects. The CLI started as TypeScript (v0.1.0, `fetch`/`list`/`remove`) and was rewritten in Rust at v0.7.0 for ~10× faster startup, with native binaries for 7 platforms distributed through an npm shim. opensrc ships as a Turborepo monorepo (Rust CLI + Next.js docs site) under Apache-2.0, and — notably — distributes itself as an **agent skill** (`skills/opensrc/SKILL.md`) with trigger phrases like "how does X work internally", plus an AGENTS.md auto-injection pattern (v0.2.0) that adds a "Source Code Reference" block to a project's AGENTS.md pointing agents at the cache.

> [!info] Reference card
> **Tool:** opensrc (vercel-labs) · **Repo:** github.com/vercel-labs/opensrc · **License:** Apache-2.0 · **Language:** Rust CLI with npm shim (TypeScript → Rust rewrite at v0.7.0) · **Registry support:** npm, PyPI, crates.io, GitHub/GitLab (public + private via `GITHUB_TOKEN`/`GITLAB_TOKEN` since v0.7.1) · **Cache:** global `~/.opensrc/` (override: `OPENSRC_HOME`) · **Current version at capture:** 0.7.1 · **Install:** `npm install -g opensrc`

## Key Insights

### 1. The core pattern: `$(opensrc path …)` as a subshell primitive

The entire UX is built around one design decision: `opensrc path` writes **progress to stderr and the path to stdout**, so it composes inside any command substitution:

```bash
rg "parse" $(opensrc path zod)
cat $(opensrc path zod)/src/types.ts
find $(opensrc path pypi:requests) -name "*.py"
opensrc path facebook/react#main     # repo + ref pinning
opensrc path zod@3.22.0              # explicit version
```

If the package is not cached, `opensrc path` fetches on first use and returns the cached path instantly thereafter — a lazy-fetch design that keeps the agent loop unblocked. For npm packages, version resolution is automatic: opensrc reads `package-lock.json`, `pnpm-lock.yaml`, or `yarn.lock` (via `--cwd` for other projects) so the agent reads **the exact version the project actually installs**, not latest.

> [!tip] Why this matters for agent context engineering
> The skill's own guidance draws a clean line: fetch source when you need "internal behavior that types don't reveal", to "debug unexpected library behavior", "learn patterns from well-known implementations", or "verify how a function handles edge cases" — and explicitly **don't** fetch source "for simple API usage questions that docs or types can answer". That is a token-budget discipline: source access is a targeted escalation, not a default.

### 2. Distribution as an agent skill + AGENTS.md auto-injection

opensrc is one of the earlier examples of a tool that **ships its own usage instructions to agents** through two channels:

| Channel | Mechanism | Version introduced |
|---------|-----------|--------------------|
| Agent skill | `skills/opensrc/SKILL.md` with a trigger-rich `description` ("how does X work internally", "read the source of…") and `allowed-tools: Bash(opensrc:*)` | v0.6.0 (#34) |
| AGENTS.md injection | v0.2.0 auto-updated the project's AGENTS.md with a `<!-- opensrc:start -->` "Source Code Reference" block telling agents the cache exists at `~/.opensrc/` and how to use it | v0.2.0 |

The `<!-- opensrc:start/end -->` marker pattern for idempotent AGENTS.md edits (plus auto-`.gitignore` updates in v0.1.0) is a reusable template for any tool that needs to mutate an agent's context files — later formalized in the `--modify` flag (v0.5.0) and a file-modification prompt with persistent preference (v0.4.4). This maps directly onto the wiki's own generated-artifact rule: tools that write into agent context should do it through explicit, marker-delimited, opt-out-able sections.

### 3. Version history as a design narrative

The CHANGELOG (0.1.0 → 0.7.1) traces a clear arc:

> [!abstract] Release arc
>
> | Version | Leap |
> |---------|------|
> | 0.1.0 | `fetch`/`list`/`remove` for npm; lockfile version resolution; `.gitignore` auto-update |
> | 0.2.0 | AGENTS.md auto-update + `sources.json` index — the agent-awareness turn |
> | 0.3.x–0.4.x | dedicated `opensrc/` folder; smart version-aware re-fetch replaces `--force`; file-modification prompt |
> | 0.5.0 | explicit `--modify` flag (opt-in control over context-file writes) |
> | 0.6.0 | multi-registry: crates.io, PyPI, GitHub/GitLab repos; private-repo tokens; **agent skill** |
> | 0.7.0 | **Rust rewrite** (~10× startup); global `~/.opensrc/` cache replaces per-project folder; `opensrc path` subshell command; Next.js docs site; 7-platform binaries |
> | 0.7.1 | private repos via `GITHUB_TOKEN`/`GITLAB_TOKEN`; `remove` accepts full repo formats |

The 0.7.0 move from a **per-project** `opensrc/` folder to a **global** cache is the architecturally significant change: dependency source is machine-shared state, not project state, and the global cache makes `$(opensrc path …)` instantaneous across every project on the box.

### 4. Repo hygiene worth copying

opensrc's own AGENTS.md is a compact example of agent-facing project documentation: monorepo layout, exact build/test/lint commands per component (`cargo … --manifest-path packages/opensrc/cli/Cargo.toml`), and a **manual, single-PR release procedure** where CI diffs `package.json` version against npm and, on mismatch, builds all 7 platform binaries, publishes, and extracts the GitHub release body from `<!-- release:start/end -->` markers in CHANGELOG.md. The release markers mean the changelog is simultaneously human documentation and the machine-readable release body — one source of truth, two consumers.

> [!warning] Capture gap
> The deep fetch captured 7 files beyond the README, but **not** `packages/opensrc/README.md` — the full CLI reference the root README points to ("See the CLI readme for full usage"). Commands documented in the captured SKILL.md (`list --json`, `clean --npm/--pypi/--crates/--packages/--repos`, `OPENSRC_HOME`) partially cover it, but a future deeper fetch should grab the CLI readme for the authoritative flag surface.

## Relationships

- RELATES TO: [[claude-code-best-practices|Claude Code Best Practices]] — opensrc is a concrete dependency-source-access technique for coding-agent context management
- RELATES TO: [[claude-code-context-management|Claude Code Context Management]] — targeted source fetch is a token-budgeted escalation path beyond types/docs
- RELATES TO: [[harness-engineering|Harness Engineering]] — the AGENTS.md marker-injection and skill distribution are harness-level control of what agents can see
- PARALLELS: [[obsidian-skills-ecosystem|Obsidian Skills Ecosystem]] — both distribute tool usage to agents via SKILL.md-style skill files with trigger-rich descriptions

## Backlinks

[[claude-code-best-practices|Claude Code Best Practices]]
[[claude-code-context-management|Claude Code Context Management]]
[[harness-engineering|Harness Engineering]]
[[obsidian-skills-ecosystem|Obsidian Skills Ecosystem]]
