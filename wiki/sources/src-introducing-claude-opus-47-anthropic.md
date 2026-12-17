---
title: "Claude Opus 4.7 — State-of-the-art agentic coding model"
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
maturity: seed
created: 2026-12-10
updated: 2026-12-10
sources:
  - id: introducing-claude-opus-47-anthropic
    type: article
    url: "https://www.anthropic.com/news/claude-opus-4-7"
tags:
  - claude-opus
  - llm
  - agentic
  - coding
  - anthropic
layer: 1
---

# Synthesis: Claude Opus 4.7

## Summary

Claude Opus 4.7 is Anthropic's latest flagship model, released April 16, 2026. It is a direct upgrade to Opus 4.6 with significant gains on advanced software engineering tasks, particularly on complex, long-running agentic workflows. Users report being able to hand off their hardest coding work—with previously required close supervision—to Opus 4.7 with confidence. The model introduces higher-resolution multimodal vision (up to ~3.75 megapixels), improved instruction following, better file system-based memory, and new effort controls (xhigh between high and max). It remains less broadly capable than Claude Mythos Preview (the experimental security-advanced model) but shows better results than Opus 4.6 across multiple benchmarks.

Pricing and availability: $5 per million input tokens and $25 per million output tokens (same as Opus 4.6), available via the Claude API, all Claude products, Amazon Bedrock, Google Cloud Vertex AI, and Microsoft Foundry. Developers can use `claude-opus-4-7` via the Claude API.

## Key Insights

> [!abstract] Reliable, self-correcting agents over raw capability
> Opus 4.7's most meaningful leap is reliability—not just speed or raw capability. It catches its own logical faults during planning, pushes through hard problems rather than giving up, and recovers gracefully from tool failures that would halt earlier Claude models. This "loop resistance" and error recovery are production differentiators that unlock longer, more autonomous agent workflows.

1. **Autonomy and long-horizon coherence.** Opus 4.7 works coherently for hours, pushing through hard problems rather than giving up. For Devin (by Cognition Labs), it unlocks a class of deep investigation work that was previously unreliable. In agentic settings it tied for the top overall score across six modules (0.715) and delivered the most consistent long-context performance.

2. **Efficiency boost: low-effort Opus 4.7 ≈ medium-effort Opus 4.6.** On internal evaluations, low-effort Opus 4.7 achieves equivalent quality to medium-effort Opus 4.6 while producing fewer output tokens. This makes Opus 4.7 more cost-effective for many tasks—though higher-effort settings (high/xhigh) remain recommended for complex coding and agentic work.

3. **Multimodal vision improves 3.5× in resolution.** Opus 4.7 accepts images up to 2,576 pixels on the long edge (~3.75 megapixels), more than three times as many as prior Claude models. This enables computer-use agents to read dense screenshots, data extractions from complex diagrams, and pixel-perfect reference work that was previously out of reach.

4. **Better instruction following—prompts written for earlier models may produce unexpected results.** Opus 4.7 takes instructions more literally. Where previous models interpreted instructions loosely or skipped parts, Opus 4.7 follows them precisely. Operators should re-tune prompts and harnesses accordingly.

5. **Memory improvements via file system-based memory.** Opus 4.7 remembers important notes across long, multi-session work and uses them to move on to new tasks that need less up-front context. This enables more efficient multi-session workflows.

6. **New effort control (xhigh) enables finer latency/quality tradeoffs.** Opus 4.7 introduces an xhigh effort level between high and max. In Claude Code, the default effort level is now xhigh for all plans. For coding and agentic use cases, Anthropic recommends starting with high or xhigh effort.

7. **Token usage shifts: more input tokens, more output tokens at higher effort.** Two migration considerations:
   - Updated tokenizer maps the same input to roughly 1.0–1.35× more tokens depending on content type.
   - Opus 4.7 thinks more at higher effort levels, particularly on later turns in agentic settings, producing more output tokens.
   - In internal coding evaluations the net effect is favorable: token usage across all effort levels improves.

8. **Safety profile similar to Opus 4.6, with some regressions.** Evaluations show low rates of concerning behavior (deception, sycophancy, cooperation with misuse). On honesty and resistance to prompt injection, Opus 4.7 is an improvement on Opus 4.6; on harm-reduction advice for controlled substances, it is modestly weaker. Mythos Preview remains the best-aligned model according to Anthropic's internal evaluations.

## Deep Analysis

### Benchmark results (selected)

- **93-task coding benchmark:** 13% resolution lift over Opus 4.6, including four tasks neither Opus 4.6 nor Sonnet 4.6 could solve. For complex multi-step workflows, +14% over Opus 4.6 at fewer tokens and a third of the tool errors.
- **Rakuten-SWE-Bench:** Resolves 3× more production tasks than Opus 4.6, with double-digit gains in Code Quality and Test Quality.
- **CursorBench:** 70% pass rate vs. 58% for Opus 4.6.
- **Terminal-Bench 2.0:** Passed tasks that prior Claude models failed, including a tricky concurrency bug Opus 4.6 couldn't crack.
- **Databricks OfficeQA Pro:** 21% fewer errors than Opus 4.6 when working with source information.
- **BigLaw Bench (Harvey):** 90.9% substantive accuracy at high effort, with better reasoning calibration on review tables and smarter handling of ambiguous document editing tasks.
- **General Finance module (research-agent benchmark):** 0.813 vs. 0.767 for Opus 4.6.

### Agent-team workflows

Opus 4.7 stands out in agent-team workflows:
- Stronger role fidelity and instruction-following.
- Better coordination and complex reasoning.
- Less need for step-by-step guidance, helping scale internal agent workflows.

For Notion Agent, it is the first model to pass implicit-need tests and keeps executing through tool failures that used to stop Opus cold—making it feel like a true teammate.

### Model comparisons

| Model | Best for | Notes |
|-------|----------|-------|
| **Opus 4.7** | Agentic coding, long-running workflows, complex multi-step tasks | Improved reliability, efficiency, and autonomy over Opus 4.6 |
| **Opus 4.6** | General-purpose high-quality work | Baseline for comparison; Opus 4.7 is a direct upgrade |
| **Sonnet 4.6** | Cost-effective daily coding, fast iterations | Still excellent for most tasks; Opus 4.7 lifts the ceiling on hardest work |
| **Mythos Preview** | Experimental security research, highest alignment | Not yet broadly available; Opus 4.7's cyber capabilities are more limited |

### What this article does NOT cover

This article is a Layer 0 (description) synthesis. The depth-verification rule says synthesis must reach Layer 1 (instance). For root-ghostproxy, this article does not include—and follow-up ingests should cover directly from Anthropic docs:

- Concrete API parameters (`effort`, `task_budget`, `tool_choice`) for agentic workloads.
- Claude Code slash commands (`/ultrareview`, `/auto` permissions).
- Deployment-specific tuning (context windows, rate limits, caching behavior).
- Integration patterns with external tooling (Notion Agent, Warp, Replit, etc.).

### Operational recommendations for operators

- **Upgrade path:** Direct replacement for Opus 4.6. No migration needed beyond updating model names.
- **Prompt tuning:** Re-tune prompts written for earlier models—Opus 4.7 follows instructions more literally.
- **Effort selection:** For complex coding and agentic workflows, start with high or xhigh effort; measure token usage in real traffic before settling on defaults.
- **Image handling:** Higher-resolution images consume more tokens. Downsample images before sending if fine visual detail is not required.
- **Memory-aware workflows:** Leverage file system-based memory for multi-session tasks to reduce context overhead.

[13 more lines in file. Use offset=201 to continue.]
## Relationships

| Target | Verb | Context |
|--------|------|---------|
| [[claude]] | predecessor-of | Opus 4.7 is the direct upgrade to Opus 4.6, which is part of the Claude 4 series |
| [[claude-mythos-preview]] | less-capable-than | Mythos Preview remains the best-aligned and most broadly capable model; Opus 4.7's cyber capabilities are more limited |
| [[claude-code]] | used-by | Claude Code now defaults to xhigh effort for all plans; supports `/ultrareview` slash command |
| [[anthropic-api]] | available-via | Accessible via `claude-opus-4-7` on the Claude Platform API, Amazon Bedrock, Google Cloud Vertex AI, Microsoft Foundry |
| [[agentic-workflows]] | advances | First model to pass implicit-need tests and keep executing through tool failures that used to stop Opus cold |
| [[multimodal-vision]] | extends | Accepts images up to 2,576 pixels on the long edge (~3.75 megapixels), more than 3× prior models |
| [[effort-controls]] | introduces | New xhigh effort level between high and max for finer latency/quality tradeoffs |
| [[tokenization-drift]] | affects | Updated tokenizer maps same input to 1.0–1.35× more tokens; users should measure on real traffic |
| [[swe-bench]] | evaluated-on | Resolves 3× more production tasks than Opus 4.6 on Rakuten-SWE-Bench |
| [[terminal-bench]] | evaluated-on | Passed tasks that prior Claude models failed, including tricky concurrency bugs |
| [[office-qa-pro]] | evaluated-on | 21% fewer errors than Opus 4.6 when working with source information |
| [[biglaw-bench]] | evaluated-on | 90.9% substantive accuracy at high effort on Harvey benchmark |
| [[cursorbench]] | evaluated-on | 70% pass rate vs. 58% for Opus 4.6 |
| [[rakuten-swe-bench]] | evaluated-on | Resolves 3× more production tasks than Opus 4.6 with double-digit gains in Code Quality and Test Quality
