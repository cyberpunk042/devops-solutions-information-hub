---
title: "Suricata Installation"
aliases:
  - "Synthesis — 3. Installation — Suricata 9.0.0-dev documentation"
type: source-synthesis
domain: infrastructure
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-18
updated: 2026-12-18
sources:
  - id: 3-installation-mdash-suricata-900-dev-documentation
    type: article
    url: https://docs.suricata.io/en/latest/install.html
    file: raw/articles/3-installation-mdash-suricata-900-dev-documentation.md
    title: "3. Installation — Suricata 9.0.0-dev documentation"
    ingested: 2026-05-04
tags:
  - suricata
  - ids
  - ips
  - installation
  - network-security
  - intrusion-detection
  - build
relationships:
  - verb: COMPLEMENTS
    targets:
      - "[[src-2-quickstart-guide-mdash-suricata-900-dev-documentation|Quickstart Guide to Suricata IDS/IPS]]"
      - "[[src-121-suricatayaml-mdash-suricata-900-dev-documentation|Suricata Configuration]]"
---

## Summary

Official installation guide for Suricata 9.0.0-dev, covering the two main install paths — compiling from source (recommended for control) and distribution binary packages — plus dependency lists for Ubuntu/Debian and RPM-based distros, common `./configure` options, the auto-setup make targets (`install-conf`, `install-rules`, `install-full`), Rust toolchain handling, and pointers to advanced/GIT-based installation guides.

> [!info] Source reference card
> - **Source:** Suricata 9.0.0-dev documentation, chapter 3 (OISF)
> - **URL:** https://docs.suricata.io/en/latest/install.html
> - **Subject:** Installing Suricata from source or binary packages
> - **Example release used in docs:** Suricata 8.0.3 source tarball

## Source vs Binary Install Paths

The docs frame the choice as: binary packages for convenience and package management; **Source** for people familiar with compiling their own software, because it "gives the most control over the Suricata installation." Source tarballs should be verified first (see the docs' "Verifying Suricata Source Distribution Files" chapter).

### Basic source build

```bash
tar xzvf suricata-8.0.3.tar.gz
cd suricata-8.0.3
./configure
make
make install
```

Default install locations with no configure flags:

| Component | Default location |
|-----------|------------------|
| Binary | `/usr/local/bin/` |
| Configuration | `/usr/local/etc/suricata/` |
| Logs/output | `/usr/local/var/log/suricata` |

## Common Configure Options

| Flag | Effect |
|------|--------|
| `--disable-gccmarch-native` | Do not optimize the binary for the build hardware; use for portable binaries or VMs |
| `--prefix=/usr/` | Install binary into `/usr/bin/` instead of `/usr/local/` |
| `--sysconfdir=/etc` | Install configuration into `/etc/suricata/` |
| `--localstatedir=/var` | Log into `/var/log/suricata/` |
| `--enable-geoip` | Enable GeoIP support for detection |
| `--enable-dpdk` | Enable the DPDK packet capture method |

Compilation concurrency: `make -j8` (choose `-j` to suit the build machine). Two install targets beyond plain `make install`:

- `make install` — binary only
- `make install-full` — also installs configuration and rulesets

## Dependencies and Compilation

### Ubuntu/Debian (minimal)

```bash
sudo apt -y install autoconf automake build-essential cargo \
  libjansson-dev libpcap-dev libpcre2-dev libtool \
  libyaml-dev make pkg-config rustc zlib1g-dev
```

### RPM-based (CentOS, AlmaLinux, RockyLinux, Fedora, etc.)

Requires enabling EPEL and a power-tools/CRB repository first:

```bash
sudo dnf -y update
sudo dnf -y install epel-release dnf-plugins-core
# AlmaLinux 8 / RockyLinux 8
sudo dnf config-manager --set-enabled powertools
# AlmaLinux 9 / RockyLinux 9
sudo dnf config-manager --set-enabled crb
# Oracle Linux 8 / 9
sudo dnf config-manager --set-enabled ol8_codeready_builder
sudo dnf config-manager --set-enabled ol9_codeready_builder
```

Then the minimal dependency set:

```bash
sudo dnf install -y dnf-plugins-core epel-release
sudo dnf install -y cargo gcc jansson-devel libpcap-devel \
  libyaml-devel make pcre2-devel zlib-devel
```

### Windows

The docs defer to a separate "Building on Windows" guide.

## Rust Support

> [!warning] Rust toolchain versions
> Rust packages exist in package managers but some distros ship outdated Rust. If the version is insufficient, install Rust from the Rust project directly (rustup), then:
> 1. Install `cbindgen` if missing or too old: `cargo install --force cbindgen`
> 2. Ensure cargo is on `PATH`: `export PATH="~/.cargo/bin:${PATH}"` (persist in `~/.bashrc`)

## Auto-Setup Make Targets

Suricata ships convenience targets that go beyond a plain install:

| Target | What it does |
|--------|--------------|
| `sudo make install-conf` | Regular `make install`, then automatically creates/sets up all necessary directories and `suricata.yaml` |
| `sudo make install-rules` | Regular `make install`, then downloads and sets up the latest Emerging Threats ruleset available for Suricata |
| `sudo make install-full` | Combines `install-conf` + `install-rules` for a ready-to-run, configured and set-up Suricata |

> [!tip] Fastest path to a running Suricata from source
> `./configure && make && sudo make install-full` yields a configured Suricata with a working config file and the latest ET rules — no manual `suricata.yaml` authoring or rule download needed.

## Binary Packages

Suricata is available as binary packages across major distributions, offered as a convenient way to install and manage Suricata without compiling:

- **Ubuntu:** PPA repositories (see the docs' "Ubuntu Package Installation")
- **Debian:** official repositories and backports
- **RPM-based distros:** COPR repositories
- **Other:** Arch Linux and others

For Ubuntu specifically, an "Installation from GIT" guide exists; general GIT/other-OS installation guides live on the OISF redmine wiki (the docs note these "may be somewhat outdated").

## Key Insights

1. **Two install philosophies, one toolchain reality**: binary packages trade control for convenience, while source builds trade build effort for control over configure flags, paths, and enabled features (GeoIP, DPDK). Both are first-class in the docs.
2. **Source builds now require a Rust toolchain**: `cargo`/`rustc` appear in every minimal dependency list, and the docs dedicate a subsection to installing/refreshing Rust (plus `cbindgen`) when distro packages are too old — Rust is a hard build dependency of modern Suricata.
3. **RPM distros need repo enablement before dependencies**: EPEL plus powertools/CRB (or Oracle codeready builder) must be enabled first; the dependency list alone will fail otherwise.
4. **`install-full` is the operational sweet spot from source**: it automates config directories, `suricata.yaml`, and the Emerging Threats ruleset download, producing a ready-to-run deployment.
5. **Portability flag matters for VMs**: `--disable-gccmarch-native` prevents the binary being optimized for the build host's CPU — relevant when the compiled binary will run elsewhere or in a VM.
6. **Path layout is configurable at build time**: `--prefix`, `--sysconfdir`, and `--localstatedir` decide where binaries, config, and logs land; the FHS-style layout (`/usr`, `/etc`, `/var`) is the recommended production arrangement versus the `/usr/local` defaults.

## Relationships

- COMPLEMENTS: [[src-2-quickstart-guide-mdash-suricata-900-dev-documentation|Quickstart Guide to Suricata IDS/IPS]] — the quickstart's PPA install and first-run steps assume an installation like the one documented here
- COMPLEMENTS: [[src-121-suricatayaml-mdash-suricata-900-dev-documentation|Suricata Configuration]] — installation places `suricata.yaml`; configuration governs its contents

## Backlinks

[[src-2-quickstart-guide-mdash-suricata-900-dev-documentation|Quickstart Guide to Suricata IDS/IPS]]
[[Suricata Configuration]]
[[src-232-setting-up-ipsinline-for-linux-mdash-suricata-900-dev-documentation|Suricata IPS/inline Setup for Linux]]
[[src-oisfsuricata|Suricata — Project, QA Process, Security Policy and Library Embedding]]
