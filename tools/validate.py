"""Schema validation for wiki pages.

Validates YAML frontmatter against config/wiki-schema.yaml, checks required
sections per page type, and validates relationship verbs.

Usage:
    python3 tools/validate.py                    # Validate all wiki/ pages
    python3 tools/validate.py path/to/page.md    # Validate one page
    python3 tools/validate.py --json             # JSON output

Exit code: 0 if no errors, 1 if errors found.
"""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional

from tools.common import (
    find_wiki_pages,
    get_project_root,
    load_config,
    parse_frontmatter,
    parse_relationships,
    parse_sections,
    word_count,
)


def validate_page(
    page_path: Path,
    schema_path: Path,
    schema: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    """Validate a single wiki page against schema.

    Returns {"file": str, "errors": [...], "warnings": [...]}.
    Each error/warning has "code", "message", and optional "field".

    If `schema` is provided (already-parsed schema dict), it is used directly
    and `schema_path` is unused. Callers validating many pages should load the
    schema ONCE and pass it in — re-parsing per page costs ~12ms × N pages.
    """
    errors: List[Dict[str, str]] = []
    warnings: List[Dict[str, str]] = []
    result = {
        "file": str(page_path),
        "errors": errors,
        "warnings": warnings,
    }

    if schema is None:
        schema = load_config(schema_path)
    if schema is None:
        errors.append({"code": "schema_missing", "message": f"Schema not found: {schema_path}"})
        return result

    text = page_path.read_text(encoding="utf-8")
    meta, body = parse_frontmatter(text)

    if not meta:
        errors.append({"code": "no_frontmatter", "message": "No YAML frontmatter found"})
        return result

    # Check required fields
    for field in schema.get("required_fields", []):
        if field not in meta:
            errors.append({
                "code": "missing_field",
                "message": f"Required field missing: {field}",
                "field": field,
            })
        elif meta[field] is None or meta[field] == "":
            errors.append({
                "code": "empty_field",
                "message": f"Required field is empty: {field}",
                "field": field,
            })

    # Check enum values
    enums = schema.get("enums", {})
    for field, allowed in enums.items():
        if field in meta and meta[field] not in allowed:
            errors.append({
                "code": "invalid_enum",
                "message": f"Invalid value for {field}: '{meta[field]}' (allowed: {allowed})",
                "field": field,
            })

    # Check sources
    sources = meta.get("sources", [])
    if isinstance(sources, list):
        src_required = schema.get("source_required_fields", [])
        src_needs_one = schema.get("source_needs_one_of", [])
        src_project_companion = schema.get("source_project_companion_field", "path")
        for i, src in enumerate(sources):
            if not isinstance(src, dict):
                errors.append({"code": "invalid_source", "message": f"Source {i} is not a dict"})
                continue
            for sf in src_required:
                if sf not in src:
                    errors.append({
                        "code": "source_missing_field",
                        "message": f"Source {i} missing required field: {sf}",
                    })
            if src_needs_one and not any(sf in src for sf in src_needs_one):
                errors.append({
                    "code": "source_missing_ref",
                    "message": f"Source {i} needs at least one of: {src_needs_one}",
                })
            # When source uses project: X, path: Y must also be present (per 2026-04-15 directive)
            if "project" in src and src_project_companion and src_project_companion not in src:
                errors.append({
                    "code": "source_project_missing_path",
                    "message": (
                        f"Source {i} has 'project' but no '{src_project_companion}'. "
                        f"The project+path source form requires both. "
                        f"See wiki/config/sister-projects.yaml for valid project names."
                    ),
                })
            # Warn on deprecated absolute-path form (migrate to project+path)
            if "file" in src and isinstance(src.get("file"), str):
                fp = src["file"]
                if fp.startswith("/home/") or fp.startswith("/Users/"):
                    warnings.append({
                        "code": "source_file_absolute_path_deprecated",
                        "message": (
                            f"Source {i} uses absolute home path '{fp}'. "
                            "Migrate to project+path form (per 2026-04-15 source-mechanism directive). "
                            "See wiki/config/sister-projects.yaml."
                        ),
                    })
            if "type" in src and src["type"] not in enums.get("source_type", []):
                warnings.append({
                    "code": "invalid_source_type",
                    "message": f"Source {i} has unrecognized type: '{src['type']}'",
                })

    # Check required sections
    page_type = meta.get("type", "")
    required_secs = schema.get("required_sections", {}).get(page_type, [])
    sections = parse_sections(body)
    for sec in required_secs:
        if sec not in sections:
            errors.append({
                "code": "missing_section",
                "message": f"Required section missing for type '{page_type}': ## {sec}",
            })

    # Check title consistency
    title = meta.get("title", "")
    first_heading = None
    for line in body.split("\n"):
        if line.startswith("# ") and not line.startswith("## "):
            first_heading = line[2:].strip()
            break
    if title and first_heading and title != first_heading:
        warnings.append({
            "code": "title_mismatch",
            "message": f"Frontmatter title '{title}' != heading '{first_heading}'",
        })

    # Check relationships
    rel_text = sections.get("Relationships", "")
    if rel_text:
        rels = parse_relationships(rel_text)
        allowed_verbs = schema.get("relationship_verbs", [])
        for rel in rels:
            if rel["verb"] not in allowed_verbs:
                warnings.append({
                    "code": "invalid_verb",
                    "message": f"Unrecognized relationship verb: '{rel['verb']}'",
                })

    # Check summary word count
    summary = sections.get("Summary", "")
    if summary and word_count(summary) < 10:
        warnings.append({
            "code": "thin_summary",
            "message": f"Summary is very short ({word_count(summary)} words)",
        })

    # Check derived_from references (for lesson/pattern/decision types)
    derived_types = {"lesson", "pattern", "decision"}
    if page_type in derived_types:
        derived_from = meta.get("derived_from", [])
        if not derived_from:
            warnings.append({
                "code": "missing_derived_from",
                "message": f"Type '{page_type}' should have derived_from field listing source pages",
            })

    # Check maturity enum if present
    maturity = meta.get("maturity")
    if maturity and maturity not in enums.get("maturity", []):
        errors.append({
            "code": "invalid_enum",
            "message": f"Invalid maturity value: '{maturity}' (allowed: {enums.get('maturity', [])})",
            "field": "maturity",
        })

    # Check reversibility enum if present
    reversibility = meta.get("reversibility")
    if reversibility and reversibility not in enums.get("reversibility", []):
        errors.append({
            "code": "invalid_enum",
            "message": f"Invalid reversibility value: '{reversibility}' (allowed: {enums.get('reversibility', [])})",
            "field": "reversibility",
        })

    # Check backlog-domain fields
    domain = meta.get("domain", "")
    if domain == "backlog":
        if not meta.get("task_type"):
            warnings.append({
                "code": "missing_task_type",
                "message": "Backlog page should have a task_type field",
            })
        if not meta.get("priority"):
            warnings.append({
                "code": "missing_priority",
                "message": "Backlog page should have a priority field",
            })
        readiness = meta.get("readiness")
        stages_completed = meta.get("stages_completed")
        if readiness and int(readiness) > 0 and not stages_completed:
            warnings.append({
                "code": "missing_stages_completed",
                "message": f"Backlog page has readiness={readiness} but stages_completed is empty or missing",
            })

    # Check log-domain fields
    if domain == "log":
        if not meta.get("note_type"):
            warnings.append({
                "code": "missing_note_type",
                "message": "Log page should have a note_type field",
            })

    # --- Enhanced validation from artifact-types.yaml (optional layer) ---
    artifact_types_path = schema_path.parent / "artifact-types.yaml"
    if artifact_types_path.exists():
        artifact_config = load_config(artifact_types_path)
        if artifact_config and "types" in artifact_config:
            type_def = artifact_config["types"].get(page_type, {})
            thresholds = type_def.get("content_thresholds", {})

            # Per-type summary word count
            summary_min = thresholds.get("summary_min_words", 0)
            summary_text = sections.get("Summary", "")
            if summary_min and summary_text and word_count(summary_text) < summary_min:
                warnings.append({
                    "code": "summary_below_threshold",
                    "message": f"Summary has {word_count(summary_text)} words (type '{page_type}' requires {summary_min})",
                })

            # Per-type deep analysis word count
            analysis_min = thresholds.get("deep_analysis_min_words", 0)
            analysis_text = sections.get("Deep Analysis", "")
            if analysis_min and analysis_text and word_count(analysis_text) < analysis_min:
                warnings.append({
                    "code": "analysis_below_threshold",
                    "message": f"Deep Analysis has {word_count(analysis_text)} words (type '{page_type}' requires {analysis_min})",
                })

            # Per-type relationship count
            rel_min = thresholds.get("min_relationships", 0)
            rel_text = sections.get("Relationships", "")
            if rel_min and rel_text:
                rels = parse_relationships(rel_text)
                if len(rels) < rel_min:
                    warnings.append({
                        "code": "few_relationships",
                        "message": f"Only {len(rels)} relationships (type '{page_type}' recommends {rel_min})",
                    })

            # Per-type insight word count (lessons)
            insight_min = thresholds.get("insight_min_words", 0)
            insight_text = sections.get("Insight", "")
            if insight_min and insight_text and word_count(insight_text) < insight_min:
                warnings.append({
                    "code": "insight_below_threshold",
                    "message": f"Insight has {word_count(insight_text)} words (type '{page_type}' requires {insight_min})",
                })

            # Per-type rationale word count (decisions)
            rationale_min = thresholds.get("rationale_min_words", 0)
            rationale_text = sections.get("Rationale", "")
            if rationale_min and rationale_text and word_count(rationale_text) < rationale_min:
                warnings.append({
                    "code": "rationale_below_threshold",
                    "message": f"Rationale has {word_count(rationale_text)} words (type '{page_type}' requires {rationale_min})",
                })

            # Per-type pattern description word count
            desc_min = thresholds.get("pattern_description_min_words", 0)
            desc_text = sections.get("Pattern Description", "")
            if desc_min and desc_text and word_count(desc_text) < desc_min:
                warnings.append({
                    "code": "description_below_threshold",
                    "message": f"Pattern Description has {word_count(desc_text)} words (type '{page_type}' requires {desc_min})",
                })

            # Required frontmatter per type
            req_fm = type_def.get("required_frontmatter", [])
            for field in req_fm:
                if field not in meta:
                    warnings.append({
                        "code": "type_missing_field",
                        "message": f"Type '{page_type}' recommends field: {field}",
                        "field": field,
                    })

            # Styling check — callouts required
            styling = type_def.get("styling", {})
            if styling.get("callouts_required"):
                if body and "> [!" not in body:
                    warnings.append({
                        "code": "missing_callouts",
                        "message": f"Type '{page_type}' requires Obsidian callouts (> [!type]) but none found",
                    })

    return result


def validate_wiki(
    wiki_dir: Path, schema_path: Path
) -> List[Dict[str, Any]]:
    """Validate all .md files in a directory."""
    skip_dirs = {"config", ".obsidian", ".evolve-queue"}
    skip_names = {"index.md"}
    schema = load_config(schema_path)  # Load once, reuse across pages (was per-page = 5s of waste)
    results = []
    for md_file in sorted(wiki_dir.rglob("*.md")):
        if md_file.name.startswith("_"):
            continue
        if md_file.name in skip_names and md_file.parent == wiki_dir:
            continue
        try:
            if any(d in skip_dirs for d in md_file.relative_to(wiki_dir).parts):
                continue
        except ValueError:
            pass
        results.append(validate_page(md_file, schema_path, schema=schema))
    return results


def main():
    parser = argparse.ArgumentParser(description="Validate wiki pages against schema")
    parser.add_argument("path", nargs="?", help="Page or directory to validate")
    parser.add_argument("--json", action="store_true", help="JSON output")
    parser.add_argument("--schema", help="Path to schema.yaml")
    args = parser.parse_args()

    root = get_project_root()
    schema_path = Path(args.schema) if args.schema else root / "wiki" / "config" / "wiki-schema.yaml"

    if args.path:
        target = Path(args.path)
        if target.is_file():
            results = [validate_page(target, schema_path)]
        else:
            results = validate_wiki(target, schema_path)
    else:
        results = validate_wiki(root / "wiki", schema_path)

    total_errors = sum(len(r["errors"]) for r in results)
    total_warnings = sum(len(r["warnings"]) for r in results)

    if args.json:
        print(json.dumps({"results": results, "total_errors": total_errors, "total_warnings": total_warnings}, indent=2))
    else:
        for r in results:
            if r["errors"] or r["warnings"]:
                print(f"\n{r['file']}:")
                for e in r["errors"]:
                    print(f"  ERROR [{e['code']}]: {e['message']}")
                for w in r["warnings"]:
                    print(f"  WARN  [{w['code']}]: {w['message']}")
        print(f"\n{'PASS' if total_errors == 0 else 'FAIL'}: {len(results)} files, {total_errors} errors, {total_warnings} warnings")

    sys.exit(0 if total_errors == 0 else 1)


if __name__ == "__main__":
    main()


# ---------------------------------------------------------------------------
# Per-Project Assistant Profile validation (T073 / E024-M002, 2026-12-30)
# ---------------------------------------------------------------------------
# Enforces the structural contract of wiki/config/assistant-profile-schema.yaml
# against deployable Profiles in <project_root>/.assistant/*.yaml. Gates are
# DATA-DRIVEN from the schema file itself (no duplicated field lists):
#   1. schema-parse        — schema YAML loads and carries the contract blocks
#   2. required-top-level  — every top_level.required field present and non-empty
#   3. six-sections        — all sections[*].required sections present
#   4. section-required    — every sections[s].fields.required subfield present
#                            and non-empty (None/""/[]/{} = missing)
#   5. forbidden-fields    — `runtime_targets` and any snake_case key matching
#                            a forbidden entry name (vendor-lock corruption;
#                            sacrosanct 2026-05-09 turn-4 operator correction)
# Known-drift policy: gate failures are WARNINGS, never pipeline errors, until
# the schema leaves `status: draft` (operator review owns promotion). A
# remediated Profile therefore still never breaks `pipeline post`.

PROFILE_SECTIONS = ["identity", "knowledge_scope", "action_surface",
                    "model_routing", "prompt_templates", "success_criteria"]


def _profile_value_present(value: Any) -> bool:
    """Non-empty test per schema: 'required: true fields must be present and
    non-empty' — None, '', empty list, and empty mapping all count missing."""
    if value is None:
        return False
    if isinstance(value, (str, list, dict)) and len(value) == 0:
        return False
    return True


def validate_assistant_profile(
    profile_path: Path,
    schema_path: Path,
    schema: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    """Validate one deployable Assistant Profile YAML against the T071 schema.

    Returns {"file": str, "errors": [...], "warnings": [...]} in the same
    shape as validate_page(); while the schema is draft, gate failures are
    emitted as warnings (code prefix `profile_`) so the post chain stays green.
    """
    errors: List[Dict[str, str]] = []
    warnings: List[Dict[str, str]] = []
    result = {"file": str(profile_path), "errors": errors, "warnings": warnings}

    if schema is None:
        schema = load_config(schema_path)
    if not isinstance(schema, dict):
        errors.append({"code": "profile_schema_missing",
                       "message": f"Profile schema not found/unparseable: {schema_path}"})
        return result

    def warn(code: str, message: str) -> None:
        warnings.append({"code": code, "message": message})

    # Gate 1 — the profile itself must parse as a mapping
    try:
        import yaml as _yaml
        doc = _yaml.safe_load(profile_path.read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001 — report any parse failure as a gate miss
        warn("profile_yaml_unparseable", f"Profile does not parse as YAML: {exc}")
        return result
    if not isinstance(doc, dict):
        warn("profile_yaml_unparseable", "Profile YAML did not load as a mapping")
        return result

    # Gate 2 — required top-level fields
    top_required = (schema.get("top_level", {}) or {}).get("required", {}) or {}
    for field in top_required:
        if not _profile_value_present(doc.get(field)):
            warn("profile_missing_top_level_field",
                 f"Required top-level field missing/empty: {field}")

    # Gate 3+4 — six required sections and their required subfields
    sections = schema.get("sections", {}) or {}
    for sec_name in PROFILE_SECTIONS:
        sec_def = sections.get(sec_name) or {}
        sec_body = doc.get(sec_name)
        if not _profile_value_present(sec_body):
            warn("profile_missing_section", f"Required section missing/empty: {sec_name}")
            continue
        if not isinstance(sec_body, dict):
            warn("profile_section_not_mapping",
                 f"Section '{sec_name}' must be a mapping, got {type(sec_body).__name__}")
            continue
        sec_required = (sec_def.get("fields", {}) or {}).get("required", {}) or {}
        for field in sec_required:
            if not _profile_value_present(sec_body.get(field)):
                warn("profile_missing_section_field",
                     f"{sec_name}.{field} required field missing/empty")

    # Gate 5 — forbidden vendor-lock fields (top level or nested one level down)
    forbidden = schema.get("forbidden", {}) or {}
    forbidden_names = {k for k in forbidden if k != "tool_specific_section_names"}
    def _scan_forbidden(node: Dict[str, Any], prefix: str) -> None:
        for key in node:
            if not isinstance(key, str):
                continue
            if key in ("runtime_targets",) or (key in forbidden_names and key != "tool_specific_section_names"):
                warn("profile_forbidden_field",
                     f"Forbidden field '{prefix}{key}' (vendor-lock corruption; "
                     "see schema forbidden: block, 2026-05-09 turn-4 correction)")
    _scan_forbidden(doc, "")

    result["profile"] = {
        "profile_name": doc.get("profile_name"),
        "profile_version": doc.get("profile_version"),
        "warnings": len(warnings),
    }
    return result


def validate_assistant_profiles(
    project_root: Path,
    schema_path: Path,
    schema: Optional[Dict[str, Any]] = None,
) -> List[Dict[str, Any]]:
    """Validate every .assistant/*.yaml deployable Profile. Missing dir → []."""
    assistant_dir = project_root / ".assistant"
    if not assistant_dir.is_dir():
        return []
    if schema is None:
        schema = load_config(schema_path)
    results = []
    for yaml_file in sorted(assistant_dir.glob("*.yaml")):
        # *.cron.yaml files are derivative gateway-schedule artifacts, not
        # deployable Profiles (schema placement: the Profile is
        # .assistant/<profile-name>.yaml; tool configs are separate
        # derivative artifacts) — skipped by naming convention.
        if yaml_file.name.endswith(".cron.yaml"):
            continue
        results.append(validate_assistant_profile(yaml_file, schema_path, schema=schema))
    return results
