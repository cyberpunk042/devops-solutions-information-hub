---
title: "Synthesis — Plannotator: Interactive Plan & Code Review for AI Coding Agents (backnotprop, dual MIT/Apache-2.0, visual annotate-and-approve loop across 6 agent CLIs)"
aliases:
  - "Plannotator"
  - "Plannotator Synthesis"
  - "backnotprop/plannotator"
  - "plannotator.ai"
type: source-synthesis
domain: tools-integration
layer: 1
status: synthesized
confidence: high
maturity: seed
created: 2026-12-19
updated: 2026-12-19
sources:
  - id: plannotator-github
    type: repository
    url: https://github.com/backnotprop/plannotator
    file: raw/articles/backnotpropplannotator.md
    title: "backnotprop/plannotator — README capture"
    description: "Authoritative open-source repository capture (ingested 2026-04-09). README read in full: features table, per-agent install instructions (Claude Code, Copilot CLI, Gemini CLI, OpenCode, Pi, Codex), sharing/collaboration design, how-it-works loop, license."
    ingested: 2026-04-09
tags: [source-synthesis, plannotator, plan-review, code-review, human-in-the-loop, claude-code-plugin, copilot-cli, gemini-cli, opencode, codex, pi, hooks, annotations, zero-knowledge-sharing, aes-256-gcm, self-hostable, dual-licensed, layer-1]
---

# Synthesis — Plannotator: Interactive Plan & Code Review for AI Coding Agents

## Summary

Plannotator ([backnotprop/plannotator](https://github.com/backnotprop/plannotator), dual-licensed Apache-2.0 / MIT) is an open-source tool that inserts a **visual, human-in-the-loop review step** into AI coding agent workflows: when the agent finishes planning (or when reviewing code), Plannotator opens a browser UI where the operator can **annotate the plan or diff inline** — delete, insert, replace, comment — and then either **Approve** (agent proceeds) or **Request changes** (annotations flow back to the agent as structured feedback). It integrates with **six agent surfaces** — Claude Code (via `/plugin marketplace add backnotprop/plannotator` plus a plan-review hook), Copilot CLI (plugin, auto-activates in plan mode via `Shift+Tab`), Gemini CLI (installer auto-detects `~/.gemini`, requires CLI ≥ 0.36.0), OpenCode (`opencode.json` plugin entry `@plannotator/opencode`), Pi (`pi install npm:@plannotator/pi-extension`, plan mode via `--plan`), and Codex (`!plannotator review` shell passthrough; plan mode not yet supported) — so the same annotate-and-approve loop follows the operator across harnesses. Beyond plan mode it ships standalone slash commands: `/plannotator-review` (git diffs or remote GitHub PRs, with line-level comments and "ask AI about this code" while reviewing), `/plannotator-annotate <file.md>` (annotate any markdown file and send feedback back), and `/plannotator-last` (annotate the agent's last response). Plan revision is visible as an automatic **plan diff**. Sharing is privacy-first: small plans are encoded entirely in the URL hash (no server, nothing stored); large plans use a zero-knowledge link service — AES-256-GCM encryption in the browser before upload, server stores only ciphertext, decryption key lives only in the shared URL, pastes auto-delete after 7 days (PrivateBin-style) — and the whole sharing stack is **self-hostable**. Supply-chain hygiene is addressed with version pinning (`--version vX.Y.Z`), automatic SHA256 sidecar verification of every released binary, and SLSA provenance verification from v0.17.2 onward. The capture is a README-only documentation source (no source code or benchmarks were fetched), so all claims below are as-stated by the project.

## Reference Card

> [!info] Plannotator reference card

| Field | Value |
|---|---|
| **Repository** | [backnotprop/plannotator](https://github.com/backnotprop/plannotator) |
| **License** | Dual — Apache-2.0 OR MIT (contributions dual-licensed without additional terms) |
| **Author** | backnotprop (Copyright 2025–2026) |
| **Docs site** | https://plannotator.ai |
| **Category** | Plan & code review UI — human-in-the-loop gate for AI coding agents |
| **Supported agents** | Claude Code · Copilot CLI · Gemini CLI (≥ 0.36.0) · OpenCode · Pi · Codex (review only, no plan mode yet) |
| **Install (shared command)** | `curl -fsSL https://plannotator.ai/install.sh \| bash` (PowerShell: `irm …/install.ps1 \| iex`) |
| **Claude Code wiring** | plugin marketplace `backnotprop/plannotator`; plan review via built-in hook; manual-hook approach documented in `apps/hook/README.md` |
| **Codex wiring** | shell passthrough: `!plannotator review [<pr-url>]` / `!plannotator annotate file.md` / `!plannotator last` |
| **Slash commands** | `/plannotator-review` (diffs or PR URLs) · `/plannotator-annotate <file.md>` · `/plannotator-last` |
| **Annotation verbs** | delete · insert · replace · comment |
| **Loop** | agent finishes plan → browser UI opens → annotate → Approve (proceeds) or Request changes (structured feedback back to agent) |
| **Sharing (small plans)** | entirely in URL hash — no server, nothing stored |
| **Sharing (large plans)** | zero-knowledge link service — AES-256-GCM browser-side encryption, ciphertext-only storage, key only in URL, 7-day auto-delete |
| **Self-hosting** | yes — sharing stack fully open source and self-hostable |
| **Supply chain** | version pinning; SHA256 sidecars verified automatically; SLSA provenance verification from v0.17.2 |
| **Confidence** | high for README-as-stated claims; README-only capture (no code, benchmarks, or docs-site deep fetch in this source) |

## Key Insights

> [!success] **Plannotator generalizes the "approve the plan before code" pattern across six different agent harnesses.**
>
> The core loop — agent produces a plan, human marks it up visually, approve/deny sends structured feedback back — is the same on Claude Code, Copilot CLI, Gemini CLI, OpenCode, and Pi (Codex gets review/annotate without plan mode). Each harness is wired differently (Claude Code plugin + hook, Copilot plan-mode hook, Gemini auto-detected `~/.gemini` config, OpenCode JSON plugin entry, Pi npm extension, Codex `!` shell passthrough), demonstrating that a harness-agnostic review UX can be layered on top of each agent's native extension point. For the [hooks-lifecycle-architecture pattern](../../domains/ai-agents/patterns/hooks-lifecycle-architecture.md), Plannotator is another production example of hook-mediated human approval in the agent loop.

> [!warning] **Privacy-preserving collaboration by design — URL-hash for small plans, zero-knowledge E2EE for large ones.**
>
> Plans and review annotations routinely contain proprietary design detail. Plannotator's sharing model keeps that out of server hands: small plans live entirely in the URL fragment (nothing is stored anywhere); large plans are encrypted client-side with AES-256-GCM before upload so the server holds only unreadable ciphertext, the decryption key travels only in the shared URL, and pastes auto-delete after 7 days. The stack is self-hostable for teams that want zero external dependency. This is the PrivateBin model applied to agent-plan collaboration rather than to pastebins.

> [!info] **Review extends beyond plans to code diffs and PRs, with AI-assisted line comments.**
>
> `/plannotator-review` opens local git diffs or remote GitHub pull requests in the same visual UI, supports commenting on specific lines of a diff, and lets the reviewer package annotations and "ask AI about the code" as they review — making the review annotations themselves a structured prompt input. `/plannotator-annotate` and `/plannotator-last` generalize the same markup UX to arbitrary markdown files and to the agent's last response, so structured human feedback can be injected at any point in a session, not just at the plan gate.

> [!success] **Supply-chain hygiene treated as a first-class feature.**
>
> Releases ship SHA256 sidecars that the installer verifies automatically, installers accept an explicit `--version vX.Y.Z` pin, and SLSA provenance verification is supported from v0.17.2 onward. Given the [CLI-anything skill supply-chain attack coverage already in this vault](src-venturebeat-agent-integration-layer-supply-chain-poisoning-cli-anything-skill-md-2026.md), Plannotator's verify-by-default installer is a useful counter-example of the pattern done right for agent-tooling distribution.

## Relationships

- EXTENDS → [[wiki/domains/ai-agents/patterns/hooks-lifecycle-architecture|hooks-lifecycle-architecture]] — hook-mediated human approval gate in the agent loop (Claude Code / Gemini plan-mode hooks)
- RELATES TO → [[wiki/sources/tools-integration/src-cavekit-spec-driven-development-claude-code-julius-brussee|cavekit spec-driven build loop]] — spec-driven build loops also gate execution on human-approved plans; Plannotator supplies the review UX layer
- COMPARES WITH → [[wiki/sources/tools-integration/src-clinecline-repository-capture-v3-78|cline repository capture]] and [[wiki/sources/tools-integration/src-opencode-harness-features|opencode harness features]] — other multi-harness agent integrations; Plannotator is review-plane, Cline/OpenCode captures are agent-plane
- CONTEXT → [[wiki/sources/tools-integration/src-venturebeat-agent-integration-layer-supply-chain-poisoning-cli-anything-skill-md-2026|CLI-anything supply-chain attack]] — agent-tooling distribution risk; Plannotator's SHA256 + SLSA verification is the mitigating pattern

## Open Questions

- What is the on-disk protocol between the hook/plugin and the browser UI (local server? file handoff?), and how is it authenticated? Not stated in the README capture.
- How does the "Request changes" structured feedback format map onto each harness's native feedback channel (and is it prompt-injection or a native review payload)?
- Version/cadence history, adoption size, and any measured effect of the review gate on plan quality — no data in this README-only capture.
- How the self-hosted sharing backend is deployed (which service, what config) — docs site referenced but not captured.

## Source Notes

- Raw capture: `raw/articles/backnotpropplannotator.md` (271 lines, ingested 2026-04-09, GitHub README). Read in full.
- All feature and install claims are as-stated by the project README; no independent verification or benchmark data exists in this source.