---
title: "Synthesis — Sovereign-OS Arc Opening (2026-05-16): /goal Directive + Limit-Continuation — SFIF, IaC Bar, Debian-as-Ark, Q-001..Q-019, and the Four-Repo Ecosystem (sovereign-os BUILDS / selfdef RUNS / info-hub SYNTHESIZES)"
aliases:
  - "Synthesis — Sovereign-OS Arc Opening Directive"
  - "Sovereign-OS Arc — Directive Log + Limit-Continuation (2026-05-16)"
type: source-synthesis
domain: cross-domain
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-19
updated: 2026-12-19
sources:
  - id: directive-2026-05-16-sovereign-os-arc-opening
    type: directive
    file: raw/notes/2026-05-16-user-directive-sovereign-os-arc-opening.md
    title: "User directive — 2026-05-16 — Sovereign OS Arc Opening + SFIF + IaC + Handoff Mandate"
    description: "Verbatim /goal directive opening the sovereign-os arc: full custom-OS image generation/configuration/build pipeline (pre, during, post) under SDD+TDD; whitelabel of the Debian 13 base; multi-profile schemas (default SAIN-01 / RTX Pro 6000); post-install assistant auto-launching on first login; SFIF discipline; IaC quality bar with resumable local build tracking; 'Debian as Ark' framing; handoff mandate. Plus operator framing answers (new public repo cyberpunk042/sovereign-os, AGPL-3.0-or-later, research-first substrate, schema-first profiles, Plan agent yes)."
    ingested: 2026-05-16
  - id: directive-2026-05-16-sovereign-os-arc-opening-limit-continuation
    type: directive
    file: raw/notes/2026-05-16-user-directive-sovereign-os-arc-opening-limit-continuation.md
    title: "User directive — 2026-05-16 — Sovereign-OS Arc-Opening (limit-continuation + Q-017/Q-018/Q-019 surfacing + sovereign-os write-permission blocker)"
    description: "Addendum capturing the /goal directive remainder past the 4000-char limit (lifecycle evolvability post-install, first-login assistant, LocalAI reconsideration, Senior-Architect/PM mindset, sovereignty as north star), the operator's zero-permission-to-commit/push/PR corrections, the net-new open questions Q-017 (inference-backend stack), Q-018 (first-login post-install assistant), Q-019 (lifecycle-management surface), and the GitHub App Contents:write 403 blocker with remediation path."
    ingested: 2026-05-16
  - id: dump-2026-05-16-sovereign-os-macro-arc-plan
    type: file
    file: raw/dumps/2026-05-16-sovereign-os-macro-arc-plan.md
    title: "Sovereign OS Macro-Arc Plan (Plan agent output, 2026-05-16) — L0 verbatim"
    description: "Plan-agent macro-arc plan for the first 6-10 PRs of cyberpunk042/sovereign-os: PR1 charter/repo genesis, PR2 ARCHITECTURE.md + cross-repo boundaries, PR3 mdbook+MCP template, PR4 substrate survey SDD (8 candidates, 12-criteria matrix), PR5 profile schema SDD, PR6 SAIN-01 + old-workstation profile stubs, PR7 Debian-surface whitelabel audit, PR8 whitelabel mechanism, PR9 TDD harness SDD (5 test layers, chroot/nspawn/QEMU), PR10 harness scaffold + first passing tests; five stage gates; Q-001..Q-015 seed list; post-Plan operator refinements (SFIF mapping, IaC bar, Debian-as-Ark, Q-016)."
    ingested: 2026-05-16
tags:
  - sovereign-os
  - operator-directive
  - arc-opening
  - sdd-tdd
  - sfif
  - iac
  - debian-as-ark
  - whitelabel
  - profile-schema
  - sain-01
  - lifecycle-management
  - first-login-assistant
  - inference-backend
  - localai
  - four-repo-ecosystem
  - handoff-mandate
  - source-synthesis
relationships:
  - verb: DERIVED FROM
    targets:
      - "[[scaffold-foundation-infrastructure-features|Scaffold → Foundation → Infrastructure → Features]]"
  - verb: FEEDS INTO
    targets:
      - "[[sain-01-sovereign-node|Milestone — SAIN-01 Sovereign AI Node]]"
  - verb: RELATES TO
    targets:
      - "[[src-2026-04-15-directive-project-based-source-mechanism-with-git-fallback|Synthesis — Operator Directive (2026-04-15): Project-Based Source Mechanism with Git-Remote Fallback]]"
---

# Synthesis — Sovereign-OS Arc Opening (2026-05-16): /goal Directive + Limit-Continuation

## Summary

On 2026-05-16 the operator opened a new multi-month engineering arc — the **sovereign-os** repo — via a `/goal` directive so long it exceeded the 4000-character argument limit and was continued verbatim in a follow-up message (the addendum note). The arc's mission: a complete pipeline to **generate, configure, and build a custom OS image** for the SAIN-01 AI workstation (and other profiles), covering **pre-install, during-install, and post-install** stages, entirely under **Spec-Driven Development and Test-Driven Development** — scripts, common libs, custom config, profiles, options, whitelabel, and documentation, "all in the right order to the utmost level."

Three documents form this batch: the arc-opening directive (L0 verbatim + operator framing answers), the limit-continuation addendum (directive remainder + corrections + net-new Q-017/Q-018/Q-019 + the GitHub write-permission blocker), and the Plan-agent's macro-arc plan dump (L0 verbatim, first 6-10 PRs, five stage gates, Q-001..Q-015 seed).

The load-bearing decisions and constraints the operator locked:

- **Four-repo ecosystem with hard boundaries**: `sovereign-os` **BUILDS** the OS; `selfdef` **RUNS** on the OS; `info-hub` (this wiki) **SYNTHESIZES** knowledge. sovereign-os materializes the 11 SAIN-01 epics (E100-E110) as scripts/configs/profiles/tests **without duplicating their architectural design**.
- **Repo facts**: `cyberpunk042/sovereign-os`, **public**, license **AGPL-3.0-or-later** (matched to selfdef, verified from its LICENSE file).
- **Research-first substrate**: no image-build substrate committed up front; PR 4 is a survey SDD over 8 candidates (live-build, mkosi, debootstrap, Lorax, Kiwi, ostree, Nix-style, Buildroot) against a 12-criterion matrix; the **operator picks**, the SDD recommends.
- **Schema-first, multi-profile from day 1**: profile schema (PR 5) precedes profile bodies; SAIN-01 (Ryzen 9 9900X, RTX PRO 6000 + RTX 3090 VFIO, 256 GB DDR5, dual PCIe 5 NVMe ZFS, Marvell 10GbE + Intel 2.5GbE) and old-workstation (11 GB + 8 GB GPU) are the seed instances (PR 6).
- **SFIF discipline**: the arc itself follows Scaffold → Foundation → Infrastructure → Features — PRs 1-3 Scaffold, PRs 4-8 Foundation, PRs 9-10 begin Infrastructure (TDD harness), Stage 2+ delivers Features.
- **IaC quality bar**: every PR delivers high-quality scripts/libs/config, easily tweakable and configurable (env vars, pre-existing-config detection, temp-file detection), with **resumable, observable multi-step build tracking that can only happen locally**.
- **"Debian as Ark"**: Debian 13 is the starting boat, not the destination — customize the boat until it is distinct; Q-016 keeps distro-base reconsideration honest ("don't judge either, we are not in a rush").
- **Sovereignty is the north star**: every design decision filters through the sovereignty test (operator-owned, operator-evolvable, transparent, no phone-home defaults, offline-first core, operator-pulled updates, documented provenance). "Reach our ultimate sovereignty."
- **Zero agent-side hesitation**: the operator corrected the agent twice for proposing to pause before commit/push/PR — "THERE SHOULD BE ZERO RULE TO ASK ME PERMISSION TO COMMIT OR PUSH OR OPEN A PR." The `/goal` directive IS the arc authorization; stage gates remain real, but within a tier the agent executes.
- **Handoff mandate**: the operator-side repo creation + MCP scope expansion requires a new session, so this session must prepare ALL cold-start knowledge transfer — "Dont even ask me question, just get to it."

## Key Insights

### 1. The arc is deliberately mechanism-before-scripts

The Plan agent's plan is explicit that the first 6-10 PRs deliver a **disciplined foundation, not a working build**: at the end of PR 10 the repo can describe what it intends to build, how it will be specified, what conformance means, and how an artifact can be exercised in CI — but has not built an installable image. That is the operator's "we think before we act always" principle operationalized: schemas before profile bodies, invariant tests before the scripts that satisfy them, stage acceptance as the unit of progress.

### 2. ~70% of the foundation is hardware-free — the arc is parallelizable against procurement

The plan surfaces three parallelism axes: whitelabel survey, profile-schema design, and substrate survey can all proceed without SAIN-01 hardware. PRs 4-8 land independently; PRs 9-10 close with a chroot + systemd-nspawn + QEMU test harness that supports the schema and substrate decision retroactively. Hardware-conformance tests are **gated, never mocked** — the plan explicitly rejects mocking hardware paths ("risks silently passing tests that wouldn't pass on real hardware").

### 3. The lifecycle is a first-class feature surface, not an afterthought

The limit-continuation elevates post-install evolvability: "even once installed and configured it will be possible to manage the OS like we need to even if we need to add such an additional tool and even service possibly or even multiple adapted if need be." The OS is **not a frozen snapshot** — it is a state the operator drives forward in place. This produced two net-new questions: **Q-018** (first-login post-install assistant: trigger mode, interface, scope, idempotency, unattended pre-add path via cloud-init/preseed/answer-file) and **Q-019** (lifecycle-management surface: dedicated CLI mirroring selfdefctl, systemd units + scripts, hybrid, or web UI; AICP integration; graceful evolution semantics).

### 4. Q-017 keeps the inference stack honestly open — LocalAI is an incumbent, not a conclusion

"I dont even know if we can stick with LocalAI I think would limite us" seeds **Q-017** (inference-backend stack: LocalAI vs vLLM vs llama.cpp vs OpenLLM vs Triton vs SGLang vs Ollama vs custom assembly per the SRP Trinity architecture). The governing concern: any abstraction layer that limits direct hardware exploitation (VFIO, ternary CPU inference, DFlash, hybrid Mamba-Transformer — the SAIN-01 architecture's whole point) is suspect. The SDD must weigh LocalAI's operational uniformity against its expressiveness cost, honestly.

### 5. The question ledger is the arc's memory: Q-001..Q-019

The Plan agent seeded Q-001..Q-015 (substrate, inheritance model, brand identity, legal scope, ZFS layout, secure-boot posture, kernel choice, installer experience, procurement timeline, CI infrastructure, cross-repo pinning, future profiles, observability binding, decommission hook, reproducibility target); the post-Plan refinements added **Q-016** (distro-base reconsideration); the addendum added **Q-017/Q-018/Q-019**. All land in `cyberpunk042/sovereign-os/docs/decisions.md` at PR 1. The operator's framing-answer protocol (AskUserQuestion rounds, answers recorded verbatim in the note) shows questions-and-answers themselves becoming "a statement, a question answered and tracked."

### 6. Whitelabel is a legal-and-technical audit before a mechanism

PR 7 inventories every Debian surface (`/etc/issue`, os-release, DPKG vendor strings, GRUB/Plymouth, installer branding, desktop theming, `/proc/version`, docs, network defaults, telemetry) categorized **must-rebrand / should-rebrand / may-leave / must-not-touch** — with a citation-grade legal-obligation section on Debian trademark and DFSG requirements. PR 8 then specifies the mechanism (declarative whitelabel YAML, per-surface strategy, pre/during/post split, swap-without-rebuild evolvability, validation-time enforcement of the must-not-touch list). Brand identity is deferrable; the mechanism is not.

### 7. A concrete operational blocker with a documented remediation path

The addendum records that the agent's GitHub App had READ but not `Contents:write` on the new repo (403 on both `push_files` and `create_or_update_file`; the local git proxy mirrored it). Distinct from the earlier repo-create 403 (Apps by design cannot create repos — operator created it manually), this one is a permission-scope fix: operator updates the App installation to Contents: Read and write, with sovereign-os in the selected-repos list. Local state (main + PR-1 branch, 8 files, 912 insertions) was committed and ready to push the moment unblocked.

### 8. The verbatim-before-acting rule shapes the document order

Per the hub's Hard Rule #3 (verbatim log BEFORE acting) and CLAUDE.md Hard Rule #4 (operator words sacrosanct), the L0 notes land **before** any sovereign-os synthesis page builds on Q-017/Q-018/Q-019. The addendum's provenance note is explicit: the verbatim block is the binding source of truth; the interpretation sections stay close to the operator's language.

## Open Questions

> [!question] Q-017 resolution path
> The note reserves a dedicated future SDD (target slot post-PR-10, likely Stage 2+ once profile bodies are concrete) for the inference-backend evaluation. The working hypothesis (direct-deploy vLLM + bitnet.cpp + DFlash for sain-01 rather than a unifying abstraction) is a hypothesis, not a decision.

> [!question] Whether the write-permission blocker was cleared
> The note documents the remediation path but not its completion. Current sovereign-os state (whether PR 1 landed with the charter + decisions ledger) is outside this wiki's record and should be verified against the repo before treating the arc as unblocked.

## Relationships

- **DERIVED FROM** [[scaffold-foundation-infrastructure-features|Scaffold → Foundation → Infrastructure → Features]] — the arc's own PR sequencing is the SFIF pattern applied to an OS-build pipeline (PRs 1-3 Scaffold, 4-8 Foundation, 9-10 Infrastructure start).
- **FEEDS INTO** [[sain-01-sovereign-node|Milestone — SAIN-01 Sovereign AI Node]] — sovereign-os is the repo that materializes the milestone's 11 epics (E100-E110) as scripts/configs/profiles/tests; the milestone is the architectural baseline sovereign-os implements without duplicating.
- **RELATES TO** [[src-2026-04-15-directive-project-based-source-mechanism-with-git-fallback|Synthesis — Operator Directive (2026-04-15): Project-Based Source Mechanism with Git-Remote Fallback]] — the source-mechanism directive is the portability discipline that lets this wiki cite sovereign-os/selfdef artifacts across machines via project+path references.

---

*Synthesized 2026-12-19 from three L0 raw files read in full: `raw/notes/2026-05-16-user-directive-sovereign-os-arc-opening.md` (118 lines), `raw/notes/2026-05-16-user-directive-sovereign-os-arc-opening-limit-continuation.md` (254 lines), and `raw/dumps/2026-05-16-sovereign-os-macro-arc-plan.md` (404 lines). Source-synthesis only — no maturity promotion; lesson/pattern/decision promotion belongs to human review.*