---
title: "Quickstart Guide to Suricata IDS/IPS"
aliases:
  - "Synthesis — 2. Quickstart guide — Suricata 9.0.0-dev documentation"
type: source-synthesis
domain: network-security
status: synthesized
confidence: high
maturity: seed
created: 2026-12-18
updated: 2026-12-18
sources:
  - id: 2-quickstart-guide-mdash-suricata-900-dev-documentation
    type: article
    url: https://docs.suricata.io/en/latest/quickstart.html
    file: raw/articles/2-quickstart-guide-mdash-suricata-900-dev-documentation.md
    title: "2. Quickstart guide — Suricata 9.0.0-dev documentation"
    ingested: 2026-05-04
tags:
  - suricata
  - ids
  - ips
  - network-security
  - quickstart
  - intrusion-detection
relationships:
  - verb: complements
    targets:
      - Suricata Configuration
      - Suricata Installation
---

## Summary

A concise, practical guide to getting Suricata IDS/IPS up and running quickly on Ubuntu systems. Covers installation via PPA, basic configuration (HOME_NET, interface), signature management with `suricata-update`, starting the service, testing with sample alerts, and viewing output via fast.log and EVE JSON with jq parsing.

---

## Quickstart Steps

### 1. Installation (Ubuntu)

```bash
sudo apt-get install software-properties-common
sudo add-apt-repository ppa:oisf/suricata-stable
sudo apt update
sudo apt install suricata jq
```

- Uses official OISF PPA for latest stable version
- `jq` recommended for parsing EVE JSON output

### 2. Basic Configuration

Edit `/etc/suricata/suricata.yaml`:

- Set `HOME_NET` to include monitored interface IP and local networks
- Configure `af-packet` interface section with your network interface name

Example interface config:
```yaml
af-packet:
  - interface: enp1s0
    cluster-id: 99
    cluster-type: cluster_flow
    defrag: yes
    tpacket-v3: yes
```

### 3. Signatures

```bash
sudo suricata-update
```

- Fetches ET Open ruleset by default
- Rules installed at `/var/lib/suricata/rules/suricata.rules`

### 4. Running Suricata

```bash
sudo systemctl restart suricata
```

Verify running:
```bash
sudo suricata --build-info
sudo systemctl status suricata
sudo tail /var/log/suricata/suricata.log
```

Expected startup message: "all X packet processing threads, Y management threads initialized, engine started."

### 5. Monitoring Alerts

Fast log (single-line alerts):
```bash
sudo tail -f /var/log/suricata/fast.log
```

Example alert format:
```
[1:2100498:7] GPL ATTACK_RESPONSE id check returned root [**] [Classification: Potentially Bad Traffic] [Priority: 2] {TCP} 217.160.0.187:80 -> 10.0.0.23:41618
```

Test with sample signature (ID 2100498):
```bash
curl http://testmynids.org/uid/index.html
```

### 6. EVE JSON Output

Advanced JSON output for integration with log tools:

```bash
sudo tail -f /var/log/suricata/eve.json | jq 'select(.event_type=="alert")'
sudo tail -f /var/log/suricata/eve.json | jq 'select(.event_type=="stats")'
sudo tail -f /var/log/suricata/eve.json | jq 'select(.event_type=="stats")|.stats.capture.kernel_packets'
```

---

## Key Insights

1. **PPA installation is Ubuntu-optimized**: The guide assumes Ubuntu with OISF PPA; other distributions require source compilation or different package management.

2. **HOME_NET must match your network**: Incorrect `HOME_NET` configuration leads to missed alerts or false positives; the default includes RFC 1918 private networks.

3. **ET Open ruleset is the baseline**: `suricata-update` fetches the free ET Open ruleset; paid rulesets (ET Pro) offer more coverage.

4. **fast.log vs eve.json tradeoff**: fast.log provides quick single-line alerts; eve.json enables structured logging and integration with log pipelines but requires parsing tools like `jq`.

5. **Performance considerations**: The quickstart uses default settings; production deployments need interface-specific tuning (`tpacket-v3`, `cluster-flow`, thread pinning).

6. **Testing requires trigger traffic**: The provided curl test (ID 2100498) generates synthetic alert traffic to verify the setup is working.

---

## Relationships

- **Prerequisite for**: [[Suricata Configuration]] (detailed YAML options)
- **Prerequisite for**: [[Suricata Installation]] (source compilation, other OS installs)
- **Follow-up to**: [[What is Suricata]] (overview, capabilities)
- **Related to**: [[Suricata Rules]] (signature syntax, rules management)
- **Related to**: [[Suricata Performance]] (threading, runmodes, high-throughput setups)

---

## Notes

- This guide focuses on Ubuntu with PPA installation
- Other OS installs require source compilation or different package managers
- The "quickstart" is basic setup — production deployments need performance tuning
- EVE JSON output requires `jq` or similar JSON parser for readable viewing
- The quickstart uses default settings; production requires `suricata.yaml` customization

---

## Action Items for New Users

1. Install via PPA as shown
2. Edit `/etc/suricata/suricata.yaml` to set correct `HOME_NET` and interface
3. Run `suricata-update` to install rules
4. Start/restart Suricata service
5. Monitor `fast.log` for initial alerts
6. Test with provided signature (ID 2100498)

For detailed configuration options, see `Suricata Configuration` chapter. For advanced setups (high throughput, multi-interface, IPS inline), see `Suricata Performance` chapter.

---

## Backlinks

[[src-3-installation-mdash-suricata-900-dev-documentation|Suricata Installation]]
[[src-oisfsuricata|Suricata — Project, QA Process, Security Policy and Library Embedding]]
