---
title: "Finding — Bash Multi-line For-Loop Variable Expansion Failure (Unreproduced)"
aliases:
  - "Bash Multiline For-Loop Variable Expansion Failure"
  - "Bash Variable Expansion Not Reproduced"
  - "Sed-I Multiline Loop Issue"
type: note
domain: ai-agents
status: active
confidence: medium
created: 2026-05-05
updated: 2026-12-14
sources:
  - id: 2026-05-05-bash-multiline-for-loop-variable-expansion-finding-not-reproduced
    type: note
    file: raw/notes/2026-05-05-bash-multiline-for-loop-variable-expansion-finding-not-reproduced.md
    description: "Operator log documenting a failed bash multi-line for-loop with backslash continuations where $f variable expansion failed with 'No such file or directory'."
    ingested: 2026-05-05
tags:
  - bash
  - multiline-for-loop
  - variable-expansion
  - sed-i
  - transient
  - agent-tooling
  - 2026-05-05
---

## Summary

A bash multi-line for-loop with backslash continuations failed to expand `$f` in the loop body, causing `sed: $f: No such file or directory` on the first iteration and terminating the loop. The issue was NOT reproducible in controlled tests, suggesting a transient harness or command-encoding edge case. The operator's directive: **register and find the source** — do not work around bugs by writing `/tmp/<script>.sh`.

# Finding — Bash Multi-line For-Loop Variable Expansion Failure (Unreproduced)

## What Was Observed

While renaming `## Cross-references` → `## Relationships` across 15 lesson files using a multi-line bash for-loop:

```bash
for f in \
  wiki/lessons/.../file1.md \
  wiki/lessons/.../file2.md \
  ...
  wiki/lessons/.../file15.md ; do
    if [ -f "$f" ]; then
      sed -i 's/^## Cross-references$/## Relationships/' "$f"
      echo "renamed: $f"
    fi
done
```

**Result**: `sed: $f: No such file or directory` printed ONCE, exit code 1. Loop terminated after first iteration. The `$f` variable was passed literally to `sed` instead of being expanded.

## Operator Framing

Operator correction: *"okay but things like this you register and find the source and we fix.. we dont just work around"*

The agent's reflex was to write a `/tmp/<script>.sh` and `bash <script>.sh` (a workaround). Operator's correction: **don't work around — register and find the source**.

## Investigation Performed

| Test | Result |
|------|--------|
| Simple 3-element multi-line for-loop with `\` continuations + body using `$f` | Works |
| Same 3 lesson paths from failing command, just `if -f` test | Works |
| All 15 lesson paths from failing command, just `if -f` test | Works |
| Read of pre-bash.sh hook (/opt) — only checks truncation pipes, no command mutation | Source ruled out |
| Read of malware-block.sh (/root) — DENY/ASK logic but no command mutation | Source ruled out |
| Cwd verification — `/opt/devops-solutions-information-hub` was correct | Source ruled out |

The exact original failing form (with `sed -i` in the body) was NOT re-tried with destructive intent because the rename had already succeeded via the workaround.

## Hypotheses (Unverified)

1. **Harness command-encoding edge case**: When the multi-line bash command + `sed -i` body crossed some serialization threshold, `$f` may have been double-escaped or stripped. Would only repro at original send-time, not on isolated retest.

2. **Transient bash subshell state**: A previous tool call left `$f` defined in the parent shell as empty or malformed string, and the for-loop unset failed silently. Bash session state persists between Bash tool calls in this harness.

3. **First-iteration race / pipe failure on stdin**: `sed -i` sometimes has issues if stdin is closed or already consumed; first iteration getting bad-fd → looks like `$f` not expanding.

## Why This Matters

The agent's reflex was workaround. Per operator directive: **register and find the source**. The workaround (writing `/tmp/<script>.sh`) succeeds but masks the underlying bug. If the bug is in the harness or hook layer, every future agent run hits it again.

## Action Taken

1. **Registered** in this finding (this file).
2. **Source not reproduced** despite controlled retests. Awaits next occurrence with full context.
3. **On next occurrence**: Capture the failing command's exact characters (including any invisible chars), the parent-shell state (`set | head`), and the hook outputs (`cat /root/.claude/hooks/malware-deny.log + /opt/.../.claude/hooks/ logs`).
4. **Lesson distillation**: The meta-pattern (agent reaches for workaround when source is non-obvious) is captured in:
   - `verbal-acknowledgment-is-not-a-fix-bug-fix-requires-structural-artefact.md` (workarounds are not structural fixes)
   - `agent-bug-fix-flow-must-be-mechanical-log-analyze-identify-fix-verify-confirm.md` (the sequence forbids skipping FIX-AT-SOURCE)

## Relationships

- **DERIVED FROM** [[2026-04-08-user-directive-continuous-evolution-loop]] — Continuous evolution requires finding sources, not working around
- **RELATES TO** [[verbal-acknowledgment-is-not-a-fix]] — Workarounds are verbal-acknowledgment-equivalents; they make symptoms go away without fixing the source
- **RELATES TO** [[agent-bug-fix-flow]] — The agent-bug-fix-flow's IDENTIFY step is "list source files to fix" — workaround skips this
- **ENABLES** [[transient-harness-bugs]] — This finding establishes a baseline for identifying transient command-encoding bugs in the harness

## Backlinks

[[2026-04-08-user-directive-continuous-evolution-loop]]
[[verbal-acknowledgment-is-not-a-fix]]
[[agent-bug-fix-flow]]
[[transient-harness-bugs]]
[[bash]]
[[agent-tooling]]

## Source Notes

**High confidence**:
- The exact failing command form (multi-line for-loop with backslash continuations)
- The error message (`sed: $f: No such file or directory`)
- The investigation steps performed (tests 1-6)
- The operator's directive: "register and find the source"

**Medium confidence** (authors' interpretation):
- "Harness command-encoding edge case" — plausible but not proven
- "Transient bash subshell state" — inferred from session persistence behavior

**Low confidence** (missing details):
- Exact file paths in the failing loop (15 lesson paths, not specified)
- Exact content of the rename operation (context suggests cross-references → relationships)
- Parent-shell state at time of failure (would require capturing `set` output)

The source is a raw operational log, not a polished report. Confidence is high for factual events (what the command was, what error occurred) and medium for interpretations (why it failed).

Confidence: **High** for Layer 1 synthesis (command, error, investigation). **Medium** for deeper insights (hypotheses, root cause).
