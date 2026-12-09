---
title: "12.1 Suricata.yaml Configuration"
type: source-synthesis
domain: networking
status: synthesized
confidence: medium
maturity: seed
created: 2026-12-05
updated: 2026-12-05
sources:
  - id: 121-suricatayaml-mdash-suricata-900-dev-documentation
    type: article
    url: "https://docs.suricata.io/en/latest/configuration/suricata-yaml.html"
    ingested: 2026-05-04
tags:
  - suricata
  - ids
  - ips
  - network-security
  - configuration
---

# Synthesis: 12.1 Suricata.yaml Configuration

## Summary

Suricata uses YAML configuration (suricata.yaml) as its central control surface, with over 20 major sections governing packet acquisition, detection, threading, application-layer parsing, and output logging. This document serves as the definitive reference for each configurable option, covering everything from basic engine behavior (max-pending-packets, runmodes) to advanced tuning (NUMA-aware CPU pinning, stream reassembly limits, app-layer parser constraints). The configuration supports splitting into multiple files via `include`/`!include` directives, enabling modular management of large deployments. Understanding this YAML structure is essential for tuning Suricata for performance, correctness, and resource-constrained environments.

> [!info] Source Reference
> | Attribute | Value |
> |-----------|-------|
> | Source | 12.1 Suricata.yaml — Suricata 9.0.0-dev documentation |
> | Type | article |
> | URL | https://docs.suricata.io/en/latest/configuration/suricata-yaml.html |
> | Date | Ingested 2026-05-04 |
> | Key claim | suricata.yaml defines 20+ configuration trees controlling detection, threading, app-layer parsing, and output |

## Key Insights

- **Core engine tuning**: `max-pending-packets` (1024 default) and `default-packet-size` (1514) form a performance-memory tradeoff triangle. Higher values increase throughput but memory usage; lower values reduce resource consumption at the cost of packet handling capacity.

- **Alert queue overflow behavior**: `packet-alert-max` (default 15) controls how many alerts per packet can be queued. When exceeded, lower-priority rules are discarded (not suppressed). This is logged as `detect.alert_queue_overflow` in stats — not a dropped packet, but a lost alert. A `noalert` rule match appears as `detect.alerts_suppressed`.

- **Runmode determines thread分工**:
  - `autofp` (auto flow partitioning): management, receive, worker, and reject threads share work
  - `workers`: dedicated worker threads per queue; management, worker, and verdict threads are separate
  - CPU affinity can be auto-managed (`autopin: yes`) for NUMA-aware pinning or manually specified per thread set

- **Stream engine memory controls**: `stream.memcap` (64MB), `reassembly.memcap` (256MB), `prealloc-sessions` (32768), and `async-oneside` (default no) control TCP session tracking. In inline/IPS mode, `midstream` and `bypass` options affect how Suricata handles mid-flow packets and oversized flows.

- **Application-layer parser limits**: Most parsers (FTP, SMB, HTTP, MQTT, SMTP) have maximum message/line length limits (e.g., MQTT `max-msg-length: 1mb`, FTP control line `max-line-length: 4kb`). Exceeding these triggers truncated logging and potential event generation.

- **Detection engine grouping**: `detect.profile` (medium/default) and `detection-engine.grouping.tcp-priority-ports`/`udp-priority-ports` determine how rules are organized. Higher profiles use more memory but enable more parallel inspection. `inspection-recursion-limit` (3000) prevents infinite loops in pattern matching.

- **Output modules**: Multiple outputs can be enabled simultaneously (fast.log, eve.json, stats.log, alert-debug.log, http.log, tls.log, pcap-log, etc.). Eve.json (JSON) is the preferred modern format for tool integration; legacy outputs (syslog, http-log, tls-log) are deprecated and will be removed in v9.0.

- **File extraction**: The `file-store` module (version 2) can force-hash files (sha1/md5/sha256) and control stream-depth per flow. When combined with `force-filestore`, all files are stored regardless of detection context.

- **Thread pool sizing**: `threading.set-cpu-affinity: yes` + manual CPU set definitions or `autopin: yes` for NUMA-aware assignment. The `detect-thread-ratio` (default 1.5× cores) oversubscribes detection threads to handle bursts.

- **Flow tracking memory**: `flow.memcap` (32MB default), `flow.hash-size` (65536), `flow.prealloc` (10000), and emergency-recovery (30%) define flow table capacity. When memcap is hit, the engine enters emergency mode with shorter timeouts.

## Deep Analysis

### Configuration Organization

The suricata.yaml is organized into hierarchical sections under a root level. Key top-level keys include:
- `max-pending-packets`, `runmode`, `default-packet-size`, `run-as`, `pid-file`, `action-order`, `packet-alert-max`
- `outputs:` — list of output modules (fast, eve-log, stats, http, dns, tls, files, smtp, etc.)
- `detect:` — detection engine, prefilter, thresholds, mpm-algo
- `threading:` — cpu-affinity, set-cpu-affinity, autopin, detect-thread-ratio
- `app-layer:` — protocols (http, smb, tls, ssh, mqtt, smtp, ftp, etc.)
- `flow:`, `stream:`, `defrag:` — network state tracking
- `logging:` — engine logging (not alerts) levels and formats

Sections can be split into external files via `!include outputs.yaml` or `include host_1.yaml`. Included sections overwrite parent definitions if redeclared later in the main file.

### Packet Alert Queue Overflow Mechanics

When `packet-alert-max` (default 15) is reached, Suricata performs priority-based eviction:
- New higher-priority rules can displace lower-priority queued rules
- New lower-priority rules are discarded entirely
- Rules with `noalert` keyword bypass the queue but still appear in stats as suppressed

The overflow is logged in stats as `detect.alert_queue_overflow`, while suppressed alerts appear as `detect.alerts_suppressed`. Neither action drops the actual packet — only `drop`/`reject` actions do.

### Stream Reassembly Behavior

The stream engine reassembles TCP flows for deep inspection:
- **Normal/IDS mode**: Reassembly occurs on ACK'd data (chunks)
- **Inline/IPS mode**: Sliding window inspection (partial data)
- `reassembly.depth` (default 1MB) limits how far into a stream Suricata inspects
- `reassembly.raw: no` disables raw reassembly for simple content keywords
- `checksum-validation: yes` rejects packets with invalid checksums
- `drop-invalid: yes` (default) drops packets the engine deems invalid

The stream engine uses two separate memcaps: one for tracking (64MB), one for reassembly (256MB). When memcap is reached in IPS mode, `memcap-policy` determines behavior: `drop-flow`, `drop-packet`, `pass-flow`, `pass-packet`, `bypass`, `reject`, or `ignore`.

### App-Layer Parser Limits

Each parser has resource controls:
- **HTTP**: `libhtp.request-body-limit`, `response-body-limit` (default 3072 bytes), `max-tx` (default 512)
- **MQTT**: `max-msg-length` (default 1MB); larger messages logged with reduced metadata
- **FTP**: `max-line-length` (default 4KB) for control channel commands
- **SMB**: `max-read-size`, `max-write-size`, `max-stub-size` (DCERPC, default 1MiB)
- **SMTP**: `raw-extraction` option stores full conversations as rawmsg files

Exceeding these limits does not halt parsing — the parser logs truncated or reduced-data events and continues.

### NUMA-Aware CPU Pinning

When `threading.autopin: yes`, Suricata automatically pins worker threads to CPUs on the same NUMA node as the capture interface. This reduces memory access latency. Requirements:
- `hwloc` library must be installed
- `--enable-hwloc` must be passed at configure time
- Multiple interfaces on different NUMA nodes may spill over to other nodes if local cores are exhausted

Interface-specific affinity (Suricata 8.0+) allows per-interface overrides of global `worker-cpu-set` and `receive-cpu-set`.

### Output Module Lifecycle

Legacy outputs (syslog, http-log, tls-log) are deprecated and will be removed in Suricata 9.0. Migration path:
- Use eve-log with `type: syslog` for syslog output
- HTTP/TLS logging via eve-log HTTP/TLS extensions

Eve-log supports multiple backends: regular file, syslog, unix_dgram, unix_stream, redis. It can include community-id for flow correlation, X-Forwarded-For header support, and tagged packet logging for rules using the `tag` keyword.

### Emergency Flow Handling

When flow memcap is reached, Suricata enters emergency mode:
- Shorter timeouts (`flow.emergency-*`) expire flows more aggressively
- `flow.emergency-recovery` (default 30%) defines when emergency mode exits (percentage of prealloc'd flows pruned)

This prevents memory exhaustion during high-traffic or attack scenarios while minimizing false negatives from overly aggressive flow pruning.

## Open Questions

- How has the `threading.autopin` NUMA-aware pinning performed in production deployments with more than 2 NUMA nodes? Are there documented cases of performance degradation due to inter-node memory access?

- What is the empirical data on `packet-alert-max` tuning? Are there benchmarks showing optimal values for different traffic profiles (e.g., DDoS vs. normal browsing)?

- Has the stream engine's "bypass" feature been tested with protocol tunneling (e.g., HTTP-over-HTTPS, DNS-over-TLS)? Does bypassing midstream flows cause missed detections for encrypted protocols that re-use connections?

- Are there real-world examples where exceeding app-layer parser limits (`max-msg-length`, `max-line-length`) caused measurable performance degradation or false negatives? What is the typical overhead of parsing large messages?

## Relationships

