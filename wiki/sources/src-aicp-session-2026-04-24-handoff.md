---
title: "Synthesis — AICP Session 2026-04-24 Handoff: Local K2.6 Running, Smart Cloud Routing Beats Hardware"
aliases:
  - "Synthesis — AICP Session 2026-04-24 Handoff"
  - "AICP 2026-04-24 Handoff"
type: source-synthesis
domain: ai-infrastructure
status: synthesized
confidence: high
maturity: seed
created: 2026-12-20
updated: 2026-12-20
sources:
  - id: aicp-session-2026-04-24-handoff
    type: documentation
    ingested: 2026-04-23
    url: "devops-expert-local-ai:docs/SESSION-2026-04-24-HANDOFF.md"
tags:
  - session-handoff
  - local-inference
  - k26
  - moe
  - llama-cpp
  - wsl
  - cloud-economics
  - hardware-tiers
  - smart-routing
  - tco-analysis
  - sovereignty
---

# AICP Session 2026-04-24 Handoff — Local K2.6 Running, Smart Cloud Routing Beats Hardware

## Summary

The 377-line index/handoff document closing the 2026-04-24 session of the operator's
`devops-expert-local-ai` (AICP) project, whose mission is a **post-Anthropic
self-autonomous AI stack by 2026-04-27**. The session recovered from the previous day's
two-day wrong-path disaster (documented in the companion postmortem) and reached the
mission's technical milestone: **Kimi K2.6 — a 1.03-trillion-parameter MoE model — running
locally on the operator's 64 GB consumer workstation** via a from-source llama.cpp build
(b8920, CUDA compute 7.5), serving the 318 GB Unsloth Q2_K_XL GGUF at `-ngl 0` with 53 GB
stable RSS. The local tier is *technically* reached but *not yet usable interactively*:
~10-minute cold mmap starts (exceeding AICP's 600 s timeout, tripping the circuit breaker
into an OpenRouter failover that succeeded end-to-end), ~0.3 tok/s warm throughput, and
garbled output from a bad `--chat-template deepseek` override — with a four-item tuning
list deferred pending explicit operator authorization. The handoff's headline economic
finding is that **smart cloud-tier routing alone cuts spend from the prior ~$540 CAD/mo to
~$70–110 CAD/mo (~80%) with zero hardware investment**: OpenRouter (pay-per-token) wins
below ~5.7M output tokens/mo, Ollama Cloud Pro ($27 CAD/mo flat) wins dramatically above —
but a hard policy boundary bars Ollama Cloud from employer/client/private-repo work, so
routing must be policy-aware, not just cost-aware. Hardware tiers 0–4 (from $0 to $200k+
CAD) and five 5-year scenarios are compared; Scenario A (cloud-only smart routing,
~$5,400 over 5 years) ranks cheapest, Tier-2 hardware (~$32k all-in, break-even at ~$430
CAD/mo cloud spend) is the sweet spot only if the workload justifies it. The document also
carries the standing hard constraints (no >100 MB downloads without per-path authorization;
never model data on WSL root; never edit the second brain directly; sovereignty/client work
never routes to Ollama Cloud) and a dated next-steps checklist.

---

## Session arc: from disaster morning to milestone

**Starting state (2026-04-24 morning).** The prior session's wrong path had to be undone:
the sglang+kt-kernel + Moonshot 555 GB safetensors re-attempt crashed the entire WSL VM and
forced a Windows reboot. That morning rebuilt storage state (`docs/STORAGE.md` with T0/T1/T2
tier taxonomy, new VHDXs at `/mnt/models` 700 GB and `/mnt/dev-envs` 50 GB, LocalAI weights
relocated off WSL root via symlinks), reclaimed the sparse VHDX via `fstrim -v /` (428 GB →
55 GB actual allocation), and wrote the ~1000-line postmortem confirming the whole
sglang+kt-kernel + Moonshot-weights path was wrong for 64 GB consumer hardware — the brain's
actual intent was always the Unsloth 318 GB Q2 GGUF.

**Recovery and milestone.** The session then: deleted the wrong 555 GB Moonshot weights;
re-downloaded the correct 318 GB Unsloth Q2_K_XL GGUF (all 8 shards verified); built
llama.cpp from source with CUDA; launched `llama-server` on port 8091 at `-ngl 0` (pure
CPU/mmap, safe for 64 GB RAM); flipped `backends.k2_6_local.enabled: true`; and confirmed
`AICP --check` reports the backend OK. The model self-reports
`n_params = 1,026,408,232,448` — **1.03 trillion parameters live on the operator's
hardware**. WSL root ended at 15 GB used (from 51 GB that morning).

## Local K2.6: milestone reached, not yet usable

The end-to-end smoke test proved the full path with honest caveats. A real generation
happened (`POST /v1/chat/completions 200`, `n_tokens = 136`), but AICP timed out at 600 s
(cold mmap load ~617 s), the circuit breaker opened after 1 failure, and the failover chain
activated: local → k2_6_local (timed out) → k2_6_openrouter (succeeded, model identified
itself correctly). The axis-by-axis state table: loads ✅, accepts HTTP ✅, generates ✅,
AICP sees healthy ✅; first-call latency ❌ (~10 min cold), warm throughput ❌ (~0.3 tok/s),
coherence ❌ (garbled under `--chat-template deepseek`); mission milestone ✅; usable as an
interactive tier ❌.

Deferred tuning (requires operator authorization to relaunch):

1. Drop the `--chat-template deepseek` override → use the GGUF-embedded `chat_template.jinja`.
2. Raise `backends.k2_6_local.timeout` from 600 s → 1800 s to absorb cold starts.
3. Consider a small `-ngl` value (2–3 GPU layers) for a 2–3× speedup if RAM holds.
4. Raise the circuit-breaker failure threshold (currently 1 — too aggressive given first-call latency).

## Cloud economics: the session's biggest finding

Prior baseline: **~$540 CAD/mo** (2× $240 + tax; both currently disabled, to be
reactivated when token balances run out). The tier math for K2.6:

- **OpenRouter** (pay-per-token): ~$0.80/$3.50 USD per M input/output tokens (~$5 CAD blended per M) → cheaper below ~5.7M output tokens/mo; ~$480 CAD/mo at 100M tokens.
- **Ollama Cloud Pro** (flat): $20 USD/mo (~$27 CAD), unlimited K2.6 + GLM 4.7; **9–18× cheaper than OpenRouter at 50–100M tokens/mo**.
- At the prior $540 baseline (implying ~112M output tokens/mo if all via OpenRouter), the operator was deep in Ollama-Cloud-advantage territory.

**The non-cost wrinkle**: Ollama Cloud has a hard policy boundary — *"do not use Ollama
Cloud for employer-adjacent work with private repos, regardless of cost math"* (shared pool,
opaque provider routing, prototyping-only framing). OpenRouter allows audit-vetted provider
pinning; Ollama Cloud doesn't. Hence a policy-aware routing table: personal/prototype volume
→ Ollama Cloud; AICP self-development → either; employer/client/private → OpenRouter-vetted
or Local; sovereignty/offline/credential-scoped → Local only; 300-agent swarm →
OpenRouter or Local (Ollama Cloud untested for swarms).

**Projected split** (10 fleet agents + personal dev + client work): ~70% volume → Ollama
Cloud flat $27; ~25% → OpenRouter $40–80; ~5% → Local (electricity only). Combined
**~$70–110 CAD/mo vs the $540 baseline — an ~80% cost reduction from routing alone, no
hardware required.** This is called out in the document as the single biggest finding of the
conversation.

## Hardware tiers and 5-year TCO

| Tier | Build (CAD, with tax) | Local K2.6 throughput | Role |
|---|---|---|---|
| 0 (current X299/64 GB) | $0 additional | 0.3–1 tok/s | sovereignty fallback only |
| 1 (Z790/W680 + 2× 5090 + 192 GB) | $15–19k | 5–8 tok/s, single user | mixed cloud+local |
| 2 (TRX50-SAGE + TR Pro 7965WX + 256 GB ECC + 2× 5090) | ~$32k | 15–25 tok/s, 2–3 concurrent | sweet spot if justified |
| 3 (TR Pro 7985WX/7995WX + H100) | $66–98k | 40–60 tok/s, 5–8 concurrent | small-swarm capable |
| 4 (2–8× H100/H200) | $200k+ | 300+ tok/s, 48-way | not realistic personally |

5-year net TCO (electricity at $0.13/kWh, ~14 h/day @ ~450 W ≈ $300/yr, 35% residual):
Tier 1 ~$15,050 (~$3,010/yr effective); Tier 2 ~$25,800 (~$5,160/yr); Tier 3 ~$53,000.
Break-even cloud spend to justify hardware: Tier 1 ~$250/mo, Tier 2 ~$430/mo, Tier 3
~$885/mo — i.e. at the *old* $540 baseline Tier 2 was cost-neutral-to-positive, but at the
*new* $90/mo smart-routing baseline no tier pays for itself.

Five ranked 5-year scenarios: **A** cloud-only smart routing ~$5,400 (cheapest); **B**
Tier 1 + backup cloud ~$16,700; **C** Tier 2 + backup ~$27,400; **D** old pattern
($540/mo) ~$33,900; **E** Anthropic-heavy ~$49,500 (most expensive).

Non-cost factors are kept explicit: hardware buys mission independence, sovereignty for
client work, swarm economics, 24/7 fleet durability, dual-use for non-AI workloads, and
"the rig means nobody can turn it off"; cloud buys lowest 5-year cost, zero maintenance,
datacenter-tier throughput at $27/mo, fast model-evolution optionality, and — pointedly —
**Blackwell consumer GPUs (RTX 60xx, 2026–2027, ~2× perf) make buying hardware today a
depreciation risk**, plus operator time is better spent building products than tuning rigs.

**Platform question answered**: the operator's proposed ASUS Pro WS TRX50-SAGE WIFI +
Threadripper Pro 7000 WX + 256 GB DDR5 ECC is best-in-class for multi-GPU ECC workstations
(8-channel DDR5, 128 PCIe 5.0 lanes). Intel Xeon W-3400 is *slightly* better for pure K2.6
serving via AMX INT8 matmul in AMX-aware llama.cpp, but Threadripper Pro wins on cores,
PCIe, clocks, and ecosystem. The one hard rule: don't downgrade to consumer B760/Z790 —
multi-channel memory bandwidth is the critical factor for MoE serving.

## Hard constraints and next steps

Standing rules restated for future sessions: **never download >100 MB without explicit
per-path operator authorization**; **never write model data to WSL root** (always
`/mnt/models` T0 or `/mnt/h/models-cold/` T1); **never edit the second brain directly** —
use the gateway contribute flow (unauthorized brain edits during this session were caught
and reverted via `git checkout`); **sovereignty/client work never routes to Ollama Cloud**.

Open operator-decision items: cloud routing strategy (Ollama Cloud + OpenRouter vs pure
OpenRouter); whether to tune local K2.6 now or wait for Tier 1/2 hardware; whether to keep
llama-server resident (53 GB RSS) as sovereignty fallback. Near-term engineering: an AICP
`ollama_cloud` backend adapter, tier_map routing updates (sovereignty/client → local,
prototype/research → ollama_cloud, mixed → openrouter), and a brain comparison-doc update
through the proper contribution flow. Medium/long-term: monitor actual volume vs the 5.7M
token/mo breakeven, a 6-month checkpoint on whether local usage justifies hardware,
revisit Tier 2 past 5 persistent fleet agents, and wait for Blackwell pricing plus
possible K3 architecture changes before committing.

## Key Insights

1. **Routing is cheaper than hardware** — the single biggest finding: policy-aware cloud-tier routing cut spend ~80% ($540 → ~$90/mo) with zero capital, and at that new baseline no hardware tier breaks even; hardware must be justified by sovereignty/mission/swarm factors, not cost.
2. **Cost math without policy math is incomplete** — Ollama Cloud's 9–18× per-token advantage is real but bounded by a hard "no employer-adjacent/private-repo work" rule, so the optimal plan routes by workload class, not price alone.
3. **"Running" ≠ "usable"** — the milestone table separates technical reach (loads, serves, generates, health-checked) from interactive viability (cold latency, throughput, coherence), preventing a green checkmark from hiding four concrete tuning gaps.
4. **Cold-start behavior should shape reliability config** — a 600 s timeout and a failure threshold of 1 turn a slow-but-working local tier into a permanent failover; timeouts and breaker thresholds must be tuned to the serving modality (mmap'd MoE).
5. **The failover chain earned its keep on day one** — local timeout → OpenRouter success in the same smoke test is the routing/failover architecture proving itself exactly as designed, not a failure.
6. **Depreciation risk is a first-class TCO term** — waiting for Blackwell consumer GPUs (2× perf) can rationally dominate an otherwise-positive break-even calculation for immediate hardware purchase.

## Relationships

- **RELATES TO**: [[src-aicp-postmortem-2026-04-24-k26-local-wrong-path|Synthesis — AICP Postmortem 2026-04-24]] — the forensics of the two-day wrong path this handoff's recovery session undid
- **RELATES TO**: [[src-aicp-session-2026-04-24-conversation-log|Synthesis — AICP Session 2026-04-24 Conversation Log]] — the chronological decisions/corrections companion to this index document
- **RELATES TO**: [[src-aicp-cloud-spend-scenarios-2026-04-24|Synthesis — AICP Cloud Spend Scenarios]] — the split-out cloud-economics document this handoff summarizes (OpenRouter vs Ollama Cloud vs Local)
- **RELATES TO**: [[src-aicp-hardware-build-scenarios-2026-04-24|Synthesis — AICP Hardware Build Scenarios]] — the split-out hardware tier analysis with CAD pricing this handoff summarizes
- **COMPARES TO**: [[kimi-k2-6-access-paths-openrouter-ollama-cloud-local|Kimi K2.6 Access Paths — OpenRouter vs Ollama Cloud vs Local]] — the brain's comparison doc whose policy boundary (no client work on Ollama Cloud) this handoff enforces in its routing table
- **RELATES TO**: [[E008-local-k2-6-offline-frontier-tier|Epic E008 — Local K2.6 Offline Frontier Tier]] — the epic whose milestone ("K2.6 inference on this machine, no cloud dependency") this session technically reached
- **RELATES TO**: [[operator-workstation-storage-tiering|Operator Workstation Storage Tiering]] — the T0/T1/T2 taxonomy the handoff's morning session codified in `docs/STORAGE.md` and restated as hard constraints

---

## Backlinks

- [[src-aicp-postmortem-2026-04-24-k26-local-wrong-path|Synthesis — AICP Postmortem 2026-04-24]]
- [[src-aicp-session-2026-04-24-conversation-log|Synthesis — AICP Session 2026-04-24 Conversation Log]]
- [[src-aicp-cloud-spend-scenarios-2026-04-24|Synthesis — AICP Cloud Spend Scenarios]]
- [[src-aicp-hardware-build-scenarios-2026-04-24|Synthesis — AICP Hardware Build Scenarios]]