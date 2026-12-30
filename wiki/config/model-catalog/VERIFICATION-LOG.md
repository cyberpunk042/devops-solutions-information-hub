# Model catalog — verification log

Records what has been checked against reality (Hugging Face) and what remains,
so `status` is always traceable to a source, never asserted from memory. Method:
Hugging Face MCP `hub_repo_details` / `hub_repo_search` (outbound HF is gated
behind the proxy, so this is an operator-approved step, not autonomous).

## 2026-07-02 — first pass

**Confirmed REAL** (source + `status: real` set from live HF lookup):

| catalog id | HF repo | note |
|---|---|---|
| microsoft-bitnet-b158-2b | `microsoft/bitnet-b1.58-2B-4T` | added — the canonical released BitNet (850M, arxiv 2504.12285) |
| 1bitllm-bitnet-b158-large | `1bitLLM/bitnet_b1_58-large` | 729M |
| falcon3-10b-158bit-prequantized | `tiiuae/Falcon3-10B-Instruct-1.58bit` | 3181M |
| falcon-e-3b | `tiiuae/Falcon-E-3B-Instruct` | BitNet edge; reported 864M despite "3B" name |
| spectra-trilm-3.9b | `SpectraSuite/TriLM_3.9B_Unpacked` | 3992M ternary |
| openthinking-7b | `open-thoughts/OpenThinker-7B` | real name **OpenThinker**; Qwen2.5-7B finetune — **not ternary** (corrected) |
| hyenadna | `LongSafari/hyenadna-medium-450k-seqlen-hf` | genomics |
| evo-arc-institute | `arcinstitute/evo2_7b` | Arc Institute; `togethercomputer/evo-1-131k-base` is the earlier release |
| esmfold | `facebook/esmfold_v1` | protein folding |
| bge-m3 | `BAAI/bge-m3` | embedding (already sourced) |
| starcoder2-3b | `bigcode/starcoder2-3b` | code (already sourced) |

**Marked ASPIRATIONAL** (evidence-based — looked, not found):
- `bitnet-70b`, `bitnet-70b-132k-context` — no public 70B/120B BitNet on HF;
  the real BitNet is the 2B above. Kept as targets.

**Explicitly left UNVERIFIED** (a lookup refuted the guess):
- `qwen25-coder-72b-158` — `Qwen/Qwen2.5-Coder-72B-Instruct` returned
  *not found* (the real Qwen2.5-Coder line tops out at 32B). Do not mark real.

## Next sweep — candidate targets

The remaining 42 unverified split into two buckets a future approved pass should
resolve differently:

1. **Real base, ternary variant is a quantization target** — verify the BASE
   exists, then treat the `-ternary` entry as "quantize this base":
   `phi-3-mini-ternary` / `security-phi-3-mini` (→ `microsoft/Phi-3-mini-*`),
   `codellama-ternary-34b` (→ `codellama/CodeLlama-34b-*`),
   `deepseek-r1-ternary-8b` (→ `deepseek-ai/DeepSeek-R1-Distill-Llama-8B`),
   `qwen25-32b-trit-uniform` (→ `Qwen/Qwen2.5-32B`),
   `llama3-8b-ternary` (→ `meta-llama/Llama-3.1-8B`),
   `mistral-large-ternary-80b` (→ `mistralai/Mistral-Large-*`),
   `gemma-4-litert-2b` (→ current Gemma), `deepseek-v3-ternary`.
2. **Coined / internal names** — likely `aspirational`; a HF search returning
   nothing is the evidence to set it (e.g. `hive-gate-7b`, `hackerlm-tiny-3b`,
   `nexus-spec-1.1b`, `prism-ml-ternary-bonsai-70b`, `trm-*`, `logic-loop-8b`,
   `tiny-ternary-ui-3b`, `ternalm3-*`, `rlm-code-reasoner-8b`, …).
3. **Research tools, not HF-loadable models** — `rosettafold-all-atom`,
   `alphafold3`, `openfold`, `warp-lang` exist as code/libraries, not HF model
   repos; record their real home (GitHub/DeepMind/NVIDIA) rather than an HF id.

Rule: only ever move a model to `real` with a confirmed `source`, or to
`aspirational` after a lookup finds nothing. Absent a check, it stays
`unverified`.

## 2026-07-02 — second pass (base models for bucket 1)

Verified the real BASE models behind the `-ternary` quantization targets and
recorded each via a new `base_model` field. The variant itself stays
`unverified` (the quantized artifact isn't a published repo), but is now
**actionable** — you know exactly what to quantize.

| catalog id | verified base (HF) | base params |
|---|---|---|
| phi-3-mini-ternary, security-phi-3-mini | `microsoft/Phi-3-mini-4k-instruct` | 3821M |
| codellama-ternary-34b | `codellama/CodeLlama-34b-Instruct-hf` | 33744M |
| deepseek-r1-ternary-8b | `deepseek-ai/DeepSeek-R1-Distill-Llama-8B` | 8030M |
| qwen25-32b-trit-uniform | `Qwen/Qwen2.5-32B` | 32764M |
| llama3-8b-ternary | `meta-llama/Llama-3.1-8B` | 8030M (gated) |
| mistral-large-ternary-80b | `mistralai/Mistral-Large-Instruct-2411` | **122610M (123B, not 80B — size corrected)** |

Fleet now: 11 real · 2 aspirational · 42 unverified (**7 of the unverified are
base-backed** — real upstream known, quant is the only open step).

**Still open (bucket 2 — likely aspirational, need a HF search to confirm
absence):** `hive-gate-7b`, `hackerlm-tiny-3b`, `nexus-spec-1.1b`,
`prism-ml-ternary-bonsai-70b`, `trm-logic-validator-2b`, `trm-recursive-reasoner`,
`logic-loop-8b`, `tiny-ternary-ui-3b`, `ternalm3-15b-instruct`, `ternlm-3-8b-instruct`,
`rlm-code-reasoner-8b`, `thinking-machines-interaction-1b`, `document-ternary-3b`,
`recursive-ref-validator-2b`, `bitnet-math-expert-30b`, `linux-kernel-tiny-1.5b`,
`llama-ternary-context-1b`, `bash-tiny-coder-1b`, `flex-prompt-tiny-1b`,
`owasp-ternary-3b`, `ternarylm-132m`, `nexus-spec-1.1b`, `zihan-wang-coe`,
`xinyuan-t-moe-8x7b`, `qwen-coder-ternary`, `llama-3-tiny-3b`, `mistral-tiny-3b`,
`mistral-2b-ternary`, `llama-3-thought-8b`, `gemma-4-litert-2b`, `deepseek-v3-ternary`,
`qwen25-coder-72b-158`.

**Bucket 3 (not HF-loadable models):** `rosettafold-all-atom`, `alphafold3`,
`openfold` (GitHub/DeepMind code), `warp-lang` (NVIDIA Python lib) — record their
real home, not an HF id.

## 2026-07-02 — third pass (more bucket-1 bases)

Six more `-ternary` entries base-backed to confirmed-real upstreams:

| catalog id | verified base (HF) | note |
|---|---|---|
| deepseek-v3-ternary | `deepseek-ai/DeepSeek-V3` | 685B MoE |
| qwen-coder-ternary | `Qwen/Qwen2.5-Coder-14B-Instruct` (+1.5B inline) | both coder sizes real |
| llama-3-tiny-3b | `meta-llama/Llama-3.2-3B-Instruct` | 3213M, gated |
| gemma-4-litert-2b | `google/gemma-3-4b-it` | **"Gemma 4" doesn't exist — latest is Gemma 3; no Gemma-3 2B (Gemma-2-2B was the 2B). Name misremembered.** |
| mistral-tiny-3b | `mistralai/Ministral-8B-Instruct-2410` | Ministral-3B is API-only; 8B is the open small Mistral |
| qwen25-coder-72b-158 → **aspirational** | base `Qwen/Qwen2.5-Coder-32B-Instruct` | **no 72B Qwen coder exists — 32B is the largest real** |

Fleet now: **11 real · 3 aspirational · 41 unverified**, of which **13 are
base-backed**. Bucket 2 remaining is the clearly-coined names
(`hive-gate-7b`, `hackerlm-tiny-3b`, `prism-ml-ternary-bonsai-70b`, `nexus-spec-1.1b`,
`trm-*`, `logic-loop-8b`, `tiny-ternary-ui-3b`, `ternalm3-*`, `ternlm-3-*`,
`rlm-code-reasoner-8b`, `thinking-machines-interaction-1b`, `document-ternary-3b`,
`recursive-ref-validator-2b`, `bitnet-math-expert-30b`, `linux-kernel-tiny-1.5b`,
`llama-ternary-context-1b`, `bash-tiny-coder-1b`, `flex-prompt-tiny-1b`,
`owasp-ternary-3b`, `ternarylm-132m`, `zihan-wang-coe`, `xinyuan-t-moe-8x7b`,
`llama-3-thought-8b`, `mistral-2b-ternary`) — these need a HF *search* to confirm
absence before flipping to `aspirational`.

## 2026-07-02 — fourth pass (bucket 2, search-to-refute)

Searched HF for the distinctive coined names. Method: `hub_repo_search`;
`No repositories found` (or no near-name match) = evidence of absence → flip to
`aspirational`.

**One REAL find:** `prism-ml/Ternary-Bonsai` is a genuine, active HF line —
`prism-ml/Ternary-Bonsai-{1.7B,4B,8B}-unpacked` + gguf + mlx-2bit (Qwen3-based,
ternary/1.58-bit) — but the **largest is 8B, not 70B**. `prism-ml-ternary-bonsai-70b`
→ `aspirational` for the 70B size, `base_model: prism-ml/Ternary-Bonsai-8B-unpacked`.

**Searched → not found → flipped to `aspirational`:** `trm-recursive-reasoner`,
`trm-logic-validator-2b`, `ternarylm-132m`, `hackerlm-tiny-3b`,
`xinyuan-t-moe-8x7b`, `bitnet-math-expert-30b`, `hive-gate-7b`, `nexus-spec-1.1b`,
`tiny-ternary-ui-3b`, `zihan-wang-coe`, `thinking-machines-interaction-1b`,
`ternlm-3-8b-instruct`, `ternalm3-15b-instruct`, `llama-3-thought-8b`.

**Still `unverified` (coined specialist tinies, not yet each searched by name):**
`rlm-code-reasoner-8b`, `document-ternary-3b`, `recursive-ref-validator-2b`,
`linux-kernel-tiny-1.5b`, `llama-ternary-context-1b`, `bash-tiny-coder-1b`,
`flex-prompt-tiny-1b`, `owasp-ternary-3b`, `logic-loop-8b`, `mistral-2b-ternary`
(a generic "ternary UI code specialist tiny" search returned nothing; kept
`unverified` rather than asserted, pending a per-name search).

Fleet: **11 real · 18 aspirational · 26 unverified · 14 base-backed.**

## 2026-07-02 — fifth pass (bucket 3 + last specialists)

- `owasp-ternary-3b`, `linux-kernel-tiny-1.5b` — searched, not found → `aspirational`.
- **Bucket 3 (research tools, confirmed NOT on HF as model repos):**
  `rosettafold-all-atom` (Baker Lab), `alphafold3` (DeepMind), `openfold`
  (AQ Laboratory), `warp-lang` (NVIDIA `github.com/NVIDIA/warp`) — all real tools,
  GitHub/DeepMind-distributed, not HF models. Annotated as such; `esmfold`
  remains the HF-loadable protein option. Kept `unverified` on the HF axis
  (their GitHub homes weren't verifiable from here — proxy blocks non-HF); record
  exact homes when web access allows.

Fleet: **11 real · 20 aspirational · 24 unverified · 14 base-backed.**

## 2026-07-02 — sixth pass (last specialist tinies) — VERIFICATION COMPLETE

Searched the final 8 per-name; all returned nothing → `aspirational`:
`rlm-code-reasoner-8b`, `recursive-ref-validator-2b`, `logic-loop-8b`,
`bash-tiny-coder-1b`, `document-ternary-3b`, `llama-ternary-context-1b`,
`flex-prompt-tiny-1b`, `mistral-2b-ternary`.

**Every one of the 55 models is now reasoned about.** Final fleet:
**11 real · 28 aspirational · 16 unverified · 14 base-backed.**

The 16 `unverified` are NOT "unchecked" — they are:
- **12 base-backed** — real upstream confirmed (see passes 2–3); the ternary
  *quantized artifact* itself isn't a published repo, so the variant stays
  `unverified` while `base_model` records exactly what to quantize.
- **4 real research tools not on HF** — `rosettafold-all-atom`, `alphafold3`,
  `openfold`, `warp-lang`; real (Baker Lab / DeepMind / AQ Lab / NVIDIA),
  GitHub-distributed, confirmed absent from HF. Unverified on the HF axis only.

Every `real` / `aspirational` / `base_model` value traces to a dated 2026-07-02
HF check recorded in this log. P4 satisfied: nothing asserted, everything gated.

## 2026-12-21 — seventh pass (frontier tier: qwen4 + qwen flash next)

Registry refresh against the operator's quality verdict of 2026-12-21
(verbatim: "its the qwen flash next and qwen4 and bonsai 2.5 that are good").
Bonsai 2.5 was added the same day (`prism-ml-ternary-bonsai-2.5-27b`); this
pass adds the other two GOOD models, each verified live via the HF API
(`https://huggingface.co/api/models/<repo>`, fetched 2026-12-21) and
cross-checked against the live sovereign-os `models/catalog.yaml`:

| catalog id | HF repo (live-verified) | sha / notes |
|---|---|---|
| `qwen4-35b-a3b-nvfp4` | `nvidia/Qwen4-35B-A3B-NVFP4` | sha 00b1f612, apache-2.0, Qwen4MoeForConditionalGeneration; base `Qwen/Qwen4-35B-A3B` live. Sovereign-os: verified-real, ACTIVE oracle candidate (qwen4-nvfp4-dual-candidate, 512K on RTX PRO 6000, isolated vLLM nightly; tool + 120K retrieval checks passed 2026-12-18) |
| `qwen4-35b-a3b-gguf` | `unsloth/Qwen4-35B-A3B-GGUF` | apache-2.0; sovereign-os ships Q8_0 (oracle) + UD-Q4_K_XL (logic, 128K llama.cpp). Engram shards required; 1M context = native capacity |
| `qwen38-flash-next-gsq-rco-iq3-s` | `ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF` | sha ed59f920, apache-2.0 tag, multimodal; mixed IQ3_S GSQ-RCO (~3.5 bpw, int4 coarse category). Sovereign-os: operator-must-confirm; qwen38-flash-next-256k profile readiness: ready (2026-10-06 qualification, documented limits) |

Also this pass:
- `KNOWN_QUANT` in `tools/model_catalog.py` extended with `int4` + `nvfp4`
  (advisory enum) so these frontier quants do not warn — the catalog schema
  itself says "the catalog is extensible".
- `bge-m3` notes annotated with the 2026-12-21 serving reality (4090 eGPU
  gpu-embed :8084, paired with bge-reranker-v2-m3 on gpu-rerank :8085); the
  entry's `tiers: [cpu]` is kept — tier edits are routing decisions, not
  facts to assert here.

Serving-tier models the operator judged BAD (gpt-oss-120b,
Nemotron-3-Nano-Omni-30B) were deliberately NOT added as recommendations;
they are recorded on
`wiki/domains/ai-models/reference-sovereign-os-current-model-profile-2026-12.md`.

## 2026-12-21 — eighth pass (close-out: research tools' exact homes + full-fleet re-verify)

Closes the one loose end left by the 2026-07-02 passes (bucket 3: "record exact
homes when web access allows") and re-verifies the whole `real` fleet. Web
access is available again this run (GitHub API via web_fetch/curl; HF API
direct). All checks 2026-12-21 (UTC ~03:20):

**Exact GitHub homes recorded in `models.yaml` notes (bucket-3 tools):**

| catalog id | home (live-verified, stars) | note |
|---|---|---|
| `rosettafold-all-atom` | `baker-laboratory/RoseTTAFold-All-Atom` (825) | the earlier 2026-12-21 morning check searched `RosettaCommons` and 404'd — wrong org; the repo lives under `baker-laboratory` |
| `alphafold3` | `google-deepmind/alphafold3` (8,903) | distinct from older `google-deepmind/alphafold` (also live, HTTP 200) |
| `openfold` | `aqlaboratory/openfold` (3,468) | successor `aqlaboratory/openfold-3` (952) also live |
| `warp-lang` | `NVIDIA/warp` (7,482) | unchanged; re-verified |

**One referential correction:**

| catalog id | was | now | evidence |
|---|---|---|---|
| `esmfold` | `facebook/esmfold_v1` | `biohub/esmfold_v1` | HF API 307-redirects `facebook/esmfold_v1` → `biohub/esmfold_v1` (sha 75a3841e); source updated to the canonical id |

**Full-fleet re-verify (all `real` entries with an HF source):** every one
returned HTTP 200 / valid JSON on `https://huggingface.co/api/models/<repo>`
this run — bitnet-b1.58-2B-4T, bitnet_b1_58-large, Falcon3-10B-1.58bit,
Falcon-E-3B, TriLM_3.9B_Unpacked, OpenThinker-7B, evo2_7b, hyenadna-medium,
esmfold_v1 (→biohub), starcoder2-3b, bge-m3, Ternary-Bonsai-2.5-27B-GGUF,
Qwen3.8-27B, Ternary-Bonsai-8B-unpacked (base-backed), DeepSeek-V3,
Qwen2.5-32B, DeepSeek-R1-Distill-Llama-8B, CodeLlama-34b-Instruct-hf,
gemma-3-4b-it (gated: manual), Llama-3.1-8B / Llama-3.2-3B-Instruct (gated:
manual), Ministral-8B-Instruct-2410, Mistral-Large-Instruct-2411, Phi-3-mini-4k-instruct,
Qwen2.5-Coder-14B-Instruct, Qwen4-35B-A3B-NVFP4, Qwen4-35B-A3B-GGUF,
Qwen3.8-Flash-Next-GSQ-RCO-GGUF. Nothing moved to `real`/`aspirational` this
pass — statuses are unchanged; this pass only recorded the bucket-3 homes,
corrected the esmfold org move, and re-proved the rest. `validate_model_catalog`:
PASS (referential integrity clean), fleet unchanged at 19 real · 28
aspirational · 12 unverified (18 base-backed).

## 2026-12-22 — ninth pass (Gemma-4 reality check; HF API live)

One correction this run, HF API direct (all fetched 2026-12-22 ~05:30 UTC):

| catalog id | was | now | evidence |
|---|---|---|---|
| `gemma-4-litert-2b` | base `google/gemma-3-4b-it` (notes: "Gemma 4 does not exist") | base `litert-community/gemma-4-E2B-it-litert-lm` | The 2026-12-21 "Gemma-4 does not exist" verdict is now **superseded**: `google/gemma-4-E2B-it` is live on HF (apache-2.0, ~2.39M downloads) and `litert-community/gemma-4-E2B-it-litert-lm` is the real LiteRT-LM artifact (apache-2.0, ~2.11M downloads). The catalog entry's base now points at the actual on-device Gemma-4 artifact instead of a nearest-real stand-in. Status kept `unverified` (the catalog entry describes an orchestration target, not the upstream repo itself) — promotion stays with human review per lane rules. |

Also re-checked live on HF this run (all HTTP 200, no status changes needed):
`Qwen/Qwen2.5-Coder-1.5B-Instruct`, `Qwen/Qwen3-0.6B`, `Qwen/Qwen3-1.7B`,
`microsoft/Phi-4-mini-instruct`, `microsoft/Phi-3-mini-4k-instruct`,
`google/gemma-3n-E2B-it`, `litert-community/Gemma3-1B-IT`,
`deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B`,
`deepseek-ai/DeepSeek-R1-Distill-Llama-8B`, `Qwen/Qwen2.5-32B`,
`meta-llama/Llama-3.1-8B`, `mistralai/Mistral-Large-Instruct-2411`,
`codellama/CodeLlama-34b-Instruct-hf`. Note: `mistralai/Ministral-3B-Instruct-2410`
returned HTTP 401 (gated/private) — consistent with the existing note that
Ministral-3B is not openly downloadable; the 8B base remains the anchor.
Fleet unchanged: 19 real · 28 aspirational · 12 unverified (18 base-backed).
`validate_model_catalog`: PASS. `pipeline post`: PASS, 0 validation errors.

## 2026-12-22 — tenth pass (gpt-oss family cataloged; HF API live)

Registry-hygiene addition this run (all four repos fetched via HF API direct,
2026-12-22 ~21:30 UTC; shas + licenses captured in each entry's notes):

| catalog id | HF repo | evidence |
|---|---|---|
| `gpt-oss-120b` | `openai/gpt-oss-120b` (sha b5c939de) | apache-2.0, arxiv 2508.10925, ~1.58M downloads; 117B-A5.1B MoE, native MXFP4, fits one 80GB GPU |
| `gpt-oss-20b` | `openai/gpt-oss-20b` (sha 6cee5e81) | apache-2.0, arxiv 2508.10925, ~5.03M downloads; 21B-A3.6B MoE, native MXFP4, ~16GB VRAM |
| `gpt-oss-safeguard-120b` | `openai/gpt-oss-safeguard-120b` (sha 3c739118) | apache-2.0, base_model:finetune:openai/gpt-oss-120b, ~22K downloads, released 2025-09-18; safety-reasoning finetune, bring-your-own-policy |
| `gpt-oss-safeguard-20b` | `openai/gpt-oss-safeguard-20b` (sha 8a11e17b) | apache-2.0, base_model:finetune:openai/gpt-oss-20b, ~51K downloads, released 2025-09-18; fits 16GB VRAM |

Gap closure: the gpt-oss line was already synthesized in the vault
(`src-gpt-oss-openai-open-weight-moe`, 2026-04-17) and named in the prime-rl
synthesis, but never entered in `models.yaml`. All four are `real` with
confirmed sources (the lane rule for promotion-to-real is a confirmed source,
not maturity-tier promotion — the maturity field is untouched). No ternary/
BitNet gpt-oss quant found on HF this pass (searched "gpt-oss" top-100 results);
the fleet stays ternary-heavy and gpt-oss entries are `native` MXFP4.
Also searched: no new official OpenAI gpt-oss repos beyond these four as of
2026-12-22.

Fleet now: 64 models · **24 real · 28 aspirational · 12 unverified** (20
base-backed). `validate_model_catalog`: PASS (referential integrity clean).
Narrative page `reference-local-model-routing-catalog` counts re-synced to
match. `pipeline post`: see run commit.

## 2026-12-23 — eleventh pass (HF API direct; Bonsai-27B drift repair)

Registry-hygiene run. All checks via HF API direct (no MCP needed this time;
`https://huggingface.co/api/models/<repo>` reachable from this host), 2026-12-23
~02:00 UTC.

**Drift repaired — `prism-ml-ternary-bonsai-70b` → `prism-ml-ternary-bonsai-27b`
(aspirational → real):** the entry described a 70B Bonsai that has never existed,
while the real 27B Bonsai 2 line shipped 2026-09-16. HF-API verified:
`prism-ml/Ternary-Bonsai-2-27B-gguf` (sha 839bd570, apache-2.0,
base_model:quantized:Qwen/Qwen3.8-27B, ~1.10M downloads, created 2026-09-16,
last-modified 2026-11-04). All 44 prism-ml Bonsai repos searched — no 70B/larger
exists; the aspirational 70B was superseded by reality, so the entry was
renamed/repointed (ids are join keys; `groups.yaml` merge pool + `profiles.yaml`
default-coding updated in the same change; `validate_model_catalog` PASS).
Historical note preserved in the entry's notes field (adding ≠ discarding).
Related real siblings confirmed: `prism-ml/Bonsai-27B-gguf` (Qwen3.6-27B base,
2026-07-04, ~126K downloads) and `Ternary-Bonsai-2.5-27B-GGUF` (sha 28a7093c
re-confirmed, ~2.03M downloads).

**Referential repair — `gemma-4-litert-2b`:** `source: null` → the live repo
`litert-community/gemma-4-E2B-it-litert-lm` (sha c6a1202a, apache-2.0,
~2.12M downloads). Status left `unverified` (orchestration-target entry;
promotion stays with human review per lane rules).

**Re-verified live, no change needed (HTTP 200):** all 24 previously-`real`
entries' source repos (bge-m3 5617a9f6, bge-reranker-v2-m3 953dc6f6,
bitnet-b1.58-2B-4T 04c3b9ad, TriLM_3.9B_Unpacked 90dbbd12, evo2_7b bda0089f,
hyenadna 42dedd4d, esmfold_v1 75a3841e, OpenThinker-7B 4ba9dee9,
bitnet_b1_58-large 85d04719, Falcon3-10B 4b61e887, Falcon-E-3B deeb1e55,
starcoder2-3b 733247c5, Qwen4-NVFP4 00b1f612, Qwen4-GGUF 3260a77d,
Flash-Next-GSQ-RCO-GGUF c3e6af47, gpt-oss ×4 shas unchanged). All 11 remaining
unverified entries' `base_model` repos confirmed live (200). GitHub-distributed
research tools (RoseTTAFold-All-Atom, AlphaFold3, OpenFold, Warp) keep
`source: null` by design — verified non-HF in prior passes.

Fleet now: 64 models · **25 real · 27 aspirational · 12 unverified** (11 of the
12 unverified are base-backed; gemma-4-litert-2b is now source-backed too).
`validate_model_catalog`: PASS. Sovereign-os ground truth spot-check same run:
`/etc/sovereign-os/active-runtime-profile` still `qwen4-nvfp4-dual-candidate`;
gateway :8081-:8085 still BitNet/Qwen4-GGUF/Qwen4-NVFP4/BGE-m3/bge-reranker;
Bonsai 2.5 vault copy resident, still not serving; old Ternary-Bonsai-27B-dspark
59 GB dir still on disk (retirement queued, not executed).

## 2026-12-23 — twelfth pass (Bonsai-2 small sizes + Feather-3B added; Ministral-3B staleness repaired)

Registry-hygiene run. All checks via HF API direct (`https://huggingface.co/api/models/<repo>`),
2026-12-23 ~09:20 UTC.

**Additions — 4 new `real` entries** (all HF-API verified this pass, shas +
licenses captured in each entry's notes):

| catalog id | HF repo | evidence |
|---|---|---|
| `prism-ml-ternary-bonsai-2-2b` | `prism-ml/Ternary-Bonsai-2-2B-gguf` | sha a6032a50, apache-2.0, base Qwen/Qwen3.5-2B, ~2.79M downloads, created 2026-09-23; PQ2_0/PTQ1_0/Q2_0 flavors |
| `prism-ml-ternary-bonsai-2-4b` | `prism-ml/Ternary-Bonsai-2-4B-gguf` | sha 50ebba61, apache-2.0, base Qwen/Qwen3.5-4B, ~859K downloads; incl. DFlash2 + MTP + mmproj files |
| `prism-ml-ternary-bonsai-2-9b` | `prism-ml/Ternary-Bonsai-2-9B-gguf` | sha 82265ccc, apache-2.0, base Qwen/Qwen3.5-9B, ~2.81M downloads; PQ2_0-MTP-Q8_0 + DFlash2-Q8_0 |
| `feather-3b-ternary` | `TobiasLogic/Feather-3B-Ternary` | sha a05679e4, apache-2.0, base Nanbeige/Nanbeige4.3-3B, ~413 downloads, created 2026-12-15; ternary GGUF + hand-written CUDA kernels |

Context: the eleventh pass searched all 44 prism-ml Bonsai repos looking for a
70B entry — the full ternary size ladder (2B/4B/8B/9B/27B) was visible there,
and the small sizes had never entered the catalog. They are now in. No
groups.yaml/profiles.yaml membership changes (additive entries only; wiring
into tiers is a human/next-pass decision).

**Staleness repaired — `mistral-tiny-3b` notes:** the standing claim "Ministral-3B
is API-only (not openly downloadable)" (and the 2026-12-22 pass's HTTP 401 on
`mistralai/Ministral-3B-Instruct-2410`) is **superseded by reality**:
`mistralai/Ministral-3-3B-Instruct-2512` is live on HF — apache-2.0, ungated,
~85.5K downloads, created 2025-10-31, last-modified 2026-11-24 — with
`-GGUF` (~93.4K), `-BF16` (~43.9K), `-ONNX` (~1.4K), and
`-3B-Reasoning-2512` siblings. The entry keeps `status: unverified` and its
8B base anchor (adding ≠ discarding — the old note is retained inline with a
dated supersession banner); the 2512 line is the openly downloadable ~3B
Mistral the old note said did not exist. No ternary Ministral-3 quant found on
HF this pass (searched "Ministral" + "ternary 3B").

Fleet now: 68 models · **29 real · 27 aspirational · 12 unverified** (11 base-
backed unverified unchanged). `validate_model_catalog`: see run commit.

## 2026-12-24 — thirteenth pass (frontier-adjacent code/Qwen line added; registry synced to sovereign-os reality)

Registry-hygiene run. Checks via HF API direct (`https://huggingface.co/api/models/<repo>`),
2026-12-24 ~12:30 UTC, plus live ground truth: `/etc/sovereign-os/active-runtime-profile`,
gateway `/v1/models` :8081-:8085, `~/sovereign-os/models/catalog.yaml`, `/mnt/vault/models/`.

**Gap found:** the sovereign-os catalog + vault carry several 2026 real models the hub
registry never entered — the Qwen3.6/3.8/3-Coder-Next frontier-adjacent line. The active
profile is unchanged (`qwen4-nvfp4-dual-candidate`; :8082 gpu-logic Qwen4 GGUF 128K,
:8083 gpu-oracle Qwen4-35B-A3B-NVFP4 512K vLLM, :8081 BitNet i2_s, :8085 bge-reranker;
:8084 silent), so those models remain qualification candidates, not serving.

**Additions — 6 new `real` entries** (HF-API verified this pass; shas/licenses in each
entry's notes):

| catalog id | HF repo | evidence |
|---|---|---|
| `qwen38-27b-gguf` | `ggml-org/Qwen3.8-27B-GGUF` | sha 04022f64, apache-2.0, ~1.22M dl; sovereign-os Q4_K_M (logic) + Q8_0 (oracle) candidates; vault copies resident |
| `qwen3-coder-30b-a3b-instruct` | `Qwen/Qwen3-Coder-30B-A3B-Instruct` | sha b2cff646, apache-2.0, ~1.48M dl; sovereign-os id Qwen3-Coder-32B-Instruct (verified-real, R212); vault resident |
| `qwen3-coder-next-gguf` | `Qwen/Qwen3-Coder-Next-GGUF` | sha b82fb738, apache-2.0, ~70K dl; sovereign-os Qwen3-Coder-Next-Q6_K oracle candidate; vault resident |
| `qwen36-27b-line` | `Qwen/Qwen3.6-27B` (+`-FP8`, `ggml-org/Qwen3.6-27B-GGUF`) | shas 1cda14dd / a56219b8 / 2a220fd6, all apache-2.0; sovereign-os dual-agent-autocomplete trio (2026-09-11), all verified-real |
| `deepseek-r1-distill-llama-70b-gguf-q4` | `unsloth/DeepSeek-R1-Distill-Llama-70B-GGUF` | sha 732dd974, license:llama3.3, ~57K dl; sovereign-os FP16+Q4_K_M; vault resident |
| `qwythos-9b-claude-mythos-5-1m-gguf` | `empero-ai/Qwythos-9B-Claude-Mythos-5-1M-GGUF` | NOT HF-API re-verified this pass — `status: real` rests on the sovereign-os catalog hf_repo_id + resident vault copy; `confidence: medium` until a live HF check lands |

Schema note: the registry's `KNOWN_QUANT` has no `fp8` slot (validator advisory);
`qwen36-27b-line` uses `fp16` as the coarsest full-precision category with the
BF16/FP8 spread documented in its notes. Adding `fp8`/`bf16` to the validator is a
schema decision left to a later pass/human.

No groups.yaml/profiles.yaml membership changes (additive entries only; wiring into
tiers is a human/next-pass decision).

Fleet now: 74 models · **35 real · 27 aspirational · 12 unverified**. `validate_model_catalog`: PASS, referential integrity clean, 0 warnings.

---

## 2026-12-24 ~13:55 UTC — 14th verification pass: qwythos-9b HF-API check closes the 13th pass's open item

hub-evolve run. The 13th pass (same day) added `qwythos-9b-claude-mythos-5-1m-gguf`
at `confidence: medium` because the live HF-API check had not been run. This pass
runs it:

- `web_fetch https://huggingface.co/api/models/empero-ai/Qwythos-9B-Claude-Mythos-5-1M-GGUF`
  → HTTP 200, repo live: sha `5cebd89dd078b033c26988248740ddadf40f2fbd`,
  `license:apache-2.0`, downloads **174,738**, likes **2,990**, lastModified
  **2026-07-14**. Tags confirm the family claims: `base_model:empero-ai/Qwythos-9B-Claude-Mythos-5-1M`,
  `qwen3.5`, `1M-context`, `multimodal`/`vision`, `function-calling`, `gguf`/`llama.cpp`.
- Read-only cross-check `~/sovereign-os/models/catalog.yaml` lines 707-763:
  ids `Qwythos-9B-Claude-Mythos-5-1M` (logic, transformers, bf16) + `-GGUF`
  (llama.cpp, Q4_K_M, ~7 GiB floor), both `status=operator-must-confirm`
  trial candidates (operator addition 2026-07-24).

**Change:** `qwythos-9b-claude-mythos-5-1m-gguf` notes replaced with the dated
HF-API evidence line (adding ≠ discarding — the prior "NOT re-verified" note is
superseded, not deleted from history: this log entry records both states) and
`confidence: medium → high`. `status` stays `real`; the open item is now only the
operator's trial decision (`operator-must-confirm` in sovereign-os), not repo
existence.

No other entries touched. Fleet unchanged: 74 models · 35 real · 27 aspirational ·
12 unverified. `validate_model_catalog`: PASS, referential integrity clean.

## 2026-12-25 — hub-evolve registry hygiene: two verified-real additions

Ground truth probed first (rule 6): `~/sovereign-os/models/catalog.yaml`,
`/mnt/vault/models/` listing, gateway `/v1/models` :8081-:8085, active profile
`qwen4-nvfp4-dual-candidate`. Two sovereign-os catalog entries with resident
vault copies were absent from the hub registry:

| catalog id | HF repo | evidence |
|---|---|---|
| `smollm2-1.7b-instruct` | `HuggingFaceTB/SmolLM2-1.7B-Instruct` | HF-API verified: sha `31b70e2e`, apache-2.0, ~225K downloads / 782 likes, lastModified 2025-04-21. Sovereign-os catalog: verified-real, pulse tier, engine `custom` (gatewayd pure-Rust safetensors decoder), operator addition 2026-08-01 — "THE MODEL THIS BOX IS ACTUALLY SERVING". Vault copy resident `/mnt/vault/models/smollm2-1.7b-instruct`. |
| `nemotron-3-nano-omni-30b-reasoning-nvfp4` | `nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-NVFP4` | HF-API verified: sha `16993199`, license:other, ~42.8K downloads / 208 likes, lastModified 2026-08-24, NemotronH_Nano_Omni_Reasoning_V3, ModelOpt NVFP4 of the live BF16 base. Sovereign-os catalog: oracle tier, verified-real, §1g operator paste 2026-05-18. Vault copy resident. **Operator caveat carried in the entry:** verdict 2026-12-21 "gpt-oss-120b and Nemotron-3-Nano-Omni-30B are BAD" — `real` records upstream existence, not a serving recommendation. |

Fleet now: 76 models · **37 real · 27 aspirational · 12 unverified**.
`validate_model_catalog`: PASS, referential integrity clean.
`model-catalog.generated.json` re-exported. No groups/profiles touched
(both additions are standalone; profile bindings stay empty — routing
selection is operator territory).

## 2026-12-25 (second pass, ~14:40 UTC) — hub-evolve: base-backed unverified sweep (HF-API, live)

Rule-5/6 verification of the base-backed `unverified` bucket using live HF-API
probes (`https://huggingface.co/api/models/...` + `?search=`), system python3,
no venv. Every base behind a `-ternary`/`-1.58` quantization target was
re-confirmed live today (shas recorded in the entry notes; adding ≠ discarding —
prior dated notes preserved). Key findings:

**Real ternary artifacts found for two targets (status unchanged — promotion
stays with human review per lane rules; recorded as dated evidence in notes):**

| target | real HF artifact found | evidence |
|---|---|---|
| `qwen-coder-ternary` | `dark-harold/qwen2.5-coder-14b-bitnet-1.58b` | sha 1bc062b4, apache-2.0, base_model:quantized:Qwen/Qwen2.5-Coder-14B-Instruct, ~1.3K dl, created 2026-01-29. Siblings: `dark-harold/qwen2.5-coder-32b-bitnet-1.58b` (sha 9ac46529, ~1.6K dl), `Ooriginador/Qwen2.5-Coder-1.5B-ArkCompact-1.58bit` (sha f22a7d31, apache-2.0, 2026-08-31) |
| `llama-3-tiny-3b` | `Ooriginador/LLaMA-3.2-3B-ArkCompact-1.58bit` | sha 33445b75, apache-2.0, base_model:finetune:meta-llama/Llama-3.2-3B-Instruct, created 2026-08-31, 0 dl (fresh/experimental) |

**Searched → no artifact → quant stays a target (notes updated with the search
evidence):** `phi-3-mini-ternary` + `security-phi-3-mini` (bases live:
microsoft/Phi-3-mini-4k-instruct sha f39ac1d2; nearest ternary is a different
base — dark-harold/phi-4-bitnet-1.58b), `llama3-8b-ternary` (base live sha
d04e592b; only LoRA/experiment artifacts — ApexCaleb Ternary-LoRA, HF1BitLLM
10B-token run, liminerity own-base gguf), `deepseek-v3-ternary` (base live sha
e815299b; ternary hits are DeepSeek-V4.1-Flash derivatives, different base),
`deepseek-r1-ternary-8b` (base live sha 6a6f4aa4; only kemon unofficial
experiment), `mistral-tiny-3b` (only 7B-era/toy ternaries), `qwen25-32b-
trit-uniform` (base live sha 1818d358; no 32B ternary), `codellama-ternary-34b`
(base live sha d4c1c474; nearest is 70B andreclaudino bitnet),
`mistral-large-ternary-80b` (base live sha d1490ce9; no Mistral-Large ternary
of any size), `qwen-coder-1.5B` base re-confirmed (sha 2e1fd397).

Also re-confirmed: `meta-llama/Llama-3.2-3B-Instruct` sha 0cb88a4f (gated),
`mistralai/Ministral-8B-Instruct-2410` sha 2f494a19,
`Qwen/Qwen2.5-Coder-14B-Instruct` sha aedcc2d4, `Qwen/Qwen2.5-32B` sha
1818d358.

No `status:` flips (no entry was refuted into `aspirational` — every base is
live and two targets gained real-artifact evidence). Fleet counts unchanged:
76 models · 37 real · 27 aspirational · 12 unverified.
`validate_model_catalog`: PASS, referential integrity clean.

## 2026-12-25 (third pass, ~18:40 UTC) — hub-evolve: sovereign-os catalog diff (92 entries vs registry)

Systematic cross-check of the full sovereign-os `models/catalog.yaml` (92
entries, schema 1.1.0) against the hub registry. Every candidate repo
HF-API-probed live (`https://huggingface.co/api/models/<repo>`, system python3,
no venv) before entry. **14 new `real` entries added** (fleet 76 → 90; real
37 → 51): Gemma-4-31B BF16 GGUF (unsloth, sha c1ac76e9), Gemma-4-26B-A4B QAT
Q4_0 (google, sha d1c082be) — both operator directive 2026-12-25 "Gemma4
profile", qualification pending; FLUX.2-dev (sha e8af80c9, license:other,
gated=auto, vault copy resident); Qwen-Image-2.1-Uncensored-BF16 (vault copy
resident — **drift correction**: the catalog's hf_repo_id
abenzerps/Qwen-Image-2.1-Uncensored-GGUF no longer resolves; HF API
301-redirects to abenzerps/Qwen-Image-2.1-Turbo-Quantized, sha 4de83c75,
base_model:quantized:Qwen/Qwen-Image-2.1-Turbo — a different base; entry
re-anchored on the live upstream Qwen/Qwen-Image-2.1, sha d26bb612, confidence
medium, sovereign-os drift flagged read-only); Qwen3-1.7B (sha 70d244cc,
pulse-tier SLM); Phi-4-mini-instruct GGUF Q5_K_M (bartowski, sha 7ff82c2a;
catalog's 2026-07-28 correction preserved — the BF16 base repo ships zero
.gguf); Ling-2.6-flash (sha 89f8441a, license:mit — carries the 2026-12-21
operator-BAD verdict caveat, existence not recommendation); Nemotron-3-Nano-
Omni BF16 (sha e5e99324) + FP8 (sha 0acd4b1c) siblings completing the NVFP4
entry's precision spread, same operator-BAD caveat; nomic-embed-text-v2-moe
(sha 1066b659, router-tier RAG embedding); Qwen2-VL-7B-Instruct (sha eed13092);
Qwen2.5-0.5B-Instruct speculative draft (sha 7ae55760, SDD-026 DFlash);
Ternary-Bonsai-8B-unpacked (sha ac20f03f — closes the registry gap for the
original Bonsai rung the 2.5-27B supersession left out); RLM code-reasoner
substrate mit-oasys/rlm-qwen3-8b-v0.1 (anchors the coined rlm-code-reasoner-8b
entry; confidence medium — liveness via catalog cross-check, not an independent
metadata pull).

Not added (deliberate): Qwen-Image/FLUX quantization fields use the registry's
coarse vocabulary (fp16/int8 = precision class, noted per entry); the
aspirational BitNet-b1.58-3B/13B + Qwen-32B-Ternary-Quant targets map to
existing aspirational entries; GLM-4.7 / GLM-4.7-Flash / MiniMax-M3 are
operator-must-confirm with no hub-side use yet — left for a future pass;
microsoft/bitnet-b1.58-2B-4T-gguf (sha a1f2f1c7) is the GGUF flavor of the
existing microsoft-bitnet-b158-2b entry (no new entry; noted here).

`validate_model_catalog`: PASS, referential integrity clean (90 models · 51
real · 27 aspirational · 12 unverified · 32 base-backed). reference-local-
model-routing-catalog.md banner counts re-synced + new frontmatter source;
generated.json re-exported by post-chain.

## 2026-12-26 (hub-evolve fourth pass) — registry hygiene: closes the deferred GLM-4.7 + MiniMax-M3 pair

The 2026-12-25 third pass deliberately deferred `GLM-4.7` / `GLM-4.7-Flash` /
`MiniMax-M3` ("operator-must-confirm with no hub-side use yet — left for a
future pass"). This pass closes the two the sovereign-os catalog actually
carries (both oracle tier, llama.cpp, `status: operator-must-confirm`,
evaluated 2026-07-19 per `docs/evaluations/oracle-alternatives-glm47-m3-gptoss-2026-07-19.md`):
**2 new `real` entries added** (fleet 90 → 92; real 51 → 53):

- `glm-4.7` — `zai-org/GLM-4.7` (sha `602d01ef`, license:mit, ~32.6K dl /
  1958 likes, lastModified 2026-01-29; `glm4_moe` config, 92-shard
  safetensors + mtp). GGUF lines verified live: `unsloth/GLM-4.7-GGUF`
  (sha `70deda3f`, license:mit, ~49K dl — 132 .gguf files; Q4_K_M 5-shard
  ~200 GB, UD-Q2_K_XL ~135 GB, UD-TQ1_0 84.5 GB) + FP8 sibling
  `zai-org/GLM-4.7-FP8` (sha `7b3b5f81`, license:mit). Hybrid RAM+VRAM
  (--n-cpu-moe) deployment shape recorded; ~8-15 tok/s is the catalog's
  AGENT ESTIMATE with a physical bench gate before promotion.
- `minimax-m3` — `MiniMaxAI/MiniMax-M3` (sha `8f110167`, license:other
  custom minimax-community, ~112K dl / 1336 likes, lastModified 2026-11-19;
  `minimax_m3_vl` multimodal MoE, 1M ctx, arxiv 2606.13392). GGUF line
  verified live: `unsloth/MiniMax-M3-GGUF` (sha `abdce34b`, license:other —
  UD-IQ3_XXS ~159 GB practical quant per catalog). Three adoption blockers
  carried in the entry: llama.cpp PR #24523 not in a released build, Sparse
  Attention unsupported (dense fallback), custom license needs operator
  review.

Not added: `GLM-4.7-Flash` — no such catalog entry or hub-side use; nothing
to anchor. Neither model has a vault copy (`/mnt/vault/models` listed
2026-12-26, no GLM/MiniMax dirs) and neither carries
`runtime_profile_bindings`; `status: real` records upstream existence only,
never a serving recommendation (operator-must-confirm trials never made).

Method: HF API direct (`https://huggingface.co/api/models/<repo>` +
`/tree/main?recursive=true` for GGUF file inventories), system python3, no
venv, 2026-12-26.

`validate_model_catalog`: PASS, referential integrity clean (92 models · 53
real · 27 aspirational · 12 unverified · 32 base-backed).

## 2026-12-26 (hub-evolve fifth pass) — registry hygiene: dspark Bonsai 1 registered against real upstream + live vault residency

Gap found during the 2026-12-26 inventory cross-check: the live vault carries
`/mnt/vault/models/Ternary-Bonsai-27B-dspark/` (86,522,564,879 bytes per
`du -sb`, ~59 GB — 8 GGUFs + LICENSE/NOTICE/README + assets, matching the
2026-12-26 model-weights-manifest inventory), but **no models.yaml entry**
covered it. The retirement decision (operator 2026-12-21, verbatim, sacrosanct:
*"you can replace the old bonsai, cleanup and all"*) lives on the profile page
and the manifest, but the registry itself had no record — so any registry-driven
tooling could not resolve the vault dir.

**1 new `real` entry added** (fleet 92 → 93; real 53 → 54; ternary 44 → 45):

- `prism-ml-ternary-bonsai-27b-dspark` — `prism-ml/Ternary-Bonsai-27B-gguf`
  (HF-API live 2026-12-26: sha `86e89f34`, license apache-2.0, likes 1441,
  ~28.3K dl, created 2026-07-04, lastModified 2026-08-31; cardData
  `base_model: Qwen/Qwen3.6-27B`, tags ternary/2-bit/gguf). The repo's file
  list matches the vault dir file-for-file (F16, PQ2_0, Q2_0, Q2_g64,
  dspark-Q4_1, dspark-bf16, mmproj-BF16, mmproj-Q8_0, assets/bonsai-logo.svg)
  — the vault dir is a download of this repo; "-dspark" is the vault's local
  name. First-generation ternary 27B line, superseded by Bonsai 2.5
  (`prism-ml-ternary-bonsai-2.5-27b`). Entry records `status: real` = upstream
  existence + local residency only, explicitly a **deletion candidate** per the
  manifest's when-the-vault-fills-up procedure — sovereign-os retirement is
  queued-not-executed and stays operator-owned (host mutation is outside this
  lane). Sibling non-ternary `prism-ml/Bonsai-27B-gguf` (sha `f10afb35`,
  ~130K dl, created 2026-07-04) noted in-entry; not separately cataloged.

Not routed: the entry carries **no** groups.yaml/profiles.yaml binding — Bonsai 1
is superseded; Bonsai 2.5 is the endorsed successor. Adding it to a routing
selection would be a serving recommendation this lane does not make.

Method: HF API direct (`https://huggingface.co/api/models/prism-ml/*` search +
repo detail), `ls` + `du -sb` on the vault dir (read-only), system python3, no
venv, 2026-12-26.

`validate_model_catalog`: PASS, referential integrity clean (93 models · 54
real · 27 aspirational · 12 unverified · 33 base-backed).

## 2026-12-28 (hub-evolve lane-5 registry hygiene) — ArkCompact/ArkheionNet Qwen4-35B-A3B lines verified + registered

`qwen4-35b-a3b-arkcompact` appended — `status: real` = HF-verified **upstream
existence only**; no vault copy resident, no group/profile bindings, no serving
recommendation (lane scope).

- HF-API direct 2026-12-28, author **Ooriginador (ArkheionNet)**, two live
  Q2_0 GGUF lines on the operator-verdict-good Qwen4-35B-A3B base:
  1. PTQ baseline `Ooriginador/Qwen4-35B-A3B-ArkCompact-Q2_0-GGUF` (sha
     `862d4ea0`, apache-2.0, ~1.3K dl, created 2026-12-07) — single file +
     14-shard layout, "reproducible pre-training quantization reference".
  2. V2 trained release cut `...-Q2_0-GGUF-v2` (sha `64fc9dde`, apache-2.0,
     ~670 dl, created 2026-12-18) — ACX-03 Sovereign Training Release Cut
     step 3675 (QAT tag `acx-03`); ships `provenance.json`, `checksums.sha256`,
     and a bundled `runtime/` (patched llama.cpp binaries, run-server.sh);
     README states it does **not** replace the PTQ baseline.
- ArkCompact family context (same author, same probe): 1.58-bit siblings for
  Qwen2.5-3B / Qwen2.5-Coder-1.5B / LLaMA-3.2-3B / Phi-4 / Granite-3.2-2B
  (all created 2026-08-31, 0 dl, apache-2.0 — re-confirmed this run, shas
  match the 2026-12-25 pass notes), plus Q4_K_M cuts across Devstral-24B /
  gpt-oss-20B / Gemma-4-31B / Qwen3.8-Flash-Next (~77–8.9K dl). Layered
  dated note (adding≠discarding) on `qwen-coder-ternary` for the 32B
  gold cut; no other entry changed.
- Context: the operator's 2026-12-21 verdict (verbatim): *"its the qwen flash
  next and qwen4 and bonsai 2.5 that are good"* — this author's Qwen4 line is
  a third-party QAT/PTQ route onto that base; evaluation stays operator-owned.

Method: HF-API direct (search + repo detail + README raw), system python3, no
venv, 2026-12-28.

`validate_model_catalog`: PASS, referential integrity clean (**95 models · 56
real · 27 aspirational · 12 unverified · 34 base-backed**).

## 2026-12-26 (hub-evolve seventh pass) — registry hygiene: Kimi K2.6 verified + registered

Closes a referential gap: the hub held the April-2026 K2.6 source-synthesis and
the E008 local-offline-tier epic but no `models.yaml` entry for the model.

- `kimi-k2-6` appended — `status: real` = HF-verified **upstream existence
  only**; no vault copy resident, no group/profile bindings (a serving
  recommendation is not this lane's to make).
- HF-API direct 2026-12-26: base `moonshotai/Kimi-K2.6` live (sha `7eb5002f`,
  119,571 dl, 1,630 likes, lastModified 2026-05-19, `license:other`, config
  `model_type kimi_k25`); GGUF lines live — `unsloth/Kimi-K2.6-GGUF` (sha
  `47c7cab1`, UD-Q2_K_XL tree-measured 8 files / **340.5 GB**), bartowski
  (~6.1K dl), baa-ai RAM-344GB, ubergarm. OpenRouter `/api/v1/models` still
  lists `moonshotai/kimi-k2.6` (2026-12-26) alongside the newer
  K2.5/K2.7-code/K3/K3.1-pro/K3.2-flash line — not delisted, no longer newest.
- E008 local-tier premise probed read-only and found historical: /dev/sdd
  absent, /mnt/models absent, no kimi dir under /mnt/vault/models (23-entry
  manifest), nvcc still absent, sovereign-os catalog.yaml carries no kimi
  entry (HEAD d9872b29). Hardware premise overtaken favorably (245 GB RAM,
  three-card fleet); recovery retarget stays operator-owned.

Evidence log: `wiki/log/2026-12-26-kimi-k2-6-hf-verification-and-local-tier-probe.md`
(new page). Method: HF-API + OpenRouter API direct, read-only host probes
(lsblk, zpool, ls, nvidia-smi, free, curl), system python3, no venv, 2026-12-26.

`validate_model_catalog`: PASS, referential integrity clean (**94 models · 55
real · 27 aspirational · 12 unverified · 33 base-backed**).

## 2026-12-26 (hub-evolve sixth pass) — registry hygiene: BitNet GGUF flavor re-verified + pulse serving-plane confirmation

Small, targeted pass on the fleet's CPU-conductor entry, closing the loop left
open by the 2026-12-23 pass's deliberate "no new entry" decision.

`microsoft-bitnet-b158-2b` entry annotated (adding≠discarding — prior note text
retained verbatim, dated re-verification layered on top):
- HF-API direct 2026-12-26: base `microsoft/bitnet-b1.58-2B-4T` live (sha
  `04c3b9ad`, 9,523 dl, 1,530 likes); GGUF flavor
  `microsoft/bitnet-b1.58-2B-4T-gguf` live (sha `a1f2f1c7`, **18,831 dl**,
  306 likes, lastModified 2025-12-17; siblings README.md,
  data_summary_card.md, ggml-model-i2_s.gguf).
- The GGUF flavor **is the serving artifact**: pulse `:8081` has run
  `/mnt/vault/models/microsoft__bitnet-b1.58-2B-4T-gguf/ggml-model-i2_s.gguf`
  via llama-server (pid 5656, `--chat-template-file
  /opt/sovereign-os/config/inference/bitnet-chat-template.jinja`) since the
  2026-12-25 boot; the vault dir matches the repo file-for-file. Still folded
  into one entry per the 2026-12-23 decision — no split, no status change
  (already `real`).
- Serving plane re-confirmed unchanged for the whole gateway (:8081-:8085 all
  the 2026-12-25-boot processes; active profile still
  `qwen4-nvfp4-dual-candidate`), corroborating the ~19:2x UTC check in
  `wiki/log/2026-12-26-gemma4-family-upstream-and-candidate-staging-probe.md`.

Evidence log: `wiki/log/2026-12-26-bitnet-gguf-repo-and-serving-plane-probe.md`
(new page). Method: HF-API direct + read-only host probes (ps, /v1/models,
nvidia-smi, ls), system python3, no venv, 2026-12-26.

`validate_model_catalog`: PASS, referential integrity clean (fleet unchanged at
93 models · 54 real · 27 aspirational · 12 unverified · 33 base-backed).

## 2026-12-28 (hub-evolve lane-5, third pass) — Ooriginador author line closed out: ACE-Music ACX3 + LLaMA-3.2-3B Step250 added

The ArkheionNet (Ooriginador) author listing was re-enumerated in full via
HF-API (`?author=Ooriginador`, 23 repos) to complete the mapping begun in the
first two passes today. Two previously uncatalogued releases verified and
appended as new entries:

- **`ace-music-v1-flash-acx3-q2-0-gguf`** — `Ooriginador/ACE-Music-V1-Flash-ACX3-Q2_0`
  (sha `ac1e4929`, apache-2.0, 418 dl, created 2026-12-16). Text-to-music
  GGUF: Q2_0 1.58-bit ternary (g=64) + Q8_0 embeddings off ACE-Music-V1-Flash
  (Qwen3.5-2B Looped [8,8,8] + orthoinj), ACX-03 Track 1 + H-Opt + FP Surgery.
  Single ~1.31 GB GGUF; config `Qwen3_5ForConditionalGeneration`, 262144 ctx.
  WildSongBench model-index metrics (cosine 0.82 vs BF16, top-1 85.2,
  compression 3.2) are vendor-reported (`verified: false` on the card itself) —
  recorded, not independently validated. First audio-modality entry in the
  registry.
- **`llama-3-2-3b-checkpoint-step250`** — `Ooriginador/LLaMA-3.2-3B-Checkpoint-Step250`
  (sha `2e0f1eee`, apache-2.0, 0 dl, created 2026-08-31). Intermediate
  ArkCompact training checkpoint — single `llama-3.2-3b-step250.ark` file
  (**not** GGUF) + tokenizer.json. 3.21B 1.58-bit Base-3 ternary STE/Poincare
  fine-tune of Llama-3.2-3B-Instruct, 250 steps; earlier stage of the program
  behind the already-cited `LLaMA-3.2-3B-ArkCompact-1.58bit` release.
  Confidence medium — `.ark` container unprobed.

All other author repos were already catalogued or cited as family context in
existing entries (Q4_K_M cuts, 1.58-bit siblings, Qwen4 line, Ark-Cortex-v3,
qwen2.5-coder-32b-arkcompact-gold, 0-dl Q4_K_M re-uploads) — author line
complete for upstream-existence scope. Both new entries: `status: real` =
upstream existence only; no vault copy, no group/profile bindings, no serving
recommendation; no maturity promotion.

Evidence log: `wiki/log/2026-12-28-ace-music-and-step250-hf-verification.md`
(new page). Method: HF-API direct + raw README/config/tree probes, system
python3, no venv, 2026-12-28.

`validate_model_catalog`: PASS, referential integrity clean (**98 models · 59
real · 27 aspirational · 12 unverified · 37 base-backed**); generated JSON
regenerated via `python3 -m tools.model_catalog export`.

## 2026-12-28 (hub-evolve lane-5, fourth pass) — GLM-4.7-Flash verified + registered (sovereign-os catalog diff)

Ground-truth diff (sovereign-os `models/catalog.yaml` 92 ids vs hub registry
98 ids) surfaced `GLM-4.7-Flash`: shipped in the sovereign-os catalog (logic
tier, vllm, `operator-must-confirm`, operator evaluation 2026-07-19) but with
zero mentions in the hub registry. HF-API direct probe confirmed the repo live
(`zai-org/GLM-4.7-Flash`, sha 7dd20894, license:mit, ~546.8K dl / 1865 likes,
created 2026-01-19; Glm4MoeLite 64-expert top-4, 31.22B params BF16 — matches
the catalog's parameters_millions and its 2026-07-28 CORRECTION to bf16/58GiB).

Appended registry entry `glm-4.7-flash`, `status: real` = upstream existence
only (no vault copy, no group/profile bindings, no serving recommendation;
runtime qualification stays with the operator; no maturity promotion).

Evidence log: `wiki/log/2026-12-28-glm-4-7-flash-hf-verification.md`
(new page). Method: HF-API direct + raw config probe, system python3/curl,
no venv, 2026-12-28. Remaining absent entries (Mistral-Ternary-3x-70B,
DeepSeek-V3-Quant, DeepSeek-R1-Distill-Llama-70B-FP16, three LoRA placeholders)
noted for a future lane-5 pass — one advance per run.

`validate_model_catalog`: PASS, referential integrity clean (**99 models · 60
real · 27 aspirational · 12 unverified · 37 base-backed**); generated JSON
regenerated via `python3 -m tools.model_catalog export`.

## 2026-12-28 (hub-evolve lane-5, fifth pass) — bitnet-70b + bitnet-70b-132k-context aspirational-status confirmation (HF-API + GitHub-API)

HF-API direct probe + GitHub-API metadata probe (system python3/curl, 2026-12-28):
- **`bitnet-70b`** remains aspirational — HF searches 'bitnet 70b' and 'bitnet 120b'
  return no true BitNet b1.58 architecture repo at 70B or 120B scale. Single 'bitnet
  70b' hit: `andreclaudino/CodeLlama-70b-Instruct-bitnet` (sha ab896bf6, 151 dl, 0 likes,
  created 2024-11-14) — a LlamaForCausalLM CodeLlama with a bitnet-style tag, NOT a
  BitNet artifact, does not satisfy this entry.
- Upstream microsoft/BitNet repo active: 43,088 stars, last push 2026-07-27 (GitHub API
  metadata) — active development but no 70B or 120B release shipped.
- **`bitnet-70b-132k-context`** inherits the same caveat — no long-context 70B BitNet
  exists upstream.

Both entries updated with dated banner + search evidence. Status stays aspirational —
promotion remains with human review per lane rules.

Evidence: `wiki/config/model-catalog/models.yaml` entries lines 94-105, 225-236.
Method: HF-API direct + GitHub-API, system python3/curl, no venv, 2026-12-28.

`validate_model_catalog`: PASS, referential integrity clean (**99 models · 60
real · 27 aspirational · 12 unverified · 37 base-backed**); generated JSON
regenerated via `python3 -m tools.model_catalog export`.

## 2026-12-28 (hub-evolve lane-1, stale-knowledge refresh) — serving plane switched to muse-glimmer-qwen4-dual; Muse-Glimmer-1.5-30B-NVFP4 added (HF-API verified)

Read-only host probe 2026-12-28 ~09:40 EST (system curl/ps/python3, no venv)
found the box moved since the 07:1x-UTC probe earlier the same day:
`/etc/sovereign-os/active-runtime-profile` is now **`muse-glimmer-qwen4-dual`**
(new untracked profile YAML, mtime 2026-12-28 08:34); serving plane restarted
~08:35 EST — logic :8082 now **Muse-Glimmer-1.5-30B-NVFP4** (vLLM, RTX 5090,
524288 ctx, fp8 KV, `--tool-call-parser muse_glimmer`), oracle :8083 unchanged
(Qwen4-35B-A3B-NVFP4), pulse BitNet + BGE embed/rerank unchanged. Profile
catalog 31→32 YAMLs; vault 23→24 entries (+Muse-Glimmer-1.5-30B-NVFP4 ~16.7 GB).

HF-API verification (Rule 5 — searched online before writing):
- `meta-models/Muse-Glimmer-1.5-30B-NVFP4` — sha 10be8b0abc62ea899ac715f7d9ad29517b203604,
  created 2026-12-10, modified 2026-12-18, apache-2.0, 40,339 dl / 487 likes;
  QAT ModelOpt NVFP4 checkpoint w/ quantized vision encoder for Blackwell;
  arxiv 2504.13181 + 2609.19969.
- base `meta-models/Muse-Glimmer-1.5-30B` — sha 4bc2b405…, 2,243 likes.

Changes (layered, dated):
- NEW `models.yaml` entry `muse-glimmer-1.5-30b-nvfp4` (status real,
  confidence high, base-backed) — registry now **100 models · 61 real ·
  38 base-backed · 12 profiles**.
- `profiles.yaml`: `live-serving-2026-12-muse-glimmer` row added (generation-2
  live plane); 2026-12-22 `live-serving-2026-12` row annotated SUPERSEDED
  (kept, not deleted).
- `wiki/domains/ai-models/reference-sovereign-os-current-model-profile-2026-12.md`:
  dated update banners on Summary + active-profile + serving-tier sections;
  prior rows preserved.
- Evidence log: `wiki/log/2026-12-28-serving-plane-switch-muse-glimmer-probe.md`.

`validate_model_catalog`: PASS, referential integrity clean. Generated JSON
regenerated via `python3 -m tools.model_catalog export`. Post chain PASS
(0 validation errors, 1429 pages). Note: Muse profile readiness is *candidate*
("Muse hardware testing pending") — serving-state fact only; no quality
endorsement implied, promotion stays with human/operator review.

## 2026-12-28 (hub-evolve lane-5, registry hygiene) — gemma-4-litert-2b moved unverified → real

HF-API re-verification (Rule 5, system curl/python3, no venv, 2026-12-28 ~10:3x EST):

- `litert-community/gemma-4-E2B-it-litert-lm` — sha c6a1202a (unchanged since
  the 2026-12-23 fill), apache-2.0, ungated, ~2,270,432 downloads, created
  2026-03-25, last modified 2026-12-17. Upstream `google/gemma-4-E2B-it`
  family re-confirmed live 2026-12-26 (evidence card
  `wiki/log/2026-12-26-gemma4-family-upstream-and-candidate-staging-probe.md`).

Why the status moves now (standing rule, this log, 2026-07-02 first pass):
*"only ever move a model to `real` with a confirmed `source`"* — unlike the 11
still-`unverified` ternary targets, this entry's source repo IS the published
artifact itself (not a quantization target whose variant is missing), and it has
carried a confirmed source since 2026-12-23. The 2026-12-23/25 holds cited the
orchestration-target promotion guard; on review that guard belongs to maturity
promotion (human lane), not to `status` truthfulness — the model is demonstrably
real, and this is registry hygiene per lane-5, not a maturity-tier promotion.
Maturity tier untouched; routing/selection decisions stay with human review.

Also re-verified today, no change (searches returned nothing new for the 11
remaining ternary targets): phi-3 ternary, codellama ternary, mistral large
ternary, r1 ternary, deepseek-v3 ternary, qwen2.5-32b ternary/trit, ministral
ternary, llama-3.2-3b ternary — all still quantization targets; nearest real
artifacts unchanged (dark-harold qwen2.5-coder bitnet siblings,
Ooriginador ArkCompact-1.58bit line still 0-dl/fresh, kemon deepseek-r1
bitnet experiment, andreclaudino CodeLlama-70b-bitnet).

`validate_model_catalog`: PASS. Registry now **100 models · 62 real ·
11 unverified · 27 aspirational**. Generated JSON regenerated via
`python3 -m tools.model_catalog export`.

## 2026-12-28 (hub-evolve lane-5, sixth pass) — DeepSeek-V3-FP8 + DeepSeek-R1-Distill-Llama-70B-FP16 + Mistral-Large-Instruct-2411 registered (sovereign-os catalog diff closure)

Continuing the sovereign-os catalog diff noted in the 2026-12-28 fifth pass
(VERIFICATION-LOG fifth pass entry, "GLM-4.7-Flash verified + registered"), the
three remaining absent catalog entries (Mistral-Ternary-3x-70B, DeepSeek-V3-Quant,
DeepSeek-R1-Distill-Llama-70B-FP16) and three LoRA placeholders are now closed
where upstream reality is verified.

HF-API direct probe (Rule 5, system curl/python3, no venv, 2026-12-28 ~12:1x EST):

1. **DeepSeek-V3 (FP8)** — sovereign-os catalog id `DeepSeek-V3-Quant` (§18.3):
   repo `deepseek-ai/DeepSeek-V3` live, sha `e815299b0bcbac849fa540c768ef21845365c9eb`,
   license other, ~1M downloads / 4K likes, lastModified 2025-03-27. Config
   DeepseekV3ForCausalLM, 684.5B params MoE, arxiv 2412.19437, tags `fp8`.
   Sovereign-os catalog: tier oracle, engine vllm, class mixture, quantization
   fp8, status verified-real, vram_gib_min 120 (native FP8 on dual-GPU tensor
   parallel), runtime_profile_bindings [] (§18 trio retired 2026-10-08).

2. **DeepSeek-R1-Distill-Llama-70B (FP16)** — sovereign-os catalog id
   `DeepSeek-R1-Distill-Llama-70B-FP16` (§18.2): repo
   `deepseek-ai/DeepSeek-R1-Distill-Llama-70B` live, sha
   `b1c0b44b4369b597ad119a196caf79a9c40e141e`, license:mit, ~14K downloads /
   816 likes, lastModified 2025-02-24. Config LlamaForCausalLM, 70.5B params,
   arxiv 2501.12948. Sovereign-os catalog: tier oracle, engine llama.cpp,
   status verified-real, purpose [reasoning, distillation-base],
   runtime_profile_bindings [] (§18 trio retired 2026-10-08).

3. **Mistral-Large-Instruct-2411 (FP16)** — base for the operator's 2026-07-02
   handwritten 80B/123B ternary targets (mistral-large-ternary-80b):
   repo `mistralai/Mistral-Large-Instruct-2411` live, sha
   `d1490ce9ce24d80866a4d7269f1b67fc0c07829f`, license:other, ~13K downloads /
   277 likes, lastModified 2026-11-24. Config MistralForCausalLM, 123B params,
   128K context window.

All three: `status: real` = upstream existence only; no vault copy, no
group/profile bindings, no serving recommendation; runtime qualification stays
with the operator; no maturity promotion.

**Mistral-Ternary-3x-70B** remains absent from the hub registry — the
sovereign-os catalog entry (status `operator-must-confirm`, mixture of three
replicated models) captures the operator's handwritten 2026-07-02
"Mistral-Ternary 3×70B" catalog note: "a replicated/ensemble group of 3;
captured as a single mixture entry pending real base + composition decision."
No upstream artifact or composition details verified; this entry stays with the
operator for decision (real base, composition, and serving recommendation
remain open).

**Three LoRA placeholders** (R212 LoRA-adapter taxonomy examples) also remain
absent from the hub registry — sovereign-os catalog entries
(`deepseek-coder-loras-rust-systems`, `sovereign-os-admin-lora`,
`coding-style-lora`) are explicitly `class: lora-adapter` with
`base_model` required per schema 1.1.0, marked "Real adapter content is
operator-authored" / "operator-must-confirm: real weights". These are
operator-authored artifacts with no upstream publication verified; they stay
out of the hub's `models.yaml` until the operator publishes them or provides
upstream sources.

Changes (layered, dated):
- THREE new `models.yaml` entries appended (status real, confidence high):
  `deepseek-v3-fp8`, `deepseek-r1-distill-llama-70b-fp16`,
  `mistral-large-instruct-2411`. Registry now **103 models · 65 real ·
  11 unverified · 27 aspirational · 12 profiles**.
- `KNOWN_QUANT` set in `tools/model_catalog.py` extended to include `fp8`
  (the sovereign-os catalog's native FP8 DeepSeek-V3 checkpoint uses it;
  previously the validator warned "unknown quantization 'fp8'").
- Generated JSON regenerated via `python3 -m tools.model_catalog export`.

`validate_model_catalog`: PASS, referential integrity clean. Post chain PASS.

## 2026-12-29 (hub-evolve lane-5, seventh pass) — BitNet-b1.58-3B + Qwen-32B-ternary AWQ substitute registered (sovereign-os catalog diff closure)

HF-API direct probes (Rule 5/6, system curl/python3, 2026-12-29 ~15:5x EST).
Scope: close the last sovereign-os catalog entries whose "closest real
alternative" is itself a real, registerable HF artifact (per the 2026-12-28
sixth-pass precedent: register upstream existence, leave sovereign-os-side
qualification to the operator).

1. **BitNet-b1.58-3B** — sovereign-os catalog §18.1 (pulse tier, bitnet.cpp)
   is `status: aspirational` with note "No 3B BitNet release on HF as of L0
   ingest. Operator substitutes the real 2B-4T variant." That note is now
   partially stale: a genuine BitNet-architecture 3B exists on HF —
   repo `1bitLLM/bitnet_b1_58-3B` live, sha `af89e318d78a70802061246bf037199d2fb97020`,
   mit, 264 likes / ~450 dl, created+lastModified 2024-03-29. config.json:
   BitnetForCausalLM, hidden 3200 / 26 layers / weight_bits 1 / 2048 ctx —
   a reproduction of arxiv 2402.17764 (RedPajama 100B tokens), distinct from
   microsoft's canonical bitnet-b1.58-2B-4T (arxiv 2504.12285). The 1bitLLM
   line tops out at ~700M (large) / xl 2-shard — no 13B: **BitNet-b1.58-13B
   stays a true upstream-absent target** (HF search: microsoft author line
   ships only 2B-4T flavors + bitnet-embedding + VibeVoice-ASR-BitNet).

2. **Qwen-32B-Ternary-Quant** — sovereign-os catalog §18.2 (logic tier,
   vllm-vulkan) is `status: aspirational`, "No ternary-quantized 32B Qwen on
   HF; AWQ 4-bit is the operator substitute." The substitute
   `Qwen/Qwen2.5-32B-Instruct-AWQ` verified live: sha `5c7cb76a268fc6cfbb9c4777eb24ba6e27f9ee6c`,
   apache-2.0, ~580K downloads / 103 likes, lastModified 2024-10-09.
   Registered as hub entry `qwen-32b-ternary-quant` (int4 = coarse class for
   AWQ), composing with the existing unverified `qwen25-32b-trit-uniform`
   target on the same base.

Both: `status: real` = upstream existence only; no vault copy, no group/profile
bindings, no serving recommendation; the sovereign-os-side status flips
(aspirational→qualified) stay with the operator; no maturity promotion.

**Registry hygiene note (search-before-hedging):** the sovereign-os catalog
ships several ids whose hub coverage was previously ambiguous in normalized-id
diffs — confirmed COVERED this pass by source URL: `Qwen4-35B-A3B-Q8_0` +
`Qwen4-35B-A3B-UD-Q4_K_XL` (→ qwen4-35b-a3b-gguf), `Qwen3-Coder-32B-Instruct`
(→ qwen3-coder-30b-a3b-instruct), `Qwen3.6-27B-{Dense,Coder}` +
`GGML-Qwen3.6-27B-Coder` (→ qwen36-27b-line trio entry), `Qwen3.8-27B-{Q4_K_M,Q8_0}`
(→ qwen38-27b-gguf), `Qwen3-Coder-Next-Q6_K` (→ qwen3-coder-next-gguf),
`Gemma4-31B-BF16` (→ gemma-4-31b-bf16-gguf), `Prism-Ternary-Bonsai-8B`
(→ prism-ml-ternary-bonsai-8b), `BAAI-bge-m3` / `BAAI-bge-reranker-v2-m3`
(exist as bge-m3 / bge-reranker-v2-m3), `DeepSeek-R1-Distill-Llama-70B-Q4_K_M`
(→ deepseek-r1-distill-llama-70b-gguf-q4), `DeepSeek-V3-Quant` (→ deepseek-v3-fp8).
Re-verified live in passing: ggml-org/Qwen3.8-27B-GGUF sha 04022f64 unchanged
(~1.22M dl), Qwen/Qwen3.6-27B sha 1cda14dd (~916K dl), Qwen/Qwen3.6-27B-FP8
sha a56219b8 (~701K dl), ggml-org/Qwen3.6-27B-GGUF sha 2a220fd6 (~115K dl),
Qwen/Qwen3-Coder-30B-A3B-Instruct sha b2cff646 (~1.30M dl),
Qwen/Qwen3-Coder-Next-GGUF sha b82fb738 (~80K dl), unsloth/gemma-4-31B-it-GGUF
sha c1ac76e9 (~1.26M dl), unsloth/Qwen4-35B-A3B-GGUF (~48.9M dl). All shas
match prior passes — no drift.

Changes (layered, dated):
- TWO new `models.yaml` entries appended (status real, confidence high):
  `bitnet-b1.58-3b`, `qwen-32b-ternary-quant`. Registry now **105 models ·
  67 real · 11 unverified · 27 aspirational · 12 profiles**.

`validate_model_catalog`: see run output. Post chain: see run output.

## 2026-12-30 (hub-evolve lane-5, eighth pass) — unverified-ternary sweep: 9 base repos re-confirmed, security-tuned Phi-3.5 GGUF registered

HF-API direct probes (Rule 5/6, system curl/python3, 2026-12-29 late EST).
Scope: sweep the remaining `status: unverified` handwritten-ternary entries
against live HF ground truth — re-confirm each base repo, then search for any
new ternary/bitnet/security-tune artifacts that landed since the 2026-12-25
and 2026-12-29 passes.

1. **Base-repo re-verification (all 9 distinct bases behind the 11 unverified
   entries) — all live, no drift:**
   microsoft/Phi-3-mini-4k-instruct (sha f39ac1d2, ~249K dl) ·
   meta-llama/Llama-3.1-8B (sha d04e592b, gated=manual, ~354K dl) ·
   deepseek-ai/DeepSeek-V3 (sha e815299b, ~1.05M dl) ·
   deepseek-ai/DeepSeek-R1-Distill-Llama-8B (sha 6a6f4aa4, ~69K dl) ·
   meta-llama/Llama-3.2-3B-Instruct (sha 0cb88a4f, gated=manual, ~443K dl) ·
   mistralai/Ministral-8B-Instruct-2410 (sha 2f494a19, ~292K dl) ·
   Qwen/Qwen2.5-32B (sha 1818d358, ~10K dl) ·
   codellama/CodeLlama-34b-Instruct-hf (sha d4c1c474, ~12K dl) ·
   mistralai/Mistral-Large-Instruct-2411 (sha d1490ce9, ~13K dl).

2. **Ternary/bitnet artifact searches** (phi-3-mini, deepseek-v3,
   qwen2.5-32b, llama-3.2-3b, ministral, code-llama, mistral-large,
   "uniform ternary"/"triton uniform"): **no new full-weight ternary
   artifacts** for any of the 11 unverified targets. Family-context hits
   only (e.g. liminerity BitNet-Mistral 70M-class slerps, TernaryNet
   T-DeepSeek-V4.1-Flash GGUFs) — none on a target base at target size.

3. **Llama-3.1-8B entry — ApexCaleb inspected in full + new community
   bitnet runs:** ApexCaleb/Llama-3.1-8B-Instruct-Ternary-LoRA (sha
   bcc0aa1c, created 2026-07-09) is a transformers safetensors SFT/TRL
   artifact (`base_model:finetune:meta-llama/Llama-3.1-8B-Instruct`, 0 dl,
   no license) — still a trainer-export LoRA, not ternary weights; does not
   change the entry. New family-context artifacts logged in the entry notes:
   huyrua1996/Llama3-8B-1.58-100B-tokens-bitnet (sha 7c787217, GGUF, ~77 dl,
   created 2024-11-14, no license) and viraatdas/bitnet-llama3-8b-1.58 (0 dl).

4. **Security-tune coverage registered (search-before-hedging payoff):**
   the `phi-3` security sweep surfaced real security-tuned Phi artifacts on
   the neighboring Phi-3.5 base — AnamayaVyas/phi3-mini-nvd-security-qlora
   (sha a1534663, mit, QLoRA, NVD-CVE instruction tuning, created 2026-04-11,
   ~12 dl) + merged GGUF AnamayaVyas/nvd-security-phi35-gguf (sha b1ca0c46,
   mit, ~93 dl). New entry **`phi-3.5-mini-nvd-security-gguf`** (status real,
   confidence medium, coarse ternary quant-class marker) added to cover the
   security-tune half of `security-phi-3-mini`; the exact target (Phi-3-MINI
   base + ternary) stays unverified — different base, quant unconfirmed.

Changes (layered, dated):
- Two existing entries annotated with dated 2026-12-29/30 evidence
  (`llama3-8b-ternary`, `security-phi-3-mini`); no status flips, no
  deletions; promotion stays with human review per lane rules.
- ONE new `models.yaml` entry appended: `phi-3.5-mini-nvd-security-gguf`
  (status real). Registry now **106 models · 68 real · 11 unverified ·
  27 aspirational · 12 profiles**.

`validate_model_catalog`: PASS, referential integrity clean. Post chain: see run output.
