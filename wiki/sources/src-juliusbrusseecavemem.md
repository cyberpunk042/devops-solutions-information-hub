---
title: "Synthesis — JuliusBrussee/cavemem — Cross-Agent Persistent Memory with Compressed Storage"
type: source-synthesis
domain: tools-and-platforms
status: synthesized
confidence: medium
maturity: seed
created: 2026-12-07
updated: 2026-12-07
sources:
  - id: juliusbrusseecavemem
    type: documentation
    url: "https://github.com/JuliusBrussee/cavemem"
tags:
  - cavemem
  - persistent-memory
  - mcp
  - compression
  - local-first
---

# Synthesis: JuliusBrussee/cavemem

## Summary

**cavemem** is a cross-agent persistent memory system for coding assistants that captures observations from editor sessions, compresses prose using a deterministic caveman grammar (~75% fewer prose tokens, code and paths preserved byte-for-byte), stores entries in a local SQLite + vector index, and exposes them to agents through a Model Context Protocol (MCP) server and a local web viewer. The signature property is that **memory is stored compressed**—every write path runs text through `@cavemem/compress`; every human-facing read path runs it back through expansion. Agents query their own history through four MCP tools (`search`, `timeline`, `get_observations`, `list_sessions`) with progressive disclosure: compact results first, full bodies on demand. It supports Claude Code, Cursor, Gemini CLI, OpenCode, and Codex, with no network calls by default (local embeddings via Transformers.js), and strips `<private>...</private>` content before write. The ecosystem includes **caveman** (output compression skill) and **cavekit** (spec-driven autonomous build loop), which compose: cavekit orchestrates the build, caveman compresses what the agent *says*, cavemem compresses what the agent *remembers*.

> [!info] Source Reference
> | Attribute | Value |
> |-----------|-------|
> | Source    | JuliusBrussee/cavemem — Cross-Agent Persistent Memory |
> | Type      | documentation |
> | Author    | Julius Brussee |
> | Date      | 2026-05-04 |
> | Key claim | Persistent, compressed memory across agent sessions with MCP access, local-first by design |

## Key Insights

- **Compression-at-rest invariant**: All persisted prose must pass through `@cavemem/compress` before hitting SQLite; writing raw prose is a defect. The tokenizer preserves code blocks, inline code, URLs, file paths, shell commands, version numbers, dates, numeric literals, and quoted identifiers byte-for-byte, while transforming prose (fillers, hedges, articles, abbreviations) based on intensity (`lite`, `full`, `ultra`).

- **Progressive disclosure in MCP**: `search` and `timeline` return compact results (`[{id, session_id, snippet, score, ts}]`, `[{id, kind, ts}]`); full observation bodies are only returned by `get_observations(ids[], expand?)`. This pattern saves ~10× tokens versus fetching full bodies upfront—agents should filter via IDs before requesting bodies.

- **Local-first by default**: Embedding provider defaults to local (Transformers.js); remote providers (Ollama, OpenAI) are opt-in via settings. No network calls in hooks; hooks write synchronously through `MemoryStore.addObservation`, never across HTTP. The worker that builds embeddings auto-spawns on first hook and self-exits when idle.

- **Hook handler p95 < 150 ms**: Hooks complete in under 150 ms; summarization, embedding, and indexing are handed off to the background worker. Hot-path writes never wait on the worker—if it's down, writes still succeed (semantic search degrades, BM25 still works).

- **Privacy enforced at write boundary**: Content inside `<private>...</private>` tags is stripped before write. Paths matching `settings.excludePatterns` are never read and never appear in logs. The worker binds to `127.0.0.1` only.

- **Cross-agent support and installers**: Supports five IDEs (Claude Code, Cursor, Gemini CLI, OpenCode, Codex) with one `cavemem install [--ide <name>]` command each. The `cavemem status` command shows wiring, DB counts, embedding backfill, and worker PID.

- **E2E publish safety**: Two dedicated scripts guard release quality: `bash scripts/e2e-publish.sh` (changeset publish path, CI default) and `bash scripts/e2e-pack-release.sh` (legacy bespoke flow). Both build, pack, install into an isolated environment, drive all hook events with realistic payloads, exercise FTS search and MCP, and self-clean. These must pass before `changeset publish` runs.

> [!abstract] Caveman grammar in practice
> ```
> Input:  "The auth middleware throws a 401 when the session token expires; we should add a refresh path."
> Stored: "auth mw throws 401 @ session token expires. add refresh path."
> Viewed: "The auth middleware throws a 401 when session token expires. Add refresh path."
> ```
> Code blocks, URLs, paths, identifiers, and version numbers are never touched.

- **Monorepo architecture with strict dependency direction**: `apps/*` may depend on `packages/*`; `packages/*` may depend on each other only in the order `config → compress → storage → { core, embedding } → hooks → installers`. No upward or sideways imports. All database I/O goes through `@cavemem/storage`; settings access goes through `@cavemem/config`.

## Deep Analysis

### Compression Engine

The compression engine is deterministic and offline (no model invocation). Its pipeline is:

```
input → tokenize → [preserved | prose] → transform prose → join → output
```

**Tokenizer kinds**:

- `fence`, `inline-code`, `url`, `path`, `version`, `date`, `number`, `identifier`, `heading`, `prose`

**Prose transforms** (in order):

1. Remove pleasantries, hedges, fillers, and articles (intensity-driven)
2. Apply the abbreviations map (intensity-driven)
3. Collapse whitespace

**Intensity levels**:

| level | articles | fillers | hedges | abbreviations |
|-------|----------|---------|--------|---------------|
| `lite` | keep | minimal | keep | minimal |
| `full` | drop | broad | drop | broad |
| `ultra` | drop | aggressive | drop | aggressive (incl. `w/`, `b/c`, `&`) |

**Guarantees verified by tests**:

- `compress(x) === compress(x)` for every fixture (determinism)
- Every code block, URL, path, command, date, and version in the input appears verbatim in both `compress(x)` and `expand(compress(x))`
- Average token reduction on the benchmark corpus is at least 30% (target ≥ 40% at `full`, ≥ 55% at `ultra`)

### MCP Tools

cavemem exposes four tools over an MCP stdio server:

- `search(query, limit?)` → `[{id, session_id, snippet, score, ts}]` — hybrid (BM25 + cosine re-rank)
- `timeline(session_id, around_id?, limit?)` → `[{id, kind, ts}]`
- `get_observations(ids[], expand?)` → `[{id, session_id, kind, ts, content, metadata}]`
- `list_sessions(limit?)` → `[{id, ide, cwd, started_at, ended_at}]`

The recommended workflow is a three-layer pattern:

1. `search` (or `list_sessions` → `timeline`) to get a compact index
2. Review IDs
3. `get_observations` with the filtered set

### Architecture Flow

```
IDE ── hooks ──▶ CLI `hook run`
                     │
                     ▼
              MemoryStore (core)
            ┌──────────┴──────────┐
            ▼                     ▼
       compress (prose)      Storage (SQLite + FTS5 + embeddings)
                                   ▲
                                   │
IDE ── MCP stdio ──▶ mcp-server ───┘
Browser ── HTTP ──▶ worker (Hono) ─┘
```

**Write path**:

1. Hook receives input from IDE
2. CLI invokes `runHook(name, input)`
3. `redactPrivate` strips `<private>` content
4. `compress` transforms prose; technical tokens pass through
5. `Storage.insertObservation` commits to SQLite; FTS5 updated via triggers
6. Embedding (when enabled) is computed out-of-band by the worker

**Read path**:

- **Model (MCP)**: compact search → `get_observations(expand: true)` returns readable text
- **Human (viewer)**: worker serves expanded text over HTTP on `127.0.0.1:37777`

### Performance Budgets

- Hook handler p95 runtime: **150 ms**
- `search` MCP call p95: **50 ms** for up to 50k observations
- Compression throughput: **≥ 5 MB/s** on one core
- Worker cold start: **≤ 500 ms** on Node, **≤ 100 ms** on Bun

### Extension Points

- **New IDE integration**: add a module in `packages/installers/src/<ide>.ts` implementing the `Installer` interface (`detect`, `install`, `uninstall`, `status`)
- **New MCP tool**: register in `apps/mcp-server/src/server.ts`, document contract in `docs/mcp.md`, add inspector test fixture
- **New compression rule**: update `packages/compress/src/lexicon.json`, add round-trip fixture, re-run benchmark
- **New embedding provider**: add module in `packages/embedding/src/providers/`, wire into `createEmbedder`, extend `EmbeddingProvider` enum
- **New storage migration**: add numbered SQL file in `packages/storage/src/migrations/` (forward-only)
- **New CLI setting**: add field to `SettingsSchema` with `.describe(...)`; `cavemem config show` and `settingsDocs()` pick it up automatically

## Open Questions

- Has the compression-at-rest approach been empirically benchmarked against alternative persistent-memory strategies (e.g., full-text-only, uncompressed SQLite + external vector DB) across real-world agent workloads? (Requires: empirical testing or external research)
- How does the progressive-disclosure MCP pattern scale in a multi-agent scenario where multiple agents query the same memory store concurrently? (Requires: load testing or external research)
- What is the actual token savings across the full agent-iteration loop (not just memory storage)? (Requires: end-to-end measurement across representative tasks)

## Relationships

