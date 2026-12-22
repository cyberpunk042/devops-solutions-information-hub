---
title: "Synthesis — Operator Directive (2026-04-16): Portability Audit and Fix Absolute Paths — Machine-Specific Config in VCS Is an Aspirational Portability Claim"
aliases:
  - "Synthesis — Portability Audit Directive (2026-04-16)"
  - "Directive — Portability Audit and Fix Absolute Paths"
type: source-synthesis
layer: 1
domain: cross-domain
status: synthesized
confidence: high
maturity: seed
created: 2026-12-21
updated: 2026-12-21
sources:
  - id: 2026-04-16-directive-portability-absolute-paths
    type: directive
    file: raw/notes/2026-04-16-directive-portability-absolute-paths.md
    title: "Directive — Portability Audit and Fix Absolute Paths (2026-04-16), verbatim"
    description: "Operator noticed that configuration using absolute paths (/home/jfortin/...) breaks when the repo transfers to another machine, authorized investigation and the fix plan, and pulled on the OpenArms side in parallel. The note records the audit findings (severity-tiered), the executed fix plan (setup.py --init generating .mcp.json per machine, template committed, .gitignore + git rm --cached, ~/-form migration, doc updates), and the lesson capture: declaring 'portability' while shipping machine-specific config in VCS is an instance of Aspirational Declaration."
    ingested: 2026-04-16
tags:
  - operator-directive
  - verbatim
  - portability
  - absolute-paths
  - mcp
  - config
  - cross-machine
  - aspirational-declaration
  - source-synthesis
relationships:
  - verb: RELATES TO
    targets:
      - "[[src-2026-04-16-directive-continue-iterating-with-openarms|Synthesis — Operator Directive (2026-04-16): Continue Iterating with OpenArms]]"
  - verb: FEEDS INTO
    targets:
      - "[[machine-specific-config-in-vcs-is-aspirational-portability|Lesson — Machine-Specific Config in VCS Is Aspirational Portability]]"
      - "[[declarations-are-aspirational-until-infrastructure-verifies-them|Lesson — Declarations Are Aspirational Until Infrastructure Verifies Them]]"
---

# Synthesis — Operator Directive (2026-04-16): Portability Audit and Fix Absolute Paths

> [!info] Reference Card
>
> | Field | Value |
> |---|---|
> | **Directive** | Portability audit + fix absolute paths |
> | **Date** | 2026-04-16 (sacrosanct verbatim, logged BEFORE acting) |
> | **Trigger** | "I think there is an issue somewhere where we are configuring using absolute paths so its not compatible when I transfer to another machine." |
> | **Critical case** | `.mcp.json` — `command`/`cwd` with `/home/jfortin/...`; MCP server won't load on another machine |
> | **Fix** | `setup.py --init` generates `.mcp.json` per machine; `.mcp.json.template` committed; `.mcp.json` gitignored + `git rm --cached` |
> | **Lesson captured** | Machine-specific config in VCS = Aspirational Declaration instance |

## Summary

This raw note captures a sacrosanct operator directive from 2026-04-16: the operator identified that some configuration files use absolute paths (`/home/jfortin/...`) that break when the repo is cloned on another machine, and authorized investigation before continuing ("lets investigate that before we continue"), while pulling on the OpenArms side in parallel. The audit that followed tiered the findings by real severity: **critical** — `.mcp.json` carries machine-specific `command` and `cwd` paths and is committed, so the MCP server simply won't load on another machine; **low** — one permission string in `.claude/settings.json` and a hardcoded `project_path_hints` in `wiki/config/contribution-policy.yaml` (dead entries, not executed); **informational** — docstring/comment examples in `tools/*.py` and `wiki/config/*.yaml` (not executed); **not an issue** — session state under `~/.cache/` lives in the user home, outside the repo. The executed fix plan has seven steps: a `setup.py --init` command that generates `.mcp.json` per machine; committing `.mcp.json.template` as a reference artifact; adding `.mcp.json` to `.gitignore` plus `git rm --cached`; migrating the contribution-policy path to `~/` form; updating README/AGENTS.md to instruct "after clone, run `python3 -m tools.setup --init`"; polishing docstring examples to `~/` form (P2); and capturing the meta-instance as a lesson — declaring "portability" while shipping machine-specific config is an **Aspirational Declaration**.

## Key Insights

> [!tip] The load-bearing pattern
> A portability claim is only real if the config that must differ per machine is GENERATED per machine, not committed. Template + gitignore + init command is the standard three-piece remedy.

### 1. Severity tiering by executability, not by path presence

The audit does not flag every occurrence of `/home/jfortin/` — it tiers by whether the path is actually executed. `.mcp.json` breaks because the harness reads `command`/`cwd` from it; a permission string or a `project_path_hints` entry that nothing reads is dead weight, and docstring examples are documentation. The distinction — executable config vs. inert text — is what makes the fix plan cheap: only the executable surface needs the generate-per-machine treatment; the rest is P2 polish.

### 2. Generated-per-machine beats templated-at-clone-time by one step

The chosen remedy is not merely "commit a template and copy it" — the fix goes through `setup.py --init` so the per-machine file is *produced by tooling* the operator already runs post-clone, and README/AGENTS.md wire that step into the documented clone procedure. This converts a manual ritual (easy to forget, silently machine-bound) into an initialized, checkable one. It is the same posture as the lesson's cure: infrastructure verifies what a declaration claims.

### 3. The git-untracking step is the one that is easy to skip and hard to undo

`git rm --cached .mcp.json` + `.gitignore` is the step that actually ends the bleeding — until it runs, every clone keeps receiving the wrong machine's paths in history. The note records it explicitly in the plan (step 3), which matters because the failure mode of skipping it is invisible: the repo "works" on the original machine forever and only breaks at transfer time, exactly when the operator discovers it.

### 4. Captured as a named lesson immediately

The directive's final step routes the incident into the lesson layer as a meta-instance of **Aspirational Declaration** — "portability" declared without machine-agnostic config — which joins the draft lesson `machine-specific-config-in-vcs-is-aspirational-portability` and the broader principle that declarations are aspirational until infrastructure verifies them. The incident is not left as an anecdote; it is folded into the wiki's standing failure taxonomy.

## Deep Analysis

The note is a compact instance of a general property of multi-machine agent stacks: the second brain and its sister projects are cloned onto multiple hosts (the note records the operator pulling on the OpenArms side the same day), so any committed absolute path is a latent fork-bomb — harmless until the moment it is needed. The audit's tiering (executable vs. dead vs. documentation) plus the generate-per-machine remedy is the minimal correct response, and the plan's documentation step ("after clone, run `python3 -m tools.setup --init`") closes the loop by making the initialization part of the documented entry path rather than tribal knowledge.

> [!warning] Constraint honored during synthesis
> The fix plan as recorded is historical state of the 2026-04-16 session (branch/commit specifics live in the sister session logs, not this note). This synthesis reports what the note says was executed; it does not re-verify current repo state.

## Relationships

- RELATES TO: [[src-2026-04-16-directive-continue-iterating-with-openarms|Synthesis — Operator Directive (2026-04-16): Continue Iterating with OpenArms]] (same-day arc; the operator was pulling on OpenArms while this audit ran)
- FEEDS INTO: [[machine-specific-config-in-vcs-is-aspirational-portability|Lesson — Machine-Specific Config in VCS Is Aspirational Portability]] (the lesson this directive mandated capturing)
- FEEDS INTO: [[declarations-are-aspirational-until-infrastructure-verifies-them|Lesson — Declarations Are Aspirational Until Infrastructure Verifies Them]] (the general principle this incident instantiates)
- RELATES TO: [[infrastructure-must-be-reproducible-not-manual|Lesson — Infrastructure Must Be Reproducible, Not Manual]] (the init-command remedy is reproducibility tooling)

## Backlinks

[[Synthesis — Operator Directive (2026-04-16): Continue Iterating with OpenArms]]
[[Lesson — Machine-Specific Config in VCS Is Aspirational Portability]]
[[Lesson — Declarations Are Aspirational Until Infrastructure Verifies Them]]
[[Lesson — Infrastructure Must Be Reproducible, Not Manual]]
