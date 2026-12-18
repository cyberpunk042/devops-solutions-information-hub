---
title: "Suricata.yaml Configuration Reference"
aliases:
  - "Synthesis — 12.1. Suricata.yaml — Suricata 9.0.0-dev documentation"
type: source-synthesis
domain: infrastructure
status: synthesized
confidence: high
maturity: seed
created: 2026-12-18
updated: 2026-12-18
sources:
  - id: 121-suricatayaml-mdash-suricata-900-dev-documentation
    type: article
    url: https://docs.suricata.io/en/latest/configuration/suricata-yaml.html
    title: "12.1. Suricata.yaml — Suricata 9.0.0-dev documentation"
    ingested: 2026-05-04
tags:
  - suricata
  - ids
  - ips
  - network-security
  - configuration
  - yaml
  - intrusion-detection
relationships:
  - verb: complements
    targets:
      - Quickstart Guide to Suricata IDS/IPS
      - Suricata Installation
      - Suricata Performance
---

## Summary

Comprehensive reference documentation for `suricata.yaml`, the primary configuration file for Suricata IDS/IPS. Covers all configuration sections from basic engine settings through detection engine, threading/CPU affinity, flow/stream handling, application layer parsers, logging outputs (fast.log, EVE JSON, stats), and advanced options. This synthesis captures the essential configuration options, their purposes, and best practices for production deployments.

---

## Configuration Sections Overview

### 1. Basic Engine Settings (12.1.1–12.1.5)

| Option | Purpose | Default/Example |
|--------|---------|-----------------|
| `max-pending-packets` | Number of packets processed simultaneously (tradeoff: performance vs. memory) | `1024` |
| `runmode` | Engine mode: `autofp` (automatic flow partitioning), `workers` (manual), `custom` | `autofp` |
| `default-packet-size` | Expected maximum packet size (affects memory allocation) | `1514` |
| `run-as` | User/group for dropping privileges after startup | `suri:suri` |
| `pid-file` | Path to PID file when running in daemon mode | `/var/run/suricata.pid` |

### 2. Action Order (12.1.6)

Signature action priority determines which action executes when multiple rules match:

```yaml
action-order:
  - pass       # Stop scanning, log flow details
  - drop       # IPS inline: block packet immediately
  - reject     # IPS inline: send reset/ICMP, block, alert
  - alert      # Log alert, allow packet
```

### 3. Packet Alert Queue (12.1.7)

Controls alerts per packet when rules trigger:

- `packet-alert-max`: Maximum alerts per packet (default: `15`)
- Overflow behavior: Higher-priority rules replace lower-priority ones
- Stats: `detect.alert_queue_overflow` (discarded) and `detect.alerts_suppressed` (noalert rules)

### 4. Configuration Splitting (12.1.8)

Use `!include` for modular configuration:

```yaml
outputs: !include outputs.yaml
```

Or include entire files:

```yaml
include: host_1.yaml
```

Later definitions override included ones.

### 5. Event Outputs (12.1.9)

#### 5.1 Logging Directory
`default-log-dir: /var/log/suricata`

#### 5.2 Stats Configuration
```yaml
stats:
  enabled: yes
  interval: 8  # seconds
  decoder-events: yes
  stream-events: no
```

#### 5.3 Output Types

| Output | Type | Deprecated | Notes |
|--------|------|------------|-------|
| `fast` | Line-based alerts | No | Single-line alerts, fast.log |
| `eve-log` | JSON structured output | No | Main structured output (EVE) |
| `http-log` | HTTP requests | **Yes (8.0)** | Use eve-log http type instead |
| `tls-log` | TLS events | **Yes (8.0)** | Use eve-log tls type instead |
| `syslog` | Syslog forwarding | **Yes (8.0)** | Use eve-log with syslog filetype |
| `pcap-log` | Packet capture | No | Save packets for analysis |
| `alert-debug` | Verbose alerts | No | Detailed alert info, performance hit |

#### 5.4 EVE JSON Output

Key configuration options:

```yaml
eve-log:
  enabled: yes
  filetype: regular  # or syslog, unix_dgram, unix_stream, redis
  filename: eve.json
  threaded: false    # multi-threaded output
  buffer-size: 0     # buffering bytes (0 = no buffer)
  community-id: false
  community-id-seed: 0
  xff:
    enabled: no
    mode: extra-data
    deployment: reverse
    header: X-Forwarded-For
  types:
    - alert
    - dns
    - tls
    - http
    - files
    - stats
    - flow
```

EVE supports many event types: alert, anomaly, dns, tls, http, files, smtp, dnp3, websocket, ftp, rdp, nfs, smb, tftp, ike, dcerpc, krb5, bittorrent, ssh, arp, ntp, snmp, rfb, sip, quic, dhcp, mqtt, http2, pgsql, frame, metadata, stream.

#### 5.5 File-store (File Extraction)

```yaml
file-store:
  version: 2
  enabled: no
  dir: filestore
  force-hash: [sha256]  # SHA256 required for version 2
```

### 6. Detection Engine (12.1.10)

#### 6.1 Inspection Configuration
```yaml
detect:
  profile: medium  # low/medium/high, or custom-values
  custom-values:
    toclient-groups: 3
    toserver-groups: 25
    sgh-mpm-context: auto  # auto/full/single
  inspection-recursion-limit: 3000
  stream-tx-log-limit: 4
  guess-applayer-tx: no
  grouping:
    tcp-priority-ports: [53, 80, 139, 443, 445, 1433, 3306, 3389, 6666, 6667, 8080]
    udp-priority-ports: [53, 135, 5060]
```

#### 6.2 Prefilter Engines
```yaml
detect.prefilter:
  default: mpm  # or auto
```

MPM (Multi-Pattern-Matcher) is the primary prefilter. Use `fast_pattern` keyword in rules.

#### 6.3 Thresholding
```yaml
detect.thresholds:
  hash-size: 16384
  memcap: 16mb
```

#### 6.4 Pattern Matcher
```yaml
mpm-algo: ac  # or hs (Hyperscan for x86_64), ac-ks
```

### 7. Threading & CPU Affinity (12.1.11)

#### 7.1 Thread Modules
- Packet acquisition
- Decode & stream application layer
- Detection
- Outputs

#### 7.2 Basic Threading
```yaml
threading:
  set-cpu-affinity: yes
  autopin: no  # NUMA-aware pinning
  detect-thread-ratio: 1.5  # threads per CPU core
  stack-size: 8MB
```

#### 7.3 CPU Affinity Sets

```yaml
cpu-affinity:
  management-cpu-set:
    cpu: [0]
  receive-cpu-set:
    cpu: [0]
  worker-cpu-set:
    cpu: ["all"]
    mode: "exclusive"  # balanced or exclusive
    prio:
      low: [0]
      medium: ["1-2"]
      high: [3]
      default: "medium"
  verdict-cpu-set:
    cpu: [0]
    prio:
      default: "high"
```

#### 7.4 Interface-Specific Affinity

```yaml
interface-specific-cpu-set:
  - interface: "enp4s0f0"
    cpu: [1, 3, 5, 7, 9]
    mode: "exclusive"
    prio:
      high: ["all"]
      default: "medium"
```

#### 7.5 NUMA-Aware Pinning

Enable `autopin: yes` to automatically use CPUs from the same NUMA node as the network interface (requires `hwloc` dependency).

### 8. IP Defrag (12.1.12)

```yaml
defrag:
  memcap: 32mb
  hash-size: 65536
  trackers: 65535
  max-frags: 65535
  prealloc: yes
  timeout: 60  # seconds
```

### 9. Flow & Stream Handling (12.1.13)

#### 9.1 Flow Settings
```yaml
flow:
  memcap: 33554432  # 32MB
  hash-size: 65536
  prealloc: 10000
  emergency-recovery: 30  # percentage of prealloc flows
```

#### 9.2 Flow Timeouts

```yaml
flow-timeouts:
  default:
    new: 30
    established: 300
  tcp:
    new: 60
    established: 3600
    closed: 120
  udp:
    new: 30
    established: 300
```

#### 9.3 Stream Engine
```yaml
stream:
  memcap: 64mb
  checksum-validation: yes
  prealloc-sessions: 32768
  midstream: false
  midstream-policy: drop-flow
  async-oneside: false
  inline: no  # IPS inline mode
  drop-invalid: yes
  bypass: no
```

### 10. Application Layer Parsers (12.1.15)

```yaml
app-layer:
  protocols:
    ftp: yes
    http:  # libhtp config
    smtp: yes
    ssh: yes
    tls: yes
    dns: yes
    mqtt: yes
    dcerpc: yes
    smb: yes
    modbus: yes
```

### 11. Engine Logging (12.1.16)

```yaml
logging:
  default-log-level: notice
  default-output-filter:
  outputs:
    - file:  # specific file outputs
```

### 12. Packet Acquisition (12.1.17)

Supported capture modes:
- af-packet (Linux)
- DPDK (Data Plane Development Kit)
- Pf-ring
- NFQ (Netfilter Queue)
- IPFW

### 13. Rules (12.1.18)

```yaml
rules:
  - suricata.rules
threshold-file: /etc/suricata/threshold.config
classifications: /etc/suricata/classification.config
rule-vars:  # custom rule variables
host-os-policy:  # OS-specific handling
```

### 14. Advanced Options (12.1.21)

- `stacktrace: no` - Enable stack trace logging

### 15. Configuration Hardening (12.1.22)

- `lua: no` - Disable Lua scripting for security

---

## Key Configuration Patterns

### IDS vs IPS Mode

**IDS (passive monitoring):**
```yaml
stream:
  inline: no
```

**IPS (inline blocking):**
```yaml
stream:
  inline: yes
  drop-invalid: yes
```

### High-Performance Setup

1. Set `max-pending-packets` appropriately for CPU count
2. Use `detect-thread-ratio: 1.5` for oversubscription
3. Enable `autopin: yes` on NUMA systems
4. Use `mpm-algo: hs` (Hyperscan) on x86_64
5. Configure `prealloc` values for flow/stream engines

### Modular Configuration

Split `suricata.yaml` into multiple files:

```yaml
include: /etc/suricata/hosts/primary.yaml
outputs: !include /etc/suricata/outputs.yaml
```

---

## Deprecation Notes

The following output modules are deprecated and will be removed in Suricata 9.0:

- `http-log` — use eve-log http type
- `tls-log` — use eve-log tls type
- `syslog` — use eve-log with `filetype: syslog`

---

## Key Insights

1. **Configuration structure is hierarchical and modular**: The `suricata.yaml` file uses nested YAML sections (e.g., `detect`, `threading`, `app-layer.protocols`), with each section containing sub-options. The `!include` directive enables splitting configuration into multiple files, supporting team collaboration and environment-specific overrides.

2. **IDS vs IPS mode requires stream engine tuning**: In passive IDS mode (`stream.inline: no`), Suricata inspects traffic chunks. In inline IPS mode (`stream.inline: yes`), it uses sliding window inspection and can drop packets. The `drop-invalid` and `bypass` options control behavior for invalid packets and flow exhaustion.

3. **Threading model balances parallelism and locality**: Suricata creates four thread modules (packet acquisition, decode/stream, detection, outputs). CPU affinity settings (`cpu-affinity` with `management-cpu-set`, `receive-cpu-set`, `worker-cpu-set`, `verdict-cpu-set`) allow dedicated cores per module. The `autopin` option (requires `hwloc`) automatically pins worker threads to NUMA-local CPUs for reduced memory latency on multi-socket systems.

4. **MPM prefilter is critical for high-throughput performance**: The Multi-Pattern-Matcher (MPM) stage filters rules before full inspection. Use `mpm-algo: hs` (Hyperscan) on x86_64 for best speed. Rules with the `fast_pattern` keyword guide MPM selection. The `inspection-recursion-limit` and `sgh-mpm-context` options balance memory usage against detection accuracy.

5. **EVE JSON is the primary structured output**: While legacy outputs (fast.log, http-log, tls-log, syslog) exist, EVE (`eve-log`) is the modern, extensible JSON format. It supports many event types (alert, dns, tls, http, files, stats, flow) and integrates with log pipelines (Elasticsearch, Loki, Splunk). The `threaded` and `buffer-size` options help manage throughput under load.

6. **Flow engine memory must be sized for peak connections**: The flow engine tracks all connections (flow = protocol+src_ip+dst_ip+src_port+dst_port). Key settings: `flow.memcap` (total memory), `flow.prealloc` (pre-allocated flows to prevent DoS), and `flow-timeouts` per protocol (shorter timeouts free memory faster). The emergency-recovery threshold determines when aggressive flow pruning begins.

7. **App-layer parser selection affects performance**: Each parser (HTTP, SMTP, TLS, SSH, DNS, etc.) consumes CPU and memory. Disable unused parsers in `app-layer.protocols` to reduce overhead. The `stream.reassembly.depth` controls how much of a stream is reconstructed for inspection—lower values reduce memory but may miss alerts in large transfers.

8. **Profile-based detection tuning**: The `detect.profile` option (`low`, `medium`, `high`) sets default values for group counts and recursion limits. `low` minimizes memory at the cost of speed; `high` maximizes speed at the cost of memory. The `custom-values` section allows fine-tuning of `toclient-groups`, `toserver-groups`, and `sgh-mpm-context` for specific network topologies.

9. **Hot reloading enables rule updates without restart**: Send `SIGUSR2` to the Suricata process or use `suricata-control reload` to reload rules without dropping packets. This is essential for production deployments where rule updates are frequent. The `--pidfile` command-line option forces PID file creation in non-daemon mode.

10. **Configuration validation is mandatory before deployment**: Always run `suricata -c suricata.yaml -T` to test configuration syntax and validate that all referenced files exist. The post-ingestion chain validates wiki pages but does not replace Suricata's own config test.

---

## Relationships

- **Prerequisite for**: [[Quickstart Guide to Suricata IDS/IPS]] — basic setup after understanding config options
- **Complements**: [[Suricata Performance]] — advanced tuning (threading, runmodes)
- **Related to**: [[Suricata Installation]] — config file location and structure
- **Related to**: [[Suricata Rules]] — signature loading and classification

---

## Notes

1. **YAML format**: The configuration file uses YAML 1.1 format; indentation is significant
2. **Validation**: Run `suricata -c suricata.yaml -T` to test configuration syntax
3. **Hot reloading**: Use `suricata-control reload` or send `SIGUSR2` to reload rules without restart
4. **Default config**: The source repository includes `suricata.yaml` as the example configuration
5. **Environment variables**: Use `${VAR}` syntax for variable substitution in some versions

---

## Backlinks

- [[Quickstart Guide to Suricata IDS/IPS]]
- [[Suricata Installation]]
- [[Suricata Rules]]
- [[Suricata Performance]]
