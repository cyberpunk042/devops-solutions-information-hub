---
title: "BitNet-70B Aspirational-Status Confirmation (2026-12-28)"
type: note
domain: ai-models
status: active
confidence: high
created: 2026-12-28
updated: 2026-12-28
sources:
  - id: hf-api-bitnet-70b-search
    type: web
    file: https://huggingface.co/api/models?search=bitnet%2070b
    title: HF API — bitnet 70b search results
    ingested: 2026-12-28
  - id: hf-api-bitnet-120b-search
    type: web
    file: https://huggingface.co/api/models?search=bitnet%20120b
    title: HF API — bitnet 120b search results
    ingested: 2026-12-28
  - id: github-api-microsoft-bitnet
    type: web
    file: https://api.github.com/repos/microsoft/BitNet
    title: GitHub API — microsoft/BitNet repo metadata
    ingested: 2026-12-28
tags: [model-catalog, registry-hygiene, bitnet, hub-evolve, aspirational]
---

## Summary

Hub-evolve lane-5 registry-hygiene confirmation pass, 2026-12-28: verified via HF-API
direct search and GitHub-API metadata probe that **`bitnet-70b`** and
**`bitnet-70b-132k-context`** remain aspirational — no true BitNet b1.58 architecture
repo exists at 70B or 120B scale upstream.

## Evidence (HF API + GitHub API, direct, system python3/curl, 2026-12-28)

### HF API search — 'bitnet 70b' and 'bitnet 120b'

- Search `bitnet 70b` returns one hit: `andreclaudino/CodeLlama-70b-Instruct-bitnet`
  (sha `ab896bf6e5ba97ce5c821f2afafeb1ccdcea00ac`, 151 dl, 0 likes, created
  2024-11-14). Config: `LlamaForCausalLM` — a CodeLlama with a bitnet-style tag,
  **NOT** a BitNet b1.58 ternary artifact. Does not satisfy the entry.
- Search `bitnet 120b` returns zero hits.
- No 70B or 120B BitNet architecture repo exists on HF as of 2026-12-28.

### GitHub API — microsoft/BitNet upstream status

- Repo `microsoft/BitNet` active: 43,088 stars (fetched 2026-12-28 13:01 UTC).
- Last push 2026-07-27T05:52:06Z — active development but no 70B or 120B release
  shipped as of this probe.
- The canonical released BitNet remains `microsoft/bitnet-b1.58-2B-4T` (2B params,
  850M non-embedding), verified live on 2026-12-26 (sha 04c3b9ad).

### Affected entries

- `bitnet-70b` (models.yaml line 94): status aspirational — confirmed.
- `bitnet-70b-132k-context` (models.yaml line 225): status aspirational — inherits
  the same caveat (no long-context 70B BitNet artifact upstream).

Both entries annotated with dated banner + search evidence in `models.yaml` and
`wiki/config/model-catalog/VERIFICATION-LOG.md` (2026-12-28 fifth pass).

Status remains aspirational. Promotion stays with human review per lane rules.

Method: HF-API direct search + raw metadata probes, GitHub-API repo metadata, system
python3/curl, no venv, 2026-12-28.