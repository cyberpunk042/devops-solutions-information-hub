---
title: "OpenFleet Agent Hooks — Per-Role Structural Enforcement via Claude Code Hooks: Commit Format, Review Quality, and Contribution Gates as Code"
aliases:
  - "OpenFleet Agent Hooks synthesis"
  - "Synthesis — OpenFleet Agent Hooks"
type: source-synthesis
layer: 1
maturity: seed
domain: ai-agents
status: synthesized
confidence: high
created: 2026-12-19
updated: 2026-12-19
sources:
  - id: openfleet-agent-hooks
    type: documentation
    file: raw/articles/openfleet-agent-hooks.yaml
    description: "OpenFleet agent hooks config (313 lines) — declarative YAML of Claude Code PreToolUse/PostToolUse hooks that enforce conventional-commit format, progress-trail-before-completion, meaningful review comments, and per-role contribution quality gates; drives scripts/configure-agent-settings.sh to write hooks into each agent's .claude/settings.json."
    ingested: 2026-04-18
tags: [openfleet, hooks, enforcement, claude-code, pre-tool-use, post-tool-use, role-based-enforcement, quality-gates, conventional-commits, trail-logging, source-synthesis]
---

# OpenFleet Agent Hooks — Per-Role Structural Enforcement via Claude Code Hooks

## Summary

The OpenFleet `agent-hooks.yaml` file (313 lines) is the fleet's declarative enforcement layer: a single YAML config of Claude Code hooks that fire on lifecycle events (PreToolUse, PostToolUse, SessionStart) and enforce agent behavior *structurally* — "the agent cannot bypass them." A deployment script (`scripts/configure-agent-settings.sh`) reads the file and writes the hooks into each agent's `.claude/settings.json` alongside permissions and effort settings. It defines two hook types (`command` — shell with exit-code semantics 0=allow / 1=warn / 2=block; and `http` — async POST for future monitoring), two default hooks for ALL agents (conventional-commit format enforcement on `fleet_commit`, and a warn-if-no-progress-trail gate on `fleet_task_complete`), a PostToolUse trail-recording hook that logs every state-modifying tool call to `.fleet-trail.log`, and seven role-specific hooks (software-engineer, fleet-ops, devsecops-expert, project-manager, architect, qa-engineer, devops, ux-designer, accountability-generator) that gate each role's signature tool call on a quality property — tests-run-before-completion, ≥20-char approval comments, task-creation field completeness, file references in design inputs, TC-XXX format in QA definitions, infra-change commit verification, states-plus-accessibility in UX specs, and evidence detail in compliance alerts.

> [!info] Reference Card
>
> | Attribute | Value |
> |-----------|-------|
> | File | OpenFleet `agent-hooks.yaml` (313 lines), ingested 2026-04-18 |
> | Deployment path | YAML → `scripts/configure-agent-settings.sh` → per-agent `.claude/settings.json` |
> | Hook types | `command` (exit 0/1/2 = allow/warn/block) and `http` (async, monitoring-future) |
> | Events used | PreToolUse, PostToolUse (SessionStart monitoring stub commented out) |
> | Default hooks | 2 (commit format block; progress-trail warn) + 1 PostToolUse trail recorder |
> | Roles with hooks | software-engineer, fleet-ops, devsecops-expert, project-manager, architect, qa-engineer, devops, ux-designer, accountability-generator |
> | Upstream sources cited in file | `tools-system-directives-and-usage.md` (Type 7 hook directives), `strategic-agent-capabilities-research.md`, `fleet-elevation/20-ai-behavior.md` (anti-corruption Line 1) |

## Key Insights

> [!tip] Hooks-as-code: one YAML file is the fleet's entire behavioral constitution
> Every quality rule the fleet cares about — commit format, review depth, test execution, design specificity — is expressed as a small Python or bash snippet attached to a specific `fleet_*` tool matcher. The config is data: adding a new gate means adding a YAML block, not editing prose instructions and hoping for compliance. This is the [[Enforcement Hook Patterns|Enforcement Hook Patterns]] pattern operating as a deployable artifact, and it directly implements the measured principle that prose instructions achieve ≈25% compliance while hooks achieve 100% — the same evidence chain behind [[Infrastructure Enforcement Proves Instructions Fail|Infrastructure Enforcement Proves Instructions Fail]].

- **Exit-code discipline separates warn from block.** Only two hooks in the whole file use `exit 2` (block): malformed conventional-commit messages and too-short approval/rejection comments. Everything else — missing tests, missing progress reports, incomplete task fields, weak design inputs — uses `exit 1` (warn). The distinction is deliberate and appears in comments ("warn but don't block (exit 2 would block)"): hard blocks are reserved for failures that would corrupt a downstream system's data (commit history parseability, review-trail meaningfulness), while soft warnings nudge without stalling work. This mirrors the validated lesson that [[Enforcement Must Be Mindful — Hard Blocks Need Justified Bypass|enforcement must be mindful]]: not every gate deserves to be a wall.

- **The commit-message hook is a data-integrity gate, not a style nit.** The regex `^(feat|fix|refactor|test|docs|chore|ci|style|perf)\(.+\): .+ \[task:[a-f0-9]{8}\]$` requires a conventional type, a scope, AND a task-hash trailer — because the fleet's traceability chain (task → commit → review → contribution) is built on parsing these messages. A malformed commit silently breaks the chain, so format violations are the rare hard block.

- **Progress-trail-before-completion closes the "out of nowhere" failure.** The `fleet_task_complete` hook greps `.fleet-trail.log` for prior `fleet_task_progress` events (or commits) from the same agent, and warns if neither exists. The stated rationale is reviewability: "Fleet-ops needs progress trail to do a meaningful review. Completing 'out of nowhere' means the review has no context about what happened during work." The PostToolUse trail-recorder complements it by guaranteeing the log is never empty for state-modifying tools — "even if individual tools forget to record." This is defense-in-depth at the observability layer, feeding the same review pipeline as the [[Three Lines of Defense — Immune System for Agent Quality|immune system]].

- **Every role hook targets that role's characteristic failure mode.** The mapping is one gate per known degradation: fleet-ops rubber-stamps approvals → minimum comment length with content requirements ("Explain WHAT was verified, not just 'looks good'"); project-manager dispatches tasks with missing fields → warn listing exactly which fields cascade into "dispatch quality, model selection, and contributions"; architects write vague designs → warn unless the contribution contains a file/dir path regex match ("Engineers need SPECIFIC target files"); QA writes unstructured test definitions → require TC-XXX tokens because "TC-XXX criteria become validation checkpoints during review"; UX designers skip states/a11y → warn unless the spec mentions loading/empty/error states AND accessibility keywords, with the pointed line "Engineers will skip what you do not specify." This is [[Per-Role Command Architecture|per-role architecture]] extended from command sets to *quality gates* — each role gets a hook calibrated to how that role fails, not a generic lint.

- **The software-engineer test hook reads the trail, not the filesystem.** "Were tests run?" is answered by grepping the session trail for `pytest|test_` rather than by re-running or inspecting artifacts — cheap, session-scoped, and consistent with the trail as the fleet's single source of behavioral truth. It also embeds the remediation command in the warning text, making the hook self-documenting.

- **Plugins own the hooks this file delegates.** The header notes three plugin-provided hook sets — `security-guidance` (9 PreToolUse devsecops patterns), `safety-net` (destructive-command detection, all agents), and `superpowers` (SessionStart skill injection) — keeping the YAML focused on fleet-workflow enforcement while security and safety hooks ship separately. The devsecops-expert role hook is explicitly a *reminder* (`exit 0`) because "the tool itself enforces the actual check" — enforcement lives in one place, not duplicated at two layers.

- **Monitoring is designed but deliberately dormant.** A commented `monitoring:` block shows the intended PO observation stream: PostToolUse `.*` matcher and SessionStart events POSTed asynchronously (`type: http, async: true`) to a dashboard. The fleet deferred it until "a monitoring service is available" — the hook substrate was built first, the consumer later, consistent with the [[Infrastructure Over Instructions|Infrastructure > Instructions]] sequencing.

> [!warning] Deployment detail worth preserving: Claude Code's nested hook schema
> The file closes with the exact `.claude/settings.json` shape — hooks are NOT a flat list; each matcher owns a *list* of hooks (`{"matcher": ..., "hooks": [...]}`). Any tooling that generates or rewrites hook settings must respect this nesting, or Claude Code silently ignores the entries. The generate-from-YAML approach (`configure-agent-settings.sh`) sidesteps hand-editing errors entirely.

## Deep Analysis

Read against the rest of the OpenFleet corpus, `agent-hooks.yaml` is the operational payload of the ecosystem's central claim — that agent governance belongs in infrastructure, not in prompt prose. [[OpenFleet CLAUDE.md — The Claude Code Delta|CLAUDE.md]] states the principle and its measured evidence (25% vs 100%); this file is the principle compiled into deployable configuration. The [[OpenFleet Fleet Architecture — Immune System, Dispatch, and Tiers|fleet architecture]] describes the immune system as prevention → detection → correction with a hidden doctor; the hooks are the *prevention* line made concrete: disease classes named in the immune-system doc (rubber-stamp approvals, scope creep, protocol violation, completion without work) each map to at least one hook here. Notably, the hooks encode *warnings for judgment-requiring failures and blocks for data-integrity failures* — a maturity signal, because a naive enforcement design blocks everything and stalls the fleet.

The config also demonstrates the declarative-to-per-agent-writespace pattern: one authoritative YAML, one generator script, N agent `settings.json` files. Changing a rule is a single commit to the YAML plus a re-run of the script — the fleet gets fleet-wide behavioral updates with the ergonomics of infrastructure-as-code, and the YAML doubles as documentation of *why* each gate exists (every block carries a `description:` and most carry the failure rationale in comments). The residual gap the file itself acknowledges: hooks fire per tool call, so their quality checks are lexical (regex, length, keyword presence) — they catch missing structure, not wrong substance. Semantic review remains the human/PO and immune-system doctor's job, which is exactly the division the fleet documents.

## Open Questions

> [!question] Do warn-level hooks actually change behavior, or do agents learn to ignore exit-1 noise?
> The file's warn/block split is a hypothesis about attention budget, but no measurement is captured in this source. (Requires: trail-log analysis of how often warns fire per agent per task, and whether warned behaviors recur — no wiki page documents warn-effectiveness data.)

> [!question] What happens when the trail log is missing entirely?
> The progress-trail and test hooks both `exit 0` (allow) when `.fleet-trail.log` does not exist — a fail-open design. If an agent's workspace is fresh or `FLEET_DIR` is misconfigured, the two most important quality gates silently disable themselves. (Requires: a decision record on whether fail-open is intentional; none exists in the wiki.)

### How This Connects — Navigate From Here

> [!abstract] From This Source → Related Knowledge
>
> | Direction | Go To |
> |-----------|-------|
> | **What doctrine does this implement?** | [[Infrastructure Over Instructions for Process Enforcement\|Infrastructure Over Instructions]] · [[Enforcement Hook Patterns\|Enforcement Hook Patterns]] |
> | **Where do the hooks come from?** | [[Hooks Lifecycle Architecture\|Hooks Lifecycle Architecture]] — the 26-event Claude Code substrate |
> | **What does the fleet do around these hooks?** | [[OpenFleet Fleet Architecture — Immune System, Dispatch, and Tiers\|Fleet Architecture]] · [[Three Lines of Defense — Immune System for Agent Quality\|Three Lines of Defense]] |
> | **What doctrine does the sibling config carry?** | [[OpenFleet CLAUDE.md — The Claude Code Delta\|OpenFleet CLAUDE.md Delta]] |

## Relationships

- IMPLEMENTS: [[enforcement-hook-patterns|Enforcement Hook Patterns]]
- IMPLEMENTS: [[hooks-lifecycle-architecture|Hooks Lifecycle Architecture]]
- DEMONSTRATES: [[infrastructure-enforcement-proves-instructions-fail|Infrastructure Enforcement Proves Instructions Fail]]
- COMPLEMENTS: [[three-lines-of-defense-immune-system-for-agent-quality|Three Lines of Defense — Immune System for Agent Quality]]
- COMPLEMENTS: [[src-openfleet-fleet-architecture|Synthesis — OpenFleet Fleet Architecture — Immune System, Dispatch, and Tiers]]
- COMPLEMENTS: [[src-openfleet-claude|OpenFleet CLAUDE.md — The Claude Code Delta]]
- PARALLELS: [[per-role-command-architecture|Per-Role Command Architecture]]
- CONSTRAINED BY: [[enforcement-must-be-mindful-hard-blocks-need-justified-bypass|Enforcement Must Be Mindful — Hard Blocks Need Justified Bypass]]

## Backlinks

[[enforcement-hook-patterns|Enforcement Hook Patterns]]
[[hooks-lifecycle-architecture|Hooks Lifecycle Architecture]]
[[infrastructure-enforcement-proves-instructions-fail|Infrastructure Enforcement Proves Instructions Fail]]
[[three-lines-of-defense-immune-system-for-agent-quality|Three Lines of Defense — Immune System for Agent Quality]]
[[src-openfleet-fleet-architecture|Synthesis — OpenFleet Fleet Architecture — Immune System, Dispatch, and Tiers]]
[[OpenFleet CLAUDE.md — The Claude Code Delta]]
[[per-role-command-architecture|Per-Role Command Architecture]]
[[enforcement-must-be-mindful-hard-blocks-need-justified-bypass|Enforcement Must Be Mindful — Hard Blocks Need Justified Bypass]]
