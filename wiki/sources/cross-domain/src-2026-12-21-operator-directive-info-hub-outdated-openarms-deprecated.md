---
title: "Synthesis — Operator Directive (2026-12-21): The Hub Is Outdated — OpenArms Deprecated, Sovereign-OS Model Knowledge Stale, 'What Is Serving' ≠ 'What Is Good'"
aliases:
  - "Synthesis — Hub-Outdated Directive (2026-12-21)"
  - "Operator Directive 2026-12-21 — hub outdated, OpenArms deprecated"
type: source-synthesis
domain: cross-domain
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-21
updated: 2026-12-21
sources:
  - id: operator-directive-2026-12-21-info-hub-outdated-openarms-deprecated
    type: directive
    file: raw/notes/2026-12-21-operator-directive-info-hub-outdated-openarms-deprecated.md
    title: "Operator directive — hub outdated; OpenArms deprecated; latest models / best profile for sovereign-os (verbatim)"
    description: "Verbatim operator directive captured 2026-12-21 (webchat, main session): the second-brain / devops-information-hub is outdated — it still talks about OpenArms, which is deprecated ('an old idea no longer needed'), and the hub's model knowledge (latest models / best profile for sovereign-os) is stale. A same-session follow-up adds an operator quality verdict on the served models: gpt-oss-120b and Nemotron-3-Nano-Omni-30B are bad; qwen flash next, qwen4, and bonsai 2.5 are good."
    ingested: 2026-12-21
tags:
  - operator-directive
  - sacrosanct
  - verbatim
  - hub-currency
  - openarms-deprecated
  - sovereign-os
  - model-routing
  - serving-vs-quality
  - layered-deprecation
  - source-synthesis
relationships:
  - verb: DERIVED FROM
    targets:
      - "[[raw/notes/2026-12-21-operator-directive-info-hub-outdated-openarms-deprecated|Raw Note — Operator Directive 2026-12-21 (hub outdated, OpenArms deprecated)]]"
  - verb: SUPERSEDES
    targets:
      - "[[openarms|Concept — OpenArms (deprecated)]]"
  - verb: RELATES TO
    targets:
      - "[[reference-sovereign-os-current-model-profile-2026-12|Reference — Sovereign-OS Current Models & Active Profile (2026-12)]]"
      - "[[src-2026-04-15-directive-openarms-was-dumb-verify-independently|Synthesis — Operator Directive (2026-04-15): OpenArms Was Dumb Development]]"
---

# Synthesis — Operator Directive (2026-12-21): The Hub Is Outdated — OpenArms Deprecated, Sovereign-OS Model Knowledge Stale, "What Is Serving" ≠ "What Is Good"

## Summary

A 2026-12-21 operator directive, captured verbatim in a 27-line raw note, that declares the second-brain / devops-information-hub **outdated** on two axes and carries one durable epistemic payload. Axis one: the hub "still talk[s] about openarms but that is deprecated, an old idea no longer needed" — OpenArms is retired as an ecosystem member and routing target, and the hub must stop presenting it as live. The raw note's own interpretation pins the handling: per the "adding ≠ discarding" and sacrosanct-log rules, this is a **layered deprecation** (status annotations + index marking + a DEPRECATED banner on the concept page), not deletion of the verbatim history in `wiki/log/` — the historical and architectural record is retained, only its currency claim is withdrawn. Axis two: the hub's knowledge of the sovereign-os inference plane is stale — specifically "the latest models / best profile for sovereign-os" — and must be refreshed from live ground truth (`profiles/orchestration/`, `/etc/sovereign-os/active-runtime-profile`, gateway tiers on the live host) rather than from the hub's frozen 2026-07-02 handwritten routing catalog. The follow-up in the same session adds the operator's **quality verdict** on the currently-served models: "gpt-oss-120b (oracle :8083), Nemotron-3-Nano-Omni-30B are bad. its the qwen flash next and qwen4 and bonsai 2.5 that are good." The distilled consequence — recorded by the raw note itself — is that the hub's current-state knowledge must carry this verdict because **"what is serving" ≠ "what is good"**: an inference inventory tells you what responds on a port, not which model earns a routing decision.

> [!info] Reference card
>
> | Field | Value |
> |---|---|
> | Raw note | `raw/notes/2026-12-21-operator-directive-info-hub-outdated-openarms-deprecated.md` (27 lines) |
> | Date / channel | 2026-12-21, webchat, main session (same-session follow-up included) |
> | Declaration 1 | OpenArms **deprecated** — "an old idea no longer needed"; hub must stop presenting it as live |
> | Handling rule | Layered deprecation (status/annotations + index marking); **no deletion** of verbatim history |
> | Declaration 2 | Hub stale on sovereign-os: latest models / best profile; refresh from live ground truth |
> | Quality verdict | gpt-oss-120b + Nemotron-3-Nano-Omni-30B = **bad**; qwen flash next + qwen4 + bonsai 2.5 = **good** |
> | Core distinction | "what is serving" ≠ "what is good" |
> | Downstream artifacts | DEPRECATED banner + updated sources on `openarms` concept page; `reference-sovereign-os-current-model-profile-2026-12` ground-truth snapshot; sovereign-os identity-profile update |

## Key Insights

> [!tip] "What is serving" ≠ "what is good"
> The follow-up verdict separates **inventory** (which model endpoints respond on which ports) from **quality** (which model deserves a routing decision). A hub that only mirrors the live gateway config will faithfully report that gpt-oss-120b answers on oracle :8083 while saying nothing about whether that answer is any good. The directive makes the operator's quality judgment first-class hub knowledge: the good models are **qwen flash next, qwen4, and bonsai 2.5**.

- **Deprecation is layered, not destructive.** The raw note's interpretation is explicit: OpenArms' retirement is applied as status/annotations and index marking, and the verbatim record in `wiki/log/` survives untouched. This is the "adding ≠ discarding" doctrine applied to the project's own ecosystem roster — retiring a member does not erase its history, it withdraws only the claim that the member is current. The [[openarms|OpenArms]] concept page now carries a DEPRECATED banner with the verbatim quote and points to sovereign-os + selfdef as the live anchors.
- **The staleness complaint is concrete, not vague.** "A bunch of knowledge such as the latest models / best profile for sovereign-os" names the exact gap: the hub's routing catalog was handwritten and frozen at 2026-07-02, while the live profile catalog had grown to ~30 orchestration profiles (qwen4/qwen38/qwythos/deepseek/GLM families) all post-dating it. The directive's doctrine (task × hardware tier) may stand, but its concrete entries are superseded for live routing.
- **Refresh from ground truth, not from memory.** The note prescribes the refresh path: read the live sovereign-os repo (`profiles/`), the active runtime profile, and the gateway tiers on the host — the same verify-independently discipline as the 2026-04-15 directive ([[src-2026-04-15-directive-openarms-was-dumb-verify-independently|Synthesis — OpenArms Was Dumb Development]]), here applied to the hub's own current-state claims: a page describing "what is live" must be reconciled against the live system, not against older pages.
- **The verdict inverts the serving reality.** As of the snapshot, the tiers that were actually serving (gpt-oss-120b oracle, Nemotron-3-Nano-Omni-30B logic) are exactly the models the operator judged bad, while the good models (qwen flash next, qwen4, bonsai 2.5) sit in the profile catalog as candidates. The resulting hub page — [[reference-sovereign-os-current-model-profile-2026-12|Sovereign-OS Current Models & Active Profile (2026-12)]] — records both states explicitly and warns it ages fast.
- **Same-day closure pattern.** The directive and its follow-up were captured, interpreted, and acted on within one session (2026-12-21): the openarms page updated, the ground-truth reference page written, the ecosystem profiles touched. The note itself does the interpretation work (numbered consequences, handling rules) that a later synthesizer must stay faithful to — this synthesis adds no claims beyond the raw note plus cross-references to existing pages.

> [!question] Open questions
> - (Requires: operator direction) Which good model (qwen flash next vs qwen4 vs bonsai 2.5) becomes the default oracle/logic tier, and when? The hub now knows the serving/quality mismatch; it does not know the intended resolution.
> - (Requires: re-verification) The ground-truth snapshot is dated 2026-12-21 and flagged fast-aging; the next frontier-delta tick should re-check `active-runtime-profile` rather than trusting the page.

## Source Notes

- The raw note carries its own interpretation (two numbered consequences + the layered-deprecation rule) and a verbatim follow-up with the operator's quality verdict; this synthesis is faithful to both and quotes the sacrosanct passages verbatim.
- Coverage check before writing: the raw note's basename appeared in no `wiki/sources/` page (only in domain pages, ecosystem profiles, and `wiki/manifest.json`), confirming this was an unsynthesized source.
- No maturity promotion is claimed — the page is a layer-1 source synthesis; promotion to lessons/patterns stays with human review per the unattended-run contract.

## Relationships

- DERIVED FROM: [[[[raw/notes/2026-12-21-operator-directive-info-hub-outdated-openarms-deprecated|Raw Note — Operator Directive 2026-12-21 (hub outdated, OpenArms deprecated)]] — the verbatim primary source.]]
- SUPERSEDES: [[openarms|Concept — OpenArms (deprecated)]] — the directive is the authority under which that page's currency claim was withdrawn (layered deprecation, history retained).
- RELATES TO: [[reference-sovereign-os-current-model-profile-2026-12|Reference — Sovereign-OS Current Models & Active Profile (2026-12)]] — the ground-truth snapshot written in response to this directive, carrying the serving-vs-quality verdict.
- RELATES TO: [[src-2026-04-15-directive-openarms-was-dumb-verify-independently|Synthesis — Operator Directive (2026-04-15): OpenArms Was Dumb Development]] — same epistemic family: sister/hub claims are pointers until independently verified against ground truth.

## Backlinks

[[Raw Note — Operator Directive 2026-12-21 (hub outdated, OpenArms deprecated)]]
[[Concept — OpenArms (deprecated)]]
[[Reference — Sovereign-OS Current Models & Active Profile (2026-12)]]
[[Synthesis — Operator Directive (2026-04-15): OpenArms Was Dumb Development]]
