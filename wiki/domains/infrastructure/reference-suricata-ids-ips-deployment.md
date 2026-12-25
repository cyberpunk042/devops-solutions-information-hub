---
title: "Suricata IDS/IPS Deployment Reference (install → configure → IPS inline → operate)"
aliases:
  - "Suricata IDS/IPS Deployment Reference"
  - "Suricata Reference"
type: reference
layer: 2
maturity: seed
domain: infrastructure
status: synthesized
confidence: high
created: 2026-12-24
updated: 2026-12-24
sources:
  - id: src-oisfsuricata
    type: wiki
    file: wiki/sources/src-oisfsuricata.md
    title: "Synthesis — OISF/suricata GitHub repository capture (project, QA, security policy, libsuricata)"
    ingested: 2026-12-18
  - id: src-3-installation
    type: wiki
    file: wiki/sources/src-3-installation-mdash-suricata-900-dev-documentation.md
    title: "Synthesis — Suricata 9.0.0-dev documentation ch.3 (Installation)"
    ingested: 2026-12-18
  - id: src-2-quickstart
    type: wiki
    file: wiki/sources/src-2-quickstart-guide-mdash-suricata-900-dev-documentation.md
    title: "Synthesis — Suricata 9.0.0-dev documentation ch.2 (Quickstart guide)"
    ingested: 2026-12-18
  - id: src-121-suricatayaml
    type: wiki
    file: wiki/sources/src-121-suricatayaml-mdash-suricata-900-dev-documentation.md
    title: "Synthesis — Suricata.yaml Configuration Reference (§12.1.1–12.1.15.2)"
    ingested: 2026-12-18
  - id: src-121-part2
    type: wiki
    file: wiki/sources/src-121-suricatayaml-part2-engine-logging-to-hardening.md
    title: "Synthesis — Suricata.yaml §12.1.15.3–12.1.22 (parsers, logging, hardening)"
    ingested: 2026-12-22
  - id: src-121-part3
    type: wiki
    file: wiki/sources/src-121-suricatayaml-part3-flow-stream-internals.md
    title: "Synthesis — Suricata.yaml §12.1.11.1–12.1.14 (memory, flow, stream internals)"
    ingested: 2026-12-22
  - id: src-232-ipsinline
    type: wiki
    file: wiki/sources/src-232-setting-up-ipsinline-for-linux-mdash-suricata-900-dev-documentation.md
    title: "Synthesis — Suricata 9.0.0-dev documentation ch.23.2 (IPS/inline setup for Linux)"
    ingested: 2026-12-18
tags:
  - infrastructure
  - network-security
  - suricata
  - ids
  - ips
  - nsm
  - deployment
  - reference
relationships:
  - verb: SYNTHESIZES
    targets:
      - "[[src-oisfsuricata|Synthesis — OISF/suricata GitHub repository capture]]"
      - "[[src-3-installation-mdash-suricata-900-dev-documentation|Synthesis — Suricata Installation]]"
      - "[[src-2-quickstart-guide-mdash-suricata-900-dev-documentation|Synthesis — Quickstart Guide to Suricata IDS/IPS]]"
      - "[[src-121-suricatayaml-mdash-suricata-900-dev-documentation|Synthesis — Suricata.yaml Configuration Reference]]"
      - "[[src-121-suricatayaml-part2-engine-logging-to-hardening|Synthesis — Suricata.yaml Engine Logging to Hardening]]"
      - "[[src-121-suricatayaml-part3-flow-stream-internals|Synthesis — Suricata Flow and Stream Engine Internals]]"
      - "[[src-232-setting-up-ipsinline-for-linux-mdash-suricata-900-dev-documentation|Synthesis — Suricata IPS/inline Setup for Linux]]"
  - verb: RELATES TO
    targets:
      - "[[src-polarproxy-tls-proxy|Synthesis — PolarProxy: Netresec's Transparent TLS Inspection Proxy]]"
---

# Suricata IDS/IPS Deployment Reference

## Summary

Single navigation spine for the seven Suricata source-syntheses already in the
vault. Suricata (OISF) is a network IDS, IPS, and NSM engine; this reference
orders the existing syntheses into the actual deployment sequence — **understand
the project → install → quickstart → configure → (optionally) go inline IPS →
operate and size** — so an operator or agent can find the right page without
reading all seven. No new upstream knowledge is claimed here; every fact below
is carried from the cited syntheses (Suricata 9.0.0-dev docs, docs.suricata.io,
fetched 2026-05; OISF repo capture, 2026-12-18).

## 1. What Suricata is (and why its QA is heavy)

[[src-oisfsuricata|OISF/suricata repository capture]] — engine identity
(IDS/IPS/NSM), the staged contribution/QA pipeline (nightly private regression,
ASAN/LSAN fuzzing, zero-warning policy), the tiered vulnerability-disclosure
policy (CRITICAL/HIGH/MODERATE/LOW → GHSA, security@oisf.net, no bounties),
`libsuricata` embedding paths, and reserved SID blocks (HTTP 2221000, TLS
2230000, DNS 2240000…). The QA severity tracks the threat model: Suricata
parses mostly-untrusted input in security-critical modes — an IPS-mode crash
knocks networks offline and the sensor is often directly attacker-reachable.

## 2. Install

[[src-3-installation-mdash-suricata-900-dev-documentation|Installation]] —
two first-class paths: distro binaries (Ubuntu OISF PPA, RPM packages) vs.
source build for control. Source builds now require a Rust toolchain
(`cargo`/`rustc`, plus `cbindgen` when distro Rust is too old); RPM distros
need EPEL + powertools/CRB enabled before dependencies resolve. `make
install-full` from source is the operational sweet spot (config dirs +
`suricata.yaml` + ET rules in one shot). `--disable-gccmarch-native` matters
when the binary will run on different hardware or in a VM. Verify NFQ/DPDK
support with `suricata --build-info` before planning IPS.

## 3. Quickstart (first sensor)

[[src-2-quickstart-guide-mdash-suricata-900-dev-documentation|Quickstart]] —
install → set `HOME_NET` + `af-packet` interface → `suricata-update` (ET Open
ruleset baseline) → `systemctl restart suricata` → watch `fast.log` and
`eve.json` (jq one-liners included). `HOME_NET` mismatch is the classic
missed-alert/false-positive cause.

## 4. Configuration (`suricata.yaml`)

Three syntheses partition the full §12.1 reference:

- [[src-121-suricatayaml-mdash-suricata-900-dev-documentation|§12.1.1–12.1.15.2 — Configuration Reference]]: engine basics, action order, EVE JSON output, stats, `!include` splitting; deprecations to know (http-log/tls-log/syslog outputs deprecated in 8.0 → eve-log types).
- [[src-121-suricatayaml-part3-flow-stream-internals|§12.1.11.1–12.1.14 — memory, flow & stream internals]]: the one bounding pattern (`memcap` + IPS `memcap-policy` + `prealloc`) across defrag/flow/stream/host engines; flow lifecycle as DoS battleground (prealloc, flow manager, emergency mode); `verdict-cpu-set` split in autofp IPS; reassembly depth as a detection/performance dial; iprep hosts never expire (memcap eviction pressure).
- [[src-121-suricatayaml-part2-engine-logging-to-hardening|§12.1.15.3–12.1.22 — parsers, logging, hardening]]: `encryption-handling` (track-only/bypass/full) as an explicit policy decision; every app-layer parser limit is a DoS boundary with its own event; libhtp server personalities + `randomize-inspection-sizes` as anti-evasion tuning.

## 5. Inline IPS mode (optional, higher stakes)

[[src-232-setting-up-ipsinline-for-linux-mdash-suricata-900-dev-documentation|IPS/inline setup for Linux]] — two architectures: Netfilter queueing (L3, NFQ; kernel stack stays in control, per-flow steering via iptables/nft) vs. layer-2 copy-mode IPS (bridge-style paired interfaces, no firewall rules). Key operating facts: **bypass** is the availability lever (fail-open silently loses blocking); layer-2 IPS mandates equal MTU + GRO/LRO/TSO off; `stream.inline` must be set for `drop` to be honored; scaling layer-2 IPS needs `cluster_ebpf`; DPDK IPS demands explicit thread/MTU/mempool budgeting.

## 6. Operate & size

Day-2 monitoring rides on the EVE JSON output (stats/alert/flow events — see
§12.1 syntheses above) and `stats.log`. Sizing a box is mostly sizing the five
`memcap` budgets against peak flow/session counts and stream lengths
(part-3 synthesis). For TLS visibility, Suricata is one half of a pair — see
[[src-polarproxy-tls-proxy|PolarProxy]] for the transparent TLS-inspection
companion synthesis.

## Scope note

No Suricata is currently deployed on ai-workstation/sovereign-os as of this
writing (no suricata process or package was probed as part of this synthesis —
this page is documentation-side knowledge only). The hub's live perimeter
material stays in sovereign-os ground truth; if a sensor is ever deployed,
refresh this page against the live box per the hub's ground-truth rule.

## Relationships

- SYNTHESIZES the seven Suricata source pages listed in frontmatter (see each page's Backlinks for the reciprocal edges).
- RELATES TO [[src-polarproxy-tls-proxy|PolarProxy TLS inspection proxy]] — complementary TLS-visibility tooling.
- PART OF [[_index|Infrastructure domain index]].

## Backlinks

[[src-oisfsuricata|Synthesis — OISF/suricata repository capture]]
[[src-3-installation-mdash-suricata-900-dev-documentation|Synthesis — Suricata Installation]]
[[src-2-quickstart-guide-mdash-suricata-900-dev-documentation|Synthesis — Quickstart Guide to Suricata IDS/IPS]]
[[src-121-suricatayaml-mdash-suricata-900-dev-documentation|Synthesis — Suricata.yaml Configuration Reference]]
[[src-121-suricatayaml-part2-engine-logging-to-hardening|Synthesis — Suricata.yaml Engine Logging to Hardening]]
[[src-121-suricatayaml-part3-flow-stream-internals|Synthesis — Suricata Flow and Stream Engine Internals]]
[[src-232-setting-up-ipsinline-for-linux-mdash-suricata-900-dev-documentation|Synthesis — Suricata IPS/inline Setup for Linux]]