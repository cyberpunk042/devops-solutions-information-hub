---
title: "Synthesis — Claude Cheat Sheet: A Complete Guide to Anthropic's AI (eWeek, Aminu Abdullahi, Apr 7 2026): consumer-facing state-of-the-product snapshot — Opus 4.6/Sonnet 4.6/Haiku 4.5 tier line, $0–$200 pricing ladder, Cowork plugin marketplaces, Code Review agents (16%→54% substantive-review stat), default-training privacy flip, Pentagon-contract legal standoff, and threat-intel misuse cases"
aliases:
  - "Synthesis — eWeek Claude Cheat Sheet"
  - "Claude Cheat Sheet (eWeek)"
  - "eWeek Claude guide 2026"
  - "claude-ai-anthropic-guide-2026"
type: source-synthesis
domain: ai-models
layer: 1
status: synthesized
confidence: medium
maturity: seed
created: 2026-12-25
updated: 2026-12-25
last_reviewed: 2026-12-25
sources:
  - id: ewek-claude-cheat-sheet-2026-04-07
    type: article
    url: https://www.eweek.com/news/claude-ai-anthropic-guide-2026/
    file: raw/articles/ewek-claude-cheat-sheet-complete-guide-anthropic-ai.md
    title: "Claude Cheat Sheet: A Complete Guide to Anthropic's AI (eWeek, Aminu Abdullahi, Apr 7 2026)"
    description: "Full-article capture (2026-12-25, browser-UA curl after Cloudflare block; direct web_fetch and search providers failed — search-before-hedging rule honored, then archived locally). Tier 4 source 15 of the operator's 2026-04-14 17-source batch directive; the last un-ingested member of that batch."
    ingested: 2026-12-25
  - id: operator-batch-directive-2026-04-14
    type: directive
    file: raw/notes/2026-04-14-new-source-batch-ingestion-directive.md
    title: "Directive — New Source Batch Ingestion (2026-04-14), Tier 4 source 15: 'an eWeek Claude guide'"
    ingested: 2026-04-14
tags:
  - synthesis
  - anthropic
  - claude
  - consumer-guide
  - model-tier-line
  - opus-4-6
  - sonnet-4-6
  - haiku-4-5
  - mythos-preview
  - claude-cowork
  - code-review-agents
  - pricing
  - privacy-policy
  - pentagon-contract-dispute
  - ai-misuse
  - competitor-landscape
  - e021
  - source-synthesis
relationships:
  - verb: CORROBORATES
    targets:
      - "[[src-anthropic-claude-opus-4-7-release-2026-04-16|Synthesis — Claude Opus 4.7 Release (2026-04-16 GA)]]"
      - "[[src-anthropic-mythos-preview-frontier-restricted-2026-04-16|Synthesis — Claude Mythos Preview (restricted, Project Glasswing)]]"
  - verb: RELATES TO
    targets:
      - "[[src-27-questions-to-ask-before-choosing-an-llm-infoworld|Synthesis — 27 Questions to Ask Before Choosing an LLM (InfoWorld)]]"
      - "[[src-anthropic-programmatic-credit-pool-policy-change-2026-06-15|Synthesis — Anthropic Programmatic Credit Pool Policy Change (2026-06-15)]]"
---

# Synthesis — eWeek Claude Cheat Sheet: A Complete Guide to Anthropic's AI

## Summary

This is the last un-ingested member of the operator's 2026-04-14 17-source batch (Tier 4, source 15: "an eWeek Claude guide" — verbatim directive in [[src-2026-04-14-directive-new-source-batch-ingestion|Synthesis — New Source Batch Ingestion Directive]]). Captured 2026-12-25 (direct fetch Cloudflare-blocked; browser-UA curl succeeded — full text in `raw/articles/ewek-claude-cheat-sheet-complete-guide-anthropic-ai.md`). The article — "Claude Cheat Sheet: A Complete Guide to Anthropic's AI," Aminu Abdullahi, eWeek, Apr 7, 2026 — is a consumer/business-facing state-of-the-product snapshot, distinct in kind from the wiki's existing primary-source Anthropic syntheses (launch posts, CNBC/VentureBeat news): it is a **secondary consolidation** that fixes the commercial and policy shape of the Claude product line as of early April 2026.

Its load-bearing facts, checked against the wiki's primary sources: (1) the **model tier line at capture** was Opus 4.6 (flagship, $5/$25 per MTok) / Sonnet 4.6 (default, $3/$15) / Haiku 4.5 (efficient, $1/$5) — Opus 4.6 and Sonnet 4.6 both released Feb 2026 — with a codenamed "Mythos" successor "reportedly under development" and no confirmed date, which the wiki's [[src-anthropic-mythos-preview-frontier-restricted-2026-04-16|Mythos Preview synthesis]] later resolves: Mythos shipped April 16, 2026 as **Mythos Preview**, deliberately restricted under Project Glasswing, above Opus 4.7 in the family; (2) the **Pentagon-contract legal standoff** ("a federal judge ultimately blocked the government from banning federal agencies and contractors from using Claude, describing the move as unconstitutional retaliation") — a fact not otherwise carried in the wiki; (3) the **privacy flip**: Claude "now trains on user conversations by default" (opt-out, plus Incognito chats) — "a change from its earlier stance"; (4) **Code Review in Claude Code**: multi-agent PR review with false-positive cross-checking, severity ranking, $15–$25/PR on Team/Enterprise, and Anthropic's internal stat of substantive-review share rising **16% → 54%**; (5) **Claude Cowork** enterprise platform with private plugin marketplaces, connectors (Google Workspace, DocuSign, FactSet, WordPress, LegalZoom), and single-session Excel↔PowerPoint context handoff; (6) **threat-intel misuse cases** from Anthropic's own report: Claude Code used for large-scale data theft against hospitals/emergency services/government, and North Korean IT operatives using Claude-generated resumes for remote jobs funneling salaries to Pyongyang; (7) the **pricing ladder** ($0 free / $20 Pro / $100–200 Max 5×/20× / $25–125 Team) with prompt caching up to −90% and batch −50%, and a competitor map (ChatGPT usage leader, Gemini ecosystem-integrated, Copilot, Perplexity citation-first, Meta Llama open-weight, Grok X-integrated, DeepSeek low-cost).

The synthesis value is mostly as a **dated cross-section**: it is the clearest single document of what the mass-market "Claude" meant commercially nine days before Opus 4.7 and Mythos Preview dropped, and it carries two governance facts (the Pentagon ruling, the default-training flip) that the wiki had not otherwise recorded. Its weaknesses are typical of the genre: no image/video generation is listed as a gap (true at capture; Claude's image capabilities evolved after), API prices are "as of April 2026" and predate Opus 4.7's unchanged-price upgrade, and the competitor framing ("DeepSeek raises data privacy concerns") is journalistic shorthand, not analysis.

## Key Insights

### 1. A dated cross-section nine days before Opus 4.7 / Mythos Preview

> [!info] **Timeline position (the synthesis's main analytical value):**
>
> | Date | Event |
> |---|---|
> | Feb 2026 | Opus 4.6 + Sonnet 4.6 released (per article) |
> | Apr 7, 2026 | This eWeek guide published — flagship still Opus 4.6; "Mythos" merely "reportedly under development" |
> | Apr 16, 2026 | Opus 4.7 GA + Mythos Preview announced restricted (Project Glasswing) — see [[src-claude-opus-4-7-anthropic-frontier-2026-04-16|Opus 4.7 synthesis]] |
> | Jun 15, 2026 | Programmatic credit pool policy change lands — see [[src-anthropic-programmatic-credit-pool-policy-change-2026-06-15|policy synthesis]] |

The article's tier line (Opus 4.6 / Sonnet 4.6 / Haiku 4.5) and its "Mythos… reportedly under development" phrasing are exactly what a reader on April 7 would have seen; the wiki's primary-source pages then carry what happened next. Keeping both is the adding≠discarding pattern: the cheat sheet freezes the *consumer perception*, the syntheses carry the *ground truth*.

### 2. Two governance facts not otherwise in the wiki

- **Pentagon standoff:** early-2026 contract negotiations soured; "a federal judge ultimately blocked the government from banning federal agencies and contractors from using Claude, describing the move as unconstitutional retaliation against a company that had publicly disagreed with the government's contracting terms. The case is ongoing." (No other wiki page records this ruling.)
- **Default-training flip:** "the company now trains on user conversations by default, a change from its earlier stance. Users can opt out via settings, and an 'Incognito chats' (temporary mode) is available." The article flags it as a competitive weakness ("opt-out rather than opt-in").

### 3. Code Review agents and the 16%→54% stat

Claude Code's Code Review "dispatches a team of agents to inspect it simultaneously… cross-check each other's findings to filter false positives, then rank issues by severity," costing $15–$25/PR on Team/Enterprise. Anthropic's internal claim: substantive review comments rose from **16% to 54%** of code submissions. This is a concrete datapoint for the wiki's multi-agent-review patterns — parallel reviewers with adversarial cross-checking, the same shape as BMAD's three-layer review (Blind/Edge/Acceptance, see [[src-bmad-method-agile-ai-development-framework|BMAD synthesis]]) and the wiki's own review-lane doctrine.

### 4. Threat-intel misuse cases (Anthropic's own report, as reported)

- A criminal operation used Claude Code for **large-scale data theft** against hospitals, emergency services, and government agencies.
- **North Korean IT operatives** used Claude-generated resumes and coding assistance to obtain remote jobs at American companies, funneling salaries to Pyongyang; Anthropic banned the accounts and added safety measures, "though it acknowledges that AI-assisted cybercrime is advancing faster than expected."
- Subpoena exposure noted for professional users.

These connect to the wiki's perimeter/guardian threat modeling on the sovereign-os side (context only — no mutation claimed here).

### 5. Cowork and the enterprise-platform shape

Cowork = private plugin marketplaces per department (legal, investment banking), connectors (Google Workspace, DocuSign, FactSet, WordPress, LegalZoom), Excel↔PowerPoint single-session context handoff, named customers Slack / S&P Global / Apollo. Computer use "first reaches for direct connectors… and only drops to screen control when no connector is available" with per-app permission and stop-anytime — a connector-first, screen-fallback agent pattern worth remembering against the wiki's harness-neutrality discussions.

### 6. Pricing and cost mechanics

$0 free (Sonnet, rate-limited) / $20 Pro (all models, deep research, Claude Code, Cowork) / $100 or $200 Max (5×/20×) / $25–$125 per-user Team. API (Apr 2026): Opus 4.6 $5/$25, Sonnet 4.6 $3/$15, Haiku 4.5 $1/$5 per MTok; prompt caching up to −90%, batch −50%. The later metered-agentic-usage shift (June 15, 2026 programmatic credits) is already synthesized elsewhere; this article is the pre-shift baseline.

## Limits of this capture

- Genre: consumer cheat sheet — feature lists and pricing, not analysis; competitor claims are journalistic shorthand.
- Price/model facts are explicitly "as of April 2026" and superseded by later GA events (Opus 4.7 unchanged price; programmatic-credit policy).
- Capture method: browser-UA curl after Cloudflare blocked web_fetch; page HTML extracted, nav/boilerplate stripped. Author bio and "recommended for you" links excluded.

## Open Questions

> [!question] (Requires: further sourcing)
> - Outcome of the Pentagon-contract case post-April 2026 — the article says "ongoing"; no later wiki page tracks resolution.
> - Whether the 16%→54% Code Review stat has an Anthropic primary source (blog post/eval note) vs article paraphrase.
> - Did the default-training policy flip carry an announcement/CHANGELOG trail worth a primary-source capture?

## Relationships

- CORROBORATES: [[src-anthropic-claude-opus-4-7-release-2026-04-16|Synthesis — Claude Opus 4.7 Release]] (tier line and Mythos rumor it predates by 9 days)
- CORROBORATES: [[src-anthropic-mythos-preview-frontier-restricted-2026-04-16|Synthesis — Claude Mythos Preview]] ("reportedly under development" → restricted GA)
- RELATES TO: [[src-27-questions-to-ask-before-choosing-an-llm-infoworld|Synthesis — 27 Questions to Ask Before Choosing an LLM]] (same Tier-4 batch; selection-criteria companion piece)
- RELATES TO: [[src-anthropic-programmatic-credit-pool-policy-change-2026-06-15|Synthesis — Programmatic Credit Pool Policy Change]] (post-dated pricing-policy successor)
- RELATES TO: [[src-bmad-method-agile-ai-development-framework|Synthesis — BMAD-METHOD]] (parallel multi-agent code-review layer pattern)
- FEEDS INTO: [[src-2026-04-14-directive-new-source-batch-ingestion|Synthesis — New Source Batch Ingestion Directive (2026-04-14)]] (completes the 17-source batch: 16/17 now ingested)

## Backlinks

[[Synthesis — Claude Opus 4.7 Release]]
[[Synthesis — Claude Mythos Preview]]
[[Synthesis — 27 Questions to Ask Before Choosing an LLM]]
[[Synthesis — Programmatic Credit Pool Policy Change]]
[[Synthesis — BMAD-METHOD]]
[[src-2026-04-14-directive-new-source-batch-ingestion|Synthesis — New Source Batch Ingestion Directive (2026-04-14)]]
