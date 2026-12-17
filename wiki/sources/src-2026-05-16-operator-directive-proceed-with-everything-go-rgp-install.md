---
title: "2026-05-16 — Operator GO: Proceed with Everything, All Gates A/B/C/D"
type: source-synthesis
domain: log
status: synthesized
confidence: high
created: 2026-05-16
updated: 2026-12-15
sources:
  - id: operator-directive-2026-05-16-proceed-with-everything-go
    type: raw-note
    file: raw/notes/2026-05-16-operator-directive-proceed-with-everything-go-rgp-install.md
tags:
  - operator-directive
  - sacrosanct
  - verbatim
  - root-ghostproxy
  - install-go
  - gate-a
  - gate-b
  - gate-c
  - gate-d
  - opus-1m
  - gateway-node
  - v5-systemprompt
---

# Synthesis: 2026-05-16 Operator GO — First Real Install of root-ghostproxy-rollout

## Key Insights

- **Load-bearing GO signal**: D16 authorizes execution of all four gates (A/B/C/D) with "Proceed with everything, GO" — a single-command authorization that overrides risk mitigation concerns.
- **Dependency-driven execution**: Installation must follow strict order (C→B→A→D→bootstrap→verification) to avoid cascading failures; gateway infrastructure is the foundational layer.
- **SACROSANCT holds**: Two sacrosanct holds (R20) protect `/home/jfortin/root-ghostproxy/` and `wiki/`.assistant/` — no deletions permitted to these paths.
- **Context budget tradeoff**: 1M context window costs ~2× vs 195k, but operator explicitly acknowledged and authorized this via "everything GO".
- **Session history is disposable**: `~/.openclaw/agents/root-ghostproxy-rollout/sessions/` will be deleted; artifacts survive in `wiki/backlog/operator-decision-queue.md`.

## Summary

Operator directive (2026-05-16) authorized full installation of root-ghostproxy-rollout with "Proceed with everything, GO" in response to a status update enumerating 4 gates (A v5 systemPromptOverride / B Opus 1M context / C gateway infrastructure / D INSTALL: GO marker). The directive specifies **dependency-driven execution order**: C (gateway first, affects all agents) → B (Opus 1M config) → A (v5 systemPromptOverride via agent delete/re-register) → D (INSTALL: GO marker) → bootstrap → verification. Two sacrosanct holds (R20) protect `/home/jfortin/root-ghostproxy/` and `wiki/`.assistant/` from deletions. Accepted risks include Anthropic beta flag validation, Node ≥22/24 requirement, agent workspace cleanup, session history loss, and 2× context cost — all acknowledged by operator.

> [!info] Source Reference
> | Attribute | Value |
> |-----------|-------|
> | Source | 2026-05-16 — Operator GO: proceed with all gates A/B/C/D for root-ghostproxy-rollout first real install · sacrosanct R20 holds |
> | Type | raw-note |
> | Ingested | 2026-05-16 |
> | Domain | log |
> | Key claim | GO: execute all 4 gates in dependency order; sacrosanct R20 holds protect target project and wiki/assistant |

## Gate Execution Order

### C — Gateway Infrastructure (FIRST)

> Command: `openclaw gateway install --force`
>
> Why first: affects all agents; gateway must be stable BEFORE agent re-registration.

**Precondition**: Node ≥22/24 on PATH as system Node (not nvm-managed). If not, defer Gate C with documented workaround.

**Risk**: `openclaw gateway install --force` requires Node ≥22/24; if nvm-managed, defer with workaround.

### B — Opus 1M Context Config

> Commands:
> ```bash
> # Patch ~/.openclaw/openclaw.json
> models.providers.anthropic.models[]:
>   headers:
>     anthropic-beta: "context-1m-2025-08-07"
>   contextWindow: 1000000
>
> # Switch agent's primary model
> # .assistant/root-ghostproxy-rollout.openclaw.json5
> primaryModel: "anthropic/claude-opus-4-7[1m]"
> ```

**Precondition**: Gateway infrastructure stable (Gate C complete).

**Risk**: Anthropic beta-flag string `context-1m-2025-08-07` must be verified against Anthropic public docs; if not present, surface as `[NEEDS OPERATOR REVIEW]`.

### A — v5 systemPromptOverride Activation

> Commands:
> ```bash
> # Remove stale v3 registration (isolated workspace ONLY)
> openclaw agents delete root-ghostproxy-rollout
>
> # Register fresh with v5 worker prompt
> bin/assistant install root-ghostproxy-rollout
> ```

**Precondition**: Opus 1M config applied (Gate B complete).

**Blast radius**: `openclaw agents delete` deletes the agent's isolated workspace (`~/.openclaw/agents/root-ghostproxy-rollout/`) — this is OpenClaw's scratch space, NOT the target project (`/home/jfortin/root-ghostproxy/`). Target project is untouched per R20 sacrosanct hold.

**Session history**: `~/.openclaw/agents/root-ghostproxy-rollout/sessions/` will be deleted; artifact Q97 survives in `wiki/backlog/operator-decision-queue.md`. Acceptable loss per operator.

### D — INSTALL: GO Marker

> File: `.assistant/_state/root-ghostproxy-rollout-operator-directives.md`
>
> Content: `INSTALL: GO` marker
>
> Why before install: formal worker-readable authorization — written BEFORE install command so the worker reads it on first fire.

**Precondition**: v5 systemPromptOverride registered (Gate A complete).

### First-Fire Bootstrap

> Cron yaml: `bootstrap-observation: first-fire` (one-shot)

**Precondition**: INSTALL: GO marker written (Gate D complete).

**Expected artifact**: Planning artifact in `.assistant/_state/root-ghostproxy-rollout-inbox.md`; Pre-Launch Dry-Run #1 reasoning shows it would pick T014.

### Verification

> Commands:
> ```bash
> bin/assistant status root-ghostproxy-rollout
> # Dry-run cron
> # Validate systemPromptOverride contains v5 worker prompt + multi-discipline frame
> # Validate model alias resolves to opus-1m
> ```

**Acceptance criteria**:
- `bin/assistant status root-ghostproxy-rollout` shows: 6/6 cron jobs registered, agent v5-registered, gateway active
- `openclaw models list` shows opus-1m with Ctx 1M (NOT 195k) — if Anthropic beta flag accepted
- Bootstrap first-fire produces planning artifact
- No deletions to `/home/jfortin/root-ghostproxy/` (R20 sacrosanct hold)
- No deletions to `wiki/`.assistant/` tracked files (R20 sacrosanct hold)

## Risks Acknowledged

| Risk | Mitigation | Status |
|------|-----------|--------|
| Anthropic beta-flag string | Verify `context-1m-2025-08-07` against Anthropic public docs; if not present, surface as `[NEEDS OPERATOR REVIEW]` | Acknowledged |
| Node ≥22/24 requirement | If not on PATH as system Node (vs nvm-managed), defer Gate C with documented workaround rather than installing Node (out of scope) | Acknowledged |
| `openclaw agents delete` blast radius | Deletes agent's isolated workspace only; target project `/home/jfortin/root-ghostproxy/` untouched per R20 | Acknowledged |
| Sessions history loss | Artifact Q97 survives in `wiki/backlog/operator-decision-queue.md`; acceptable loss | Acknowledged |
| 1M context cost ~2× | Operator-acknowledged via "everything GO" | Authorized |

## Forward Chain

This GO signal layers onto existing root-ghostproxy-rollout lifecycle:
- [[root-ghostproxy-rollout]] → [[install-go-2026-05-16]]
- [[sacrosanct-R20-holds]] → [[root-ghostproxy-protected]]
- [[opus-1m-context]] → [[context-budget-tradeoff-accepted]]

## Relationships

- [[openclaw-gateway-install]]
- [[opus-1m-context-config]]
- [[v5-systempromptoverride-activation]]
- [[install-go-marker]]
- [[sacrosanct-R20-holds]]

## Execution Status

**Recorded status (2026-05-16)**: "Logged. Executing in dependency order."

**Note for future review**: Verify execution completed per acceptance criteria; if not, surface blockers.
