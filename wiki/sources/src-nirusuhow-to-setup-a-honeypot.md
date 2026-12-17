---
title: "How to Setup a TLS-Compatible Honeypot"
type: source-synthesis
domain: security
status: synthesized
confidence: medium
maturity: seed
created: 2026-12-10
updated: 2026-12-10
sources:
  - id: nirusuhow-to-setup-a-honeypot
    type: article
    url: "https://github.com/Nirusu/how-to-setup-a-honeypot"
    ingested: 2026-05-04
tags:
  - honeypot
  - tls
  - network-security
  - ids
  - surveillance
---

# Synthesis: How to Setup a TLS-Compatible Honeypot

## Summary

This guide documents a production-grade honeypot architecture using two-server infrastructure: a Gateway Server (Ubuntu 20.04) that handles traffic routing and TLS interception via PolarProxy, and a Proxmox VE server that hosts multiple isolated VMs. Each VM is assigned a dedicated external IP address via VLAN tagging (VLAN 2-255), with traffic routing controlled by iptables DNAT/SNAT rules. The setup supports both unencrypted services and TLS-terminated services, with decrypted TLS traffic captured for analysis by Suricata IDS and the ELK stack (Elasticsearch, Logstash, Kibana, Filebeat, Packetbeat). The architecture enables large-scale network monitoring with per-VM isolation, TLS decryption, packet capture (PCAP), and behavioral tracking using Falco, Auditbeat, Filebeat, and Metricbeat.

> [!info] Source Reference
> | Attribute | Value |
> |-----------|-------|
> | Source | How to Setup a TLS-compatible Honeypot — Nirusu |
> | Type | article |
> | URL | https://github.com/Nirusu/how-to-setup-a-honeypot |
> | Date | Ingested 2026-05-04 |
> | Key claim | Two-server architecture with VLAN-tagged VM isolation and PolarProxy TLS interception |

## Key Insights

### Infrastructure Architecture

- **Two-server design**: Gateway Server (Ubuntu 20.04, external-facing) + Proxmox Server (internal-only, VM host)
- **VLAN-per-VM model**: Each VM assigned a unique VLAN tag (2-255) and corresponding /30 subnet for isolation
- **Subnet flexibility**: While the guide uses a /24 subnet (e.g., 198.51.100.0/24), smaller subnets or multiple independent IPs can be used by adjusting the Netplan configuration
- **Proxmox network reconfiguration**: Requires creating a VLAN-aware Linux Bridge (vmbr1) and per-VLAN interfaces (vmbr1.x) to support per-VM VLAN tagging

### Traffic Routing Rules

#### Non-TLS VMs:
```bash
sudo iptables -t nat -A PREROUTING -d 198.51.100.XX/32 -j DNAT --to-destination 192.168.XX.2
sudo iptables -t nat -A POSTROUTING -s 192.168.XX.2/32 -j SNAT --to-source 198.51.100.XX
sudo iptables -A FORWARD -s 192.168.XX.2 -o enp4s0f0 -j ACCEPT
sudo iptables -A FORWARD -d 192.168.XX.2 -m conntrack --ctstate ESTABLISHED,RELATED -j ACCEPT
sudo iptables -A FORWARD -d 192.168.XX.2 -p tcp --dport YY -m iprange ! --src-range 192.168.0.0-192.168.255.255 -j ACCEPT
```

#### TLS VMs (PolarProxy termination):
```bash
sudo iptables -t nat -A PREROUTING -d 198.51.100.XX/32 -j DNAT -p tcp --to-destination 192.168.XX.2 ! --dport YY
sudo iptables -t nat -A PREROUTING -d 198.51.100.XX/32 -j DNAT --to-destination 192.168.XX.2 ! -p tcp
```

- `XX` = VLAN tag / 100 (e.g., VLAN 150 → 192.168.150.2)
- `YY` = TLS port to intercept (e.g., 443)
- `ZZ` = internal service port (PolarProxy connects to)

### PolarProxy TLS Interception

Two operation modes:

- **Termination Proxy**: PolarProxy terminates TLS, decrypts traffic, then re-encrypts with its own certificate before forwarding to VM. Use when VM service doesn't support TLS or accepts unencrypted connections.

- **Reverse Proxy**: PolarProxy terminates TLS and forwards decrypted traffic directly to VM's existing TLS service. Requires providing PolarProxy with the VM's actual certificate in .p12 format.

PolarProxy can run concurrently with TShark packet capture, with TShark filters to exclude redundant encrypted traffic on the TLS port.

### IDS and SIEM Integration

- **Suricata**: Monitors both unencrypted traffic (on VLAN interface) and decrypted TLS traffic (via polarproxytls dummy interface). Uses Suricata EVE JSON logs.

- **ELK Stack**:
  - **Elasticsearch**: Centralized storage for logs, metrics, and events
  - **Packetbeat**: Network traffic analysis (gateway-facing interface only)
  - **Filebeat**: Collects Suricata EVE logs and Falco JSON logs
  - **Logstash**: Optional—sends Suricata alerts to Slack channel
  - **Kibana**: Visualization dashboards (separate spaces for gateway vs. VM data)

- **Falco**: Runtime security monitoring using Linux kernel audit rules. Outputs to JSON for Filebeat ingestion.

- **Auditbeat, Metricbeat**: System integrity and performance monitoring, respectively. Use API keys with least-privilege permissions.

### Security Hardening

- **VM isolation**: iptables rules prevent VM-to-VM traffic and Docker network access from compromised VMs
- **API key rotation**: All Beats services use restricted API keys; admin credentials only used for initial index creation
- **Loopback restrictions**: Elasticsearch/Packetbeat access limited to trusted subnets
- **PCAP filtering**: TShark captures can exclude Beats-to-Elasticsearch traffic to reduce PCAP bloat

## Deep Analysis

### VLAN Networking Design

The VLAN-per-VM approach leverages 802.1q tagging for logical isolation:
- Each VM's VLAN is a /30 subnet (2 usable IPs: .1 for Gateway, .2 for VM)
- Gateway Server's Netplan defines static IPs for each external IP and VLAN interfaces
- Proxmox network reconfiguration creates a VLAN-aware bridge (vmbr1) and per-VLAN interfaces
- Traffic enters via enp4s0f0 (internet), gets routed to vmbr1.VLAN via NAT, then to VM

This design avoids the need for dedicated physical interfaces per VM while maintaining network separation.

### TLS Decryption Flow

1. External TLS traffic arrives at Gateway Server on port YY
2. iptables rule prevents direct forwarding to VM, sending traffic to PolarProxy
3. PolarProxy terminates TLS, decrypts payload, forwards to VM's internal IP:ZZ
4. VM response returns via reverse path
5. PolarProxy re-encrypts with its certificate (or forwards decrypted if reverse mode)
6. TShark captures decrypted traffic on polarproxytls dummy interface

This allows analysis of encrypted traffic without modifying VM configurations.

### ELK Deployment Strategy

Gateway Machine:
- Elasticsearch/Kibana run in Docker
- Packetbeat and Filebeat run natively
- API keys created with minimal permissions (view_index_metadata, create_doc)

VMs:
- All Beats run natively, configured to send to internal Gateway IP:9200
- Filebeat configured to read Falco JSON logs from /var/log/falco/falco.json
- Auditbeat configured with custom audit rules for file integrity and process monitoring

The separation ensures compromised VMs cannot directly access Elasticsearch (traffic must pass through Gateway), reducing blast radius.

### Performance Considerations

- **Packet buffer sizing**: TShark `-B 256` (256MB capture buffer), ring buffer `-b filesize:1000000` (1GB rotated)
- **Ring buffer rotation**: Prevents PCAP files from growing unbounded during long captures
- **Suricata buffer size**: `buffer-size: 131072` (128MB) per interface in af-packet mode
- **Packetbeat ring buffer**: `buffer_size_mb: 150` (150MB)

These settings prevent packet loss during high-traffic periods while keeping memory usage bounded.

## Open Questions

- How does this architecture scale beyond 255 VMs (VLAN limit)? Are there documented extensions using VXLAN or geneve for larger deployments?

- What is the empirical overhead of PolarProxy TLS interception on high-traffic services (e.g., 1000+ RPS)? Are there benchmarks comparing termination vs. reverse proxy mode performance?

- Has the dual-interface approach (one interface for packet capture, one for encrypted traffic) been tested with multi-GPU Suricata setups? Does the polarproxytls dummy interface introduce bottlenecks at scale?

- Are there real-world cases where this setup detected a sophisticated attack that evaded traditional perimeter IDS? What specific rules or patterns were most effective?

## Relationships

- [[SEC-001]] — Honeypot design patterns and attack attribution
- [[SEC-002]] — TLS interception architectures for security monitoring
- [[NET-010]] — VLAN-based network isolation techniques
- [[SEC-003]] — Suricata configuration and rule tuning
- [[SEC-004]] — ELK stack deployment for security logs
- [[SEC-005]] — Falco runtime security monitoring
- [[SEC-006]] — API key management for Beats services
