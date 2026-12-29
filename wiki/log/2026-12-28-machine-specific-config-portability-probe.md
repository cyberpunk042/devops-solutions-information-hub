---
title: "Ground-truth probe 2026-12-28 (hub-evolve) — Lesson: Machine-Specific Config in Version Control Is Aspirational Portability — thesis HOLDS, corrective mechanism intact (gitignore + template + setup --init generator, re-verified in live repo); new nuance: the lesson's own audit rule needs a scope carve-out for frozen knowledge content, and TOOLS.md carries the exact 'frozen count vs live code' drift the sibling MCP probe named"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-28
updated: 2026-12-28
authorship_note: "agent-authored evidence log by unattended evolution agent (lane 1 stale-knowledge refresh support). Read-only probes only: git grep/ls-files, .gitignore read, tools/setup.py source read, module imports. No mutation outside this log + the lesson page banner."
sources:
  - id: probe-fix-mechanism-live-2026-12-28
    type: observation
    file: "read-only: .gitignore, .mcp.json.template, tools/setup.py (init_self_mcp), git ls-files"
    description: "Live read 2026-12-28 ~02:0x UTC: the lesson's corrective mechanism is intact in the hub repo. `.mcp.json` is gitignored (.gitignore lines 40-41, comment: 'The template .mcp.json.template is tracked as reference'); `.claude/settings.local.json` also ignored; `.mcp.json.template` is tracked with `{{BRAIN_ROOT}}` placeholders; `tools/setup.py` `init_self_mcp()` generates `.mcp.json` per-machine (idempotent, resolves brain root + interpreter at setup time). `git ls-files` confirms only the template is tracked — the real file never re-entered the index after the 2026-04-16 fix."
  - id: probe-system-python-fallback-2026-12-28
    type: observation
    file: "read-only: tools/setup.py init_self_mcp, host filesystem"
    description: "New nuance since April: this host has NO `.venv` (standing directive: system `python3` only, no venv bootstrapping). `init_self_mcp()` already handles this — it warns and falls back to `shutil.which('python3')` — so the portability fix survives the venv-less topology that the lesson's original Evidence 2 (`/home/jfortin/.venv/bin/python`) did not anticipate. The generator resolves whatever interpreter the machine actually has."
  - id: probe-audit-rule-scope-2026-12-28
    type: observation
    file: "read-only: git grep -l '/home/jfortin'"
    description: "Applying the lesson's own Applicability audit ('grep for /home/<user> in tracked files') today hits 219 tracked files. Almost all are frozen knowledge content — raw/ ingests, wiki/log evidence logs, session docs, backlog pages quoting operator directives — which the hub's adding≠discarding doctrine protects verbatim, and which are EVIDENCE about machine-specific state, not runtime config that breaks a clone. Runtime-config drift found: TOOLS.md line 496 says '21 tools registered' while tools/mcp_server.py now defines 28 `wiki_*` functions (same frozen-count-vs-live-code drift as the sibling 2026-12-28 MCP Integration Architecture probe); TOOLS.md also still prescribes `.venv/bin/python` invocations that do not exist on this venv-less host. The audit rule needs the carve-out: portability applies to RUNTIME config, not to historical knowledge artifacts."
tags: [evidence-log, ground-truth, portability, machine-specific, config, mcp, absolute-paths, setup-tooling, venv, frozen-counts, carrier-probe, read-only, "2026-12-28", evolution-agent]
---

# Ground-truth probe — Machine-Specific Config in VCS Is Aspirational Portability (2026-12-28)

## Summary

Read-only probe supporting the layered carrier-status banner on
[[machine-specific-config-in-vcs-is-aspirational-portability|Machine-Specific Config
in Version Control Is Aspirational Portability]] (`updated: 2026-04-22`, flagged stale
by `pipeline evolve --stale`: its DERIVED-FROM source Infrastructure Must Be
Reproducible, Not Manual moved 2026-12-28). The thesis **HOLDS** and the corrective
mechanism it prescribed is verified intact in the live repo. One scope nuance and one
drift finding, both annotated not corrected (adding ≠ discarding).

## Findings (all read-only, 2026-12-28)

1. **The fix is intact and unbroken.** `.mcp.json` is gitignored, only
   `.mcp.json.template` (with `{{BRAIN_ROOT}}` placeholders) is tracked, and
   `python3 -m tools.setup --init` → `init_self_mcp()` regenerates the real file
   per-machine. `git ls-files` shows the real file never re-entered the index after
   the 2026-04-16 `git rm --cached`. The template's own `_comment` field cites the
   operator directive note — the fix is self-documenting.

2. **The venv-less topology the lesson did not anticipate is handled.** This host
   runs system `python3` with no `.venv` (standing host directive). The generator
   already falls back to `shutil.which("python3")` with a warning, so the
   portability claim survives even where the original incident's
   `/home/jfortin/.venv/bin/python` path could never exist.

3. **The audit rule needs a scope carve-out.** The lesson's Applicability table says
   "audit for absolute paths in tracked files." Applied literally today, that grep
   hits 219 tracked files — nearly all frozen knowledge content (raw/ ingests,
   wiki/log probes, session docs, backlog pages quoting verbatim operator
   directives). Those are *evidence about* machine-specific state and are protected
   by the hub's adding≠discarding doctrine; they do not break a fresh clone because
   no runtime reads them. The portability rule scopes to **runtime config**
   (anything a consumer or tool executes); historical knowledge artifacts are a
   different category and must be annotated, never scrubbed.

4. **Frozen-count drift is live in TOOLS.md.** TOOLS.md §5 says "21 tools registered"
   while `tools/mcp_server.py` defines 28 `wiki_*` functions — the same
   read-the-code-not-frozen-counts pattern the sibling
   [[2026-12-28-mcp-integration-carrier-probe|MCP Integration Architecture probe]]
   documented. TOOLS.md also still prescribes `.venv/bin/python` invocations absent
   on this host. Flagged for the operator (executor config file, human edit lane —
   not lane-fixed, same treatment as the CLAUDE.md '17 relationship verbs' finding
   in the schema-is-real-product probe).
