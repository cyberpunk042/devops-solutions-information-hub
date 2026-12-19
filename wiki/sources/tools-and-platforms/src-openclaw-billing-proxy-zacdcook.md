---
title: "Synthesis — OpenClaw Subscription Billing Proxy (zacdcook): 7-Layer Transparent HTTP Middleman Defeating Anthropic's Multi-Layer Third-Party Detection to Route OpenClaw Traffic Through a Claude Max/Pro Subscription (v1.0.0 2026-04-05 → v2.2.4 2026-04-09)"
aliases:
  - "openclaw-billing-proxy"
  - "OpenClaw Subscription Billing Proxy"
  - "Anthropic Detection Layers 1-4"
type: source-synthesis
layer: 1
maturity: growing
domain: tools-and-platforms
status: synthesized
confidence: high
created: 2026-12-18
updated: 2026-12-18
sources:
  - id: zacdcook-openclaw-billing-proxy
    type: documentation
    url: https://github.com/zacdcook/openclaw-billing-proxy
    file: raw/articles/zacdcookopenclaw-billing-proxy.md
    title: "zacdcook/openclaw-billing-proxy — README + CHANGELOG + docker-compose.yml (deep fetch)"
    author: zacdcook
    ingested: 2026-04-14
    read: 2026-12-18
tags: [openclaw, anthropic, billing, subscription, claude-code, detection-evasion, http-proxy, nodejs, docker, systemd, pm2, extra-usage, tool-fingerprinting, template-matching, reverse-mapping, anti-vendor-lock-in, mit-license, oauth, macos-keychain, sse-streaming]
---

# Synthesis — OpenClaw Subscription Billing Proxy (zacdcook): 7-Layer Transparent HTTP Middleman Defeating Anthropic's Multi-Layer Third-Party Detection to Route OpenClaw Traffic Through a Claude Max/Pro Subscription (v1.0.0 2026-04-05 → v2.2.4 2026-04-09)

## Summary

`zacdcook/openclaw-billing-proxy` (MIT, Node.js, zero dependencies) is a transparent local HTTP proxy (default `127.0.0.1:18801`) that sits between OpenClaw and the Anthropic API so OpenClaw requests bill against the user's existing **Claude Max/Pro subscription** instead of pay-per-token Extra Usage. It exists because of one vendor action: on **2026-04-04 Anthropic revoked subscription billing for third-party tools**, after which OpenClaw traffic drew from Extra Usage. The README's framing is blunt: *"Zero cost increase. Full OpenClaw functionality. No code changes to OpenClaw."* The substantive contribution is not the proxy plumbing but the **detection-evasion arms-race record**: the CHANGELOG documents, day by day, what Anthropic's classifier detects (4 layers) and how the proxy defeated each one — a rare primary-source account of a vendor's API-side fingerprinting of agent harnesses. v1.x defeated string triggers; on **2026-04-08** Anthropic upgraded to multi-layer fingerprinting (**tool-name set fingerprinting** + **system-prompt template matching** + **cumulative body-density scoring**), which string sanitization cannot defeat; v2.0 responded with 7 outbound layers (billing-header injection, OAuth token swap, 30 string replacements, 29 PascalCase tool renames, ~28K config-section strip replaced by a ~0.5K prose paraphrase, tool-description stripping, schema-property renaming) plus a full **inbound reverse-mapping** pass (including SSE tail-buffering and escaped-JSON handling) so OpenClaw still sees its real tool names and paths. Routing is via `models.providers.anthropic.baseUrl` in `~/.openclaw/openclaw.json`; the auth token is borrowed from Claude Code CLI credentials (`~/.claude/.credentials.json` or macOS Keychain), refreshed by briefly launching Claude Code. Operationally: Docker Compose (localhost-bound port, read-only credential mount, healthcheck), systemd unit, PM2, or Windows startup; `troubleshoot.js` tests 8 layers independently. The README's own disclaimer is load-bearing: *"This is an unofficial workaround. Anthropic may change their detection at any time. Use at your own risk."*

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |---|---|
> | Repo | [zacdcook/openclaw-billing-proxy](https://github.com/zacdcook/openclaw-billing-proxy) |
> | Raw capture | `raw/articles/zacdcookopenclaw-billing-proxy.md` (796 lines; README + CHANGELOG.md + docker-compose.yml deep fetch, ingested 2026-04-14) |
> | Type | Documentation (GitHub README + full changelog) |
> | License | MIT · zero dependencies · Node.js 18+ |
> | Version arc | v1.0.0 (2026-04-05) → v2.2.4 (2026-04-09) — five days, five breaking detections |
> | Trigger event | Anthropic revocation of subscription billing for third-party tools, 2026-04-04 |
> | Default port | `127.0.0.1:18801` (health: `GET /health`) |

## Key Insights

### 1. The proxy is a symptom-document of the 2026-04-04 subscription-billing revocation

The repo's entire reason to exist is a policy change: after 2026-04-04, OpenClaw (a third-party harness) could no longer draw from Claude subscriptions and fell through to **Extra Usage** (metered API-rate billing). The proxy's value proposition — *"Zero cost increase. Full OpenClaw functionality. No code changes to OpenClaw"* — positions a flat-rate subscription owner as being able to keep running an always-on personal agent for marginal cost. This is the user-side mirror of the policy arc already tracked in [[src-anthropic-programmatic-credit-pool-policy-change-2026-06-15|the Anthropic Programmatic Credit Pool synthesis]]: vendor meters programmatic/agentic use, users build workarounds, vendors raise detection. Chronologically this source is the **earliest recorded community counter-move** in that arc (April 2026), predating the programmatic credit pool (June 2026).

### 2. Anthropic's detection is a 4-layer classifier, documented empirically by the proxy author

The README (updated 2026-04-08) enumerates what the API side detects — a rare vendor-behavior map reconstructed from outside:

> [!abstract] The four detection layers (as documented in the proxy CHANGELOG/README)
>
> | Layer | Signal | Mechanism | Defeated by |
> |---|---|---|---|
> | 1 | Billing header | String match for `x-anthropic-billing-header` in system prompt; absent → Extra Usage | Inject 84-char Claude Code billing identifier |
> | 2 | String triggers | Keyword scan of full body: `OpenClaw`, `sessions_*`, `HEARTBEAT_OK`, `running inside`, `clawhub`, `clawd`… | 30 replacements + reverse map (v1.x handled 7 verified triggers) |
> | 3 | **Tool-name fingerprinting** (NEW 2026-04-08) | Identifies the harness by the *set* of tool names; threshold ≈25 matching tools. Proved: identical empty schemas with original names = FAIL, with PascalCase names = PASS | Rename all 29 OpenClaw tools to Claude Code PascalCase convention throughout the whole body |
> | 4 | **System-prompt template matching** (NEW 2026-04-08) | Structured config sections (`## Tooling`, `## Workspace`, `## Messaging`…) match a known template fingerprint at ~26K chars; *structure* survives word substitution | Strip ~28K config section, replace with ~0.5K natural-prose paraphrase |
>
> Scoring is **cumulative over the entire body** (system + tools + messages): *"Each signal source contributes to an overall score… all four layers must be addressed simultaneously for large conversation bodies."*

Layer 3's proof methodology is worth keeping as evidence practice: the author ran an **ablation with deliberately empty tool schemas** to isolate tool *names* as the only variable — a clean controlled experiment inside an arms race. Layer 2's confirmation method was a **binary search on a 103K system prompt** to localize `HEARTBEAT_OK` as a trigger.

### 3. The v1→v2 arc: detection is cumulative and vendor escalation is fast

The changelog is a five-day arms race in microcosm:

- **v1.0.0–v1.4.1 (2026-04-05→08):** billing-header injection, OAuth token swap, beta-flag injection, string sanitization; incremental trigger discovery (`HEARTBEAT_OK`, `sessions_yield`), macOS Keychain credential extraction, UTF-8 BOM handling. v1.1.0 also *removed* tool-stub injection after systematic testing proved tool fingerprinting was not (yet) part of detection — i.e., the author initially over-modeled the detector.
- **v2.0.0 (2026-04-08):** Anthropic ships layers 3+4; string-only sanitization stops working. v2.0 adds tool-name renames (29), config-section strip + paraphrase, tool-description stripping, property renaming, CC stub injection (5), and Claude Code signature emulation (SHA256 fingerprint hash, Stainless SDK headers, CC identity headers, `user-agent`/`x-app`/`x-claude-code-session-id`). Validation: a full **235K captured body** (100-turn conversation, 29 tools, 127K system prompt) passes on Sonnet and Opus.
- **v2.1.x–v2.2.4 (2026-04-09):** a cluster of real-world failure fixes — SSE **tail-buffer reverse mapping** (64-byte buffer so patterns split across TCP chunks don't leak through as `.ocplatform/` paths), escaped-JSON reverse mapping for SSE `input_json_delta` args, string-aware bracket matching (descriptions containing `[optional]` corrupted depth counting), system-strip boundary anchored to filesystem paths (`\n## /`) instead of `AGENTS.md` (which appears in skill text earlier in the body), config **merge semantics** (a frozen `config.json` snapshot silently masked 20+ new default patterns added by updates — every pre-v2.0 installer was affected), and Opus 4.6 assistant-prefill stripping (OpenClaw's prefill of a trailing assistant turn caused permanent 400 errors once the model stopped supporting prefill).

**Takeaway for the operator stack:** any detection/filter that a vendor owns is an arms race, and the *deployment* tail is where these hacks actually break (stale config snapshots, chunk-boundary splits, BOMs, keychain-vs-file credentials). The proxy's own maintenance cadence (5 breaking releases in 5 days) quantifies the fragility.

### 4. Reverse mapping is the architectural keystone — sanitization one-way is a broken agent

The design insight that makes the whole thing functional rather than merely deceptive: every outbound substitution needs an inverse applied to responses, **in both SSE streaming chunks and JSON**, restoring original tool names, schema properties, and file paths. Without it, *"the model sees sanitized paths in its context (e.g., `.ocplatform/workspace/scripts/`) and uses them for tool calls. But the actual filesystem has `.openclaw/`."* Two failure classes were fixed in the wild: (a) pattern split across SSE chunk boundaries leaking through unreversed; (b) tool arguments embedded in escaped `partial_json` where quote forms differ. The path-safe naming rule (space-free `ocplatform`, never `assistant platform`) exists because replacements touch filesystem paths inside tool calls. This is a general lesson for any translation/normalization middleware: **a bidirectional mapping with a tested inverse is the contract; one-way rewriting is a corruption source.**

### 5. Routing and credential mechanics (the operational core)

- **Routing:** the ONLY mechanism that puts OpenClaw behind the proxy is `models.providers.anthropic.baseUrl` in `~/.openclaw/openclaw.json` (`http://127.0.0.1:18801`). `ANTHROPIC_BASE_URL` env vars do **not** control OpenClaw routing; a direct API-key auth profile (`~/.openclaw/agents/*/agent/auth-profiles.json`) can silently bypass the proxy and must be removed. Restart the gateway after config changes; `node troubleshoot.js` verifies both proxy health and OpenClaw pointing at it.
- **Credentials:** OAuth token borrowed from Claude Code CLI (`claude auth login` → `~/.claude/.credentials.json`; macOS Keychain services checked when no file exists). Token expires ~every 24h; the proxy re-reads from disk per request; refresh by briefly launching Claude Code or cron-running `claude -p "ping" --max-turns 1 --no-session-persistence`.
- **Deployment:** Docker Compose (node:18-alpine, `127.0.0.1` port binding, read-only `~/.claude` mount, `OAUTH_TOKEN` env alternative, healthcheck), systemd unit, PM2, or Windows startup line. Rollback = point `baseUrl` back to `https://api.anthropic.com`.

### 6. What is explicitly NOT detected (the safe list)

v1.1.0's verified-safe list is as useful as the trigger list: assistant names, workspace files (AGENTS.md, SOUL.md, USER.md), config paths (`.openclaw/`, `openclaw.json`), plugin names, individual tool names, bot names, and runtime references are **not** detected in isolation — detection keys on combinations (layer 3) and structure (layer 4), not any single item. This is consistent with the cumulative-scoring model: individual signals pass, ensembles fail.

### 7. Ethics and risk framing — the README's own disclaimer

> [!warning] Unofficial workaround, at owner's risk
> *"This is an unofficial workaround. Anthropic may change their detection at any time. Use at your own risk."* The proxy deliberately misrepresents the harness identity to Anthropic's classifier (layers 2–4 exist only to defeat detection). Nothing here suggests Anthropic sanctions this; the 429-rate-limit and "out of extra usage" failure modes are the vendor side pushing back. For this wiki the value is **informational**: it documents (a) the vendor's detection architecture, (b) the user-side response pattern to the 2026-04-04 policy, and (c) concrete engineering lessons (reverse mapping, merge semantics, ablation testing). Whether the operator should ever *use* such a proxy is an operator decision, not a wiki conclusion — and note the stack's direction of travel (local models, AICP multi-backend) is itself the anti-vendor-lock-in answer to this dependency.

## Strategic Implications

- **Vendor-policy dependency of always-on personal agents.** OpenClaw's economics on a subscription-only vendor are now policy-sensitive: a single vendor decision (2026-04-04) moved an entire class of workloads from flat-rate to metered. The durable mitigations are the ones this wiki already tracks — multi-backend routing ([[aicp|AICP]]), local/open-weight models, and the [[post-anthropic-self-autonomous-stack|Post-Anthropic Self-Autonomous Stack]] milestone.
- **Detection is becoming a harness-identity concern.** Layer 3 (tool-name set fingerprinting) means a harness is identifiable by its *tool vocabulary* even with all descriptions and strings neutralized. For anyone building an agent harness that must interoperate with vendor APIs under subscription terms, tool naming is now an identity surface, not just a UX surface.
- **The escape-hatch pattern generalizes.** Transparent localhost proxies that rewrite auth/billing identity are a recurring community response to vendor metering (see also the programmatic credit pool arc). Expect the detection arms race to continue; each round raises the vendor's cost of enforcing policy and the community's maintenance cost.

## Relationships

- **EXTENDS** [[src-anthropic-programmatic-credit-pool-policy-change-2026-06-15|Synthesis — Anthropic Programmatic Credit Pool (2026-06-15)]] — this source is the earlier (April 2026) chapter of the same vendor-metering arc: community-built billing workaround preceding the official programmatic-credit separation
- **RELATES TO** [[anti-vendor-lock-in-is-an-empirical-claim-when-every-stack-layer-has-paper-evidence|Lesson — Anti-Vendor-Lock-In as empirical claim]] — the proxy is direct evidence of single-vendor policy risk on the agent stack; the lock-in counter-strategy is backend diversification, not proxying
- **RELATES TO** [[post-anthropic-self-autonomous-stack|Post-Anthropic Self-Autonomous Stack milestone]] — operator-stack direction of travel that reduces dependence on Anthropic subscription billing policy
- **PEERS** [[src-openarms-readme|Synthesis — OpenArms]] and [[multi-channel-ai-agent-access|Multi-Channel AI Agent Access]] — both describe the OpenClaw/OpenArms-style always-on personal-agent stack whose billing model this proxy targets
- **RELATES TO** [[src-venturebeat-agent-integration-layer-supply-chain-poisoning-cli-anything-skill-md-2026|VentureBeat — Agent Integration Layer Supply-Chain Vulnerability]] — companion risk-surface source: the integration layer between agents and vendors is a trust/security boundary in both directions

## Open Questions

- **Post-2026-04-09 escalation:** the captured record ends at v2.2.4 (2026-04-09). Has Anthropic added a fifth detection layer since? The README warns "if it was working and stopped: Anthropic may have added new detection." Requires: re-fetch of the repo README/CHANGELOG at ingest time (not done this run — no WebFetch for corpus URLs per run contract).
- **Vendor terms-of-service boundary:** whether subscription-billing-via-proxy violates Anthropic's ToS and what enforcement (account-level vs request-level) looks like. Not documented in the source.
- **Did the operator (jfortin) ever adopt or evaluate this proxy?** No wiki page records an operator decision on it; if the billing workaround was actually used on this host, that decision belongs in the operator's own records, not synthesized here.

## Reference card

> [!info] Tool card
>
> | Field | Value |
> |---|---|
> | Tool | openclaw-billing-proxy (zacdcook) |
> | Language / deps | Node.js 18+, zero dependencies |
> | License | MIT |
> | Listen | `127.0.0.1:18801` (configurable `port` / `PROXY_PORT`) |
> | Config | `config.json` (patterns MERGE with proxy.js defaults since v2.2.2; `mergeDefaults: false` opts out) |
> | Outbound layers | billing header · token swap · 30 string replacements · 29 tool renames · ~28K config strip + 0.5K paraphrase · description stripping · property renaming |
> | Inbound | full reverse mapping (JSON + SSE, 64-byte tail buffer, escaped-quote aware) |
> | Auth source | `~/.claude/.credentials.json` or macOS Keychain (`Claude Code-credentials` etc.); ~24h token life |
> | Health | `GET /health` — token status, request count, uptime, subscription type, pattern counts |
> | Diagnostics | `node troubleshoot.js` (8 layers: credentials, token, API, billing header, trigger detection, proxy health, end-to-end) |
> | Deploy | Docker Compose · systemd · PM2 · Windows startup |
> | Rollback | `baseUrl` → `https://api.anthropic.com` (or remove section) + gateway restart |
> | Tested body | 235K captured (100 turns, 29 tools, 127K system prompt) passes on Sonnet + Opus |
> | Disclaimer | "Unofficial workaround… Use at your own risk." |

## Sources ingested

- `raw/articles/zacdcookopenclaw-billing-proxy.md` (GitHub README + CHANGELOG.md + docker-compose.yml deep fetch, ingested 2026-04-14, read in full 2026-12-18)