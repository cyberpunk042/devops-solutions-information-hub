---
title: "AI Authority-Partition Patterns — Operator-Selected Permission Tiers and Hook-Readable Active State"
aliases:
  - "Permission Modes + Active State Patterns"
  - "Monotonic Authority Tiers (Think / Edit / Act)"
  - "AI Authority-Partition Patterns — Permission Tiers + Hook-Readable Active State"
type: concept
domain: ai-infrastructure
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-21
updated: 2026-12-23
sources:
  - id: aicp-three-permission-modes-draft
    type: article
    file: raw/articles/from-aicp/patterns/01_drafts/three-permission-modes-think-edit-act.md
    title: "Pattern: Three Permission Modes (Think / Edit / Act) — AICP contribution draft (2026-04-18)"
    description: "AICP's pattern spec for partitioning AI authority into three operator-selected, monotonically ordered tiers (Think ⊂ Edit ⊂ Act), mechanically enforced server-side, and used as the primary routing dimension correlated with cost-of-mistake (profiles set force_cloud_modes: [edit, act]). Includes the pattern reference card (per-mode MAY/MAY-NOT + default backend), four correctness properties, four instances (AICP CLAUDE.md/AGENTS.md, profiles' force_cloud_modes, aicp/guardrails/, Claude Code Plan Mode as cross-platform validation), when-to-apply/when-NOT, tradeoffs, and four documented failure modes."
  - id: aicp-active-state-decision-draft
    type: article
    file: raw/articles/from-aicp/decisions/01_drafts/aicp-active-state-mechanism-for-hooks.md
    title: "Decision: AICP active-state mechanism — `.aicp/state.yaml` per-repo with git-branch fallback (AICP contribution draft, 2026-04-18)"
    description: "AICP's 184-line decision resolving the Layer-B blocker 'what task + stage am I in right now?': `.aicp/state.yaml` per repo (gitignored; active_task / active_stage / mode / updated) as primary source of truth, git-branch-name inference (^(feat|fix|refactor|docs|chore|test)/T<id>- → task file → current_stage frontmatter) as advisory fallback, and a no-active-task sentinel (Layer A rules only) as final fallback. Five rejected alternatives argued: global ~/.aicp/active-task.json, pure branch inference, state-file-only, .env embedding, SQLite/daemon."
  - id: src-aicp-contribution-drafts-enforcement-runtime
    type: article
    file: wiki/sources/ai-infrastructure/src-aicp-contribution-drafts-enforcement-runtime-2026-04-18.md
    title: "Existing vault synthesis of the five-draft enforcement+runtime cluster (2026-04-18)"
    description: "Prior synthesis covering the same cluster at cluster level; this page extracts the two authority/state patterns as transferable domain concepts."
tags:
  - permission-modes
  - authority-tiers
  - think-edit-act
  - mechanical-enforcement
  - hooks
  - state-yaml
  - stage-gate
  - routing
  - aicp
  - ai-infrastructure
  - source-synthesis
relationships:
  - verb: DERIVED FROM
    targets:
      - "[[src-aicp-contribution-drafts-enforcement-runtime-2026-04-18|Synthesis — AICP Contribution Drafts: Enforcement + Runtime Cluster (2026-04-18)]]"
  - verb: RELATES TO
    targets:
      - "[[src-aicp-4-tier-router-with-profiles-2026-04-18|Synthesis — AICP 4-Tier Router with Configurable Profiles (2026-04-18)]]"
      - "[[src-aicp-profile-as-coordination-bundle-2026-04-18|Synthesis — AICP Profile as Coordination Bundle (2026-04-18)]]"
      - "[[src-aicp-reliability-stack-patterns-circuit-breaker-dlq-2026-04-19|Synthesis — AICP Reliability Stack Patterns (2026-04-19)]]"
      - "[[src-devops-control-plane-architecture|Synthesis — DevOps Control Plane docs architecture]]"
  - verb: COMPLEMENTS
    targets:
      - "[[stage-gate-methodology|Stage-Gate Methodology]]"
---

# AI Authority-Partition Patterns — Permission Tiers + Hook-Readable Active State

## Summary

Two of the AICP contribution drafts (staged 2026-04-18 in `raw/articles/from-aicp/`, contributed from `~/devops-expert-local-ai`, since ingested into `wiki/patterns/01_drafts/` and `wiki/decisions/01_drafts/`) specify a transferable **authority-partition architecture** for AI orchestration: (1) **Three Permission Modes** — authority partitioned into three monotonically ordered tiers (**Think** ⊂ **Edit** ⊂ **Act**), selected by the operator before the session and *mechanically* enforced rather than instructed; and (2) the **active-state mechanism** that makes such enforcement possible — a per-repo, gitignored `.aicp/state.yaml` answering "what task + stage + mode am I in right now?", with git-branch-name inference as an advisory fallback and a no-task sentinel as the final fallback. Together they answer a question every tool-calling agent platform eventually hits: how does a runtime *know* the operator's current intent, and how does it *enforce* authority boundaries without trusting the model's self-report? The cluster's motivating evidence is the vault's own enforcement ladder — instruction-only compliance ≈25%, structured rules ≈60%, deterministic hooks/enforcement ≈98% — which both drafts refuse to argue against: modes that are only prompt text fail the compliance bar by construction.

> [!info] Reference card
> - **Source drafts:** `three-permission-modes-think-edit-act.md` (pattern, 2026-04-18) and `aicp-active-state-mechanism-for-hooks.md` (decision, 2026-04-18)
> - **Origin:** AICP (`~/devops-expert-local-ai`), contributed to this vault as `contribution_status: pending-review` drafts; the cluster-level synthesis lives at [[src-aicp-contribution-drafts-enforcement-runtime-2026-04-18|Enforcement + Runtime Cluster]]
> - **Mode tiers:** Think (read/analyze/plan) · Edit (scoped writes, diffs) · Act (commands, workflows) — monotonic, operator-selected, mechanically enforced
> - **State substrate:** `.aicp/state.yaml` per repo (gitignored) → branch-name fallback → no-task sentinel
> - **Reversibility (state decision):** easy — three-layer fallback degrades gracefully at every removal step
> - **Cross-platform validation:** Claude Code's Plan Mode is structurally a Think instance; AICP names all three tiers explicitly

## Key Insights

- **Authority is monotonic and tiered, not binary.** Think ⊂ Edit ⊂ Act; the middle tier exists because operators want review-before-apply semantics. Collapsing to two modes loses the diff-review workflow.
- **Enforcement must be mechanical to count.** Both drafts cite the same evidence chain (instructions ~25% → structured rules ~60% → deterministic enforcement ~98%) and refuse instruction-only designs: hooks reject tool calls regardless of model intent; guardrails reject Write/Edit in Think mode regardless of what the model claims.
- **Authority transitions are operator operations.** The AI cannot self-promote its own mode — self-promotion defeats the entire control model.
- **Authority IS a routing dimension.** Higher tiers carry higher cost-of-mistake, which justifies stronger backends; `force_cloud_modes: [edit, act]` makes that correlation an explicit profile setting rather than an accident of caller choice.
- **State belongs in its own gitignored file, per repo.** `.env` is for secrets and stable config; transient per-task runtime state with a different lifecycle gets `.aicp/state.yaml`. The three-layer fallback (file → branch name → sentinel) makes removal graceful at every step.
- **Independent convergence validates the partition.** Claude Code's Plan Mode (Anthropic) and AICP's Think tier are structurally identical designs from independent teams — evidence the three-way partition reflects a real design constraint.

## Deep Analysis

### Pattern 1 — Three Permission Modes (Think / Edit / Act)

The pattern partitions AI authority into three tiers. **Authority is monotonic**: Edit has every Think capability plus writes; Act has every Edit capability plus command execution. Tier selection happens **before** the session begins — the operator chooses based on the goal and how much autonomous authority they are comfortable granting.

| Mode | AI MAY | AI MAY NOT | Default backend |
|------|--------|-----------|-----------------|
| **Think** | Read files, search, analyze, plan, propose, summarize, read-only MCP tools | Modify files, run commands, write to disk, invoke side-effecting tools | local (cheaper — analysis dominant) |
| **Edit** | All Think capabilities + Write/Edit tools targeting explicit scope, produce diffs | Run shell commands beyond a small allowlist, push to remote, deploy | cloud (configurable per profile — diff quality matters) |
| **Act** | All Edit capabilities + Bash, scripts, deploy/test workflows | Bypass guardrails (no mode → no enforcement) | cloud (most authority demands strongest model) |

### The four correctness properties

1. **Mechanical enforcement, not instructional.** "You're in Think mode, don't write" achieves the ~25% compliance baseline; a runtime check that REJECTS Write tool calls in Think mode regardless of what the AI claims achieves ~98%. The pattern requires Level 2+ enforcement — instruction-only is insufficient.
2. **Tier transitions are explicit operator operations.** The AI does not self-promote. An AI in Think mode asking "should I switch to Edit?" is asking correctly — the answer comes from the operator.
3. **Per-tier backend coupling is a profile choice.** AICP profiles carry `force_cloud_modes: [edit, act]` so Edit and Act sessions route to the stronger cloud backend even on local-first profiles: mode is **the primary routing dimension correlated with cost-of-mistake**.
4. **Modes COMPOSE with stage gates.** Modes are SESSION-level authority; stages (e.g. the Document→Design→Scaffold→Implement→Test chain in [[stage-gate-methodology|Stage-Gate Methodology]]) are TASK-level scope. A task in `document` stage in `Edit` mode still carries its stage's forbidden zones. Both layer.

### Documented failure modes

- **Two modes only** (Think vs Act) — collapses the diff-producing middle tier; operators want "I'll review the diff before applying" semantics that Edit provides.
- **Three names but no enforcement** — mode is just instruction text in the prompt; fails the compliance bar.
- **AI self-promotion** — mode set in-session by the model ("I'll switch to autonomous mode now") defeats operator control.
- **Modes not composing** with other authority dimensions (scope, stage, role) — over-loads mode as the only authority knob.

### When to apply / not apply

> [!tip] Apply when
> The platform's AI can invoke side-effecting tools (Write, Edit, Bash, deploy); deployments mix exploratory and operational sessions; cost-sensitive routing can exploit mode↔backend coupling; compliance contexts need the session's auth tier in the audit log; teams have mixed trust profiles (junior contributors get Think-only).

> [!warning] Do NOT apply for
> Single-purpose chatbots that never write (no Edit/Act tiers exist); fully autonomous systems with no human in the loop (mode selection assumes an operator — such systems need capability-based authorization instead); read-only assistants ("Think" is the only mode); or workloads where a binary tool-use toggle already suffices (three modes is over-engineering).

### Instances

1. **AICP CLAUDE.md + AGENTS.md** — definition lives in CLAUDE.md `## Architecture > Three Permission Modes` (operator-facing); enforcement lives in `aicp/core/modes.py` (machine-readable per-mode tool allowlists).
2. **AICP profiles' `force_cloud_modes`** — the profile system encodes per-mode routing (`[edit, act]` in the default profile).
3. **AICP guardrails (`aicp/guardrails/`)** — server-side enforcement: Think-mode Write/Edit calls are rejected before they reach any backend; the AI cannot talk its way out.
4. **Claude Code Plan Mode** — Anthropic's Plan Mode is structurally identical to Think; Claude Code does not name an Edit tier explicitly and has no formal Act tier. Two independent designs landing on the same partition is evidence the pattern reflects a real design constraint, not an AICP idiosyncrasy.

### Tradeoffs

| Cost | Mitigation |
|------|-----------|
| Per-session mode choice is cognitive overhead | Default new sessions to Think (lowest-authority default); upgrade explicitly |
| In-session transitions need restart or per-tool prompts | AICP defaults to per-session mode (set once, valid for the session) |
| Three names to remember | Names map to intuition (Think → Edit → Act); prompts surface the active mode |
| Mode + stage + role + scope = 4 authority dimensions | Each axis adds enforcement signal; the profile system bundles mode settings so operators tune one knob |

### Pattern 2 — Hook-Readable Active State (`.aicp/state.yaml`)

Mechanical enforcement of modes AND stage gates needs a runtime answer to "what task + stage + mode am I in right now?". AICP's decision adopts a three-layer resolution:

| Layer | Source | When used |
|-------|--------|-----------|
| **Primary** | `.aicp/state.yaml` (gitignored, per repo) | Whenever the file exists |
| **Fallback** | Git branch name (`^(feat\|fix\|refactor\|docs\|chore\|test)/T<id>-` → task file → `current_stage` frontmatter) | When state.yaml is missing or unreadable |
| **Final fallback** | "no active task" sentinel — hooks default to no per-stage enforcement; only the stateless Layer A safety rules apply | When neither yields a task ID |

State schema v1 (four fields): `active_task` (task ID matching `wiki/backlog/tasks/T<N>-<slug>.md`), `active_stage` (mirrors task frontmatter for hook performance), `mode` (think/edit/act — where the permission tier lives at runtime), `updated` (ISO 8601, detects stale state). Writers: `aicp task switch <id>` CLI, feature skills advancing task stages, or manual edit.

### Why per-repo (the five rejected alternatives)

- **Global `~/.aicp/active-task.json`** — wrong for multi-repo operators: a global file holds ONE active task, but the operator works across 4 projects (AICP, openfleet, second brain, NNRT); per-repo state correctly partitions the concern and moves with `cd`.
- **Pure branch-name inference as primary** — relies on naming conventions (operators forget; auto-generated branches drift), captures no STAGE (current_stage lives in task frontmatter, not the branch name), and can't represent multi-task or task-less work. Kept as *fallback* because it bootstraps fresh checkouts for free.
- **State-file-only (no fallback)** — a fresh checkout would give hooks no signal at all until the operator remembers `aicp task switch`; the fallback costs one extra check and covers the bootstrap case.
- **Embedding in `.env`** — `.env` is for secrets and stable config; transient per-task state with a different lifecycle invites accidental commits (deleting a gitignore to share a snippet would leak the active task ID). Different lifecycle → different file.
- **SQLite or an in-memory daemon** — huge complexity for a single record; a daemon adds operational surface (must be running for hooks to work). A plain YAML file at a known path has zero runtime cost and survives restarts.

### Enforcement wiring

The state file feeds the same hook that ships the stateless safety baseline: `tools/hooks/pretool_safety.py` already carries Layer A deny rules R01-R04 (`sudo`, `.git/` writes, `.env*` writes, `git push --force`); Layer B adds `check_stage_gate(tool_name, tool_input)` → new rule `R05_STAGE_GATE` reading state.yaml + the domain profile's per-stage `forbidden_zones` and denying Write/Edit/MultiEdit matches with a reason naming the stage and zone. Because `.aicp/` is gitignored, per-operator state never lands in commits and multi-developer scenarios don't collide.

> [!tip] The transferable core
> Enforcement that depends on runtime state needs the state itself to be (a) per-workspace (multi-repo correctness), (b) bootstrap-able without operator ceremony (branch-name fallback), (c) gitignored (per-operator, never committed), and (d) gracefully degradable (sentinel → baseline rules only). Remove any layer and the system degrades to the next, which is why reversibility is rated **easy**.

### How the two patterns compose

The state file's `mode` field is where the permission tier lives at runtime, closing the loop: the operator selects the mode, the CLI/skills write it to `.aicp/state.yaml`, the hook reads it on every Write/Edit/Bash call, and the profiles carry the routing consequence (`force_cloud_modes`). Modes are session-level authority, stages are task-level scope, paths are file-level scope — three composable enforcement layers, all mechanical. This is the AICP instantiation of the vault's own governing principle: **Infrastructure > Instructions** (prose 25% → tables 60% → deterministic infrastructure 100%+).

## Relationships

- DERIVED FROM: [[src-aicp-contribution-drafts-enforcement-runtime-2026-04-18|Synthesis — AICP Contribution Drafts: Enforcement + Runtime Cluster (2026-04-18)]] — the cluster-level synthesis this concept page extracts the two authority/state patterns from
- RELATES TO: [[src-aicp-4-tier-router-with-profiles-2026-04-18|Synthesis — AICP 4-Tier Router (2026-04-18)]] — `force_cloud_modes` is the mechanism that makes mode a routing dimension; the router's tier-1 backend is the LocalAI runtime
- RELATES TO: [[src-aicp-profile-as-coordination-bundle-2026-04-18|Synthesis — AICP Profile Coordination Bundle (2026-04-18)]] — profiles are deployment-state coordination bundles; `.aicp/state.yaml` is operator-state at a different layer
- RELATES TO: [[src-aicp-reliability-stack-patterns-circuit-breaker-dlq-2026-04-19|Synthesis — AICP Reliability Stack (2026-04-19)]] — protects the swap-on-demand runtime that mode-gated sessions dispatch through
- COMPLEMENTS: [[stage-gate-methodology|Stage-Gate Methodology]] — stages are task-level scope; modes are session-level authority; both must compose for stage-gate enforcement

> [!question] Open questions
> - **Mode transitions mid-session**: the draft defaults to per-session mode with restart; how should a platform handle an operator who needs Edit→Act escalation without losing context? (Requires: empirical data from AICP sessions on restart cost vs per-tool authorization friction.)
> - **Unattended runs vs modes**: the pattern explicitly excludes fully autonomous systems ("mode selection assumes an operator"). This vault's own cron/unattended agents sit outside the pattern — what authority mechanism (capability-based authorization, signed commands) applies to them? (Requires: research on unattended-agent authority models; compare with this hub's own unattended contract.)
> - **Stale-state detection**: schema v1 carries `updated` but no policy — when should a stale state.yaml trigger a re-prompt vs silently degrade to branch inference? (Requires: AICP operational experience.)

## Backlinks

[[Synthesis — AICP Contribution Drafts: Enforcement + Runtime Cluster (2026-04-18)]]
[[Synthesis — AICP 4-Tier Router (2026-04-18)]]
[[Synthesis — AICP Profile Coordination Bundle (2026-04-18)]]
[[Synthesis — AICP Reliability Stack (2026-04-19)]]
[[stage-gate-methodology|Stage-Gate Methodology]]
[[three-permission-modes-think-edit-act|Three Permission Modes (Think / Edit / Act) — Operator-Selected AI Authority Tiers]]
