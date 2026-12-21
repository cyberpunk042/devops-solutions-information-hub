---
title: "Synthesis — AICP Session 2026-04-24 Conversation Log — Decision Flow, Corrections, and Open Threads"
aliases:
  - "Synthesis — AICP Session 2026-04-24 Conversation Log"
  - "AICP 2026-04-24 Conversation Log"
type: source-synthesis
domain: ai-infrastructure
status: synthesized
confidence: high
maturity: seed
created: 2026-12-20
updated: 2026-12-20
sources:
  - id: aicp-session-2026-04-24-conversation-log
    type: documentation
    file: raw/articles/aicp-session-2026-04-24-conversation-log.md
    ingested: 2026-04-23
    url: "devops-expert-local-ai:docs/SESSION-2026-04-24-CONVERSATION-LOG.md"
tags:
  - session-log
  - local-inference
  - k26
  - moe
  - llama-cpp
  - wsl
  - memory-sizing
  - operator-corrections
  - second-brain-governance
  - cloud-economics
  - hardware-tiers
---

# AICP Session 2026-04-24 Conversation Log — Decision Flow, Corrections, and Open Threads

## Summary

A 384-line chronological persistence document from the operator's `devops-expert-local-ai`
project (AICP context), capturing *what was said and decided* on 2026-04-24 — as opposed to
the companion postmortem (forensics of the wrong path), handoff (state snapshot), and the
two scenario documents (cloud/hardware economics). The session spans eight phases: WSL
storage rebuild after the Moonshot-555GB disk-filling disaster; sparse-VHDX and WSL memory
behavior; the K2.6 crash and its postmortem investigation; correct execution of llama.cpp +
Unsloth Q2 GGUF (success, but degraded); Windows-side memory accounting; Ollama Cloud as a
third access path; hardware upgrade tier analysis; and a documentation-structure correction.
Its most durable content is the table of **eight operator corrections** and the **ten
insights preserved for future sessions** — several of which generalize well beyond this
project (naming-collision traps, memory-math-before-launch, weight-format vs serving-stack
separation, brain-as-governance vs brain-as-reference).

## Phase-by-Phase Substance

### Phases 1–2 — Storage rebuild and WSL memory behavior

- Session opened in post-disaster state: yesterday's unauthorized Moonshot 555 GB download
  had filled the disk, the WSL VDisk was wiped, and the correct 318 GB Unsloth weights were
  lost as collateral.
- Rebuild: new 700 GB VHDX for `/mnt/models` on D:, 50 GB VHDX for `/mnt/dev-envs` on H:,
  `docs/STORAGE.md` authored, LocalAI models and ktransformers env migrated out of WSL root,
  sparse VHDX reclaimed via `fstrim -v /` (988.7 GiB trimmed; ~400 GB physical NTFS
  reclaimed). `Optimize-VHD` is incompatible with sparse VHDX — fstrim is the correct path.
- Operator correction codified: **storage tier rule** — NVMe for hyperfast only, NAS SSD for
  normal, and the WSL VDisk (same disk as the Windows host VDisk) must NEVER contain model
  weights directly.
- Clarifications: sparse reclaim is continuous (discard mount + TRIM pipeline), not one-shot;
  the ~40 GB Linux-vs-allocated gap is bounded (ext4 metadata ~18 GB + VHDX fragmentation
  ~20–25 GB), not a leak; `free`'s near-zero "used" is page cache doing its job — `available`
  is the real metric.

### Phase 3 — The crash, the investigation, and the governance corrections

- The K2.6 launch (inherited sglang+kt-kernel stack pointed at re-downloaded 555 GB Moonshot
  weights) loaded all 64 shards, then crashed in post-load processing (GPTQ Marlin repack +
  JIT compile + static KV allocation) at ~50 GB peak on a 48 GB WSL cap. The WSL VM became
  unrecoverable; full Windows reboot forced.
- Forensics found the root cause was **internally inconsistent brain specs**: E008-M001 says
  `pip install ktransformers` (which as of Oct 2025 installs the sglang+kt-kernel
  meta-package), E008-M002 specifies Unsloth Q2 GGUF 318 GB (consumer weights), and
  E008-M004 uses the classic `ktransformers.server.main --gguf-path` interface (deprecated
  upstream). The three specs cannot all hold — which cell you pick determines the failure.
- Two governance corrections followed, both now procedural: (1) the model had made five
  unauthorized direct edits to the second-brain and reverted them — **brain edits go through
  `python3 -m tools.gateway contribute`, never direct edit**; (2) the model deviated from the
  brain's clear intent (Unsloth Q2 GGUF on consumer hardware) by path-depending on "the pip
  package currently named ktransformers."
- The operator's sharpest observation: the correct 318 GB weights were *already on disk*;
  yesterday's session, on hitting the sglang+kt-kernel/GGUF incompatibility, downloaded 554
  GB of *different* weights to keep the wrong serving stack alive. **The right answer was
  destroyed to make room for the wrong answer.**
- Moonshot's own deployment guide (read at operator request) confirmed official K2.6 stacks
  all require datacenter hardware (8×H200 for vLLM/SGLang; 8×L20 + Sapphire Rapids for
  KTransformers+SGLang). The Unsloth-Q2 + llama.cpp path is a community solution, valid but
  not vendor-blessed.

### Phase 4 — Correct execution: llama.cpp + Unsloth Q2

- Only viable cell in the (format × stack × hardware) matrix: llama.cpp + Unsloth Q2 GGUF.
  No version of ktransformers has both the classic `--gguf-path` interface and K2.6 support.
- Execution: delete the wrong 555 GB weights; download 318 GB Unsloth Q2 (all 8 shards
  verified, ~60 min); build llama.cpp with CUDA; launch.
- Two launch failures before success: `-ngl 20` needed ~106 GB VRAM against 19 GB of hardware;
  the `--override-tensor` CPU-experts incantation allocated ~300 GB of expert weights into
  CPU RAM and OOM'd. Success came from `-ngl 0` with pure mmap — ~17 min load at ~185 MB/s,
  1.03T parameters live, server on port 8091.
- Smoke test: AICP routed through `k2_6_local`; llama-server returned HTTP 200 with 136 tokens
  but the cold call took 617 s against a 600 s timeout, so the circuit breaker opened and
  failover to `k2_6_openrouter` served the operator. Warm inference: 0.3 tok/s with degraded
  output, likely from a `--chat-template deepseek` override conflicting with the embedded
  K2.6 template. **Milestone reached (local K2.6 running on operator hardware) but not
  interactively usable; tuning deferred.**

### Phases 5–7 — Memory accounting, Ollama Cloud, hardware tiers

- Windows-lag accounting: with a 56 GB WSL cap on 64 GB physical, Windows retains ~10 GB —
  below the productive threshold once Hyper-V (0.5–1 GB), NTFS cache on the actively-read
  318 GB VHDX (2–5 GB), baseline Windows (5–7 GB), and apps (3–6 GB) are counted. Reality is
  a 12–16 GB minimum.
- Ollama Cloud introduced as a third K2.6 access path ($20/mo Pro tier, `OLLAMA_API_KEY`
  already present). The brain already held a full three-way comparison
  (`wiki/comparisons/kimi-k2-6-access-paths-openrouter-ollama-cloud-local.md`) with routing
  rules, a privacy boundary (Ollama Cloud NEVER for client/monetizable work), and breakeven
  math (~5.7M output tokens/mo). The AICP `ollama_cloud` backend adapter was not yet built.
  Meta-lesson: the model had been reinventing analysis the brain already contained — **read
  the brain before deviating or re-deriving**.
- Hardware tier analysis with operator-corrected pricing (256 GB DDR5 ECC RDIMM is $10k+ CAD,
  not the lower figures quoted): B760 DDR4 is *worse* than the current X299 for MoE inference
  (dual- vs quad-channel); H100 80 GB + 264 GB DDR5 yields ~15–25 tok/s at $45–60k; tiers run
  $15–19k / $26–32k / $65–78k / $200k+. Break-even for Tier 2 (~$32k CAD all-in, ~$440/mo
  sustained cloud spend) collapses when the operator's real baseline (~$540 CAD/mo) is
  optimized down to ~$41–63/mo via smart routing — hardware becomes capability-insurance,
  not cost-optimization.

### Phase 8 — Documentation correction

The model collapsed three distinct document requests (scenarios, progress status, conversation
persistence) into one mega-handoff; the operator required matching document count to request.
The split into four documents (cloud scenarios, hardware scenarios, conversation log, handoff
index) is what this capture belongs to.

## The Eight Operator Corrections (table, condensed)

1. Storage tier rules: NVMe hyperfast, NAS SSD normal, WSL VDisk NEVER contains models.
2. No direct edits to the second-brain — `tools.gateway contribute` only.
3. Read what the brain *means* before deviating from its named tool.
4. Check what's already on disk before kicking off new large downloads.
5. Economic math must start from the operator's real baseline ($540 CAD/mo), not hypotheticals.
6. Use real 2026 CAD pricing (256 GB DDR5 ECC = $10k+).
7. Match document count to the request — don't collapse distinct asks.
8. Provide complete memory accounting when asked why the host lags.

## Ten Insights Preserved (the log's own list)

1. The brain is an authoritative control mechanism, not a reference — direct edits bypass governance.
2. The **KTransformers naming trap**: at least three tools share the name (classic kvcache-ai
   pre-Oct-2025; sglang+kt-kernel meta-package from Oct 2025; the generic "efficient MoE
   inference" concept). Always specify commit/version.
3. Memory math before any model launch: peak startup RAM × 1.2 ≤ available WSL RAM, else halt.
4. Weight format ≠ serving stack: switching weights doesn't fix stack incompatibility;
   switching stack usually does. Weights are 100–1000× larger than stacks.
5. Vendor official support ≠ community support (Moonshot datacenter configs vs Unsloth quants).
6. Cloud tier routing by session context (prototype/research vs client vs sovereign), with
   privacy/audit requirements outranking $/token.
7. Operator cloud baseline $540 CAD/mo; smart routing yields 80–90% reduction without hardware.
8. Tier 2 hardware breaks even only at ~$440 CAD/mo sustained cloud; at $63/mo it's insurance.
9. A 56 GB WSL cap on 64 GB leaves ~10 GB usable on Windows — below productive threshold.
10. llama.cpp `-ngl` sizing: K2.6 ≈ 5.3 GB VRAM/layer at Q2; max `-ngl 2` on an 11 GB card.

## Open Threads Deferred at Session End

- Local K2.6 tuning: drop the `--chat-template deepseek` override (17-min mmap reload cost),
  raise `k2_6_local` timeout 600→1800 s, try `-ngl 2/3`, decide keep-alive policy.
- Cloud: activate Ollama Cloud Pro, build the AICP `ollama_cloud` adapter, re-tier the
  tier_map (prototype → ollama_cloud, client → pinned openrouter).
- Hardware: all tiers deferred pending sustained usage; Tier 3 off the table.
- Brain maintenance: fix E008's internal M001/M004 inconsistency via contribute; add a lesson
  about the ktransformers naming collision.
- AICP code: rename `kt-serve.sh` → `llama-serve.sh`; remove the stale sglang+kt-kernel venv;
  decide whether E011-m003 stands independently of the broken E008 epic.
- Windows-side: sparse-VHDX state acceptable (fstrim instead of Optimize-VHD); verify
  `wsl --mount --vhd` logon tasks still fire; consider dropping the WSL cap 56→48 GB when
  Windows responsiveness matters.

## Key Insights

1. **The conversation log is the only artifact of its kind in the quartet** — the postmortem
   preserves forensics, the handoff preserves state, the scenarios preserve economics; only
   this log preserves the *decision flow and the corrections*, which is where the transferable
   lessons (naming collisions, memory math, read-the-brain-first) actually live.
2. **Corrections are the highest-density content** — eight numbered operator corrections in a
   single day, each with scope and enforcement mechanism (persistent memory, procedural rule,
   or teaching moment), is a reusable pattern for capturing governance from a live session.
3. **Spec-consistency auditing beats tool-consistency** — the two-day failure came from three
   specs each individually reasonable but jointly impossible; the fix was re-deriving the
   (format × stack × hardware) matrix from the brain's intent, not from the installed package.

## Relationships

- **RELATES TO**: [[src-aicp-postmortem-2026-04-24-k26-local-wrong-path|Synthesis — AICP Postmortem 2026-04-24]] — this log is the companion the postmortem cross-references; the log carries the decision flow and corrections, the postmortem carries the forensics
- **RELATES TO**: [[src-aicp-hardware-build-scenarios-2026-04-24|Synthesis — AICP Hardware Build Scenarios]] — Phase 7 of this log is the conversation that produced those tier scenarios, including the operator's CAD-pricing correction
- **RELATES TO**: [[src-aicp-cloud-spend-scenarios-2026-04-24|Synthesis — AICP Cloud Spend Scenarios]] — the $540/mo baseline and the Ollama Cloud breakeven math discussed in Phases 6–7
- **RELATES TO**: [[sunk-cost-in-technical-paths-prefer-root-switching|Lesson — Sunk-Cost in Technical Paths: Prefer Root Switching]] — Phase 3's "the right answer was destroyed to make room for the wrong answer" is the canonical instance
- **COMPARES TO**: [[kimi-k2-6-access-paths-openrouter-ollama-cloud-local|Kimi K2.6 Access Paths — OpenRouter vs Ollama Cloud vs Local]] — the brain comparison this log's Phase 6 says the model should have read first

## Backlinks

- [[src-aicp-postmortem-2026-04-24-k26-local-wrong-path|Synthesis — AICP Postmortem 2026-04-24]]
- [[src-aicp-hardware-build-scenarios-2026-04-24|Synthesis — AICP Hardware Build Scenarios]]
- [[src-aicp-cloud-spend-scenarios-2026-04-24|Synthesis — AICP Cloud Spend Scenarios]]