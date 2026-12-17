---
title: OISF/suricata
type: source-synthesis
domain: tooling
status: synthesized
confidence: high
created: '2026-05-04'
updated: '2026-12-10'
sources:
  - id: src-oisfsuricata
    type: github-readme
    url: https://github.com/OISF/suricata
    file: raw/articles/oisfsuricata.md
tags:
  - network-security
  - ids
  - ips
  - nsm
  - intrusion-detection
  - openinfosecfoundation
---

# OISF/suricata

Source [[wikilink:src-oisfsuricata.md]]

This note synthesizes the Suricata project documentation from the official GitHub repository. Suricata is a network IDS (Intrusion Detection System), IPS (Intrusion Prevention System), and NSM (Network Security Monitoring) engine developed by the Open Information Security Foundation (OISF) and community.

## Summary

Suricata is a mature, production-grade security engine with extensive QA and contribution processes. The project emphasizes reliability and security by design—since Suricata itself is a security tool, its own stability and resilience are paramount. A compromised IDS/IPS can lead to catastrophic outcomes including network downtime, data exposure, or undetected breaches.

The project's contribution workflow is deliberate:
1. GitHub-CI automated checks run on every pull request
2. Peer review by developers and community
3. Private QA runs (overnight minimum, several hours minimum) that cover:
   - Extensive build tests across OS/compiler/optimization combinations
   - Static analysis with cppcheck, scan-build
   - Runtime analysis with valgrind, AddressSanitizer, LeakSanitizer
   - Regression testing for past bugs
   - Output validation for logging
   - Unix socket testing
   - PCAP-based fuzz testing with ASAN/LSAN
   - Traffic replay testing (IDS/IPS modes)
4. Post-merge Coverity Scan submissions (once per day max)

PRs may be closed without comments if QA fails—this is expected behavior. The project requires a new PR for every change rather than force-pushes to the same PR.

## Key Insights

- **Stakes are high**: Misbehavior can knock networks offline (IPS mode) or leak confidential data (ID mode)
- **QA as acceptance criteria**: Almost all tests serve as acceptance tests; failures require fixes before merge
- **Contributor license agreement**: Required to maintain single-entity ownership (OISF)
- **Severity-based response**: Security issues trigger private releases for CRITICAL and HIGH severity; MODERATE/LOW may be fixed in next public release
- **CVE coordination**: Works with GitHub CNA via Security Advisories; GHSA published ≥2 weeks after public fix
- **Support tiers**: Four levels (Tier 1, Tier 2, Community, Unmaintained) documented publicly

## Relationships

- RELATES TO: [[network-security-monitoring|Network Security Monitoring]]
- RELATES TO: [[ids-ips-engines|IDS/IPS Engines]]
- RELATES TO: [[suricata-yaml-configuration|Suricata YAML Configuration]]

## Backlinks

[[Network Security Monitoring]]
[[IDS/IPS Engines]]
[[Suricata YAML Configuration]]
