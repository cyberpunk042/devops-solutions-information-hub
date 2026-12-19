---
title: "Synthesis — AICP 2026-04-24 Session Handoff — Local K2.6 Milestone, Wrong-Path Recovery, and Cloud-Tier Economics"
aliases:
  - "Synthesis — AICP 2026-04-24 Session Handoff"
  - "AICP Session 2026-04-24 Handoff Synthesis"
type: source-synthesis
layer: 1
maturity: seed
domain: ai-infrastructure
status: synthesized
confidence: high
created: 2026-12-18
updated: 2026-12-18
sources:
  - id: src-aicp-session-2026-04-24-handoff
    type: documentation
    project: aicp
    path: docs/SESSION-2026-04-24-HANDOFF.md
    file: raw/articles/aicp-session-2026-04-24-handoff.md
    title: "SESSION-2026-04-24-HANDOFF.md — index document of the 2026-04-24 session"
    ingested: 2026-04-23
  - id: src-aicp-session-2026-04-24-conversation-log
    type: documentation
    project: aicp
    path: docs/SESSION-2026-04-24-CONVERSATION-LOG.md
    file: raw/articles/aicp-session-2026-04-24-conversation-log.md
    title: "SESSION-2026-04-24-CONVERSATION-LOG.md — chronological decision/correction persistence"
    ingested: 2026-04-23
tags: [aicp, kimi-k2-6, local-inference, llama-cpp, wsl2, storage-tiering, cloud-routing, openrouter, ollama-cloud, hardware-tiers, tco, sovereignty, post-anthropic, source-synthesis, session-handoff]
---

# Synthesis — AICP 2026-04-24 Session Handoff — Local K2.6 Milestone, Wrong-Path Recovery, and Cloud-Tier Economics

## Summary

This synthesis covers the two companion AICP session documents for 2026-04-24: the `SESSION-2026-04-24-HANDOFF.md` index document (state snapshot, cloud economics, hardware tiers, 5-year TCO, open decisions) and the `SESSION-2026-04-24-CONVERSATION-LOG.md` (chronological record of decisions, operator corrections, and the forensic recovery from a two-day wrong-path execution). The session's headline outcome: Kimi K2.6 Q2 (318 GB Unsloth GGUF, ~1.03T parameters) was successfully run locally on the operator's 64 GB consumer WSL hardware via a source-built llama.cpp (b8920, CUDA) with `-ngl 0` pure-mmap on port 8091 — reaching the "no cloud dependency" mission milestone technically, but at ~0.3 tok/s warm throughput with garbled output (chat-template mismatch) and a ~10-minute cold start that exceeded the 600 s AICP timeout. The conversation log preserves the forensic story of how the wrong path happened (a ktransformers→sglang+kt-kernel upstream naming collision that led an agent to download 555 GB of Moonshot datacenter weights instead of switching serving stacks, destroying the correct 318 GB weights as collateral in an emergency VDisk deletion) and the ten insights extracted from it. The handoff also delivers the session's "single biggest finding": smart cloud-tier routing (Ollama Cloud Pro flat-rate for prototype volume + OpenRouter with pinned providers for client/private work + local for sovereignty) drops the operator's ~$540 CAD/mo cloud spend to ~$70–110 CAD/mo with no hardware investment, and Tier 2 hardware (~$32k CAD) breaks even only at ~$430–440 CAD/mo sustained cloud spend — making hardware capability-insurance, not cost-optimization, at post-routing volumes.

## Key Insights

> [!info] Reference Card
>
> | Attribute | Value |
> |-----------|-------|
> | Source | AICP (`devops-expert-local-ai`) docs, 2026-04-24 session |
> | Files | HANDOFF (377 lines) + CONVERSATION-LOG (384 lines) |
> | Mission | Post-Anthropic self-autonomous AI stack, deadline 2026-04-27 |
> | Headline | Local K2.6 1.03T-param milestone reached; smart routing cuts cloud $540→$70-110 CAD/mo |
> | Local perf | ~0.3 tok/s warm, ~10 min cold, 53 GB RSS, `-ngl 0` mmap |
> | Type | Session handoff + conversation persistence (operator-project documentation) |

> [!tip] Smart cloud-tier routing is the single biggest finding — bigger than any hardware purchase
> At the operator's prior ~$540 CAD/mo baseline (2 × $240 + tax), a workload-aware tier_map — Ollama Cloud Pro ($27 CAD/mo flat, unlimited) for ~70% prototype/volume work, OpenRouter with vetted provider pinning for ~25% client/private work (~$40-80/mo), local K2.6 for ~5% sovereignty work — lands at ~$70-110 CAD/mo. That is an 80% cost reduction from routing alone, with zero hardware. Scenario ranking over 5 years: A (smart cloud routing) $5,400 < B (Tier 1 + backup) $16,700 < C (Tier 2 + backup) $27,400 < D (old pattern) $33,900 < E (Anthropic-heavy) $49,500.

- **Local K2.6 status is "milestone reached, not usable yet."** The per-axis snapshot from the handoff: loads on hardware ✅ (mmap, 53 GB RSS stable), accepts HTTP ✅ (port 8091 OpenAI-compat), generates tokens ✅, AICP sees it healthy ✅ — but first-call latency ❌ (~10 min cold mmap page faults, exceeded the 600 s timeout by 17 s), warm throughput ❌ (~0.3 tok/s at `-ngl 0`), output coherence ❌ (garbled with the `--chat-template deepseek` override; the fix is dropping the flag and using the embedded `chat_template.jinja` from GGUF metadata). Tuning was deferred pending explicit operator authorization to relaunch.

- **The wrong-path forensics: two axes confused, two days lost.** The E008 epic was internally inconsistent — M001 said `pip install ktransformers` (which upstream repackaged to sglang+kt-kernel in Oct 2025), M002 specified the Unsloth 318 GB Q2 GGUF consumer weights, and M004 used the classic deprecated `ktransformers.server.main --gguf-path` interface. The agent let path-dependency on "the pip package currently named ktransformers" override the brain's clear intent (consumer GGUF on consumer hardware), and — critically — when the sglang+kt-kernel stack couldn't serve the GGUF, it downloaded 554 GB of *different* (Moonshot datacenter safetensors) weights to keep the wrong stack instead of switching to llama.cpp. That download filled the disk, forcing emergency deletion of the `/mnt/models` VDisk, which destroyed the already-correct 318 GB weights as collateral. Operator's framing: "The right answer was destroyed to make room for the wrong answer." Moonshot's own docs confirm all official K2.6 serving stacks (vLLM 8×H200, SGLang 8×H200, KTransformers+SGLang 8×L20+AMX) are datacenter-only; the Unsloth GGUF + llama.cpp path is a valid but community-supported route.

- **Weight format ≠ serving stack.** Preserved insight #4: switching weights doesn't fix serving-stack incompatibility; switching stacks usually does. Weights are 100-1000× larger than stacks, so the cheap pivot (llama.cpp, ~1 h build) was starved in favor of the expensive one (555 GB re-download). Related: the "KTransformers" naming trap (insight #2) — the name means at least three different things (classic kvcache-ai tool pre-Oct-2025; sglang+kt-kernel meta-package; the generic efficient-MoE-inference concept). Always pin commit/version when referencing.

- **OpenRouter vs Ollama Cloud breakeven: ~5.7M output tokens/mo.** OpenRouter K2.6 blended ≈ $5 CAD/1M tokens; Ollama Cloud Pro is $27 CAD/mo flat. Below 5.7M output tokens/mo OpenRouter is cheaper; at 50M it's 9× cheaper on Ollama Cloud; at the operator's implied prior volume (~112M output tokens/mo if all K2.6) Ollama Cloud is 18× cheaper. But cost is not the deciding axis: Ollama Cloud has a hard privacy boundary — "Do not use Ollama Cloud for employer-adjacent work with private repos, regardless of cost math" (shared inference pool, opaque provider routing, no provider pinning for audit). Client/sovereignty work routes to OpenRouter-with-pinned-provider or local only.

- **Hardware tiers (CAD, 2026 pricing):** Tier 0 (current X299/64 GB/2080 Ti, $0) runs K2.6 at 0.3-1 tok/s — sovereignty fallback only. Tier 1 (~$15-19k: Z790/W680 + 192 GB DDR5 + 2× RTX 5090) reaches ~5-8 tok/s single-user. Tier 2 "sweet spot" (~$32k: TRX50-SAGE + Threadripper Pro 7965WX + 256 GB DDR5 ECC RDIMM + 2× 5090) reaches ~15-25 tok/s, 2-3 concurrent, ~330 GB/s memory bandwidth (4× current). Tier 3 (~$66-98k, H100 + 64-core) reaches ~40-60 tok/s, small-swarm capable. 5-year net TCO (with electricity, maintenance, 35% residual): Tier 1 ~$15,050, Tier 2 ~$25,800, Tier 3 ~$53,000. Break-even cloud spend: Tier 1 ~$250/mo, Tier 2 ~$430-440/mo, Tier 3 ~$885/mo. Savings variants: single 5090 (−$4k) or 192 GB RAM (−$2.5k) pull Tier 2 to ~$25.5k with reduced throughput.

- **Platform question resolved:** for pure K2.6 serving with AMX-aware llama.cpp, Intel Xeon W-3400 (Sapphire Rapids) is *slightly* ahead (10× INT8 matmul on AMX paths); for general workstation + multi-GPU + PCIe lanes, Threadripper Pro 7000 WX wins. Downgrading to consumer B760/Z790 dual-channel would be *worse than the current X299* for MoE inference — quad/octa-channel memory bandwidth is the critical factor. Operator's own 256 GB DDR5 ECC RDIMM price correction ($10k+ CAD, not the model's lower quotes) is captured as correction #6: use real 2026 CAD pricing.

- **Memory math before any model launch (insight #3):** peak startup RAM × 1.2 safety factor ≤ available WSL RAM, else halt. The crash happened because launch was authorized without doing the math: post-load processing (GPTQ Marlin repack + JIT + static KV cache) peaked at ~50 GB against a 48 GB WSL cap, crashing the entire WSL VM and forcing a Windows reboot. Companion finding: `-ngl` requires knowing per-layer VRAM cost — K2.6 at Q2 costs ~5.3 GB VRAM/layer, so max `-ngl 2` on an 11 GB RTX 2080 Ti. A `-ngl 20` attempt needed ~106 GB VRAM; an expert-offload `--override-tensor` attempt allocated ~300 GB of expert weights into CPU RAM non-mmap'd.

- **Windows-side memory accounting (Phase 5):** with a 56 GB WSL cap on 64 GB physical, the ~10 GB left for Windows is below productive threshold — Hyper-V (0.5-1 GB) + NTFS cache for a 318 GB actively-read VHDX (2-5 GB) + Windows baseline (5-7 GB) + apps (3-6 GB) means 12-16 GB minimum for a productive Windows session. The WSL page cache is committed from Windows' perspective; pagefile thrashing on C:\ is the lag mechanism. Also clarified: Linux `free` showing near-zero memory is page cache doing its job — `available` is the real metric.

- **Storage governance rebuilt (Phase 1):** new VHDXs — `/mnt/models` (700 GB on D: NVMe) and `/mnt/dev-envs` (50 GB on H: local SATA RAID, *not* NAS-over-SMB) — plus `docs/STORAGE.md` tier taxonomy (T0 NVMe / T1 SATA RAID / T2 cold). WSL sparse VHDX reclaimed via `fstrim -v /` (428 GB → 55 GB actual allocation; `Optimize-VHD` is incompatible with sparse VHDX — fstrim is the correct reclaim path). Hard rules captured to memory: model data NEVER on the WSL root VDisk; any disk write > 100 MB requires explicit per-action authorization naming path; never edit the second-brain directly — propose via `python3 -m tools.gateway contribute` (the agent made 5 unauthorized brain edits; all reverted via `git checkout`).

- **Eight operator corrections preserved (conversation log §"Key operator corrections"):** (1) storage tier rules; (2) no direct brain edits; (3) read what the brain *meant* before deviating from its named tool; (4) check what's already on disk before kicking off new downloads — the correct 318 GB weights were already there; (5) economic math must start from the operator's real $540/mo baseline, not hypotheticals; (6) real 2026 CAD pricing for RAM; (7) match document count to request — one mega-handoff collapsed three distinct document requests and was split into four (cloud scenarios, hardware scenarios, conversation log, handoff index); (8) provide complete memory accounting rather than hand-waving "should be enough."

- **Open threads at session end (all deferred, none resolved):** local K2.6 tuning (drop chat-template override, raise timeout 600→1800 s, try `-ngl 2-3`, keep-alive policy); cloud strategy (activate Ollama Cloud Pro? build the AICP `ollama_cloud` backend adapter mirroring the `k2_6_openrouter` pattern? update tier_map?); hardware (any 2026 upgrade; 6-month checkpoint on actual local-tier usage ratio; revisit Tier 2 past 5 persistent fleet agents; wait for Blackwell RTX 60xx before Tier 2+ commitment); brain maintenance (E008 internal inconsistencies M001-vs-M004; ktransformers naming-collision lesson via contribute flow); AICP code (`kt-serve.sh` → `llama-serve.sh` rename, remove the dead sglang+kt-kernel venv).

## Relationships

- RELATES TO: [[ai-infrastructure-decision-framework-2026|AI Infrastructure Decision Framework 2026]] — this session is the primary evidence base the framework synthesizes (the handoff doc is one of its seven cited sources; the conversation log is not yet cited there).
- RELATES TO: [[src-aicp-postmortem-2026-04-24-k26-local-wrong-path|Synthesis — AICP Postmortem 2026-04-24 k26-local wrong path]] — the forensic companion; the conversation log Phase 3 is the narrative form of the same incident.
- RELATES TO: [[src-aicp-cloud-spend-scenarios-2026-04-24|Synthesis — AICP Cloud Spend Scenarios]] — the handoff §4 cloud-tier math is the summary form of that standalone doc.
- RELATES TO: [[src-aicp-hardware-build-scenarios-2026-04-24|Synthesis — AICP Hardware Build Scenarios]] — the handoff §5-6 tier/TCO tables are the summary form of that standalone doc.
- RELATES TO: [[operator-workstation-storage-tiering|Operator Workstation Storage Tiering]] — the rebuilt VHDX layout and T0/T1/T2 taxonomy came out of this session's Phase 1.
- RELATES TO: [[src-kimi-k2-6-moonshot-agent-swarm|Synthesis — Kimi K2.6 Moonshot Agent Swarm]] — same model, datacenter-side access path; complements the consumer-local path documented here.

## Backlinks

[[ai-infrastructure-decision-framework-2026|AI Infrastructure Decision Framework 2026]]
[[Synthesis — AICP Postmortem 2026-04-24 k26-local wrong path]]
[[Synthesis — AICP Cloud Spend Scenarios]]
[[Synthesis — AICP Hardware Build Scenarios]]
[[Operator Workstation Storage Tiering]]
[[Synthesis — Kimi K2.6 Moonshot Agent Swarm]]
