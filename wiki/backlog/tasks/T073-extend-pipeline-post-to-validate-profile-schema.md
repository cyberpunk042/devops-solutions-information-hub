---
title: "T073 — Extend pipeline post to validate Profile schema"
type: task
domain: backlog
status: draft
priority: P1
task_type: task
current_stage: implement
readiness: 90
progress: 75
stages_completed: [document, design, implement]
artifacts:
  - tools/validate.py
  - tools/pipeline.py
  - wiki/log/2026-12-30-t073-profile-validator-integration.md
estimate: M
epic: "E024"
module: "E024-M002"
depends_on:
  - T071
depends_on_note: "T071 schema (wiki/config/assistant-profile-schema.yaml) authored 2026-12-23"
confidence: high
created: 2026-12-30
updated: "2026-12-30"
sources:
  - id: e024-m002-module
    type: wiki
    file: wiki/backlog/modules/e024-m002-per-project-assistant-profile-pattern-and-schema.md
    description: "Parent module E024-M002 — task delivers validator integration via pipeline post"
  - id: profile-schema-v1
    type: wiki
    file: wiki/config/assistant-profile-schema.yaml
    description: "T071 schema (v1, draft) — validator gates are data-driven from this file"
  - id: t075-revalidation-2026-12-29
    type: wiki
    file: wiki/log/2026-12-29-t075-profile-revalidation.md
    description: "Prior manual gate run whose verdicts (CR/PS/RGP PASS, CK v3 FAIL×4) the automated validator independently reproduces"
  - id: t073-verification-log
    type: wiki
    file: wiki/log/2026-12-30-t073-profile-validator-integration.md
    description: "Verification run log — live post-chain evidence"
tags: [task, "T073", e024, per-project-assistant, profile-schema, validator, pipeline-post, "2026-12-30", "draft"]
---

# T073 — Extend pipeline post to validate Profile schema

## Summary

Wire deployable Assistant Profile validation (`wiki/config/assistant-profile-schema.yaml`
against `.assistant/*.yaml`) into `python3 -m tools.pipeline post`, so the hub's
standing quality gate enforces the T071 six-section schema contract on every run
instead of relying on ad-hoc manual gate scripts. The validator is data-driven
from the schema file (no duplicated field lists), skips derivative artifacts
(`*.cron.yaml`), and — while the schema is `status: draft` — reports gate
failures as WARNINGS, never post-chain errors, because the schema's own
versioning policy makes promotion operator-territory ("Migration across major
versions is a human-reviewed operation (never automated auto-mutation of
Profiles)"; schema promotion is likewise an operator call). Known drift is
therefore surfaced, not enforced-blocking, until the operator promotes the
schema.

> [!note] **2026-12-30 layered update (evolution-agent, unattended, lane 3
> backlog advancement)** — Implemented and verified live.
> **`tools/validate.py`**: new `validate_assistant_profile()` +
> `validate_assistant_profiles()` enforcing five data-driven gates —
> schema-parse, required top-level fields (`profile_version`,
> `profile_name`, `project`, `owner`), all six required sections, every
> section-level required subfield, and the forbidden vendor-lock field
> (`runtime_targets` et al., per the sacrosanct 2026-05-09 turn-4 operator
> correction). **`tools/pipeline.py`**: `run_validate` now also validates
> `.assistant/*.yaml` Profiles (skipping `*.cron.yaml` derivative schedule
> artifacts) and folds their results into the same errors/warnings tally the
> post chain reports. **Live verification (system python3; host has no
> `.venv`):** first automated post run reproduced the 2026-12-23/29 manual
> gate verdicts exactly — continuous-research v3 / pipeline-synthesis v3 /
> root-ghostproxy-rollout v4 clean (0 warnings); circular-knowledge v3 the
> same four required-subfield misses the manual runs found
> (`action_surface.escalation_triggers`, `model_routing.preferences`,
> `model_routing.cost_ceilings`, `success_criteria.observable_outcomes`) —
> with post chain PASS 0 validation errors (1490 pages). Evidence log:
> [[2026-12-30-t073-profile-validator-integration|T073 verification run log]].
> CK v3 remediation remains a human-reviewed v3→v4 migration per the schema's
> versioning policy — the validator surfaces it every post run; it does not
> auto-mutate. Task status stays `draft` (promotion is operator-territory);
> `progress: 75` reflects implement-done / operator-review-of-schema-pending.

## Done When

- [x] `pipeline post` validates `.assistant/*.yaml` Profiles against `wiki/config/assistant-profile-schema.yaml` (2026-12-30 — `run_validate` folds profile results into the post-chain tally)
- [x] Validator is schema-driven (gates read from the schema file; no duplicated field lists) (2026-12-30)
- [x] Known-drift policy honored: while schema is `draft`, gate misses are warnings, post chain stays PASS (2026-12-30 — post chain PASS 0 validation errors with CK v3 drift surfaced as 4 warnings)
- [x] Automated verdicts match the manual 2026-12-23/29 gate runs (CR/PS/RGP PASS, CK v3 FAIL×4) (2026-12-30 — independent reproduction, evidence log)
- [x] Derivative artifacts (`*.cron.yaml`) correctly excluded (2026-12-30)
- [ ] Schema promoted out of `draft` and drift gates flipped to blocking — operator-territory; cannot be ticked unattended
- [ ] CK v3→v4 remediation migration — human-reviewed per schema versioning policy; operator call

## Procedure

```bash
cd /home/jfortin/devops-solutions-information-hub

# Standalone validator probe (no post chain needed)
python3 - <<'EOF'
from pathlib import Path
from tools.validate import validate_assistant_profiles
from tools.common import load_config
sp = Path("wiki/config/assistant-profile-schema.yaml")
for r in validate_assistant_profiles(Path("."), sp, schema=load_config(sp)):
    print(r["file"], "E:", len(r["errors"]), "W:", len(r["warnings"]))
EOF

# Full gate via the post chain
python3 -m tools.pipeline post   # profile warnings appear in the validate step
```

## Rollback

Revert the two tool edits (both purely additive):

```bash
git checkout HEAD~1 -- tools/validate.py tools/pipeline.py   # or revert the T073 commit
```

No wiki content, schema content, or live Profile was mutated by this task.

## Relationships

- PART OF: [[e024-m002-per-project-assistant-profile-pattern-and-schema|E024-M002 — Profile Pattern + Schema]]
- PART OF: [[e024-per-project-assistant-configurations-to-capture-programmatic-credit-and-enable-ecosystem-spawn|E024 — Per-Project Assistant Configurations]]
- DEPENDS ON: [[T071-author-per-project-assistant-profile-schema-formal-definition|T071 — Profile Schema Formal Definition]]
- ENABLES: [[[[T075-author-assistant-profile-canonical-example|T075 — Canonical Profile Example]] (gate drift now machine-detected every run)]]
- DEMONSTRATES BY: [[2026-12-30-t073-profile-validator-integration|2026-12-30 verification run log]]
- RELATES TO: [[T072-author-profile-template|T072 — Profile Template]]
- RELATES TO: [[per-project-assistant-profile-pattern-tailored-config-to-spawn-ecosystem-runtimes|Pattern — Per-Project Assistant Profile]]

## Backlinks

[[E024-M002 — Profile Pattern + Schema]]
[[E024 — Per-Project Assistant Configurations]]
[[T071 — Profile Schema Formal Definition]]
[[T075 — Canonical Profile Example]]
[[2026-12-30 verification run log]]
[[T072 — Profile Template]]
[[per-project-assistant-profile-pattern-tailored-config-to-spawn-ecosystem-runtimes|Pattern — Per-Project Assistant Profile]]
