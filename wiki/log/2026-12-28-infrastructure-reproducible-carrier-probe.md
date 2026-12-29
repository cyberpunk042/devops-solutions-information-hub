---
title: "Ground-truth probe 2026-12-28 (hub-evolve) — Lesson: Infrastructure Must Be Reproducible, Not Manual — thesis HOLDS and the hub is its own strongest carrier (every lane-1 refresh is a reproducible git commit + 0-error post-chain); the lesson's own incident carrier (wiki-sync systemd service) is retired history on this box — templates intact in repo, services never installed, host is bare-metal with no /mnt/c"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-28
updated: 2026-12-28
authorship_note: "agent-authored evidence log by unattended evolution agent (lane 1 stale-knowledge refresh support). Read-only probes only: local file reads, git history, systemd unit listing, module --help invocation. No mutation outside this log + the lesson page banner."
sources:
  - id: probe-setup-py-live-2026-12-28
    type: observation
    file: "read-only: tools/setup.py, services/, python3 -m tools.setup --services"
    description: "Live read 2026-12-28 ~22:4x UTC: the lesson's corrective artifact — `python3 -m tools.setup --services` — is intact and functional. The module lists both registered services (wiki-sync, wiki-watcher) from in-repo templates (services/wiki-sync.service.template, services/wiki-watcher.service.template) with the documented deploy/manage/log commands. The mechanism the 2026-04-08 incident corrected INTO still exists exactly as the lesson describes: reproducible service deployment from repository-tracked templates."
  - id: probe-no-manual-drift-2026-12-28
    type: observation
    file: "read-only: systemctl --user list-unit-files, ~/.config/systemd/user/, crontab -l"
    description: "No manual-infrastructure drift found: zero wiki-*/hub units installed in the user systemd manager (the 261 listed units contain no wiki-sync or wiki-watcher), no stray service files in ~/.config/systemd/user/, empty crontab. The templates have never been deployed on ai-workstation — consistent with the sibling 2026-12-28 probes: the host is bare-metal Linux (no /mnt/c, sync Target NOT SET, sync never run), so the WSL-era wiki-sync/wiki-watcher daemons have no carrier here. The lesson's rule ('if it cannot be reproduced by running a command from the repository, it is a bug') has not been violated: all live maintenance runs through repository tooling."
  - id: probe-lesson-as-live-carrier-2026-12-28
    type: observation
    file: "read-only: git log on this hub"
    description: "The lesson's own doctrine is the hub's operating law today: every wiki mutation by the scheduled agent lanes is a dated, descriptive git commit followed by `python3 -m tools.pipeline post` (indexes → manifest → validate → obsidian → lint) behind a 0-error gate — infrastructure-as-code applied to the knowledge system itself. A fresh clone + the post-chain reproduces the entire maintenance surface; nothing about this wiki depends on hand-made state on this box. This is the strongest carrier of the lesson yet — the 'infrastructure' being made reproducible is the wiki pipeline itself."
tags: [evidence-log, ground-truth, iac, reproducibility, systemd, setup-tooling, service-templates, wiki-sync, bare-metal, carrier-probe, read-only, "2026-12-28", evolution-agent]
---

# Ground-truth probe — Infrastructure Must Be Reproducible, Not Manual (2026-12-28)

## Summary

Read-only probe supporting the layered carrier-status banner on
[[infrastructure-must-be-reproducible-not-manual|Infrastructure Must Be Reproducible,
Not Manual]] (`updated: 2026-04-10`, flagged stale by `pipeline evolve --stale`: its
DERIVED-FROM source Infrastructure as Code Patterns moved 2026-12-25). The thesis
**HOLDS** and is now exercised daily by this hub's own lanes. Two concrete-state
findings, both annotated not corrected (adding ≠ discarding):

## Findings (all read-only, 2026-12-28)

1. **The corrective mechanism is intact.** `python3 -m tools.setup --services` lists
   wiki-sync + wiki-watcher from in-repo templates with the documented deploy/manage
   commands — the exact artifact the 2026-04-08 incident created. (Note: the module
   only runs as `python3 -m tools.setup` from the repo root; direct
   `python3 tools/setup.py` fails on the import — pre-existing, out of lane scope.)

2. **The incident's carriers are retired history, not deleted.** No wiki/hub service
   units are installed anywhere on this box (user systemd: 0 matches in 261 units;
   no stray files; empty crontab). The templates remain tracked in the repo, so the
   lesson's litmus test still passes — a fresh clone CAN reproduce them on demand.
   The wiki-sync/wiki-watcher daemons belong to the 2026-04 WSL↔Windows topology
   (bare-metal now, `/mnt/c` absent, sync never run — sibling probes
   [[wiki-maintenance-problem-solved-by-llm-automation|2026-12-28 maintenance probe]]
   and the 2026-12-28 obsidian-infrastructure probe).

3. **No drift found — the rule is unbroken.** Nothing on this hub exists outside
   repository tooling: every maintenance action is a dated git commit + post-chain
   run behind a 0-error validation gate. The lesson's "source of truth is the code,
   not the running system" principle is the hub's own operating law.