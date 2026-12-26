---
title: "T056 fill pass — Harness Contract compliance suite enumerated (12 tests) + §2/§3/§6 doc refresh"
type: note
domain: cross-domain
status: processing
confidence: high
created: 2026-12-26
updated: 2026-12-26
sources:
  - id: harness-contract-page
    type: wiki
    file: wiki/spine/standards/harness-contract.md
    title: "The contract page this pass fills (updated → 2026-12-26)"
  - id: opencode-docs-skills
    type: online-docs
    url: https://opencode.ai/docs/skills/
    title: "OpenCode docs — Skills (V2)"
    ingested: 2026-12-26
  - id: opencode-docs-commands
    type: online-docs
    url: https://opencode.ai/docs/commands/
    title: "OpenCode docs — Commands (V2)"
    ingested: 2026-12-26
  - id: opencode-docs-plugins-server
    type: online-docs
    url: https://opencode.ai/docs/build/plugins/server/
    title: "OpenCode docs — Building plugins / Server hooks (V2)"
    ingested: 2026-12-26
  - id: opencode-docs-build-api
    type: online-docs
    url: https://opencode.ai/docs/build/api
    title: "OpenCode API reference (V2) — session stats/export, Money.USD, Generate.Usage"
    ingested: 2026-12-26
  - id: opencode-docs-cli
    type: online-docs
    url: https://opencode.ai/docs/cli/
    title: "OpenCode docs — CLI (V2) — debug paths db, background service"
    ingested: 2026-12-26
  - id: t051-audit
    type: wiki
    file: wiki/log/2026-12-23-opencode-skill-format.md
    title: "T051 — OpenCode Skill / Agent Format Audit (2026-12-23)"
tags: [log, e009, harness-contract, t056, compliance-suite, opencode, backlog-advancement]
---

# T056 fill pass — compliance suite + §2/§3/§6 doc refresh

## Summary

T056's remaining doc-lane work (lane 3, backlog advancement, 2026-12-26
evolution-agent run): the [[harness-contract|Harness Contract]]'s 12-test
compliance suite went from stub heading to **12 enumerated pass/fail tests**
(2 per section, each naming its artifact path), and three doc-verified updates
landed against canonical opencode.ai V2 docs fetched 2026-12-26 (search-first
per the operator directive — the previous pass's §6 "GAP (open)" was hedged
without checking the API reference; it narrowed the gap on re-check):

- **§6 cost tracking** — the rollup gap is *narrowed, not closed*: per-session
  `cost[Money.USD]` + `tokens{input,output}` fields are documented in the API
  reference, `GET /api/experimental/session/stats` aggregates activity/usage/
  tool-reliability over a time range, and `experimental.session.export` gives
  full transcripts — but the stats routes are explicitly **experimental** and
  no stable first-party rollup command equals `aicp routing-report`
  consumption. Still not run-verified (binary absent, T045 draft).
- **§3 skill invocation** — added the **commands** surface as the user-facing
  slash-command twin: `.opencode/commands/*.md` → `/name` with `$ARGUMENTS` /
  `$1..$n` passthrough, nested paths → `/team/review`, optional agent/model
  frontmatter. Re-confirmed the lowercase `skills/*/skill.md` trap (OpenCode
  needs root-level `*.md` or nested exact-case `SKILL.md`).
- **§2 hooks** — the 2026-12-23 "no named SessionStart event" hedge is
  superseded: plugin `setup(ctx)` is the documented load-lifecycle analogue
  (fires at plugin load with location/version context); full session-hook
  family also recorded (`prompt` admission-time mutable draft with no typed
  reject API; `context`/`compaction`/`generate`/`title` model-request hooks;
  `fork`; `http.request`/`http.response`; `retry`).

All edits layered with dated banners (adding ≠ discarding); `updated:`
2026-12-23 → 2026-12-26 on the contract page; six new frontmatter sources.

## Honesty ledger

- **Nothing executed.** OpenCode binary still absent from this host (T045
  draft — verified 2026-12-23, unchanged). Every cell/test remains
  docs-verified only. No Done-When checkbox on T056 ticked; the two remaining
  open items (run-verification, operator closure) stay operator/T045-owned.
- T056 `Done When` progress: 4 of 6 boxes remain open; the "12 enumerated
  tests" box and the §4/§6 gap-naming box are now satisfied in doc-lane form,
  but the checkbox tick itself is left to operator review (evolution-agent
  rule 4 — no maturity/status promotion).

## Relationships

- FILLS: [[T056-fill-harness-contract-sections|T056-fill-harness-contract-sections]]
- FEEDS INTO: [[T057-harness-neutrality-proof-log|T057-harness-neutrality-proof-log]]
- PART OF: [[e009-m004-harness-contract-document|e009-m004-harness-contract-document]]
- RELATED: [[harness-contract|harness-contract]]
- RELATED: [[T051-audit-opencode-skill-and-agent-format|T051-audit-opencode-skill-and-agent-format]]

## Backlinks

[[T056-fill-harness-contract-sections|T056-fill-harness-contract-sections]]
[[T057-harness-neutrality-proof-log]]
[[e009-m004-harness-contract-document|e009-m004-harness-contract-document]]
[[harness-contract|harness-contract]]
[[T051-audit-opencode-skill-and-agent-format|T051-audit-opencode-skill-and-agent-format]]
