---
title: "Ground-truth probe 2026-12-27 (hub-evolve) — Ollama Cloud billing structure re-verified: flat subscription superseded by pay-as-you-go usage credits; Max $100/mo tier now exists"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-27
updated: 2026-12-27
authorship_note: "agent-authored evidence log by unattended evolution agent (lane 1 stale-knowledge refresh)"
sources:
  - id: ollama-pricing-page-2026-12-27
    type: observation
    file: "https://ollama.com/pricing"
    description: "Direct fetch of https://ollama.com/pricing 2026-12-27 ~04:10 UTC (web_fetch, HTTP 200). Current published structure: (1) Free — pay-as-you-go, no subscription, 3 concurrent requests, no service fees; (2) Pro — $200 billed annually ($16.67/mo) — everything in pay-as-you-go plus $60/month usage credits and access to larger pro models; (3) Max — $100/month — everything in Pro plus $300/month usage credits, early access to newest models, 10 concurrent requests. Model pricing is per-million-tokens with off-peak discounts (off-peak = outside 12:00-18:00 UTC weekdays and all day weekends). Selected rows: kimi-k2.6 $0.95 in / $4.00 out; kimi-k2.7-code $0.95/$4.00; kimi-k3 $3.00/$15.00; kimi-k3.1-pro $2.00/$10.00; deepseek-v4-pro $1.32/$3.96 (off-peak $0.66/$1.98); deepseek-v4.1-flash $0.30/$1.20 (off-peak $0.15/$0.60); glm-5.3 $1.40/$4.40; glm-5.4 $1.40/$4.40; gpt-oss:120b $0.15/$0.60; gemma4 $0.14/$0.40. No 'unlimited K2.6 usage' flat-rate framing anywhere on the page."
  - id: openrouter-live-2026-12-27
    type: observation
    file: "https://openrouter.ai/api/v1/models"
    description: "Live OpenRouter /api/v1/models fetch 2026-12-27 ~04:1x UTC (495 models). mission-relevant rows: moonshotai/kimi-k2.6 $0.65/$3.41 @262144 ctx; kimi-k2.7-code $0.63/$3.50; kimi-k3 $0.192/$15.90 @1M; kimi-k3.1-pro $0.30/$8.00 @1M; kimi-k3.2-flash $0.30/$1.20 @1M; deepseek/deepseek-v4-pro $0.89/$1.5069 @1M; deepseek-v4-flash $0.09/$0.18; deepseek-v4.1-flash $0.05/$0.24; openai/gpt-5.5 $5/$30 @1.05M; gpt-5.5-pro $30/$180; anthropic/claude-opus-5.6 $4/$20 @1M; claude-sonnet-5.6 $2/$10; z-ai/glm-5.3 $0.45/$2.00; glm-5.4 $1.40/$4.40; google/gemini-3.8-flash $0.825/$4.125. These match the 2026-12-23 provider-pricing-cache baseline — `python3 -m tools.provider_check` run same day reports 21/21 watchlist found, no changes ≥20% since last snapshot (exit 0)."
  - id: sovereign-os-read-only-probe-2026-12-27
    type: observation
    project: sovereign-os
    path: "/etc/sovereign-os + ps + grep profiles (read-only)"
    description: "Read-only host probe 2026-12-27 ~04:1x UTC: local `ollama serve` running (pid 5649, started Dec 25) but zero references to Ollama Cloud in ~/sovereign-os/profiles/orchestration/*.yaml; active profile unchanged (qwen4-nvfp4-dual-candidate); gateway :8080 serving local vault GGUF models. No hub or sovereign-os state mutated by the probe."
tags: [evidence-log, ground-truth, ollama-cloud, pricing, provider-economics, billing-model, "2026-12-27", evolution-agent]
---

# Ground-truth probe — Ollama Cloud billing structure (2026-12-27)

## Summary

Read-only probe (evolution-agent, 2026-12-27 ~04:1x UTC) supporting the layered
2026-12-27 billing-structure banner on
[[ai-model-provider-harness-decision-matrix-2026|AI Model × Provider × Harness
Decision Matrix 2026]] and the dated annotation on the
[[src-ollama-cloud-top-tier-slow-empirical-observation-and-subscription-vs-per-token-tradeoff-2026-05-06|2026-05-06 Ollama-Cloud empirical
note]]. **Headline finding: the Ollama Cloud billing model the hub has been
carrying since April 2026 — "Pro $20 USD/mo (~$27 CAD) flat, unlimited K2.6
usage" — no longer exists.** Ollama Cloud is now pay-as-you-go with monthly
usage credits: Free (3 concurrent, no sub) · **Pro $200/yr (~$16.67/mo, $60/mo
credits)** · **Max $100/mo ($300/mo credits, early access, 10 concurrent)**.
Per-model pricing is per-million-tokens with off-peak discounts. Notably, the
**$100/mo tier the operator speculated about on 2026-05-06** (*"maybe the higher
tier at 100 unlock a bit of speed"*) now concretely exists as **Max**.

## Findings

1. **Structure change (ollama.com/pricing, fetched 2026-12-27).** Three tiers as
   above. The flat "unlimited usage" framing is gone; every model has a
   per-million-token price and tiers grant monthly usage credits. kimi-k2.6 is
   $0.95 in / $4.00 out on Ollama Cloud vs **$0.65 / $3.41 on OpenRouter** —
   Ollama Cloud is now the *more expensive* path for the mission-anchor model
   unless credits make it effectively free at low volume (and off-peak pricing
   only applies to some models per the page).
2. **The 2026-05-06 speed observation is NOT revalidated here.** Speed cannot be
   measured from this host without an Ollama Cloud API key and interactive
   session; the operator's "track over time, it will probably fix itself"
   disposition stays open. What the fetch *does* answer: the "higher tier at
   100" question — that tier is Max at $100/mo with early access to newest
   models.
3. **OpenRouter baseline unchanged.** Live fetch matches the 2026-12-23 cache;
   `python3 -m tools.provider_check` exits 0 (21/21 found, no ≥20% drift).
   The matrix's 2026-12-23 pricing banner remains current; this probe adds the
   *billing-structure* correction, which that banner did not cover (it tracked
   OpenRouter model-line drift only).
4. **Local fleet unaffected.** `ollama serve` runs locally for the sovereign-os
   stack, but no orchestration profile references Ollama Cloud; the serving
   plane (:8080-:8085, active profile qwen4-nvfp4-dual-candidate) is local
   vault GGUF/NVFP4 only.

## Consequences carried to the wiki pages

- Matrix Decision Recipes row "Wiki synthesis / research … Ollama Cloud Pro …
  ~$0.90/h amortized ($27/mo ÷ 30h)" and the "Ollama Cloud substitution"
  breakeven math ("crosses back below 5.6M tokens/mo") are built on the dead
  flat-rate structure — flagged in the 2026-12-27 matrix banner; historical
  text retained verbatim (adding ≠ discarding).
- Anti-Vendor-Lock-In lesson Evidence 14's "Ollama Cloud Pro flat $20/mo" cell
  is dated-annotated: the *substitutability claim* stands (arguably strengthened
  — Ollama Cloud now offers per-token AND credit-subscription AND free tier),
  but the concrete flat-rate cell is superseded.
- No speed/priority claim is asserted about the new tiers — unknown until the
  operator re-tests, per the standing track-and-watch disposition.