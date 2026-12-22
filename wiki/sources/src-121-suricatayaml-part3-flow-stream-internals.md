---
title: "Suricata.yaml — Memory, Flow & Stream Engine Internals (§12.1.11.1–12.1.14: CPU-affinity roles, NUMA autopin, IP defrag, flow table, timeouts, stream reassembly, host tracking)"
aliases:
  - "Synthesis — 12.1. Suricata.yaml (deep dive: flow & stream internals)"
  - "Suricata Flow and Stream Engine Internals"
type: source-synthesis
domain: infrastructure
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-22
updated: 2026-12-22
sources:
  - id: 121-suricatayaml-deep-dive-flow-stream-internals
    type: article
    url: https://docs.suricata.io/en/latest/configuration/suricata-yaml.html
    title: "12.1. Suricata.yaml — Suricata 9.0.0-dev documentation (deep dive: §12.1.11.1–12.1.14)"
    file: raw/articles/121-suricatayaml-mdash-suricata-900-dev-documentation.md
    ingested: 2026-05-04
tags:
  - suricata
  - ids
  - ips
  - network-security
  - configuration
  - flow-engine
  - stream-engine
  - reassembly
  - memcap
  - numa
  - cpu-affinity
  - defrag
  - host-tracking
  - intrusion-detection
relationships:
  - verb: COMPLEMENTS
    targets:
      - Suricata.yaml Configuration Reference
      - Suricata.yaml — Engine Logging, Packet Acquisition, Rules, Profiling, Decoder & Hardening (§12.1.15–12.1.22)
      - Suricata IPS/inline Setup for Linux
      - Suricata Performance
---

## Summary

Deep-dive companion to the two existing `suricata.yaml` synthesis pages. Those pages covered §12.1.1–12.1.15.2 as a configuration reference and §12.1.15.3–12.1.22.1 as a second-half reference; neither fully absorbed the *mechanism* detail of the middle sections — which CPU-affinity thread sets do what in IDS vs IPS runmodes, how `autopin` NUMA pinning actually resolves across sockets, how the defragmentation engine bounds its memory, the flow engine's tuple table / prealloc / emergency-mode lifecycle, the complete flow-timeout matrix, the stream engine's tracking-vs-reassembly split with midstream/async/inline/urgent-pointer handling, and host tracking's eviction rules. This page synthesizes that machinery from the full official Suricata 9.0.0-dev reference (raw file, ~123 KB).

> [!info] Reference card
> - **Source:** Suricata 9.0.0-dev docs, §12.1.11.1–12.1.14 (single raw file, two existing reference syntheses)
> - **Scope:** threading roles, NUMA autopin, IP defrag, flow settings/timeouts, stream engine (tracking + reassembly + TCP urgent), host tracking
> - **Key pattern:** every stateful engine (defrag, flow, stream-tracking, stream-reassembly, host) is bounded by a `memcap` + IPS-mode `memcap-policy` pair, and most also expose a `prealloc` knob against session-flood attacks

## CPU-Affinity Thread Sets by Runmode (§12.1.11.1–12.1.11.2)

The four fixed thread sets (`management-cpu-set`, `receive-cpu-set`, `worker-cpu-set`, `verdict-cpu-set`) map onto runmodes and engine direction differently than the reference pages implied:

> [!abstract] Affinity sets per runmode
> **IDS mode — autofp:** management → flow managers/recyclers; receive → receive + decode; worker → streamtcp, detect, output (logging), reject.
> **IDS mode — workers:** management → flow managers/recyclers; worker → receive, streamtcp, decode, detect, output, respond/reject (one set does everything).
> **IPS mode — autofp:** receive → receive + decode; worker → streamtcp, detect, output; **verdict → verdict + respond/reject** (the rejecter gets its own pinned set in inline mode).
> **IPS mode — workers:** worker → receive, streamtcp, decode, detect, output, respond/reject, verdict.

### Interface-specific affinity & NUMA autopin (§12.1.11.3–12.1.11.4)

- Suricata 8.0 introduced `interface-specific-cpu-set`: per-interface `cpu` / `mode` / `prio` lists for `worker-cpu-set` (and `receive-cpu-set`, autofp only), keyed by kernel name (`eth0`), PCI address (`0000:3b:00.0`), or virtual device name (`net_bonding0`). Interface-specific settings **override** the global sets; CPUs need not be in the parent set; falls back to global when undefined. Only interface-based capture modes (af-packet, DPDK, …) support it.
- `autopin: yes` pins worker threads to CPUs on the **same NUMA node as the capture interface** (reduced memory-access latency). When a node's cores are exhausted, workers spill to the other NUMA node. Combines with interface-specific settings. Requires the **hwloc** dependency (`--enable-hwloc` at configure time).

## IP Defrag Engine (§12.1.12)

Fragmented packets are reconstructed by the defragmentation engine before inspection. Suricata holds missing fragments in memory until a timeout — **default 60 s** — after which they are discarded.

> [!warning] Defrag knobs
> `memcap: 32mb`, `hash-size: 65536`, `trackers: 65535` (flows followed), `max-frags: 65535` (kept fragments — must exceed trackers), `prealloc: yes`, `timeout: 60`. In IPS mode, `memcap-policy` decides behavior when the memcap is hit: `drop-packet`, `pass-packet`, or `ignore` (default).

## Flow Engine (§12.1.13.1)

A **flow** is the 5-tuple (protocol, src IP, dst IP, src port, dst port); all packets sharing a tuple are internally linked to the same flow record. Flow tracking costs memory proportional to flow count.

- **DoS exposure:** creating a flow for a new tuple is expensive; an attacker spraying unique tuples forces flow creation at scale. `prealloc: 10000` keeps that many flow slots ready in memory, and the independent **flow-manager** thread continuously refills them within `memcap`.
- **`memcap-policy`** (IPS mode) when memcap is hit: `drop-packet`, `pass-packet`, `reject`, or `ignore`/`bypass` (example config uses `bypass`).
- **Emergency mode:** if memcap is reached despite prealloc, the engine shortens timeouts to expire flows aggressively; `emergency-recovery: 30` is the percentage of prealloc'd flows that must complete before normal mode resumes. As a final resort it can end flows before their timeouts.
- **`rate-tracking`** (disabled by default): flags elephant flows exceeding `bytes` (e.g. 1 GiB) per `interval` (e.g. 10 s).

## Flow Time-Outs (§12.1.13.2)

State machines: TCP has **new → established → closed** (new = three-way handshake; closed reached via RST or four-way FIN); UDP has only **new** (one direction seen) and **established** (both directions). Every protocol block (default, tcp, udp, icmp) carries normal **and** emergency timeout pairs:

> [!example]- Example timeout matrix (from the docs)
> default: new 30 / established 300 / emergency-new 10 / emergency-established 100
> tcp: new 60 / established 3600 / closed 120 / emergency-new 10 / emergency-established 300 / emergency-closed 20
> udp, icmp: new 30 / established 300 / emergency-new 10 / emergency-established 100

## Stream Engine (§12.1.13.3)

Two parts, each with its own memcap and IPS-mode `memcap-policy` (`drop-flow`, `drop-packet`, `pass-flow`, `pass-packet`, `bypass`, `reject`, `ignore`):

1. **Stream tracking** — keeps connection state, TCP sequence numbers, and window in memory (`stream.memcap`, default example 64mb). `checksum-validation: yes` makes the engine skip packets with bad checksums (can be turned off). `prealloc-sessions: 32768` pre-creates sessions against fast-session-creation floods.
2. **Stream reassembly** — reconstructs the original byte stream from segments (`stream.reassembly.memcap`, example 256mb). `depth` (default **1 MB**) caps how far reassembly goes; protocol parsers doing file extraction can override per stream. Inspection runs on chunks: `toserver-chunk-size` / `toclient-chunk-size` (example 2560) with `randomize-chunk-size: yes` (range 10%) to make chunk borders unpredictable. `raw: no` disables raw reassembly used by `content`/`pcre`. `segment-prealloc: 2048` per-thread segment pool avoids constant allocation. `check-overlap-different-data: true` catches the "different data on same sequence number" confusion attack.

### Session pickup, async, inline, invalid (§12.1.13.3 continued)

- `midstream: false` by default — Suricata started mid-session misses the original setup; setting `true` allows inspection from that point on, with IPS-mode `midstream-policy` (example: `drop-flow`).
- `async-oneside: false` — when traffic follows asymmetric routes, enabling this makes Suricata inspect the one side it sees instead of getting confused.
- `inline: no` for IDS; inline/IPS inspects on a **sliding window** and inspects **unACK'd** data (IDS reassembles on ACK'd data, in chunks).
- `drop-invalid: yes` drops packets the stream engine deems invalid (set `no` for quirky layer-2 IPS setups); `bypass: no` — when enabled, a flow/session is bypassed once either side reaches its depth (warning: can miss important traffic).
- OS behavior differences are handled via **Host-os-policy** (see the §12.1.18 companion page): OSes differ in how they process stream anomalies.

### TCP Urgent pointer handling (§12.1.13.3.1)

RFC 6093 context: middleboxes commonly strip URG because receiver behavior is unknowable. `stream.reassembly.urgent.policy` options: `drop` (drop URG packets before they affect the stream engine), `inline` (ignore the pointer, process inline), `oob` (treat last byte as out-of-band — the documented default), `gap` (skip last byte without adjusting sequence offsets). With `oob`, OOB bytes that advance the sequence number are tracked up to **64k per direction**; exceeding that triggers `oob-limit-policy` (drop / inline / gap).

> [!example]- Urgent observables
> Each URG packet increments `tcp.urg`; dropped packets carry drop reason `ips.drop_reason.stream_urgent`; the stream event `stream-event:reassembly_urgent_oob_limit_reached` matches the packet that hits the OOB limit (rule 2210066 matches it); with `stats.stream-events` enabled, counter `stream.reassembly_urgent_oob_limit_reached` increments.

## Host Tracking (§12.1.14)

The host table tracks state **per IP address** — the substrate for per-IP thresholding, per-IP tagging, iprep (reputation) data, and hostbits.

- Settings: `hash-size: 4096` (rows), `prealloc: 1000` (Host objects preallocated for efficiency), `memcap: 32mb` (including the hash table).
- **Eviction:** the flow-manager thread evicts a Host once all its data (tag, threshold, etc.) has expired. **Hosts with iprep data never expire.**

## Key Insights

1. **One bounding pattern, five engines.** Defrag, flow, stream-tracking, stream-reassembly, and host tracking all use `memcap` + (IPS) `memcap-policy` + `prealloc`. Sizing a Suricata box is mostly sizing these five budgets against peak flow/session counts and stream lengths.
2. **The flow lifecycle is a DoS battleground.** prealloc + the flow-manager thread exist specifically so tuple-spraying attackers can't force expensive flow creation; emergency mode with `emergency-recovery` is the designed last resort when memory is still exhausted.
3. **IPS mode splits the verdict onto its own CPU set.** In autofp IPS, `verdict-cpu-set` (respond/reject) is separate from the worker set — the docs' per-runmode mapping is the authoritative guide to what to pin where.
4. **Reassembly depth is a detection/performance dial.** 1 MB default depth means large transfers beyond depth are never reassembled for content inspection — this interacts directly with pcap-log defaults (packets beyond `stream.reassembly.depth` are not logged).
5. **Hosts with iprep never expire** — a long-running sensor with heavy reputation data grows its host table monotonically; `memcap` then becomes a real eviction pressure point.

> [!question] Open questions
> - How do these memcap defaults interact on the sovereign host's actual traffic mix? (Requires: local sensor stats from `stats.log` / eve stats events.)

## Relationships

- COMPLEMENTS [[src-121-suricatayaml-mdash-suricata-900-dev-documentation|Suricata.yaml Configuration Reference]] — that page covers §12.1.1–12.1.15.2 as a reference; this page goes deep on §12.1.11.1–12.1.14 mechanics (thread-set roles, autopin, defrag, flow, stream, host).
- COMPLEMENTS [[src-121-suricatayaml-part2-engine-logging-to-hardening|Suricata.yaml — Engine Logging to Hardening]] — covers §12.1.15.3–12.1.22.1; together the three pages partition the full §12.1 reference.
- COMPLEMENTS [[src-232-setting-up-ipsinline-for-linux-mdash-suricata-900-dev-documentation|Suricata IPS/inline Setup for Linux]] — IPS memcap-policies and verdict threading are only meaningful in that inline deployment context.
- BUILDS ON [[Suricata Performance]] — threading/affinity/NUMA tuning referenced throughout §12.1.11.

## Backlinks

- [[Suricata.yaml Configuration Reference]]
- [[Suricata.yaml — Engine Logging, Packet Acquisition, Rules, Profiling, Decoder & Hardening (§12.1.15–12.1.22)]]
- [[Suricata IPS/inline Setup for Linux]]