---
title: "Synthesis: Suricata 9.0.0-dev IPS/inline setup for Linux"
type: source-synthesis
domain: infrastructure
status: synthesized
confidence: high
maturity: seed
created: 2026-12-04
updated: 2026-12-04
sources:
  - id: suricata-900-dev-ips-inline-linux
    type: documentation
    url: "https://docs.suricata.io/en/latest/ips/setting-up-ipsinline-for-linux.html"
tags:
  - suricata
  - ips
  - inline
  - network-security
  - netfilter
  - af-packet
  - dpdk
  - netmap
  - layer-1
  - suricata-9
layer: 1
---

# Synthesis: Suricata 9.0.0-dev IPS/inline setup for Linux

## Summary

Distills the official Suricata 9.0.0-dev `setting-up-ipsinline-for-linux.html` documentation into the concrete configurations, commands, and trade-offs needed to operate Suricata in inline IPS mode on Linux. Covers three primary methods: **Netfilter** (iptables/nftables with NFQUEUE), **AF_PACKET IPS mode** (Layer 2 bridge), and **DPDK/Netmap** (high-performance Layer 2 appliances). Each method has distinct performance, deployment complexity, and hardware requirements.

> [!info] Source Reference
> | Attribute | Value |
> |-----------|-------|
> | Source | `docs.suricata.io/en/latest/ips/setting-up-ipsinline-for-linux.html` |
> | Suricata version target | 9.0.0-dev (development branch) |
> | Type | documentation (IPS setup guide) |
> | Maintainer | Open Information Security Foundation (OISF) |
> | Built with | Sphinx + Read the Docs theme |
> | Ingested | 2026-05-04 |

## Key Insights

> [!abstract] Netfilter is simplest for Layer 3 inline; AF_PACKET/DPDK/Netmap are required for Layer 2 bridge mode
> The choice of IPS implementation depends on your network position and performance needs. Netfilter (iptables/nftables) works at Layer 3 and requires firewall rules. AF_PACKET, DPDK, and Netmap operate at Layer 2 and act as transparent bridges but require paired interfaces or eBPF for scaling.

1. **Netfilter/NFQUEUE is the easiest to prototype**:
   - No dedicated interfaces required
   - Uses existing Linux firewall tooling
   - Works on any kernel with NFQUEUE support
   - Traffic can be filtered via `iptables`/`nftables` before queuing to Suricata
   - Example: `sudo iptables -I FORWARD -j NFQUEUE`

2. **AF_PACKET IPS mode is a Layer 2 transparent bridge**:
   - No firewall rules needed; Suricata copies packets between paired interfaces
   - MTU must match on both interfaces
   - Requires disabling offloading features (GRO, LRO, TSO)
   - For multi-threaded setups, use eBPF load balancing to avoid fragmentation issues
   - `copy-mode: ips` enforces drop behavior; `copy-mode: tap` acts as IDS only

3. **DPDK/Netmap provide high-performance IPS**:
   - Bypass kernel networking stack entirely
   - Require dedicated NICs and DPDK/Netmap-aware drivers
   - CPU affinity is critical for performance ( dedicate cores per worker thread)
   - Both support host stack mode (Netmap) or native mode (DPDK)

4. **NFQUEUE advanced options for scalability**:
   - Load balancing across multiple queues (`num 3-5`)
   - `fanout`: map packets to queues by CPU ID instead of connection hash
   - `bypass`: allow traffic to flow if no Suricata process is listening (prevents downtime at cost of IPS protection)

5. **Stream inline mode must be enabled**:
   - Set `stream.inline: auto` or `stream.inline: yes` so Suricata actively blocks instead of pass-through

---

## Implementation Details

### Netfilter (iptables/nftables) Configuration

#### Basic Suricata Launch

```bash
sudo suricata -c /etc/suricata/suricata.yaml -q 0
```

Verify NFQ support:

```bash
suricata --build-info
```

#### iptables Rules

- **Gateway (protect downstream hosts)**:
  ```bash
  sudo iptables -I FORWARD -j NFQUEUE
  ```

- **Host (protect local machine)**:
  ```bash
  sudo iptables -I INPUT -j NFQUEUE
  sudo iptables -I OUTPUT -j NFQUEUE
  ```

- **Filter specific traffic**:
  ```bash
  sudo iptables -I INPUT -p tcp --dport 80 -j NFQUEUE
  sudo iptables -I OUTPUT -p tcp --sport 80 -j NFQUEUE
  ```

- **IPv6**:
  Replace `iptables` with `ip6tables`

- **Multiple interfaces**:
  ```bash
  sudo iptables -I FORWARD -i eth0 -o eth1 -j NFQUEUE
  sudo iptables -I FORWARD -i eth1 -o eth0 -j NFQUEUE
  ```

#### nftables Configuration

```bash
nft> add chain filter IPS { type filter hook forward priority 10; }
nft> add rule filter IPS queue
nft> add rule filter IPS iif eth0 oif eth1 queue
nft> add rule filter IPS iif eth1 oif eth0 queue
```

#### NFQUEUE Advanced Options

```bash
nft add rule filter IPS queue num 3-5 options fanout,bypass
# Then launch Suricata:
suricata -q 3 -q 4 -q 5
```

### AF_PACKET IPS Mode Configuration

#### Basic Two-Interface Bridge

```yaml
af-packet:
  - interface: eth0
    threads: 1
    defrag: no
    cluster-type: cluster_flow
    cluster-id: 98
    copy-mode: ips
    copy-iface: eth1
    buffer-size: 64535
  - interface: eth1
    threads: 1
    cluster-id: 97
    defrag: no
    cluster-type: cluster_flow
    copy-mode: ips
    copy-iface: eth0
    buffer-size: 64535
```

#### Multi-threaded with eBPF Load Balancing

```yaml
af-packet:
  - interface: eth0
    threads: 16
    defrag: no
    cluster-type: cluster_ebpf
    ebpf-lb-file: /usr/libexec/suricata/ebpf/lb.bpf
    cluster-id: 98
    copy-mode: ips
    copy-iface: eth1
    buffer-size: 64535
  - interface: eth1
    threads: 16
    cluster-id: 97
    defrag: no
    cluster-type: cluster_ebpf
    ebpf-lb-file: /usr/libexec/suricata/ebpf/lb.bpf
    copy-mode: ips
    copy-iface: eth0
    buffer-size: 64535
```

### DPDK IPS Mode Configuration

```yaml
dpdk:
  eal-params:
    proc-type: primary
  interfaces:
    - interface: 0000:3b:00.1
      threads: 4
      promisc: true
      multicast: true
      checksum-checks: true
      checksum-checks-offload: true
      mempool-size: 262143
      mempool-cache-size: 511
      rx-descriptors: 4096
      tx-descriptors: 4096
      copy-mode: ips
      copy-iface: 0000:3b:00.0
      mtu: 3000
    - interface: 0000:3b:00.0
      threads: 4
      promisc: true
      multicast: true
      checksum-checks: true
      checksum-checks-offload: true
      mempool-size: 262143
      mempool-cache-size: 511
      rx-descriptors: 4096
      tx-descriptors: 4096
      copy-mode: ips
      copy-iface: 0000:3b:00.1
      mtu: 3000

threading:
  set-cpu-affinity: yes
  cpu-affinity:
    management-cpu-set:
      cpu: [0]
    worker-cpu-set:
      cpu: [2,4,6,8,10,12,14,16]
```

### Netmap IPS Mode Configuration

#### Two-Interface Host Stack

```yaml
netmap:
  - interface: enp6s0f0
    threads: auto
    copy-mode: ips
    copy-iface: enp6s0f1
  - interface: enp6s0f1
    threads: auto
    copy-mode: ips
    copy-iface: enp6s0f0
```

#### Single Interface (Host Stack Only)

```yaml
netmap:
  - interface: enp6s0f0
    copy-mode: ips
    copy-iface: enp6s0f0^
  - interface: enp6s0f0^
    copy-mode: ips
    copy-iface: enp6s0f0
```

---

## Relationships

* **Related domain**: `infrastructure`
* **Layer**: 1 (Surface-level configuration and setup)

---

## References

- [[Suricata IPS Mode]]
- [[AF_PACKET capture]]
- [[DPDK]]
- [[Netmap]]
- [[eBPF and XDP]]
- [[NFQUEUE]]
- [[Suricata quickstart guide]] — [[src-2-quickstart-guide-mdash-suricata-900-dev-documentation]]
- [[Suricata configuration (suricata.yaml)]] — [[src-121-suricatayaml-mdash-suricata-900-dev-documentation]]

---

*Synthesized from Suricata 9.0.0-dev documentation, 2026-05-04.*
