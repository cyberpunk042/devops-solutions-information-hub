---
title: "Synthesis — Suricata.yaml Configuration Reference — Suricata 9.0.0-dev"
type: source-synthesis
domain: security
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-04
updated: 2026-12-04
sources:
  - id: suricata-suricata-yaml-reference
    type: article
    url: https://docs.suricata.io/en/latest/configuration/suricata-yaml.html
    file: raw/articles/121-suricatayaml-mdash-suricata-900-dev-documentation.md
    description: "Complete Suricata.yaml configuration reference documenting every option for Suricata 9.0.0-dev, including detection engine, threading, outputs, and network capture configuration."
    author: Suricata Project
    published: 2026-05-04
    ingested: 2026-05-04
tags: [suricata, intrusion-detection, nids, network-security, configuration, security, source-synthesis]
---

# Synthesis — Suricata.yaml Configuration Reference

## Summary

This reference documents the complete **Suricata.yaml configuration structure** for Suricata 9.0.0-dev, the community-driven network intrusion detection and prevention system. Suricata uses YAML for all configuration, with the main `suricata.yaml` file serving as the primary entry point that can include separate configuration files. The configuration spans packet acquisition, detection engine tuning, threading and CPU affinity, multiple output formats (fast.log, EVE JSON, stats,pcap-log), and application-layer parser settings for protocols including HTTP, SMB, FTP, SSH, SMTP, DNS, and more.

## Key Insights

1. **Configuration Organization** — The Suricata.yaml file can be split across multiple YAML files using `include` and `!include` directives, enabling modular configuration management (e.g., separating outputs into `outputs.yaml` and per-host settings into `host_1.yaml`).

2. **Packet Processing Tradeoffs** — `max-pending-packets` controls concurrent packet processing (1 to 100,000+), directly trading memory usage for throughput. `default-packet-size` (typically 1514 bytes) affects performance when larger packets arrive.

3. **Action Priority Order** — Rule actions are processed in priority order: `pass`, `drop`, `reject`, `alert`. This ensures pass rules are evaluated first and drop/reject decisions take precedence over alerts.

4. **EVE JSON Output (Extensible Event Format)** — The primary structured logging output supporting JSON format for integration with log aggregation tools like Logstash. Supports multiple event types including alerts, DNS, TLS, HTTP, files, stats, and anomaly records.

5. **Detection Engine Tuning** — `detect.profile` controls memory vs performance balance (`low`, `medium`, `high`, or `custom-values`). `inspection-recursion-limit` prevents infinite loops in buggy rule patterns.

6. **Threaded Architecture** — Suricata uses four thread modules: packet acquisition, decode/stream, detection, and outputs. CPU affinity settings allow dedicated cores per thread set (management, receive, worker, verdict) for predictable performance.

7. **Multi-Pattern Matcher (MPM)** — The `mpm-algo` setting (`ac`, `hs`, `ac-ks`) controls pattern matching performance. On x86_64, Hyperscan (`hs`) provides best performance.

8. **Deprecated Logging Modules** — Several log outputs are deprecated in Suricata 8.0+ and scheduled for removal in 9.0: `tls-log`, `http-log`, `syslog`. Migration to EVE JSON output is recommended.

## Deep Analysis

### Output Configuration Categories

The configuration supports numerous output types, each with `enabled`/`filename`/`append` controls:

| Output Type | Purpose | Deprecated |
|-------------|---------|------------|
| `fast` | Single-line alert log | No |
| `eve-log` | Structured JSON with multiple event types | No |
| `http-log` | Line-based HTTP request log | Yes (8.0) |
| `tls-log` | Line-based TLS handshake log | Yes (8.0) |
| `pcap-log` | Packet capture files for forensics | No |
| `alert-debug` | Verbose alert metadata | No |
| `stats` | Engine statistics log | No |
| `syslog` | System log integration | Yes (8.0) |
| `file-store` | Extracted files to disk | No |

### Detection Engine Parameters

The detection engine grouping and prefiltering configuration:

- **Detection profile**: `low` (minimal memory), `medium` (balanced), `high` (maximum performance), or `custom-values`
- **MPM context**: `sgh-mpm-context` can be `auto`, `full` (one MPM per signature group head), or `single` (shared MPM across all groups)
- **Prefilter engines**: Default is `mpm` (fast_pattern); can be set to `auto` for automatic selection
- **Inspection recursion limit**: Prevents infinite loops (default: 3000)

### Threading and CPU Affinity

Thread configuration supports several modes:

- **Runmodes**: `autofp` (automatic flow partitioning) or `workers` (dedicated threads per function)
- **CPU affinity sets**:
  - `management-cpu-set`: Flow managers, flow recyclers
  - `receive-cpu-set`: Packet receive and decode
  - `worker-cpu-set`: Stream TCP, detection, output
  - `verdict-cpu-set`: IPS verdict and respond/reject
- **Interface-specific affinity**: Per-interface CPU pinning available for multi-NUMA deployments

### Application Layer Parsers

Configurable protocol parsers include:
- HTTP (libhtp), SMB, FTP, DCERPC, SSH, SMTP, DNS
- HTTP2, MQTT, Modbus, NFC, PostgreSQL, RDP, RTP, SIP, SNMP, TFTP, VXLAN

Each parser has extended configuration options for logging, metadata extraction, and performance tuning.

## Open Questions

1. **NUMA-aware configuration** — How should interface-specific CPU affinity interact with cross-NUMA memory access patterns for high-throughput deployments?

2. **Hyperscan dependency** — What is the migration path for Suricata deployments on non-x86_64 architectures where Hyperscan may not be available?

3. **EVE JSON versioning** — With multiple output formats (DNS v1/v2), how are backward compatibility and version upgrades handled in the JSON schema?

4. **Conditional PCAP logging** — How does the `conditional` setting (alerts/tagged) affect memory usage and packet buffering compared to unconditional logging?

## Relationships

- **ENABLES** [[network-security]] — Core configuration reference for Suricata-based IDS/IPS deployments
- **RELATED** [[infrastructure-security]] — Complements infrastructure hardening guides with runtime configuration examples
- **SOURCES** [[nids-ips]] — Complete configuration reference for network-based intrusion detection systems
- **ENABLES** [[security-automation]] — Template configuration for automated security tool deployment

## Key Takeaways

1. **Modular config management** — Splitting `suricata.yaml` into multiple files via includes enables team specialization and environment-specific overrides
2. **Performance tunability** — Packet queue depth, MPM algorithms, and threading model allow optimization for different hardware profiles
3. **Log flexibility** — Multiple output formats support different integration needs (human-readable fast.log, machine-processable EVE JSON, forensic pcap files)
4. **Protocol coverage** — Native support for modern protocols (HTTP2, MQTT, QUIC) and legacy systems (SSH, SMTP, SMB)
5. **Deprecation cycle** — Line-based outputs (tls-log, http-log, syslog) being replaced by EVE JSON, requiring migration planning

## Implementation Guidance

Organizations deploying Suricata should:

1. **Start with medium profile** — Use `detect.profile: medium` as baseline, adjust to `high` only when CPU-bound
2. **Use EVE JSON primarily** — Configure eve-log as primary output; enable legacy formats only for specific integrations
3. **Enable conditional PCAP** — Use `conditional: alerts` in production to limit storage while retaining forensic data
4. **Tune MPM for architecture** — Set `mpm-algo: hs` on x86_64, `ac` elsewhere
5. **Separate outputs** — Extract `outputs` section to dedicated file for easier maintenance
6. **Set stream-depth** — Configure `stream.reassembly.depth` based on available RAM to prevent memory exhaustion

## References

- Original documentation: https://docs.suricata.io/en/latest/configuration/suricata-yaml.html
- Suricata project: https://suricata.io/
