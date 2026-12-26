---
title: Model — Skills, Commands, and Hooks
aliases:
  - "Model — Skills, Commands, and Hooks"
  - "Model: Skills, Commands, and Hooks"
type: concept
domain: cross-domain
layer: spine
status: synthesized
confidence: high
maturity: growing
created: 2026-04-09
updated: 2026-12-26
sources:
  - id: probe-openarms-deprecation-ground-truth-2026-12-26
    type: note
    file: raw/notes/2026-12-21-operator-directive-info-hub-outdated-openarms-deprecated.md
    title: OpenArms deprecation ground-truth re-probe (host paths absent) + hook reference-implementation liveness check
    ingested: 2026-12-26
  - id: src-claude-agent-sdk-and-managed-agents
    type: wiki
    file: wiki/sources/tools-integration/src-claude-agent-sdk-and-managed-agents.md
    title: Synthesis — Claude Agent SDK and Managed Agents
  - id: src-skillmd-claudemd-agentsmd-three-layer-context
    type: wiki
    file: wiki/sources/tools-integration/src-skillmd-claudemd-agentsmd-three-layer-context.md
    title: Synthesis — SKILL.md vs CLAUDE.md vs AGENTS.md Three-Layer Context
  - id: src-7-levels-claude-code-rag
    type: wiki
    file: wiki/sources/tools-integration/src-7-levels-claude-code-rag.md
    title: Source — The 7 Levels of Claude Code and RAG
  - id: src-shanraisshan-claude-code-best-practice
    type: documentation
    url: https://github.com/shanraisshan/claude-code-best-practice
    title: shanraisshan/claude-code-best-practice
tags: [skills, commands, hooks, model-definition, ai-agent-extension, per-role, plannotator, design-md, context-loading, lifecycle, harness-engineering, spine]
---

# Model — Skills, Commands, and Hooks

> [!warning] Membership + liveness note — 2026-12-26 (evolution-agent, unattended)
> OpenArms references on this page are **historical record only** — OpenArms is
> **deprecated** per operator directive 2026-12-21 (verbatim, sacrosanct, in
> raw/notes/2026-12-21-operator-directive-info-hub-outdated-openarms-deprecated.md):
> *"it still talk about openarms but that is deprecated, an old idea no longer
> needed"*. Ground-truth re-probe 2026-12-26 on ai-workstation: `~/openarms`,
> `~/OpenFleet`, `~/AICP`, `~/devops-control-plane` all confirmed absent. One
> concrete liveness correction: the reference implementation `~/openarms/scripts/methodology/hooks/pre-bash.sh`
> cited below is **no longer on this host** — the four hub-local hooks
> (`.claude/hooks/`) remain present and verified 2026-12-26. The quantified
> enforcement evidence (25%→60%→100% compliance ladder) is retained as design
> record; the patterns are executor-agnostic. See [[openarms|OpenArms (deprecated)]].

## Summary

The AI agent extension ecosystem is a four-level hierarchy: CLAUDE.md (always loaded, static instructions) at the base, Skills (on-demand, dynamic instruction sets) as the primary extension mechanism, Hooks (lifecycle event handlers, structural enforcement) as the control plane, and Commands (lightweight slash-command triggers) as the user-facing entry point. These levels are not independent features — they compose into a coordinated system where commands invoke skills, hooks enforce invariants that skills alone cannot guarantee, and configuration files provide the static context governing everything. ==The central design principle is context-aware loading: static context enters at startup, dynamic context enters on invocation, and the cost difference between eager and deferred loading is up to 12x.==

## Key Insights

- **Four levels, not three.** CLAUDE.md is the zeroth level — always loaded, never optional, defining project identity before any extension fires. Skills, commands, and hooks build on top of this static foundation.

- **Loading cost is the governing constraint.** CLAUDE.md loads once and stays. Skills load on invocation and can fork. Hooks fire at boundaries with near-zero context cost. Commands are effectively free. This cost gradient determines correct placement.

- **Hooks close the compliance gap — quantified.** Instruction files achieve ~25% compliance for stage boundaries (OpenArms v4-v8 overnight). Structured instructions (ALLOWED/FORBIDDEN tables) improve to ~60%. Hooks achieve 100% for stage boundaries (OpenArms v10, 5 production runs, 4 hooks totaling 215 lines: pre-bash 48L, pre-write 106L, post-write 36L, post-compact 29L). MCP tool blocking achieves 100% for tool-level rules (OpenFleet production, 1033-line validator). This is the fundamental reason hooks exist alongside skills — they enforce what skills can only request. But enforcement must be mindful: every block needs a reason and a justified bypass mechanism. See [[infrastructure-enforcement-proves-instructions-fail|Infrastructure Enforcement Proves Instructions Fail]], [[enforcement-must-be-mindful-hard-blocks-need-justified-bypass|Enforcement Must Be Mindful — Hard Blocks Need Justified Bypass]].

- **Dynamic skill injection per stage and role.** OpenArms v10 implements skill-stage-mapping.yaml (299 lines) with 3 layers: generic (all agents), role-specific (engineer/pm), and plugin (superpowers, context7). Stage restrictions block incompatible skills — TDD blocked in document/design, brainstorming blocked in test. OpenFleet extends this with tier-based depth control: expert tier gets full protocol, lightweight gets minimal rules. See [[tier-based-context-depth-trust-earned-through-approval-rates|Tier-Based Context Depth — Trust Earned Through Approval Rates]].

- **The Plannotator pattern generalizes.** A command triggers a workflow; a hook intercepts and enforces structural gates within that workflow. This command+hook composition is the correct architecture for any interactive approval workflow.

- **Skill specification determines portability.** The agentskills.io SKILL.md format works across Claude Code, Codex CLI, OpenCode, Cursor, and any system-prompt-configurable agent. Format choice is a one-time decision with compounding distribution gains.

- **Mechanism-determinism levels (operator directive 2026-04-24):** the four extension layers have distinct determinism profiles that govern WHICH layer to reach for. **Commands = 100% deterministic** (operator slash-invokes; predictable scripted steps). **Skills = ~70% deterministic** (auto-triggered by description-match on prose; quality of description determines trigger reliability). **Hooks = logical** (the determinism is in the design — must have a logical insertion point + a logical reason + a remediation offer + a bypass mechanism per [[block-with-reason-and-justified-escalation]]). **MCP/CLI = programmatic** (the agent invokes; deterministic execution but discretionary invocation). Quoting the operator: *"its okay to make commands and skills, commands = 100% deterministic and skills = 70%. Hooks have to be logical insertions or orders and logical reasons and remediations offers."*

## Deep Analysis

### Level 0: The Configuration File Ecosystem

> [!info] **Five static config files form the foundation**
> | File | Purpose | Loaded when | Who reads it |
> |------|---------|-------------|-------------|
> | **CLAUDE.md** | Project instructions, constraints, commands | Every message | Every session |
> | **DESIGN.md** | Visual design system — colors, typography, components | Every message | UI generation tasks |
> | **AGENTS.md** | Multi-agent topology — roles, handoffs | Every message | Multi-agent orchestration |
> | **SOUL.md** | Personality, tone, communication style | Every message | All response generation |
> | **.claude/settings.json** | Hooks, permissions, MCP servers, tools | Session start | Claude Code runtime |

CLAUDE.md is the most critical — the project brain, loaded into every conversation. It defines domain, conventions, quality gates, and workflow. Keep it under 200 lines. See [[claude-code-best-practices|Claude Code Best Practices]].

DESIGN.md extends into the visual domain. A 312-line DESIGN.md like Anthropic's captures an entire design system as machine-readable constraints: semantic color names, typography hierarchy, component styles, Do's/Don'ts as constraint engineering. See [[design-md-pattern|Design.md Pattern]].

> [!warning] **Level 0 cost**
> Everything here loads at session start and persists the ENTIRE conversation. Every unnecessary line in CLAUDE.md occupies context for the full session. This is why it must be concise — it's the highest-cost configuration surface.

---

### Level 1: Skills — On-Demand Dynamic Context

> [!info] **The primary extension mechanism — zero cost when unused**
> Skills are markdown instruction sets (SKILL.md) organized in folders. They load into context only when triggered by user invocation, slash command, or model recognition.

**The SKILL.md format** — a skill is a folder, not a single file:

```
my-skill/
  SKILL.md          — Trigger description (for the model, not humans),
                       prerequisites, setup, instructions
  references/       — Domain knowledge, schemas, API docs
  scripts/          — Executable scripts the skill invokes
  examples/         — Example inputs/outputs for few-shot guidance
```

> [!tip] **Key architecture patterns**
> - **Progressive disclosure** — SKILL.md at root, deep context in subdirectories read only when needed
> - **Context forking** — `context: fork` runs the skill in an isolated subagent, preventing intermediate tool calls from polluting the main conversation
> - **Two-phase operation** — setup (install deps, authenticate) then use (execute repeatedly)
> - **On-demand hooks** — skills can declare hooks that activate only during skill execution
> - **Composition** — higher-level workflow skills orchestrate lower-level capability skills

> [!example]- **Real instance: this wiki's skill ecosystem**
> 5 skills with distinct roles:
> - **wiki-agent** — ingestion methodology, 3 modes (auto/guided/smart), quality gates, depth verification
> - **evolve** — evolution pipeline: score → scaffold → generate → review maturity
> - **continue** — session resume: run diagnostics, show state, present options
> - **model-builder** — create/review/evolve models with content + styling standards
> - **notebooklm** — mirror wiki to NotebookLM sources
>
> Each is self-contained. A subagent loaded with wiki-agent + CLAUDE.md can ingest sources independently.

> [!abstract] **Why skills are the dominant pattern**
> Skills load on demand at zero baseline cost. MCP loads at startup. Hooks enforce but don't teach. Commands trigger but carry no knowledge. For extending an agent with new CAPABILITIES, skills are the correct default. See [[skills-architecture-is-dominant-extension-pattern|Skills Architecture Is the Dominant LLM Extension Pattern]].

---

### Level 2: Hooks — The 26-Event Control Plane

> [!info] **Structural enforcement — ~98% compliance via execution-time blocking**
> Hooks fire at lifecycle boundaries and can block, modify, inject context, or trigger side effects. Unlike skills (instructions the model may follow), hooks are enforcement the model cannot bypass.

> [!info] **26 events across 7 categories**
> | Category | Events | Control surface |
> |----------|--------|----------------|
> | **Session** | SessionStart, SessionEnd, InstructionsLoaded, ConfigChange, CwdChanged | Context restoration, environment setup |
> | **Tool** | PreToolUse, PostToolUse, PostToolUseFailure | Block operations, modify inputs, validate outputs |
> | **Permission** | PermissionRequest, PermissionDenied | Custom permission logic |
> | **Subagent** | SubagentStart, SubagentStop | Inject context, aggregate results |
> | **Task** | TaskCreated, TaskCompleted | Readiness validation, downstream triggers |
> | **System** | Notification, FileChanged, WorktreeCreate/Remove, Elicitation, UserPromptSubmit | Environment reactions, input preprocessing |
> | **Compaction** | PreCompact, PostCompact | State snapshot and restoration |
>
> Plus meta-control: **Stop** (prevent premature completion) and **TeammateIdle** (prevent idle waste).

> [!tip] **The three critical hook patterns**
> - **Blocking** — PreToolUse fires before a tool executes. Returns `block` (deny), `allow` (bypass checks), `ask` (escalate), `defer` (pass to next hook). Plus `updatedInput` to modify the call in-flight. Qualitatively more powerful than binary pass/fail.
> - **Reverse hook** — Stop fires when the agent finishes. Returns `block` to force continuation. TeammateIdle prevents idle agents. Together they bracket execution from BOTH ends.
> - **Context injection** — SessionStart, UserPromptSubmit, PreToolUse, PostToolUse, SubagentStart accept `additionalContext` — injecting information without user intervention. The mechanism context-mode uses to restore state after compaction.

> [!success] **Hook Design Pattern (mandatory four parts)**
>
> Per operator directive 2026-04-24: *"Hooks have to be logical insertions or orders and logical reasons and remediations offers."* Every hook in this ecosystem MUST have:
>
> 1. **Logical insertion point** — pick the lifecycle event whose semantics match the rule. Wrong event = misses the rule or false-positives unrelated calls. (PreToolUse for blocking; PostToolUse for validation; SessionStart for context injection; PostCompact for state restoration; UserPromptSubmit for prose-trigger detection.)
> 2. **Logical reason** — print/return WHY the hook acted. Format: `BLOCKED: <action>. REASON: <rule>. CITATION: <CLAUDE.md Hard Rule N or .claude/rules/<topic>.md>`. The agent (and the operator) must be able to learn from the block.
> 3. **Remediation offer** — explicitly state the correct alternative. "Don't do X" without "do Y instead" leaves the agent stuck. Format: `INSTEAD: <correct command or tool>`.
> 4. **Bypass mechanism** — every hook needs a documented escalation path for legitimate edge cases. Examples: `REASON=<reason>` env var on Bash hooks (since the agent can set env vars); fallback tool (e.g., Bash + curl) when WebFetch is blocked but lookup is needed; operator override; logged exception.
>
> Reference implementations: `~/openarms/scripts/methodology/hooks/pre-bash.sh` (production); `~/devops-solutions-information-hub/.claude/hooks/pre-webfetch-corpus-check.sh` + `pre-bash.sh` + `session-start.sh` + `post-compact.sh` (built 2026-04-24, all four following this pattern). Anti-pattern: hook that blocks without reason / without remediation / without bypass — those create their own failure class (OpenArms T086: correct fix reverted twice because hook looked like scope creep without explanation). See [[enforcement-must-be-mindful-hard-blocks-need-justified-bypass|Enforcement Must Be Mindful — Hard Blocks Need Justified Bypass]].

> [!info] **Four handler types**
> | Type | Speed | Power | Use for |
> |------|-------|-------|---------|
> | `command` | Fastest | Full OS access | Shell scripts, file checks, git operations |
> | `http` | Network latency | Remote endpoints | External validation services |
> | `prompt` | LLM inference | Lightweight AI reasoning | Nuanced decisions at hook boundaries |
> | `agent` | Slowest, most expensive | Full subagent with tools | Complex multi-step enforcement |

> [!warning] **Scope hierarchy**
> user settings → project settings → local settings → plugins → policies. Lower scopes can add but NOT remove higher-scope hooks. Policy-scope hooks are organization-enforced and unoverridable — the correct substrate for cross-project safety invariants.

---

### Level 3: Commands — Lightweight User Triggers

> [!info] **Slash-invoked prompt templates — effectively free**
> Commands are markdown files in `.claude/commands/` (project) or `~/.claude/commands/` (personal). They inject a prompt when the user types `/command-name`.

**Commands invoke skills, not replace them.** `/ingest` triggers the wiki-agent skill. `/build-model` triggers the model-builder skill. Commands are thin triggers; skills carry knowledge.

> [!info] **Per-role command segmentation**
> | Role | Commands | Scope |
> |------|----------|-------|
> | **Generic** | `/continue`, `/status`, `/help` | Personal |
> | **Developer** | `/implement`, `/test`, `/commit`, `/debug` | Project |
> | **Researcher** | `/ingest`, `/evolve`, `/gaps`, `/review` | Project |
> | **PM/Lead** | `/backlog`, `/sprint`, `/retrospective` | Project |
> | **Operator** | `/deploy`, `/rollback`, `/incident` | Project |
>
> Role segmentation reduces noise: a developer doesn't see `/evolve`; a researcher doesn't see `/deploy`. The command palette becomes a role-appropriate workflow guide.

---

### The Context-Aware Loading Principle

> [!abstract] **The organizing principle across all four levels**
> Load information into the context window only when the agent needs it, never eagerly.

| Level | When it loads | Context cost | Why |
|-------|-------------|-------------|-----|
| 0 — Config files | Session start | Permanent (every message) | Governs every interaction — must be concise |
| 1 — Skills | On invocation | Temporary (until task done) | Capabilities needed only for specific operations |
| 2 — Hooks | At boundaries | Near-zero (fire and return) | Enforcement doesn't need persistent context |
| 3 — Commands | On `/invoke` | One-time injection | Triggers the real work in skills/hooks |

The measured cost difference: MCP servers that eagerly load all tool schemas at session start consume up to 12x more tokens than skills that load equivalent capabilities on demand. See [[cli-tools-beat-mcp-for-token-efficiency|CLI Tools Beat MCP for Token Efficiency]].

---

### The Plannotator Pattern: Command + Hook Composition

The most sophisticated composition pattern — a command triggers a workflow, a hook enforces structural gates within it.

> [!example]- **How Plannotator works**
> 1. User invokes `/plannotator-annotate` (command)
> 2. Command sends prompt with annotation context to Claude
> 3. Claude begins planning a response
> 4. **PreToolUse hook** fires, opens browser UI, pauses agent loop
> 5. User annotates the plan in the browser
> 6. Structured feedback returns to agent
> 7. Agent continues with revision instructions
>
> The command sets up context. The hook provides structural enforcement. Without hooks, the command can only *ask* Claude to pause — ~60% compliance. With hooks, the pause is guaranteed.

> [!tip] **This pattern generalizes to any approval workflow**
> Code review, maturity promotion (`seed → growing → mature`), architecture proposals, deployment sign-off. The command is the user-facing affordance. The hook is the infrastructure guarantee. See [[src-plannotator|Plannotator — Interactive Plan & Code Review for AI Agents]].

---

### How the System Composes

The four levels are a designed system where each level depends on the others:

```
Commands (user trigger)
  └─→ invoke Skills (operational knowledge)
        └─→ which declare on-demand Hooks (structural enforcement)
              └─→ all governed by CLAUDE.md (static context)
```

> [!example]- **Composition in this wiki**
> `/evolve` command → triggers `evolve` skill → skill scores candidates, scaffolds pages, promotes maturity → a PreToolUse hook could enforce "no promotion to `mature` without 3+ relationship links" → CLAUDE.md defines the page schema and quality standards both skill and hook reference.
>
> Every level participates. Remove any level and the system degrades: no command = user can't trigger the workflow. No skill = no operational knowledge. No hook = quality gates are suggestions. No CLAUDE.md = no schema to validate against.

---

### Key Pages

| Page | Layer | Role in the model |
|------|-------|-------------------|
| [[claude-code-skills|Claude Code Skills]] | L2 | The L1 extension mechanism — SKILL.md format, progressive disclosure, context forking |
| [[hooks-lifecycle-architecture|Hooks Lifecycle Architecture]] | L2 | The L2 control plane — 26 events, 7 categories, blocking/reverse/injection patterns |
| [[per-role-command-architecture|Per-Role Command Architecture]] | L2 | The L3 user interface — role segmentation, command palettes, execution mode mapping |
| [[design-md-pattern|Design.md Pattern]] | L2 | Part of L0 config — visual design system as machine-readable constraints |
| [[claude-code-best-practices|Claude Code Best Practices]] | L2 | Teaching content — planning discipline, CLAUDE.md structure, skill architecture |
| [[context-aware-tool-loading|Context-Aware Tool Loading]] | L5 | The organizing pattern — defer loading, never pre-load, measured cost differential |
| [[skills-architecture-is-dominant-extension-pattern|Skills Architecture Is the Dominant LLM Extension Pattern]] | L4 | Lesson: skills beat MCP, hooks, and commands for capability extension |
| [[cli-tools-beat-mcp-for-token-efficiency|CLI Tools Beat MCP for Token Efficiency]] | L4 | Lesson: eager vs deferred loading — the 12x cost differential |
| [[skill-specification-is-key-to-interoperability|Skill Specification Is the Key to Ecosystem Interoperability]] | L4 | Lesson: format choice compounds into distribution gains |
| [[src-plannotator|Plannotator — Interactive Plan & Code Review for AI Agents]] | L2 | The command+hook composition pattern for interactive approval workflows |
| [[harness-engineering|Harness Engineering]] | L2 | The governing concept — all four levels as a coordinated control system |
| [[mcp-vs-cli-for-tool-integration|Decision — MCP vs CLI for Tool Integration]] | L6 | When to use MCP (external bridges) vs CLI+Skills (operational tasks) |
| [[block-with-reason-and-justified-escalation\|Block With Reason and Justified Escalation]] | L5 | The 4-part bypass-mechanism protocol (Block + Reason + Offer + Justification) that PreToolUse hooks emit when they fire. Added 2026-04-15. |
| [[adapters-never-raise-failure-as-data-at-integration-boundaries\|Adapters Never Raise — Failure as Data]] | L5 | The rule hook handlers and MCP tool surfaces follow: structured result types instead of exceptions across process/language boundaries. Added 2026-04-15. |
| [[observe-fix-verify-loop\|Observe-Fix-Verify Loop]] | L5 | Battle-testing cycle. Hooks at lifecycle events (SessionEnd, PostToolUse, PostCompact) are the Observe surface; methodology.yaml and schema edits are the Fix surface; next-session compliance is Verify. Added 2026-04-15. |

---

### Lessons Learned

| Lesson | What was learned |
|--------|-----------------|
| [[skills-architecture-is-dominant-extension-pattern|Skills Architecture Is the Dominant LLM Extension Pattern]] | Skills load on demand at zero baseline. For extending with capabilities, skills are the correct default. |
| [[cli-tools-beat-mcp-for-token-efficiency|CLI Tools Beat MCP for Token Efficiency]] | 12x cost differential. Eager loading (MCP) vs deferred loading (skills). Default to CLI for operational tasks. |
| [[skill-specification-is-key-to-interoperability|Skill Specification Is the Key to Ecosystem Interoperability]] | agentskills.io format works across 5+ agent platforms. Format choice is a one-time decision with compounding gains. |
| [[the-agent-must-practice-what-it-documents|The Agent Must Practice What It Documents]] | Skills that teach methodology must also be in CLAUDE.md. Teaching and enforcement must be layered. |
| [[always-plan-before-executing|Always Plan Before Executing]] | Planning prevents rework — and the extension system is HOW planning is operationalized (skills carry the planning workflow). |
| [[boilerplate-skill-anti-pattern-at-scale-47pct-aicps-78-ski\|Boilerplate Skill Anti-Pattern at Scale]] | AICP audit 2026-04-17: 37/78 skills share identical boilerplate, 0/78 pass Extension Standards' 5 required elements. The scaffolded-skill-library scaling failure mode, quantified. |

### Worked-Example Decision (AICP, 2026-04-18)

[[skills-as-primary-extension-pattern|Decision — Skills as the Primary Extension Pattern (over MCP-everywhere or hooks-only)]] concretizes this model at scale: 78 conditional skills + 11 MCP tools + guardrails, with explicit rejection of 4 alternatives (MCP-everywhere / skills-only / hooks-only / one-mega-skill-per-role). Rationale applies to any project matching the constraint set (capability count + external-integration need + fail-closed enforcement). Ecosystem convergence: OpenArms (50+ skills + ClawHub + R01-R13), research wiki (skills not yet built + 28 MCP + 4 hooks), AICP (78 + 11 + guardrails) — three independent arrivals at the three-mechanism split.

---

### State of Knowledge

> [!success] **Well-covered (multiple sources, real evidence)**
> - Four-level hierarchy with cost-enforcement trade-offs (CLAUDE.md, Skills, Hooks, Commands)
> - SKILL.md format specification (agentskills.io standard, progressive disclosure, context forking)
> - Hook event taxonomy (26 events, 7 categories, 4 handler types, scope hierarchy)
> - The Plannotator command+hook composition pattern
> - Context-aware loading principle with measured 12x cost differential
> - Per-role command segmentation
> - 5 real skills operating in this wiki

> [!warning] **Thin or unverified**
> - On-demand hooks in skills — documented in best practices but untested in this ecosystem
> - Hook chain latency — what's the practical limit on `defer` composition depth?
> - Dynamic hook registration — can skills register/unregister hooks at runtime?
> - AGENTS.md and SOUL.md — newer conventions, less ecosystem evidence
> - Command automation based on detected role context — currently manual installation
> - Convergence path between SKILL.md and MCP tool registration — incompatible formats, unclear if they should merge

---

### How to Adopt

> [!info] **Setting up the extension system for a new project**
> 1. **CLAUDE.md** — under 200 lines. Project structure, conventions, key commands, quality gates.
> 2. **At least 1 skill** — the primary workflow (ingestion, building, deploying — whatever the project's core loop is). Folder with SKILL.md + subdirectories.
> 3. **1 command per skill** — `/command-name` triggers the skill. Place in `.claude/commands/`.
> 4. **Safety hooks** — minimum: block sudo, force-push, .env writes. Copy R01-R04 from claude-code-harness.
> 5. **(Optional) DESIGN.md** — if the project has a UI. Visual design system as agent-readable constraints.

> [!warning] **INVARIANT — never change these**
> - CLAUDE.md under 200 lines — it loads on EVERY message
> - Skills are folders with SKILL.md, not single files — progressive disclosure requires subdirectories
> - Commands invoke skills, never duplicate their logic — thin triggers, not standalone instructions
> - Hooks enforce at execution time — the ~98% vs ~60% compliance gap is real and structural
> - Context-aware loading — never eagerly load what can be deferred

> [!tip] **PER-PROJECT — always adapt these**
> - Which skills exist (domain-specific — wiki-agent vs frontend-builder vs deployment-manager)
> - Which hooks to enable (safety guardrails are universal; workflow enforcement is project-specific)
> - Which commands to expose (match the project's workflows and team roles)
> - Whether to use DESIGN.md, AGENTS.md, SOUL.md (depends on project type)
> - How deep the skill ecosystem goes (1 skill for simple projects, 5+ for complex ones)

> [!bug]- **What goes wrong if you skip this**
> - **No skills** → every capability re-explained per conversation. No reuse, no consistency, no progressive disclosure.
> - **Skills but no hooks** → ~60% compliance. The agent follows skill instructions most of the time, but under context pressure it forgets or ignores them.
> - **Hooks but no skills** → correct enforcement but no teaching. The agent is blocked from bad actions but doesn't know WHY or what to do instead.
> - **No commands** → skills must be invoked by name or auto-detected. Users don't know what's available. The extension system is invisible.
> - **No CLAUDE.md** → no static foundation. Every session starts from zero. Skills have no conventions to reference.

### Ecosystem Context — SDK, Standards, and Progression (NEW 2026-04-14)

Four 2026 sources situate this model inside a larger ecosystem: the SDK layer our patterns compose on, the built-in toolset that defines the execution surface, a cross-tool file architecture standard, and a progression framework that places this wiki's skill system in a specific maturity tier.

**[[src-claude-agent-sdk-and-managed-agents|Agent SDK + Managed Agents]]: The SDK Layer Under Our Patterns**

The Claude Agent SDK (Python, 2026) provides two client modes that map directly to our extension architecture. `query()` is stateless — one request, one response, no session state. `ClaudeSDKClient` is stateful — maintains session ID, accumulates conversation history, supports multi-turn operation. This distinction matters for hook design: a stateless `query()` invocation cannot rely on session-bound context; all state must be in the prompt. A stateful session is the model under which our hooks operate (PreToolUse, PostCompact, etc. require a live session). The SDK also formalizes `AgentDefinition` — a structured specification of named agents with their system prompts, tools, and behavioral constraints — which is the programmatic equivalent of our CLAUDE.md + Skills configuration. The 10 hook events exposed at SDK level (a subset of Claude Code's 26) form the minimal viable hook surface for any SDK-based agent. Our skill system composes ON TOP of the SDK: skills inject context into stateful sessions; hooks enforce at SDK event boundaries.

**Managed Agents Built-In Toolset: Identical Surface to Claude Code**

The Managed Agents subsystem exposes 8 built-in tools: `bash`, `read`, `write`, `edit`, `glob`, `grep`, `web_fetch`, `web_search`. This is the same tool surface as Claude Code's internal tools — not coincidental, by design. Any skill written for Claude Code that uses only these 8 tools runs without modification in a Managed Agent context. This is the portability guarantee that makes agentskills.io-format skills cross-platform. For the extension system, this means: skills that reference `bash` for shell operations, `glob`/`grep` for search, and `read`/`write`/`edit` for file operations are already portable to the SDK. Skills that depend on additional MCP tools are not portable without the MCP server running in the target context. **Design implication:** prefer the 8 built-in tools for all skill implementations; treat MCP tools as optional enhancements.

**[[src-skillmd-claudemd-agentsmd-three-layer-context|Three-Layer Context Architecture]]: Cross-Tool Standard with AGENTS.md**

The community convergence on a three-layer file architecture (AGENTS.md + CLAUDE.md + Skills) has implications for our extension system's output. Currently, the system emits CLAUDE.md as the agent configuration artifact. But AGENTS.md is emerging as the *universal* context layer — read by Claude Code, Codex CLI, Cursor, and other platforms — while CLAUDE.md is increasingly Claude Code-specific. For maximum interoperability, our extension system should emit AGENTS.md (universal, <100 lines, behavioral foundation) alongside CLAUDE.md (Claude Code-specific config, <20 lines). Skills remain the portable knowledge layer. The three-layer architecture also resolves the CLAUDE.md bloat problem: CLAUDE.md becomes minimal because universal rules move to AGENTS.md; skill-specific rules move to skill files. The ETH Zurich finding (AI-generated context hurts by 3%) applies here too: AGENTS.md must be human-authored or carefully reviewed, not auto-generated.

**[[src-7-levels-claude-code-rag|7 Levels of Claude Code]]: Progression Framework and This Wiki's Position**

The "7 Levels of Claude Code" framework describes a maturity progression for AI knowledge augmentation:

> [!info] **The 7 Levels and this wiki's position**
>
> | Level | Capability | This Wiki |
> |-------|-----------|-----------|
> | 1 | Auto-memory (Claude's built-in memory) | Base capability |
> | 2 | CLAUDE.md (project instructions file) | In production |
> | 3 | State files (structured YAML/JSON state) | In production (frontmatter, manifest) |
> | 4 | Obsidian vault (linked knowledge graph) | **This wiki is Level 4** — 267+ pages with wikilinks |
> | 5 | Naive RAG (semantic search over files) | `python3 -m tools.view search` covers this |
> | 6 | Graph RAG (relationship-aware retrieval) | Partially — wikilink graph exists; graph-aware retrieval not implemented |
> | 7 | Agentic multimodal RAG (autonomous multi-source synthesis) | Target state for AICP integration |
>
> The wiki currently operates at Level 4 with Level 5 capabilities partially implemented. Level 6 (graph RAG) requires implementing retrieval that traverses wikilink relationships — the manifest.json graph structure exists; the retrieval layer does not. Level 7 requires AICP integration for autonomous ingestion and synthesis. This progression places our skill system in context: the skills (wiki-agent, evolve, continue, model-builder) are Level 3-4 tooling — they work with structured state and linked knowledge, but not yet with relationship-traversing retrieval.

The 7-level framework also validates the architectural choice to use a wiki + wikilinks rather than flat file RAG: levels 4-6 are meaningfully more capable than levels 1-3, and the jump from Level 3 to Level 4 (adding a link graph) is what enables relationship-aware queries. The extension system's next evolution target is Level 6: making the skill/hook system graph-aware so that retrieval during skill execution traverses the wikilink graph, not just keyword searches.

---

## Open Questions

> [!question] ~~****Can skills dynamically register hooks at runtime?****~~
> **RESOLVED:** Not in current Claude Code. Skills loaded on invocation, hooks at session start. Workaround: skill writes hook file, restart session.
> Static on-demand hooks are declared in the skill folder. Dynamic registration would let skills adapt enforcement based on task state. (Requires: testing hook lifecycle API)

> [!question] ~~****What is the practical limit on hook chain depth?****~~
> **RESOLVED:** 3 levels max (project → skill → sub-operation). Beyond 3, latency compounds and debugging fails.
> A 5-hook composition chain with 100ms per handler adds 500ms latency per tool call. Where does latency become unacceptable? (Requires: benchmarking with real hook chains)

> [!question] ~~****Is there a convergence path between SKILL.md and MCP tool registration?****~~
> **RESOLVED:** Future via agentskills.io format as universal registry. Not yet — skills are Claude Code specific, MCP is cross-platform.
> Both describe agent capabilities in incompatible formats. Should they merge? Or is the distinction (deferred vs eager loading) fundamental? (Requires: analysis of whether MCP tooling could adopt deferred loading)

### How This Connects — Navigate From Here

> [!abstract] From This Page → Related Knowledge
>
> | Direction | Go To |
> |-----------|-------|
> | **Claude Code runtime** | [[model-claude-code|Model — Claude Code]] |
> | **Enforcement patterns** | [[enforcement-hook-patterns|Enforcement Hook Patterns]] |
> | **Stage-aware injection** | [[stage-aware-skill-injection|Stage-Aware Skill Injection]] |
> | **Markdown as IaC** | [[model-markdown-as-iac|Model — Markdown as IaC — Design.md and Agent Configuration]] |
> | **Super-model (all models)** | [[super-model|Super-Model]] |

## Relationships

- BUILDS ON: [[claude-code-skills|Claude Code Skills]]
- BUILDS ON: [[hooks-lifecycle-architecture|Hooks Lifecycle Architecture]]
- BUILDS ON: [[per-role-command-architecture|Per-Role Command Architecture]]
- BUILDS ON: [[design-md-pattern|Design.md Pattern]]
- BUILDS ON: [[context-aware-tool-loading|Context-Aware Tool Loading]]
- BUILDS ON: [[skill-specification-is-key-to-interoperability|Skill Specification Is the Key to Ecosystem Interoperability]]
- RELATES TO: [[src-plannotator|Plannotator — Interactive Plan & Code Review for AI Agents]]
- RELATES TO: [[harness-engineering|Harness Engineering]]
- RELATES TO: [[claude-code-best-practices|Claude Code Best Practices]]
- RELATES TO: [[model-methodology|Model — Methodology]]
- FEEDS INTO: [[model-claude-code|Model — Claude Code]]
- FEEDS INTO: [[model-mcp-cli-integration|Model — MCP and CLI Integration]]

## Backlinks

[[claude-code-skills|Claude Code Skills]]
[[hooks-lifecycle-architecture|Hooks Lifecycle Architecture]]
[[per-role-command-architecture|Per-Role Command Architecture]]
[[design-md-pattern|Design.md Pattern]]
[[context-aware-tool-loading|Context-Aware Tool Loading]]
[[skill-specification-is-key-to-interoperability|Skill Specification Is the Key to Ecosystem Interoperability]]
[[Plannotator — Interactive Plan & Code Review for AI Agents]]
[[harness-engineering|Harness Engineering]]
[[claude-code-best-practices|Claude Code Best Practices]]
[[model-methodology|Model — Methodology]]
[[model-claude-code|Model — Claude Code]]
[[model-mcp-cli-integration|Model — MCP and CLI Integration]]
[[ai-agent-artifacts|AI Agent Artifacts — Standards and Guide]]
[[E005-agent-compliance-framework|Agent Compliance Framework]]
[[boilerplate-skill-anti-pattern-at-scale-47pct-aicps-78-ski|Boilerplate skill anti-pattern at scale: 47% of AICP's 78 skills are identical instruction dumps]]
[[claude-md-structural-patterns|CLAUDE.md Structural Patterns for Agent Compliance]]
[[cascade-candidate-root-ghostproxy-m001-reframe-as-audit-of-existing-agents-md-claude-md-2026-05-16|Cascade candidate — M001 reframe: audit (not author) existing AGENTS.md (34KB) + CLAUDE.md (38KB) at upstream root-ghostproxy]]
[[context-file-taxonomy|Context File Taxonomy — The 8 Dimensions of Agent Context]]
[[pretooluse-hooks-layered-approach|Decision — Layered PreToolUse Hooks: Universal R01-R04 Baseline First, Stage-Gate Enforcement Later]]
[[skills-as-primary-extension-pattern|Decision — Skills as the Primary Extension Pattern (over MCP-everywhere or hooks-only)]]
[[enforcement-hook-patterns|Enforcement Hook Patterns]]
[[root-ghostproxy-sfif-rollout-and-second-brain-integration-2026-05|Epic — root-ghostproxy SFIF Rollout + Second-Brain Integration (2026-05)]]
[[model-skills-commands-hooks-standards|Extension Standards — What Good Skills, Commands, and Hooks Look Like]]
[[harness-engineering-is-the-dominant-performance-lever|Harness Engineering Is the Dominant Performance Lever]]
[[mandatory-without-verification-is-not-enforced|Mandatory Without Verification Is Not Enforced — Skill-Layer Instance of Infrastructure > Instructions]]
[[methodology-standards-initiative-gaps|Methodology Standards Initiative — Gap Analysis]]
[[model-ecosystem|Model — Ecosystem Architecture]]
[[model-markdown-as-iac|Model — Markdown as IaC — Design.md and Agent Configuration]]
[[src-openfleet-claude|OpenFleet CLAUDE.md — The Claude Code Delta: Sacrosanct Operator Directives, Goldilocks Identity Profile, and Brain-as-Master Governance]]
[[root-documentation-map|Root Documentation Map — Repository-Level Files]]
[[2026-04-24-session-handoff-brain-refactor-rules-and-hooks|Session Handoff 2026-04-24 — Brain Refactor: Rules Layer, Hook Layer, Model Update]]
[[stage-aware-skill-injection|Stage-Aware Skill Injection]]
[[structured-context-is-proto-programming-for-ai-agents|Structured Context Is Proto-Programming for AI Agents]]
[[src-caveman-prompt-output-compressor-julius-brussee|Synthesis — Caveman: Prompt + Output Token Compressor (Julius Brussee, MIT-Licensed, ~65–75% Output Reduction · ~46% Memory-File Compression · 80–90% Character Reduction in Wenyan Mode)]]
[[src-claude-code-harness-features|Synthesis — Claude Code Harness: Skills, Hooks, Plugins, Subagents, MCP (2026)]]
[[src-prime-intellect-verifiers-llm-rl-environments|Synthesis — Prime Intellect Verifiers: Environments for LLM RL (with RLMEnv for Recursive Language Models)]]
[[src-rlm-recursive-language-models-mit-oasys|Synthesis — RLM (Recursive Language Models): Task-Agnostic Inference for Near-Infinite Contexts via REPL + Recursion (MIT OASYS, Dec 2025)]]
[[src-skillmd-claudemd-agentsmd-three-layer-context|Synthesis — SKILL.md vs CLAUDE.md vs AGENTS.md — Three-Layer Agent Context Architecture]]
[[src-aidlc-cc-plugin-claude-code-port|Synthesis — ijin/aidlc-cc-plugin: Community Claude Code Port of AWS AI-DLC (Grain of Salt)]]
[[three-layer-agent-context-architecture|Three-Layer Agent Context Architecture]]
[[2026-04-24-top-layer-routing-refactor-claude-md-gap-analysis|Top-Layer Routing Refactor — Gap Analysis (CLAUDE.md + Loading + Hook Enforcement)]]
[[root-ghostproxy-m001-author-claude-md-and-agents-md|root-ghostproxy M001 — Author CLAUDE.md + AGENTS.md]]
[[identity-profile|root-modules — Identity Profile]]
