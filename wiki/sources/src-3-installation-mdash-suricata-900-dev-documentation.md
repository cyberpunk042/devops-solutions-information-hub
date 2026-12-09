---
title: "Synthesis: Suricata 9.0.0-dev installation guide"
type: source-synthesis
domain: security
status: synthesized
confidence: high
maturity: seed
created: 2026-12-04
updated: 2026-12-04
sources:
  - id: suricata-900-dev-installation
    type: documentation
    url: "https://docs.suricata.io/en/latest/install.html"
tags:
  - suricata
  - installation
  - ids
  - ips
  - security
  - layer-1
  - network-security
  - suricata-9
layer: 1
---

# Synthesis: Suricata 9.0.0-dev installation guide

## Summary

Distills the official Suricata 9.0.0-dev `install.html` documentation into the concrete commands, dependencies, and auto-setup options needed to install Suricata on various Linux distributions and Windows. This is a Layer-1 instance for root-ghostproxy's M005 Suricata module work — the real `apt`/`dnf`/`cargo` commands, the real `./configure` flags, and the real `make install-*` variants. The canonical reference for the installation path remains `src-suricata-install-quickstart.md`; this page captures the 9.0.0-dev-specific version for precise version alignment.

> [!info] Source Reference
> | Attribute | Value |
> |-----------|-------|
> | Source | `docs.suricata.io/en/latest/install.html` |
> | Suricata version target | 9.0.0-dev (development branch) |
> | Type | documentation (installation guide) |
> | Maintainer | Open Information Security Foundation (OISF) |
> | Built with | Sphinx + Read the Docs theme |
> | Ingested | 2026-05-04 |

## Key Insights

> [!abstract] Canonical installation path: source compilation with configure, then binary packages for convenience
> The official documentation recommends source installation for most control over Suricata, but binary packages offer a convenient alternative for quick setups. Auto-setup scripts (`make install-conf`, `make install-rules`, `make install-full`) streamline configuration and rule deployment.

1. **Source installation gives the most control over Suricata installation** — enables customization of build options, paths, and features.
2. **Binary packages are available on Ubuntu (PPA), Debian (official repos/backports), and RPM-based distros (COPR)** — convenient for quick setups without compiling.
3. **Auto-setup scripts combine installation with configuration and rule deployment** — `make install-full` produces a ready-to-run Suricata.

## Installation Methods

### Source Installation

Installing from source gives the most control over the Suricata installation. The source distribution files should be verified before building (see [[wikilink:31-appendix-Verifying-Suricata-Source-Distribution-Files]]).

Basic steps using Suricata 8.0.3 as an example:

```bash
tar xzvf suricata-8.0.3.tar.gz
cd suricata-8.0.3
./configure
make
make install
```

This installs Suricata into `/usr/local/bin/`, uses default configuration in `/usr/local/etc/suricata/`, and outputs logs to `/usr/local/var/log/suricata`.

#### Common configure options

| Option | Description |
|--------|-------------|
| `--disable-gccmarch-native` | Do not optimize the binary for the hardware it is built on (for portability or VM use) |
| `--prefix=/usr/` | Installs Suricata binary into `/usr/bin/` (default: `/usr/local/`) |
| `--sysconfdir=/etc` | Installs configuration files into `/etc/suricata/` (default: `/usr/local/etc/suricata/`) |
| `--localstatedir=/var` | Sets up logging into `/var/log/suricata/` (default: `/usr/local/var/log/suricata`) |
| `--enable-geoip` | Enables GeoIP support for detection |
| `--enable-dpdk` | Enables DPDK packet capture method |

#### Dependencies and compilation

**Ubuntu/Debian:**

```bash
sudo apt -y install autoconf automake build-essential cargo \
libjansson-dev libpcap-dev libpcre2-dev libtool \
libyaml-dev make pkg-config rustc zlib1g-dev
```

**CentOS, AlmaLinux, RockyLinux, Fedora, etc.:**

```bash
sudo dnf install -y dnf-plugins-core epel-release
sudo dnf install -y cargo gcc jansson-devel libpcap-devel \
libyaml-devel make pcre2-devel zlib-devel
```

**Compilation steps:**

```bash
./configure
make -j8
make install           # install compiled binary
make install-full      # also install configuration and rulesets
```

**Rust support:** Rust packages can be found in package managers, but some distributions don't provide Rust or provide outdated versions. Install directly from Rust project if needed, plus `cbindgen`.

#### Auto-Setup

Suricata provides auto-setup features:

- `./configure && make && sudo make install-conf` — installs and sets up directories and `suricata.yaml`
- `./configure && make && sudo make install-rules` — installs and downloads latest ruleset from Emerging Threats
- `./configure && make && sudo make install-full` — combines both above (ready-to-run installation)

### Binary packages

Suricata is available as binary packages on various distributions for convenient installation without compiling:

- **Ubuntu:** PPA repositories (see [[wikilink:3-2-1-Ubuntu-Package-Installation]])
- **Debian:** Official repositories and backports (see [[wikilink:3-2-2-Debian-Package-Installation]])
- **RPM-based (CentOS, AlmaLinux, RockyLinux, Fedora, etc.):** COPR repositories (see [[wikilink:3-2-3-RPM-Installation]])
- **Other distributions:** See [[wikilink:3-2-4-Other-Package-Installations]] (Arch Linux and others)

### Advanced Installation

For Ubuntu, follow [[wikilink:Installation-from-GIT]]. Other installation guides for installing from GIT and for other operating systems are available at [[wikilink:https://redmine.openinfosecfoundation.org/projects/suricata/wiki/Suricata_Installation]] (note: some may be outdated).

## See also

- [[wikilink:Suricata]]
- [[wikilink:Security]]
- [[wikilink:IDS]]
- [[wikilink:IPS]]
- [[wikilink:src-2-quickstart-guide-mdash-suricata-900-dev-documentation]]
- [[wikilink:src-232-setting-up-ipsinline-for-linux-mdash-suricata-900-dev-documentation]]

## Relationships

| Relationship | Target |
|--------------|--------|
| source | [[wikilink:src-2-quickstart-guide-mdash-suricata-900-dev-documentation]] |
| source | [[wikilink:src-232-setting-up-ipsinline-for-linux-mdash-suricata-900-dev-documentation]] |

---

*Ingested from Suricata 9.0.0-dev documentation, 2026-05-04*
