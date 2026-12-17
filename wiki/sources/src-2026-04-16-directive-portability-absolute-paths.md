---
title: "Directive — Portability Audit and Fix Absolute Paths (2026-04-16)"
type: note
domain: log
status: synthesized
confidence: authoritative
maturity: seed
layer: 1
created: 2026-04-16
updated: 2026-12-14
sources:
  - id: 2026-04-16-directive-portability-absolute-paths
    type: note
    description: "Operator session directive on cross-machine portability issue with absolute paths"
    file: raw/notes/2026-04-16-directive-portability-absolute-paths.md
    author: operator
    published: 2026-04-16
    ingested: 2026-12-14
tags:
  - directive
  - portability
  - absolute-paths
  - mcp
  - config
  - cross-machine
---

# Directive — Portability Audit and Fix Absolute Paths

## Summary

Operator identified a portability gap: some configuration files use absolute paths `/home/jfortin/...` that break when the repo is cloned on another machine. Investigation confirmed `.mcp.json` as the critical case (committed with machine-specific paths). Operator authorized a fix plan and executed parallel work on the OpenArms side.

## Investigation Findings

### Critical (breaks cross-machine)
- `.mcp.json` — `command` and `cwd` fields contain `/home/jfortin/...` paths. MCP server won't load on another machine without manual edits.

### Low severity (dead entries, not executable)
- `.claude/settings.json` line 43 — one permission string with absolute path
- `wiki/config/contribution-policy.yaml` line 91 — `project_path_hints` hardcoded to `/home/jfortin/openarms`

### Informational (docstring/comment examples — not executed)
- `tools/{gateway,mcp_server,source_resolver,sister_project}.py` — help text examples
- `wiki/config/{wiki-schema,mcp-runtime-values}.yaml` — comment examples

### Not an issue
- `~/.cache/research-wiki/session-state.json` lives in user home, outside repo.

## Fix Plan Executed

1. **Add `setup.py --init` command** that generates `.mcp.json` per-machine
2. **Commit `.mcp.json.template`** as a reference artifact for manual edits
3. **Add `.mcp.json` to `.gitignore`** and remove from index (`git rm --cached .mcp.json`)
4. **Fix `wiki/config/contribution-policy.yaml`** — replace absolute path with `~/` form
5. **Update documentation** in README/AGENTS.md: "After clone, run `python3 -m tools.setup --init`"
6. **Update docstring examples** to use `~/` form (P2 polish)
7. **Capture as lesson** — meta-instance of *Aspirational Declaration*: "portability" declared without machine-agnostic config = aspirational

## Relationships

- **RELATES TO** [[2026-04-16-directive-continue-iterating-with-openarms|Continue Iterating with OpenArms]]
- **FEEDS INTO** new lesson on machine-specific config as Aspirational Declaration instance

## Key Takeaways

1. **Absolute paths in committed config break portability** — always prefer relative paths or `~/` expansions
2. **Template + ignore pattern is the standard** — commit a `.template` file, ignore the generated instance
3. **Operator directive drove the fix** — explicit authorization and parallel work accelerated resolution
4. **Docstring examples become anti-patterns** — update them to show the correct `~/` form
