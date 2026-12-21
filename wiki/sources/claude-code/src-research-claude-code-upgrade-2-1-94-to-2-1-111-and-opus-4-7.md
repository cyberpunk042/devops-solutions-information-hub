---
title: "Synthesis — Claude Code 2.1.94→2.1.111 + Opus 4.7: the backup-first upgrade directive, breaking API deltas, harness risk ranking, and the multi-model architecture question"
aliases:
  - "Synthesis — Claude Code Upgrade Research 2026-04-16"
  - "Claude Code 2.1.94 to 2.1.111 Research Note"
type: source-synthesis
layer: 1
maturity: seed
domain: claude-code
status: synthesized
confidence: high
created: 2026-12-19
updated: 2026-12-19
sources:
  - id: research-note-claude-code-upgrade-2026-04-16
    type: wiki
    file: raw/notes/2026-04-16-research-claude-code-2.1.94-to-2.1.111-and-opus-4.7.md
    title: "Research note — Claude Code 2.1.94→2.1.111 + Opus 4.7 launch (2026-04-16)"
    description: "Operator-directed research note compiled 2026-04-16 before upgrading the Claude Code CLI: current-state backup/parallel-install plan, the Opus 4.7 breaking API change table, new model features, CLI changelog deltas 2.1.95–2.1.111, a HIGH/MEDIUM/LOW risk ranking for OpenArms/OpenFleet, and the multi-model architecture implications. Note-derived synthesis (raw note, not a transcript)."
tags:
  - claude-code
  - opus-4-7
  - upgrade-safety
  - version-pinning
  - breaking-changes
  - adaptive-thinking
  - tokenizer-change
  - effort-levels
  - task-budgets
  - multi-model-routing
  - harness-engineering
  - openarms
  - openfleet
  - source-synthesis
relationships:
  - verb: DERIVED FROM
    targets:
      - "Research note — Claude Code 2.1.94→2.1.111 + Opus 4.7 launch (raw/notes/2026-04-16)"
  - verb: FEEDS INTO
    targets:
      - "Decision — Extended Thinking to Adaptive Thinking Migration"
  - verb: RELATES TO
    targets:
      - "Synthesis — Claude Opus 4.7 (Anthropic, 2026-04-16 GA)"
      - "Synthesis — Claude Code Hooks Reference — 26 Lifecycle Events, 4 Handler Types"
      - "Synthesis — Claude Code Harness Engineering"
---

# Synthesis — Claude Code 2.1.94→2.1.111 + Opus 4.7 Upgrade Research

> [!info] Reference Card
>
> | Attribute | Value |
> |-----------|-------|
> | Source type | Operator-directed research note (2026-04-16), `raw/notes/` tier |
> | Trigger | Claude Code CLI updated 2.1.94 → 2.1.111 (stable tag 2.1.97); Opus 4.7 model generation launched |
> | Safety plan | Backup current CLI to `~/.claude-code-backups/2.1.94/`; parallel executable via `ln -s … ~/.local/bin/claude-old` |
> | Breaking API changes | extended thinking removed, adaptive-thinking-only, sampling params rejected, thinking content off by default, new tokenizer (1.0–1.35×) |
> | Ecosystem at risk | OpenArms + OpenFleet harnesses calibrated for 4.6 |

## Summary

This 2026-04-16 research note was compiled under an explicit operator directive: **back up the working Claude Code CLI (2.1.94) before upgrading, because OpenArms and OpenFleet may fail after the update, and a return path (or parallel existence with the old version) must remain possible.** The note delivers four things: (1) the concrete backup/parallel-install mechanics; (2) the Opus 4.7 model-generation delta — five breaking API changes (extended thinking removed in favor of adaptive-only thinking, thinking content omitted by default, `temperature`/`top_p`/`top_k` rejected, and a new tokenizer that maps the same content to up to 35% more tokens) plus new capabilities (`xhigh` effort tier, advisory task budgets, 3.75 MP high-res vision, better file-system memory) and six prompt-affecting behavior changes (more literal instruction following, fewer tool calls and fewer subagents by default, more opinionated tone); (3) the Claude Code CLI changelog surface for 2.1.95–2.1.111 (new commands `/effort`, `/ultrareview`, `/less-permission-prompts`, `/tui`, `/undo`; new env vars for prompt-cache TTLs; default effort raised from medium to HIGH; PreCompact hooks gaining block capability; several Bash permission-bypass security fixes); and (4) a HIGH/MEDIUM/LOW risk ranking for the OpenArms/OpenFleet harnesses — topped by the tokenizer change (turnCount thresholds and cost budgets shift by up to 35%), harness prompts miscalibrated for 4.7's reduced tool-calling, and any surviving `budget_tokens` usage failing hard on 4.7. The note closes by generalizing the event: a model-generation shift is a trigger to design **multi-model architecture** — model-aware harness dispatch, per-model context budgets (`budget × tokenizer_factor`, 4.7 factor ≈ 1.35), effort levels as an additional routing dimension alongside the AICP complexity scorer, and a mandatory extended→adaptive thinking audit.

## Key Insights

- **Backup-first is the upgrade contract.** The operator directive inverts the usual flow: the upgrade is only allowed once a rollback path exists. The mechanics are cheap — copy the current CLI to `~/.claude-code-backups/2.1.94/` and symlink `claude-old` into `~/.local/bin` — giving both an instant return path and a genuine parallel installation so 4.6-calibrated harnesses keep running while 4.7 prompts are adjusted.

- **The tokenizer change is the highest-risk item, and it is silent.** A +35% token mapping does not throw errors; it shifts every threshold the harness owns. OpenArms turnCount thresholds (already buggy at 150/200) fire earlier, cost budgets underestimate by up to 35%, and compaction triggers move. Any budget expressed in tokens must carry a model-specific multiplier.

- **`budget_tokens` is a hard break, adaptive thinking is the replacement.** Any harness code, skill, or MCP tool still using `thinking: {type: "enabled", budget_tokens: N}` gets a 400 on 4.7. Adaptive thinking is OFF by default and must be set explicitly; streaming products also lose visible reasoning unless `display: "summarized"` is restored. This forced a formal wiki decision (gradual migration, 4.6 default with per-task 4.7 opt-in).

- **Behavior changes are prompt-affecting even though they are not API-breaking.** 4.7 follows instructions more literally (no silent generalization from "fix file A" to "fix file B"), calls tools and spawns subagents less by default, and calibrates response length to perceived task complexity. Harness stage skills that relied on generous inference may need explicit statements; effort level becomes the steering dial (raising effort increases tool usage).

- **The CLI changelog itself carries harness-relevant capability shifts.** Default effort moved medium→HIGH (2.1.95) — a cost-baseline change; PreCompact hooks can now BLOCK compaction via exit code 2 (2.1.105) — a new enforcement primitive; MCP tool-result persistence can be overridden up to 500K via `_meta` (2.1.111); and several Bash permission-bypass holes (backslash-escaped flags, compound commands, `/dev/tcp` redirects) were fixed in 2.1.98.

- **Multi-model is the real architectural takeaway.** With 4.6 and 4.7 coexisting, the routing stack gains dimensions: task complexity → model, and model + effort → cost. The note maps this onto existing wiki knowledge — Context Engineering tiers need per-model token economics, the AICP local/cloud router gains a model choice, skills may become model-specific, and the harness should declare its target model and adapt prompt style per model.

> [!tip] The reusable pattern
> Before any model/CLI generation shift: (1) pin and symlink the old version, (2) grep the codebase for removed parameters (`budget_tokens`, sampling params), (3) recompute every token-denominated threshold with the new tokenizer factor, (4) re-calibrate prompts for the new default behavior, and only then (5) migrate task-by-task with the old version retained as fallback.

## Relationships

- **DERIVED FROM** `raw/notes/2026-04-16-research-claude-code-2.1.94-to-2.1.111-and-opus-4.7.md` — this page is the source synthesis of that research note.
- **FEEDS INTO** [[extended-to-adaptive-thinking-migration|Decision — Extended Thinking to Adaptive Thinking Migration]] — the decision page's recommended gradual-migration path (4.6 default, per-task 4.7 opt-in, `budget_tokens` audit) is drawn from this note's risk ranking.
- **RELATES TO** [[src-claude-opus-4-7-anthropic-frontier-2026-04-16|Synthesis — Claude Opus 4.7 (Anthropic, 2026-04-16 GA)]] — the vendor-side release synthesis; this note is the operator-side upgrade-risk reading of the same model generation.
- **RELATES TO** [[src-claude-code-hooks-reference|Synthesis — Claude Code Hooks Reference]] — the 2.1.105 PreCompact block capability extends the hooks surface this reference documents.
- **RELATES TO** [[src-harness-engineering|Synthesis — Claude Code Harness Engineering]] — the multi-model dispatch and per-model context-budget proposals are direct harness-engineering follow-ons.