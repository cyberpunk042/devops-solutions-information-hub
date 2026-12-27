---
title: "Ground-truth probe 2026-12-27 (hub-evolve) — Decision: Hooks Design Decisions vs live carriers + live Claude Code hook docs: all 5 April decisions HOLD; async mechanism confirmed shipped; dynamic stage-gating carrier NEVER LANDED (hub hooks are hygiene/enforcement, not stage-gated); UserPromptSubmit never wired; recursive-depth limit moot on this host; --dangerously-skip-permissions interaction remains undocumented upstream"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-27
updated: 2026-12-27
authorship_note: "agent-authored evidence log by unattended evolution agent (lane 1 stale-knowledge refresh); read-only probes; no mutation beyond this log + the decision-page banner"
sources:
  - id: probe-hooks-live-carriers-2026-12-27
    type: observation
    file: ".claude/settings.json (hub), .claude/hooks/ (8 scripts), ~/.claude/settings.json (user-level), `claude --version`"
    description: "Live read 2026-12-27: hub settings.json wires 8 project hooks on 5 events — PreToolUse (Bash → pre-bash.sh exit-2 block + REASON bypass; Write|Edit|MultiEdit → pre-write-no-blockers.sh blocker-slop kill per operator directive 2026-05-19; WebFetch → pre-webfetch-corpus-check.sh), SessionStart (session-start.sh + session-orient.sh), PostCompact (post-compact.sh + post-orient.sh), Stop (end-of-cycle-stamp.sh). Zero UserPromptSubmit hooks; zero agent-type handlers; zero async:true usage; no recursion guard anywhere (no agent handlers exist to guard). User-level ~/.claude/settings.json has NO hooks key; ~/.claude/hooks absent. Claude Code on host: 2.1.337."
  - id: probe-hooks-docs-2026-12-27
    type: documentation
    url: "https://code.claude.com/docs/en/hooks"
    description: "Official hooks reference fetched 2026-12-27 11:39 UTC (docs.anthropic.com/en/docs/claude-code/hooks → code.claude.com redirect): async field CONFIRMED shipped for command hooks ('runs in the background without blocking'); asyncRewake also shipped; async hooks cannot block (decision fields have no effect). No documented mechanism suspends hooks for agent-type handler tool calls — the depth-1 recursion limit remains a convention, not a runtime guarantee. No statement found that --dangerously-skip-permissions disables or preserves policy hooks (the April page's 'Medium confidence — not explicitly documented' stands)."
tags: [hooks, carrier-probe, staleness, evidence-log, evolution-agent, async, stage-gating, pretooluse]
---

# Ground-truth probe 2026-12-27 — Hooks Design Decisions vs live carriers + live docs

Read-only carrier probe supporting the layered staleness banner on
[[hooks-design-decisions|Decision — Hooks Design Decisions]]
(updated 2026-04-13). Complements the 2026-12-23/24 refresh of
[[hooks-lifecycle-architecture|Hooks Lifecycle Architecture]] (35-event/5-handler
delta banner) — this probe covers the five decision claims against live carriers.

## Summary

All five April decisions HOLD interpretively. Carrier split: (1) FS-read stage-gating
pattern PROVEN but the stage-gating carrier itself NEVER LANDED — the hub's live
PreToolUse hooks are hygiene/enforcement (truncation block, blocker-slop kill,
corpus-check), not task-frontmatter stage gates; (2) `--dangerously-skip-permissions`
interaction STILL undocumented upstream — Medium-confidence clause stands unchanged;
(3) the async escape-hatch mechanism the decision named (`async: true`) is CONFIRMED
shipped in the live hook schema, though unused on this host (all 8 hooks are fast
shell checks); (4) recursive-depth-1 limit is MOOT as written — zero agent-type
handlers exist, and upstream documents no runtime suspension mechanism, so it remains
a convention; (5) plan-generation-via-UserPromptSubmit was never exercised — zero
UserPromptSubmit hooks wired, and Plannotator is not installed on this host (its
wiki synthesis page is a research artifact, not a live carrier).

| Decision claim | Carrier status 2026-12-27 |
|---|---|
| PreToolUse CAN read task frontmatter for dynamic stage-gating | Pattern LIVE, gate NEVER LANDED — FS access proven (pre-bash.sh parses stdin JSON via python3), but no hub hook reads wiki/backlog task frontmatter or checks `current_stage` |
| Policy hooks SHOULD survive `--dangerously-skip-permissions` | STILL MEDIUM — live docs (fetched 2026-12-27) say nothing about the flag's effect on hooks; clause unchanged |
| ≤50ms latency budget; `async: true` for heavy handlers | Mechanism CONFIRMED shipped (`async` + `asyncRewake` in command-hook schema); unused — all 8 hub hooks are sub-second shell scripts; budget untested |
| Recursive hook chains limited to depth 1 | MOOT as written — no agent-type handlers exist to recurse; upstream documents no hook-suspension for agent-handler tool calls, so depth limit stays a convention |
| Plan generation via UserPromptSubmit + prompt handler, no dedicated event | NEVER EXERCISED — zero UserPromptSubmit hooks on this host; Plannotator absent (wiki synthesis only) |

## Detail

1. **Stage-gating: the pattern, yes; the gate, no.** The decision's core claim —
   a shell handler with full FS access can read task state and block writes —
   is exactly how the three live PreToolUse handlers are built (JSON on stdin →
   python3 parse → exit 0/2). But none of them reads
   `wiki/backlog/tasks/*.md` frontmatter or gates on `current_stage`. What the
   hub actually enforces at hook level: output-truncation hygiene (pre-bash.sh,
   citing "CLAUDE.md Hard Rule 1"), AI blocker-pattern slop (pre-write-no-blockers.sh,
   citing the operator's 2026-05-19 directive verbatim), and WebFetch corpus checks.
   The stage-gate use case remains Level-0 convention in CLAUDE.md/rules — the
   same declarations-aspirational pattern the 2026-12-27 sibling probes found.

2. **Async confirmed, budget untested.** The April decision derived a ≤50ms
   per-handler budget "from UX expectations" and prescribed `async: true` for
   heavy handlers. The live schema confirms the field exists (and adds
   `asyncRewake`); async hooks cannot block by design. On this host the budget
   question never arose — 8 hooks, all fast shell checks with 5-10s timeouts
   set but never approached.

3. **Recursion guard: nothing to guard.** Zero agent-type handlers in any
   settings file on this host; the depth-1 rule is untestable here and upstream
   documents no runtime mechanism that suspends hooks for an agent handler's own
   tool calls. The bounded-execution rationale stands; the carrier is hypothetical.

4. **Plan generation: unexercised prediction.** No `UserPromptSubmit` hooks are
   wired in hub or user settings. Plannotator itself is not installed on
   ai-workstation — the page validating the pattern
   ([[src-plannotator-interactive-plan-code-review-backnotprop|Plannotator synthesis]])
   is a 2026-12-19 research artifact. Notably, upstream's current event list still
   has no PlanGenerated event — the "rejected unnecessary extension" alternative
   was never overtaken by platform change.

5. **Scope caveat.** This probe covers hub project hooks + user-level
   `~/.claude/settings.json` (which carries no hooks key at all). It does not
   adjudicate hook behavior inside sovereign-os or OpenClaw — out of scope per
   the evolution-agent lane rules.