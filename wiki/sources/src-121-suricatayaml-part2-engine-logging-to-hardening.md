---
title: "Suricata.yaml — Engine Logging, Packet Acquisition, Rules, Profiling, Decoder & Hardening (§12.1.15–12.1.22)"
aliases:
  - "Synthesis — 12.1. Suricata.yaml (second half) — Suricata 9.0.0-dev documentation"
  - "Suricata Engine Logging and Hardening"
type: source-synthesis
domain: infrastructure
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-22
updated: 2026-12-22
sources:
  - id: 121-suricatayaml-part2-engine-logging-to-hardening
    type: article
    url: https://docs.suricata.io/en/latest/configuration/suricata-yaml.html
    title: "12.1. Suricata.yaml — Suricata 9.0.0-dev documentation (§12.1.15–12.1.22 remainder)"
    file: raw/articles/121-suricatayaml-mdash-suricata-900-dev-documentation.md
    ingested: 2026-05-04
tags:
  - suricata
  - ids
  - ips
  - network-security
  - configuration
  - engine-logging
  - packet-acquisition
  - dpdk
  - pf-ring
  - nfq
  - rule-management
  - profiling
  - decoder
  - hardening
  - lua-sandbox
  - intrusion-detection
relationships:
  - verb: COMPLEMENTS
    targets:
      - "[[src-121-suricatayaml-mdash-suricata-900-dev-documentation|Suricata Configuration]]"
  - verb: EXTENDS
    targets:
      - "[[src-121-suricatayaml-mdash-suricata-900-dev-documentation|Suricata Configuration]]"
---

## Summary

Companion synthesis covering the second half of the official Suricata 9.0.0-dev `suricata.yaml` reference (§12.1.15.3 through §12.1.22.1), which the earlier configuration-reference page did not fully absorb: the remaining application-layer parser internals (libhtp HTTP personalities, SMB/DCERPC resource limits, HTTP2, TLS/SSH encryption-handling, Modbus, MQTT, SMTP, max-tx), engine (diagnostic) logging, packet-acquisition modes (DPDK, PF-ring, NFQ, IPFW), rule loading (rule-files, threshold/classification files, address/port vars, host-os-policy), engine analysis and rule/packet profiling, decoder settings (Teredo, VXLAN, recursion level), and the security-hardening section (`limit-noproc`, Landlock, and the Suricata 8.0+ Lua sandbox).

## Application-Layer Parser Internals (§12.1.15.3–12.1.15.12)

### HTTP (libhtp) — §12.1.15.3

Suricata parses HTTP via **libhtp**. Because servers process HTTP anomalies differently, libhtp uses a **personality** per IP/network: `Minimal`, `Generic IDS` (default, best-effort), `IIS_4_0`–`IIS_7_5`, `Apache`, `Apache_2_2`. Named `server-config` blocks assign personality + body limits:

```yaml
libhtp:
  default-config:
    personality: IDS
    request-body-limit: 3072
    response-body-limit: 3072
  server-config:
    - apache:
        address: [192.168.1.0/24, 127.0.0.0/8, "::1"]
        personality: Apache_2_2
        request-body-limit: 0   # 0 = inspect entire body
        response-body-limit: 0
```

Extensive libhtp knobs are exposed: path normalization controls (`path-convert-backslash-separators`, `path-separators-compress`, `path-separators-decode`, `path-u-encoding-decode`, `path-url-encoding-invalid-handling` with values `preserve_percent|remove_percent|decode_invalid|status_400`, `path-utf8-convert-bestfit`), inspection windows (`request-body-minimal-inspect-size`, `request-body-inspect-window`, response equivalents), `http-body-inline: auto` (IPS mode), SWF decompression (`deflate`/`lzma`/`both`), and anti-evasion `randomize-inspection-sizes` (default yes, ±10% via `randomize-inspection-range`).

**Decompression-bomb protection** (§12.1.15.3.1): `decompression-time-limit` caps time spent decompressing one transaction (µs); when hit, the `http.compression_bomb` app-layer event fires. Lower limits protect better against DoS but risk false positives on slow hardware. Other limits: `lzma-memlimit` (1 MB), `compression-bomb-limit` (1 MB), `max-tx: 512` live transactions per flow, `headers-limit: 1024`.

### SMB / DCERPC — §12.1.15.4–12.1.15.5

SMB parser handles SMBv1/2/3 over TCP with pattern-based detection plus probing fallback on `detection-ports` (139, 445). Resource limits: `max-read-size: 8mb`, `max-write-size: 1mb` (0 disables the check; events raised when exceeded or when a negotiate response promises more), `dcerpc.max-stub-size: 1MiB`. Out-of-order READ/WRITE chunk queues are bounded per flow by `max-read-queue-size/cnt` and `max-write-queue-size/cnt` (16 MB / 16 each by default); processing blocks and an event fires when a limit is exceeded. Five per-flow caches evict oldest entries at their ceilings: `max-guid-cache-size` (1024), `max-rec-offset-cache-size` (128), `max-tree-cache-size` (512), `max-dcerpc-frag-cache-size` (128), `max-session-cache-size` (512).

### HTTP2 / TLS / SSH — §12.1.15.6–12.1.15.8

- **HTTP2**: `max-table-size` (SETTINGS_HEADER_TABLE_SIZE, default 4096 bytes) and `max-streams` (SETTINGS_MAX_CONCURRENT_STREAMS, default unlimited) trade analysis completeness against resource use.
- **TLS**: detection by pattern + probing parser on TCP/443 by default. `encryption-handling` controls post-handshake behavior: `track-only` (default; keep tracking + anomaly checks like Heartbleed, raw `content` inspection disabled), `bypass` (stop processing the flow, offload to kernel/hardware if possible — best performance), `full` (normal inspection with no limitations). Replaces the old `no-reassemble` option (false→track-only, true→bypass).
- **SSH**: same `encryption-handling`, plus `hassh: yes|auto|no` (yes = log HASH; auto = enable if rules use hassh keywords; no = refuse to load such rules).

### Modbus / MQTT / SMTP / max-tx — §12.1.15.9–12.1.15.12

- **Modbus**: `stream-depth: 0` (unlimited) recommended because MODBUS/TCP keeps connections open long-term.
- **MQTT**: `max-msg-length: 1mb` (protocol max is 256 MB); oversized messages are logged with reduced metadata and rules evaluate only a subset of fields — a DoS mitigation.
- **SMTP**: `raw-extraction: true` stores the whole conversation (headers + body) as a file named `rawmsg` so file signatures match raw email content; incompatible with `decode-mime` (raw-extraction auto-disabled if both set).
- **max-tx**: SMTP, MQTT, FTP, PostgreSQL, SMB, DCERPC, HTTP1, ENIP and NFS each accept `max-tx` (live transactions per flow); reaching it triggers `protocol.too_many_transactions`. HTTP2's equivalent is `max-streams`, and the configured value applies regardless of the negotiated SETTINGS value.

## Engine Logging (§12.1.16)

Diagnostic logging about Suricata itself (startup/runtime/shutdown errors) — **not** alerts/events. Levels: `error, warning, notice, info, perf, config, debug` (debug only with `--enable-debug` build). `default-log-level: notice` shows error/warning/notice and above; `-v` raises it at runtime; `SC_LOG_LEVEL`, `SC_LOG_FORMAT`, `SC_LOG_OP_FILTER` env vars override config.

Format string specifiers: `%z` ISO timestamp, `%t` original Suricata timestamp, `%p` process ID, `%i` thread ID, `%m` thread module name (Outputs, Detect…), `%d` log level, `%D` compact level (E/i…), `%S` subsystem, `%T` thread name, `%M` message body, `%f`/`%l`/`%n` source file/line/function (developer-oriented). Default format: `[%i] %t - (%f:%l) < %d> (%n) --`. `default-output-filter` accepts a regex; matching lines are shown.

Outputs: `- console` (stdout/stderr), `- file` (e.g. `/var/log/suricata.log` with own level), `- syslog` (facility `local5`, custom format). Each output can override the default level and format; `type: json` available.

## Packet Acquisition (§12.1.17)

- **DPDK** (§12.1.17.1): userspace polling framework — no interrupts, direct NIC memory access, zero packet copies via packet descriptors. Requires `./configure --enable-dpdk`; used with the `workers` runmode. Config lives under the `dpdk:` node with two subnodes: `eal-params` (EAL arguments — `proc-type: primary`, `allow: ["0000:3b:00.0", …]`; repeated argument types like `--vdev/--allow/--block` take comma-separated lists) and `interfaces` (PCI address, `threads: auto`, `promisc`, `multicast`, `checksum-checks`, `vlan-strip-offload`, `linkup-timeout`, `mtu`, `mempool-size`, `rx/tx-descriptors`, and IPS `copy-mode: none` + `copy-iface` for inline pairs).
- **PF-ring** (§12.1.17.2), **NFQ** (§12.1.17.3), **IPFW** (§12.1.17.4): the remaining capture methods documented in this chapter (BSD pf ring buffering; Netfilter Queue; FreeBSD ipfw epoch logging). IPS-inline queueing/routing details are covered on the [[src-232-setting-up-ipsinline-for-linux-mdash-suricata-900-dev-documentation|IPS/inline setup]] page.

## Rules Loading (§12.1.18)

- **Rule files**: default Suricata-Update layout — `default-rule-path: /var/lib/suricata/rules`, `rule-files: [suricata.rules]`. Extra unmanaged files can be added by absolute path or bare name (resolved against `default-rule-path`). A missing rule file logs a warning and loading continues **unless** `--init-errors-fatal` is set.
- **Threshold-file**: default `/etc/suricata/threshold.config`.
- **Classifications**: file maps classification name → description → priority (1 highest, 4 lowest), e.g. `misc-activity,Misc activity,3`; the `classtype` in a rule surfaces the classification/priority in alerts.
- **Rule-vars** (§12.1.18.4): address groups and port groups passed into rules so they stay relevant per deployment. `vars.address-groups`: `HOME_NET: "[192.168.0.0/16,10.0.0.0/8,172.16.0.0/12]"`, `EXTERNAL_NET: any`, `HTTP_SERVERS/SMTP_SERVERS/SQL_SERVERS/DNS_SERVERS/TELNET_SERVERS: "$HOME_NET"`, `AIM_SERVERS: any`. `vars.port-groups`: `HTTP_PORTS: "80"`, `SHELLCODE_PORTS: "!80"`, `ORACLE_PORTS: 1521`, `SSH_PORTS: 22`, `SIP_PORTS: "[5060, 5061]"`. Convention: upper-case names; every option must be set — use `any` where an address is not needed.
- **Host-os-policy** (§12.1.18.5): OSes differ in fragmented-packet/stream handling and anomaly behavior (e.g. overlapping payloads in stream reassembly). Map OS names to addresses: `windows: [0.0.0.0/0]`, `linux: [10.0.0.0/8, 192.168.1.100, "8762:…"]`, plus `bsd`, `old-linux`, `solaris`, `macos`, `vista`, `windows2k3`, etc.

## Engine Analysis & Profiling (§12.1.19)

- **Engine-analysis** (§12.1.19.1): `engine-analysis.rules-fast-pattern: yes` + run with `--engine-analysis` writes `rules_fast_pattern.txt` to the log dir showing, per SID, which content the MPM selected and why (`fast_pattern`/`fast_pattern:only`/`chop` state, negation, original vs final content) — the signature-writer's tool for steering pattern selection.
- **Rule profiling** (§12.1.19.2): requires `--enable-profiling` at compile time (compiled-in cost applies even when disabled in config). `profiling.rules.enabled: yes` prints per-session rule statistics sorted by `sort: avgticks` (choices: ticks, avgticks, checks, maxticks, matches), `limit: 100` signatures shown. One tick = one CPU computation (3 GHz ≈ 3 billion ticks/s); table shows ticks, % share, checks, matches, max/avg ticks per rule.
- **Packet profiling** (§12.1.19.3): `packets.enabled: yes` (default) writes `packet_stats.log` (append or overwrite); optional per-packet CSV (`packet_stats.csv`). Use runmode `single` for clean speed profiling — multi-thread runs include inter-thread wait time in the measurements.

## Decoder (§12.1.20)

- **Teredo** (§12.1.20.1): enabled by default but known to produce false positives ("sometimes detects non-teredo as teredo"). `decoder.teredo.ports: $TEREDO_PORTS` — up to 4 ports; missing/`any` means detection runs on **all** UDP packets (default inspects UDP port 1… per the example config comment).
- **VXLAN** (§12.1.20.2): enabled, UDP 4789 (IANA), up to 4 ports (`[8472, 4789]` syntax). `reserved-bits-check: strict` (default; RFC 7348 — all reserved bits zero, rejects extensions like GBP) or `permissive` (no checks; accepts VXLAN-like traffic using reserved fields).
- **Recursion level** (§12.1.20.3): `decoder.recursion-level.use-for-tracking: true` (default) associates flows only when compared packet headers are encapsulated in the same number of headers — matters because packet pickup may see tunnelled packets before the kernel strips/adds headers.

## Advanced Options & Hardening (§12.1.21–12.1.22)

- **stacktrace-on-signal** (§12.1.21.1): `on` prints a brief diagnostic stacktrace when Suricata dies unexpectedly (SIGSEGV/SIGABRT); requires libunwind at build time.
- **security section** (§12.1.22): `limit-noproc: yes` sets `RLIMIT_NPROC` via setrlimit to prevent process creation — stops a compromised Suricata from forking (does **not** prevent `exec`). Warning: no effect when running as root on Linux, so pair with `run-as` privilege dropping. Complementary hardening: compile with ASLR/exploit mitigations; run on a host with no direct Internet access. Landlock LSM confinement is documented in the parent manual (ch. 12.7).
- **Lua sandbox** (§12.1.22.1): since Suricata 8.0 Lua rules are sandboxed by default; `security.lua` tunes the sandbox for rules and Lua transforms: `allow-rules: true` (default), `max-bytes: 500000` (allocation cap per rule), `max-instructions: 500000` (instruction cap), `allow-restricted-functions: false` (blocks dangerous ops like external packages and file I/O). Lua rules can be fully disabled as in 7.0 defaults.

## Key Insights

1. **Encrypted traffic is a policy decision, not an oversight**: `encryption-handling` (track-only / bypass / full) makes Suricata's post-handshake behavior explicit — `bypass` is the performance-optimal choice because there is no decryption, so pattern matching on known-encrypted traffic is wasted work; anomaly detection (Heartbleed-style) survives in track-only mode.
2. **Every parser boundary is a DoS boundary**: libhtp body limits and `decompression-time-limit`, SMB read/write queue caps, MQTT `max-msg-length`, per-protocol `max-tx`, HTTP2 `max-streams`/`headers-limit` — the config consistently trades analysis completeness against resource exhaustion resistance, and each limit raises a dedicated app-layer event when tripped.
3. **Server personalities turn HTTP normalization into a tuning surface**: assigning libhtp personalities (Apache_2_2, IIS_7_0…) plus path-normalization flags lets Suricata decode requests the way *your* servers would, shrinking evasion-by-normalization-difference; `randomize-inspection-sizes` (±10%) adds run-to-run jitter specifically to blunt evasion techniques.
4. **Profiling is compile-time gated**: rule profiling and packet profiling only work with `--enable-profiling` (and the compiled-in overhead persists even when disabled in YAML); clean measurements require runmode `single` to exclude inter-thread waits. Signature writers get MPM pattern-visibility via `--engine-analysis` instead.
5. **Hardening is defense-in-depth with an explicit root caveat**: `limit-noproc` blocks fork-based exploitation but not `exec`, and is inert for root — the docs push operators toward `run-as` privilege dropping, Landlock, ASLR builds, and network isolation rather than a single silver bullet. The Lua sandbox (allocation + instruction caps, restricted-functions off by default) extends the same containment to scripting.
6. **Rule loading fails soft by default**: missing rule files warn and continue unless `--init-errors-fatal` — deliberate for IDS availability, but a silent-misconfiguration risk for IPS deployments where a missing rule file means missing coverage.

## Relationships

- COMPLEMENTS [[src-121-suricatayaml-mdash-suricata-900-dev-documentation|Suricata Configuration]] — that page covers §12.1.1–12.1.15.2 (engine basics, outputs/EVE, detection engine, threading/CPU affinity, defrag, flow/stream); this page covers §12.1.15.3–12.1.22.1 (parser internals, engine logging, capture, rules, profiling, decoder, hardening).
- COMPLEMENTS [[src-232-setting-up-ipsinline-for-linux-mdash-suricata-900-dev-documentation|Suricata IPS/inline Setup for Linux]] — packet-acquisition and IPS-inline specifics referenced from §12.1.17.
- RELATES TO [[src-2-quickstart-guide-mdash-suricata-900-dev-documentation|Quickstart Guide to Suricata IDS/IPS]] — quickstart rule management via suricata-update matches the §12.1.18.1 default layout.

## Backlinks

- [[Suricata Configuration]]
- [[Suricata IPS/inline Setup for Linux]]
- [[Quickstart Guide to Suricata IDS/IPS]]