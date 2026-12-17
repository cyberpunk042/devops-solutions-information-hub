---
title: "Synthesis — Decision: AICP Active-State Mechanism — `.aicp/state.yaml` per-repo with git-branch fallback"
aliases:
  - "AICP Active-State Mechanism Decision"
  - "AICP runtime state management"
type: source-synthesis
domain: backend-ai-platform-python
status: synthesized
confidence: high
maturity: seed
layer: 6
created: 2026-04-18
updated: 2026-12-10
sources:
  - id: aicp-active-state-mechanism-for-hooks
    type: decision
    file: raw/articles/from-aicp/decisions/01_drafts/aicp-active-state-mechanism-for-hooks.md
    description: "AICP decision adopting `.aicp/state.yaml` per-repo as primary active-task source with git-branch inference as advisory fallback."
    ingested: 2026-12-10
    author: aicp
    published: 2026-04-18
    derived_from:
      - pretooluse-hooks-layered-approach
      - model-quality-failure-prevention
tags:
  - decision
  - hooks
  - state
  - stage-gate
  - aicp
  - backend-ai-platform-python
  - transferable
  - pattern
  - runtime
---

# Synthesis — Decision: AICP Active-State Mechanism — `.aicp/state.yaml` per-repo with git-branch fallback

## Summary

AICP adopts **`.aicp/state.yaml` per-repo as the primary source of truth** for runtime active-task state, with **git-branch name inference as an advisory fallback** when the state file is missing or unreadable. This combination correctly handles multi-repo workflows (operator working on multiple projects with different active tasks), provides a sensible default when no state file exists, and integrates cleanly with AICP's existing YAML configuration patterns.

The decision rejects three alternatives:
1. **Global `~/.aicp/active-task.json`** — fails to partition state per-repo
2. **Pure git-branch inference** — lacks stage information and fails when branches don't follow conventions
3. **`.env` embedding** — inappropriate for transient runtime state

The schema is simple:
```yaml
active_task: T001
active_stage: implement
mode: edit
updated: 2026-04-18T12:34:56Z
```

## Key Insights

> [!abstract] Per-repo state partitions multi-repo workflows correctly
> AICP's operator works across 4 active projects (AICP, openfleet, second brain, NNRT). Per-repo state (`~/project-a/.aicp/state.yaml`, `~/project-b/.aicp/state.yaml`) correctly holds one active task PER REPO. A global state can hold only ONE active task.

> [!abstract] Branch-name fallback covers the bootstrap problem
> Fresh `git checkout` of a feature branch has no `.aicp/state.yaml`. Branch-name inference (`feat/T<id>-<slug>`) provides sensible defaults when the file doesn't exist yet. Many feature branches already follow AICP's commit conventions.

> [!abstract] YAML integrates with existing AICP patterns
> AICP operators already read `config/profiles/*.yaml`, `config/models/*.yaml`, `wiki/config/methodology.yaml`. Adding `.aicp/state.yaml` doesn't introduce a new format. Tools like `make profile-show` can extend to `state.yaml`.

> [!abstract] Gitignored state stays per-operator clean
> `.aicp/` is already gitignored. Operator-specific runtime state never commits. Multi-developer scenarios (each working on different tasks in same repo) work without state collisions.

> [!abstract] Layer B stage-gate extends existing pretool_safety.py in-place
> `tools/hooks/pretool_safety.py` already has R01-R04 deny rules. Layer B adds `check_stage_gate(tool_name, tool_input)` — same hook script, additional rules, no second hook process.

> [!abstract] Three-layer fallback enables graceful reversibility
> Remove state.yaml → falls back to branch-name → if branch doesn't match → Layer A only. Each removal layer is safe and reversible.

## Decision

> [!success] Adopt `.aicp/state.yaml` per-repo as primary; git-branch name as advisory fallback.

| Layer | Source | When used |
|-------|--------|-----------|
| **Primary** | `.aicp/state.yaml` (gitignored, per repo) | Whenever the file exists |
| **Fallback** | Git branch name pattern (e.g., `feat/T001-router-rewrite`) | When `.aicp/state.yaml` is missing or unreadable |
| **Final fallback** | "no active task" sentinel (hooks default to Layer A safety only) | When neither primary nor branch-name yields a task ID |

### Schema (v1)

```yaml
active_task: T001                # task ID, matches wiki/backlog/tasks/T<N>-<slug>.md
active_stage: implement          # current_stage; mirrors task frontmatter for hook performance
mode: edit                       # Three Permission Mode (think | edit | act)
updated: 2026-04-18T12:34:56Z    # ISO 8601; helps detect stale state
```

`.aicp/state.yaml.example` (committed template) ships with full comments.

## Alternatives Considered (and Rejected)

### Alternative 1: `~/.aicp/active-task.json` (global per-user)

Single file in user home, hook reads it for ALL Claude Code sessions.

> [!warning] Rejected: Global state fails when operator works across multiple repos (AICP, openfleet, second brain, NNRT). A global active-task can hold only ONE active task; per-repo state correctly holds one PER REPO.

### Alternative 2: Pure git-branch-name inference (no state file)

Parse git HEAD branch name for `^(feat|fix|refactor|docs|chore|test)/T(\d+)-`.

> [!warning] Rejected as primary: relies on naming convention (operators forget); doesn't capture per-task STAGE; doesn't support multi-task branches or task-less work. KEPT as fallback because it's the BEST available heuristic when no state.yaml exists.

### Alternative 3: `.aicp/state.yaml` only (no fallback)

Per-repo state file as sole source; if missing, hooks behave as if no task is active.

> [!warning] Rejected (the primary is BETTER WITH a fallback): on fresh checkout or after `rm .aicp/state.yaml`, the hook has no signal. Branch-name fallback covers the common case ("operator started a branch but hasn't run `aicp task switch <id>` yet").

### Alternative 4: Embed state in `.env`

Use existing `.env` mechanism: `AICP_ACTIVE_TASK=T001`, `AICP_ACTIVE_STAGE=implement`.

> [!warning] Rejected: `.env` is for SECRETS and stable config (per the `config-secrets` skill), not transient runtime state. Mixing transient state with `.env` invites accidental commits if an operator removes gitignore for `.env`.

### Alternative 5: SQLite or in-memory daemon

Run an aicp daemon that holds state in memory; hook queries via local socket.

> [!warning] Rejected: Huge complexity for single-record state. SQLite adds database dependency; daemon adds operational surface (must be running for hooks to work). Plain YAML at known path is simpler, zero runtime cost, survives restarts.

## Rationale

> [!info] Evidence-backed reasons
>
> 1. **Per-repo correctness for multi-repo operators.** AICP's operator works across 4 active projects. Per-repo state correctly partitions the concern.
>
> 2. **Branch-name fallback covers the bootstrap problem.** Fresh checkout has no `.aicp/state.yaml`. Branch name is the BEST available heuristic.
>
> 3. **YAML integrates with existing AICP patterns.** AICP operators already read YAML configs. Adding `.aicp/state.yaml` doesn't introduce a new format.
>
> 4. **Gitignored = per-operator clean.** `.aicp/` is already gitignored. Operator-specific state never commits.
>
> 5. **Layer A hook can be extended in-place.** `tools/hooks/pretool_safety.py` already exists with R01-R04 deny rules. Layer B adds `check_stage_gate()` — same hook script, additional rules.
>
> 6. **Reversibility is trivial.** Delete `.aicp/state.yaml` → hook falls back to branch-name → if branch doesn't match → only Layer A rules apply.

## Reversibility

**Easy** — three layers of fallback mean removal is graceful at any point:

- Stop using state.yaml: delete the file. Hook falls back to git-branch inference.
- Disable git-branch inference: edit hook to skip the fallback. Hook returns to Layer A behavior only.
- Remove Layer B entirely: delete the `check_stage_gate` function from the hook. Layer A rules still operational.

No dependencies break either direction.

### If reversed (remove Layer B):

- `.aicp/state.yaml` and `.aicp/state.yaml.example` become unused
- `tools/hooks/pretool_safety.py` loses the stage-gate check (Layer A R01-R04 still active)
- `aicp task` CLI subcommand becomes orphan tooling
- Skill rewrites reference state.yaml updates → those references become advisory

### If extended (add more state fields):

- `state.yaml` schema v2 could add: `active_milestone`, `active_epic`, `active_module`, `last_committed_at`, `operator`
- Each new field is additive; old hooks ignore unknown fields gracefully

### If integrated with skills:

- `feature-implement`'s Operation 4 (Update task state) already plans to write `current_stage: test` to task frontmatter; same operation can write `active_stage: test` to `.aicp/state.yaml` so hook sees transition immediately

## Dependencies

**Files to create/modify**:

- **NEW**: `.aicp/state.yaml.example` — committed template + comments
- **VERIFY**: `.gitignore` — confirms `.aicp/` already ignored
- **NEW**: `aicp/cli/state.py` — `state read()`, `state write()`, `state switch(task_id)` helpers (~60 lines)
- **NEW**: `aicp/cli/task.py` — `aicp task` subcommand surface (~80 lines)
- **MODIFIED**: `tools/hooks/pretool_safety.py` — add `check_stage_gate()` function, new `R05_STAGE_GATE` rule
- **MODIFIED**: `aicp/cli/main.py` — register the `task` subcommand
- **Tests**: `tests/test_state.py`, `tests/test_task_cli.py`, extension to existing hook tests

### Branch-name parsing pattern

Inferred task ID matches `^(feat|fix|refactor|docs|chore|test)/T(\d+)-`. Extracted task ID is `T<N>`. Hook then opens `wiki/backlog/tasks/T<N>-*.md` and reads `current_stage` from frontmatter.

If the branch doesn't match OR the task file doesn't exist, fallback fails gracefully → no Layer B enforcement, only Layer A.

### Stage-gate forbidden_zones lookup

`wiki/config/domain-profiles/backend-ai-platform-python.yaml` defines per-stage `forbidden_zones`. Hook reads it once on startup (cached), then for each Write/Edit/MultiEdit checks: does the file_path match any pattern in the active stage's forbidden_zones? If yes, deny with reason "Stage `<stage>` forbids writes to `<zone>` per backend-ai-platform-python domain profile."

## Relationships

- **BUILDS ON** [[4-tier router with profiles over hardcoded routing]] — Layer A decision enumerated this design space; this decision resolves it
- **BUILDS ON** [[model-quality-failure-prevention]] — the 60→98% enforcement evidence motivating Layer B
- **IMPLEMENTES** per-repo runtime state pattern (transferable to any project that needs hook-readable session state)
- **ENABLES** Layer B PreToolUse stage-gate enforcement — closes the per-stage compliance gap that AGENTS.md hard rules currently leave at instruction-only level
- **RELATES TO** [[Three Permission Modes]] — state.yaml's `mode` field is where the Three Permission Mode lives at runtime
- **RELATES TO** [[Profile as Coordination Bundle]] — `.aicp/state.yaml` is operator-state; profiles are deployment-state; both are coordination bundles at different layers
- **RELATES TO** feature-* skills — feature-implement / feature-test / feature-review's Operation 4 already updates task frontmatter; this decision adds `state.yaml` as a parallel update destination for hook performance

## Backlinks

[[4-tier router with profiles over hardcoded routing]]
[[model-quality-failure-prevention]]
[[Three Permission Modes]]
[[Profile as Coordination Bundle]]

## Implementation Notes

This decision is load-bearing for AICP's Layer B stage-gate hooks. The implementation path is straightforward:

1. Ship `.aicp/state.yaml.example` as committed template
2. Implement `aicp/cli/state.py` (read/write/switch helpers)
3. Implement `aicp/cli/task.py` (`task switch`, `task show`, `task list`)
4. Extend `tools/hooks/pretool_safety.py` with `check_stage_gate()` function
5. Register `task` subcommand in `aicp/cli/main.py`
6. Write tests for state read/write, CLI, and stage-gate behavior

The decision is **reversible** but **not trivial** — the CLI tools and hook extensions will need refactoring if AICP later switches to a different state mechanism.

## Source Notes

The source is an AICP decision document that evaluates three candidate active-task state mechanisms (global JSON, per-repo YAML, git-branch inference) and selects per-repo YAML with git-branch fallback as the optimal solution.

**High confidence**:
- Decision rationale (per-repo correctness for multi-repo operators)
- Schema definition (active_task, active_stage, mode, updated)
- Branch-name parsing pattern
- Stage-gate forbidden_zones lookup
- Reversibility layers

**Medium confidence** (authors' interpretation):
- "Branch-name fallback gives sensible default with zero operator burden"
- "YAML integrates with existing AICP patterns"
- "Layer A hook can be extended in-place"

The decision context matters: this is Layer B of AICP's PreToolUse hook design, closing the gap between instruction-level AGENTS.md rules and enforced stage-gate compliance.
