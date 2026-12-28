---
title: "Ground-truth probe 2026-12-28 (hub-evolve) — Lesson: Harness Ownership Converges Independently Across Projects — 2026-12-28 carrier re-verification: convergence thesis stands, now with a LIVE Rust carrier — sovereign-os ships sovereign-agent-loop (ReAct control loop with step cap + repeat guard, StopReason enum), wired into gatewayd/chat/runtime/retrieval crates and LIVE-ENABLED on this host (SOVEREIGN_GATEWAY_AGENTIC=1 drop-in, SDD-712); OpenArms/OpenFleet April carriers retired (deprecated 2026-12-21, GitHub 404); loop ownership now also lives inside the model-serving daemon itself, gated two ways"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-28
updated: 2026-12-28
authorship_note: "agent-authored evidence log by unattended evolution agent (lane 1 stale-knowledge refresh); read-only probes of ~/sovereign-os (no mutation) + one localhost gateway request"
sources:
  - id: probe-agent-loop-crate-2026-12-28
    type: observation
    file: "~/sovereign-os/crates/sovereign-agent-loop/src/lib.rs (read-only)"
    description: "Live read 2026-12-28 (repo HEAD d9872b29, crate last touched 2026-07-13, commits 740e29db 'feat(agent-loop): ReAct-style agent control loop' + 8f8b75fc 'agent-loop: repeat-guard + explicit StopReason'): sovereign-agent-loop is the harness-owns-the-loop lesson encoded in Rust. AgentLoop asks a Responder for a reply; if it contains a [[tool:NAME|ARGS]] call the loop dispatches it via ToolRegistry, appends an Observation, and asks again — the model NEVER drives the cycle. Structural guarantees: max_steps step cap; with_repeat_guard (same tool name+args N times → StopReason::RepeatedAction); explicit StopReason enum {FinalAnswer, StepCap, RepeatedAction}; every step recorded (AgentStep {reply, tool}) so the whole trajectory is inspectable; generic over Responder so 'the control flow itself is fully testable independent of model quality'; #![forbid(unsafe_code)]. Crate header states the premise verbatim: 'A language model plus tools becomes an agent only with a control loop around them.'"
  - id: probe-agent-loop-consumers-2026-12-28
    type: observation
    file: "~/sovereign-os crates/*/Cargo.toml (read-only grep)"
    description: "Live grep 2026-12-28: sovereign-agent-loop is consumed by FIVE crates — sovereign-agent-runtime (LlmResponder bridges the real quantized inference engine into the loop), sovereign-chat, sovereign-gatewayd, sovereign-inference-demo, sovereign-retrieval (RagResponder injects retrieval context per prompt). The harness pattern is not a single-instance artifact; it is the shared control-flow spine of the live serving stack — the same 'one harness, many runtimes' convergence shape as the April OpenArms/OpenFleet pair, in a third language (Rust) and a fourth project."
  - id: probe-gatewayd-agentic-live-2026-12-28
    type: observation
    file: "~/sovereign-os/crates/sovereign-gatewayd/src/agentic.rs + /etc/systemd/system/sovereign-gatewayd.service.d/20-agentic.conf + localhost probe"
    description: "SDD-712/713 (F-2026-088) runs the ReAct loop INSIDE the gateway daemon: 'AGENTIC FIRST, then proxy' ordering in main.rs (agentic check precedes proxy dispatch; the comment records the pre-fix silent-drop failure where an agentic request to a proxy model returned an ordinary completion). Sovereignty posture = TWO gates: per-request opt-in ('sovereign_agentic': true) AND daemon env kill-switch SOVEREIGN_GATEWAY_AGENTIC (default OFF). LIVE ON THIS HOST: /etc/systemd/system/sovereign-gatewayd.service.d/20-agentic.conf (scripts/iac-managed) sets Environment=SOVEREIGN_GATEWAY_AGENTIC=1; DEFAULT_MAX_STEPS=4 (request-overridable, clamped 1-16), DEFAULT_MAX_REPEATS=2; tool catalog is all read-only/pure (string transforms, calc, time, recall via Cortex, search over the RAG corpus — 'no shell / fs / network tool exists'). Live localhost probe 2026-12-28 ~01:5x UTC: POST :8081/v1/chat/completions with sovereign_agentic:true returned a normal completion served by the local BitNet GGUF model (finish_reason:stop) — daemon-side agentic path is enabled and answering (the small model's tool-call compliance is a separate, model-quality question, not a harness one)."
tags: [evidence-log, ground-truth, harness-ownership, convergence, sovereign-agent-loop, sdd-712, sdd-713, repeat-guard, step-cap, read-only, "2026-12-28", evolution-agent]
---

# Ground-truth probe — Harness Ownership Convergence, live carriers (2026-12-28)

## Summary

Read-only probe (evolution-agent, 2026-12-28 ~01:5x UTC) supporting the layered
2026-12-28 re-verification banner on
[[harness-ownership-converges-independently-across-projects|Harness Ownership
Converges Independently Across Projects]] (frozen `updated: 2026-04-12`, stale
evolved page whose derived-from source 'Harness-Owned Loop — Deterministic
Agent Execution' moved 2026-12-25).

**Verdict: thesis HOLDS and the evidence base has rotated to a live carrier.**
The three April systems (OpenArms TS solo, OpenFleet Python fleet, external
harness-engineering article) are historical — OpenArms deprecated by operator
directive 2026-12-21 (verbatim: *"it still talk about openarms but that is
deprecated, an old idea no longer needed"*), both repos absent + GitHub 404 per
the 2026-12-25/26/27 sibling probes. The convergence claim, however, now has a
**fourth independent member that is LIVE on this host**: sovereign-os's
`crates/sovereign-agent-loop` — a Rust ReAct control loop that removes loop
control from the model by construction (step cap, repeat guard, explicit
StopReason, full trajectory recording, model-independent testability), consumed
by five crates and wired into the serving gateway as SDD-712 in-daemon
agentic tool use, enabled via an iac-managed systemd drop-in
(`SOVEREIGN_GATEWAY_AGENTIC=1`, default OFF behind a second per-request gate).

## Findings

1. **The harness is now inside the model-serving daemon.** The April lesson
   framed the harness as an external orchestrator around the agent. SDD-712
   pushes loop ownership one layer deeper: `/v1/chat/completions` with
   `"sovereign_agentic": true` runs the ReAct loop inside gatewayd itself —
   the model emits `[[tool:…]]` calls, the DAEMON dispatches them through
   `ToolRegistry`, appends observations, and re-prompts until a final answer or
   the caps fire. "Agent must not own the loop" becomes "the daemon owns the
   loop; the model is just the Responder."

2. **The failure modes the lesson names are encoded as guards.** The lesson's
   self-check asks whether the agent decides when to stop — the crate answers
   structurally: `StopReason::{FinalAnswer, StepCap, RepeatedAction}`,
   `DEFAULT_MAX_STEPS=4`, `DEFAULT_MAX_REPEATS=2` (same tool name+args twice →
   loop broken). The runaway-optimization surface (rush, spin, partial work) is
   removed the same way OpenArms v9 removed it: not by more rules, by removing
   the loop from the model's control.

3. **Sovereignty gating is two-key, and the blast radius is bounded by a pure
   tool catalog.** Env kill-switch (default OFF) AND per-request opt-in; every
   tool is read-only or pure (transforms, calc, time, Cortex recall, RAG
   search) — "no shell / fs / network tool exists (those need the sandbox +
   capability story in selfdef)". A root-adjacent daemon gets autonomy only
   inside a side-effect-free envelope. This is the hub's
   [[infrastructure-enforcement-proves-instructions-fail|Infrastructure
   Enforcement Proves Instructions Fail]] hierarchy applied to the agentic
   surface itself.

4. **Ordering bug as convergent evidence.** main.rs records that the agentic
   check originally ran AFTER proxy dispatch, so an agentic request naming a
   proxy model silently fell back to an ordinary completion — "the capability
   dropped without a word." The two API surfaces (`/v1/messages`,
   `/v1/chat/completions`) were reconciled to agentic-first. An instance of
   the hub's own silent-failure lessons on a live carrier — enforcement that
   fails silently is enforcement that fails.

5. **Live status on ai-workstation (read-only).** systemd drop-in
   `20-agentic.conf` present (iac-managed, "do not edit by hand"); gatewayd
   listening :8081-:8085; localhost agentic request returned a normal
   completion from the local BitNet GGUF model. Whether this small model
   actually uses the offered tools is a model-quality question (see the hub's
   own fatigue-cliff/compliance evidence); the harness mechanics are what this
   probe verifies.

## Method

System python3-free (read-only shell + cargo-source inspection); `~/sovereign-os`
inspected read-only (HEAD d9872b29 — note: working tree carries uncommitted
gatewayd edits owned by another lane; crate-level facts above are from committed
HEAD and the crate's git history). One localhost HTTP probe to :8081 (read-only
completion request). No mutation of sovereign-os, config, or systemd.

Evidence for: [[harness-ownership-converges-independently-across-projects|Harness Ownership Converges Independently Across Projects]]
Related carriers: [[harness-owned-loop-deterministic-agent-execution|Harness-Owned Loop — Deterministic Agent Execution]] (2026-12-25 ecosystem-membership banner already names sovereign-os as the live plane), [[deterministic-shell-llm-core|Deterministic Shell, LLM Core]] (2026-12-26 SDD-712/713 ground-truth source entry)