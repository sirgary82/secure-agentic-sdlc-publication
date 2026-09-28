#!/usr/bin/env python3
"""Mechanical checks for the eight Wave 2 golden control drafts.

This validates YAML/JSON-Schema shape, traceability references, local Markdown links,
and frozen tracked-file integrity. It does not assess whether control semantics or
security evidence are adequate. Draft-time runs report missing outputs as pending;
--require-complete makes the final artifact set mandatory.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit, urlunsplit

import yaml
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[4]
BASELINE_HEAD = "7f57d0e39e3c3336e796558d5edc14c67f35941b"
SCHEMA_PATH = ROOT / "controls/control-schema.yaml"
FAMILY_MAP = ROOT / "controls/CONTROL-FAMILY-MAP.md"
HUMAN_GUIDE = ROOT / "controls/golden/GOLDEN-CONTROLS.md"
SCHEMA_REVIEW = ROOT / "controls/GOLDEN-CONTROL-SCHEMA-REVIEW.md"
DECISION_RECORD = ROOT / "research/notes/wave2/GOLDEN-CONTROL-DECISION.md"
EVIDENCE_NOTE = ROOT / "research/notes/wave2/GOLDEN-CONTROL-EVIDENCE.md"
ADVERSARIAL_REVIEW = ROOT / "research/notes/wave2/GOLDEN-CONTROL-ADVERSARIAL-REVIEW.md"
SCHEMA_SHAPE_CHECK = ROOT / "research/notes/wave1.5/validation/schema_shape_check.py"
OUTPUT_DIR = ROOT / "research/notes/wave2/validation"
VALIDATOR_PATH = OUTPUT_DIR / "validate_golden.py"
RESULTS_PATH = OUTPUT_DIR / "results.json"

EXPECTED = {
    "authorization": ("SASDLC-AUTH-001", {"03"}),
    "execution": ("SASDLC-EXEC-001", {"08"}),
    "egress": ("SASDLC-EGRESS-001", {"07"}),
    "supply-chain": ("SASDLC-SUPPLY-001", {"10"}),
    "acceptance": ("SASDLC-ACCEPT-001", {"12"}),
    "delegation": ("SASDLC-DELEG-001", {"04"}),
    "revocation": ("SASDLC-REVOKE-001", {"15"}),
    "telemetry": ("SASDLC-EVID-001", {"14"}),
}
EXPECTED_OUTPUTS = [
    FAMILY_MAP,
    HUMAN_GUIDE,
    SCHEMA_REVIEW,
    DECISION_RECORD,
    EVIDENCE_NOTE,
    ADVERSARIAL_REVIEW,
    *(ROOT / f"controls/golden/{name}.yaml" for name in EXPECTED),
]

# These are prose lists where a YAML flow-style comma can silently split a sentence
# into valid-looking fragments while still passing JSON Schema. Enum/id arrays remain OK.
FLOW_PROSE_PATHS = {
    ("property", "losses"),
    ("property", "adversary"),
    ("property", "trusted_base"),
    ("property", "residuals"),
    ("applicability", "consequences"),
    ("applicability", "prerequisites"),
    ("ownership", "interfaces"),
    ("enforcement", "bypass_assumptions"),
}


def run_git(args: list[str], *, binary: bool = False):
    return subprocess.check_output(["git", *args], cwd=ROOT, text=not binary)


def frozen_baseline_check() -> dict:
    raw = run_git(["ls-tree", "-r", "-z", "--full-tree", BASELINE_HEAD], binary=True)
    entries = []
    for item in raw.split(b"\0"):
        if not item:
            continue
        meta, path_bytes = item.split(b"\t", 1)
        _mode, object_type, oid = meta.decode("ascii").split(" ", 2)
        if object_type != "blob":
            continue
        path = path_bytes.decode("utf-8", "surrogateescape")
        blob = run_git(["cat-file", "blob", oid], binary=True)
        expected_hash = hashlib.sha256(blob).hexdigest()
        live = ROOT / path
        if not live.is_file():
            entries.append({"path": path, "status": "missing", "expected_sha256": expected_hash})
            continue
        actual_hash = hashlib.sha256(live.read_bytes()).hexdigest()
        entries.append({
            "path": path,
            "status": "unchanged" if actual_hash == expected_hash else "changed",
            "expected_sha256": expected_hash,
            "actual_sha256": actual_hash,
        })
    changed = [x for x in entries if x["status"] != "unchanged"]
    return {
        "baseline_head": BASELINE_HEAD,
        "tracked_file_count": len(entries),
        "changed_or_missing_count": len(changed),
        "status": "pass" if not changed and len(entries) == 84 else "fail",
        "changed_or_missing": changed,
        "canonical_catalog_empty": _canonical_catalog_empty(),
    }


def _canonical_catalog_empty() -> bool:
    try:
        catalog = yaml.safe_load((ROOT / "controls/controls.yaml").read_text(encoding="utf-8"))
        return catalog == {
            "framework": "Secure Agentic SDLC Framework",
            "version": "0.1-bootstrap",
            "status": "research",
            "controls": [],
        }
    except Exception:
        return False


def source_register() -> dict[str, set[str]]:
    """Extract ID-to-URL relations from canonical register and linked source fragments."""
    files = [ROOT / "research/sources.md"]
    files += sorted((ROOT / "research/notes/wave1/sources").glob("*.md"))
    files += sorted((ROOT / "research/notes/wave1/reconciliation").glob("*-sources.md"))
    id_re = re.compile(r"\b(?:RI|RL|RP)-S\d{2}\b|\b[A-F]-S\d{2}\b")
    link_re = re.compile(r"\[[^\]]*\]\((https?://[^)\s]+)\)")
    bare_re = re.compile(r"https?://[^\s)>]+")
    result: dict[str, set[str]] = {}
    for file in files:
        if not file.exists():
            continue
        text = file.read_text(encoding="utf-8")
        headings = list(re.finditer(r"(?m)^#{2,4}\s+(.+?)\s*$", text))
        for i, heading in enumerate(headings):
            ids = set(id_re.findall(heading.group(1)))
            if not ids:
                continue
            end = headings[i + 1].start() if i + 1 < len(headings) else len(text)
            body = text[heading.end():end]
            urls = set(link_re.findall(body)) | set(bare_re.findall(body))
            for source_id in ids:
                result.setdefault(source_id, set()).update(urls)
    return result


def normalize_url(value: str) -> str:
    parts = urlsplit(value.strip())
    host = (parts.hostname or "").lower()
    port = parts.port
    netloc = host
    if port and not ((parts.scheme.lower() == "https" and port == 443) or (parts.scheme.lower() == "http" and port == 80)):
        netloc = f"{host}:{port}"
    path = unquote(parts.path).rstrip("/") or "/"
    # Query strings can select meaningful versions or files, so preserve them.
    return urlunsplit((parts.scheme.lower(), netloc, path, parts.query, ""))


def expand_schema_node(node: dict, schema: dict) -> dict:
    """Merge $ref/allOf object constraints without double-counting required keys."""
    merged: dict = {"type": node.get("type"), "required": set(node.get("required", [])), "properties": dict(node.get("properties", {}))}
    if "$ref" in node:
        target = schema
        for part in node["$ref"].removeprefix("#/").split("/"):
            target = target[part]
        ref_merged = expand_schema_node(target, schema)
        merged["required"].update(ref_merged["required"])
        merged["properties"].update(ref_merged["properties"])
        if not merged["type"]:
            merged["type"] = ref_merged["type"]
    for child in node.get("allOf", []):
        child_merged = expand_schema_node(child, schema)
        merged["required"].update(child_merged["required"])
        merged["properties"].update(child_merged["properties"])
        if not merged["type"]:
            merged["type"] = child_merged["type"]
    return merged


def recursive_required_occurrences(instance, schema_node: dict, schema: dict) -> int:
    merged = expand_schema_node(schema_node, schema)
    total = 0
    if isinstance(instance, dict):
        total += len(merged["required"])
        for key, value in instance.items():
            child_schema = merged["properties"].get(key)
            if child_schema is not None:
                total += recursive_required_occurrences(value, child_schema, schema)
    elif isinstance(instance, list):
        item_schema = schema_node.get("items")
        if item_schema is None and "$ref" in schema_node:
            item_schema = merged.get("items")
        if item_schema:
            for value in instance:
                total += recursive_required_occurrences(value, item_schema, schema)
    return total


def _path_tuple(path) -> tuple[str, ...]:
    return tuple(str(x) for x in path)


def find_flow_prose_sequences(yaml_text: str) -> list[dict]:
    root_node = yaml.compose(yaml_text)
    issues = []

    def walk(node, path=()):
        if isinstance(node, yaml.SequenceNode):
            relative = path[2:] if len(path) >= 2 and path[0] == "controls" and path[1].isdigit() else path
            prose_path = relative in FLOW_PROSE_PATHS
            if len(relative) == 3 and relative[0] == "assurance" and relative[1] in {"L1", "L2", "L3"} and relative[2] in {"requirements", "changed_assumptions"}:
                prose_path = True
            risky_items = [child for child in node.value if isinstance(child, yaml.ScalarNode) and child.style is None and (" " in child.value or "," in child.value)]
            if node.flow_style and prose_path and risky_items:
                issues.append({
                    "path": ".".join(relative),
                    "line": node.start_mark.line + 1,
                    "parsed_items": [child.value for child in node.value],
                    "unquoted_prose_items": [child.value for child in risky_items],
                })
            for index, child in enumerate(node.value):
                walk(child, path + (str(index),))
        elif isinstance(node, yaml.MappingNode):
            for key_node, value_node in node.value:
                key = key_node.value if isinstance(key_node, yaml.ScalarNode) else str(key_node.value)
                walk(value_node, path + (key,))
    if root_node:
        walk(root_node)
    return issues


def collect_parsed_prose_arrays(instance: dict) -> list[dict]:
    """Expose parsed prose arrays so reviewers can inspect what YAML actually means."""
    result = []

    def visit(value, path=()):
        if isinstance(value, dict):
            for key, child in value.items():
                visit(child, path + (str(key),))
        elif isinstance(value, list):
            relative = path[1:] if path and path[0] == "controls" else path
            is_prose = relative in FLOW_PROSE_PATHS
            if len(relative) == 3 and relative[0] == "assurance" and relative[1] in {"L1", "L2", "L3"} and relative[2] in {"requirements", "changed_assumptions"}:
                is_prose = True
            if is_prose:
                result.append({"path": ".".join(relative), "parsed_items": value})
            for index, child in enumerate(value):
                visit(child, path + (str(index),))

    visit(instance)
    return result


def extract_family_refs(record: dict) -> set[str]:
    notes = record.get("notes", "")
    return {f"{int(n):02d}" for n in re.findall(r"(?:W1-)?C(\d{2})\b", str(notes), flags=re.IGNORECASE)}


def check_reference_source(source_id: str, url: str, registry: dict[str, set[str]]) -> dict:
    ids = [x.strip() for x in re.split(r"[,/;]", source_id) if x.strip()]
    missing = [x for x in ids if x not in registry]
    known_urls = set().union(*(registry.get(x, set()) for x in ids)) if ids else set()
    norm_expected = {normalize_url(x) for x in known_urls}
    norm_actual = normalize_url(url)
    if missing:
        status = "unresolved_source_id"
    elif norm_actual in norm_expected:
        status = "match"
    else:
        status = "url_alias_or_mismatch"
    return {
        "source_id": source_id,
        "source_ids_expanded": ids,
        "registered_urls": sorted(known_urls),
        "url": url,
        "status": status,
    }


def validate_control(path: Path, schema: dict, validator: Draft202012Validator, registry: dict[str, set[str]], seen: dict) -> dict:
    result = {"path": str(path.relative_to(ROOT)), "status": "pending", "errors": [], "warnings": []}
    raw = path.read_text(encoding="utf-8")
    result["yaml_lines"] = len(raw.splitlines())
    result["flow_style_prose_lists"] = find_flow_prose_sequences(raw)
    for issue in result["flow_style_prose_lists"]:
        result["warnings"].append(f"prose array uses YAML flow style at {issue['path']} (line {issue['line']}); comma-separated prose may split into valid fragments")

    try:
        wrapper = yaml.safe_load(raw)
    except Exception as exc:
        result["status"] = "fail"
        result["errors"].append(f"YAML parse error: {exc}")
        return result
    if not isinstance(wrapper, dict) or set(wrapper) != {"schema_version", "controls"}:
        result["errors"].append("file root must contain exactly schema_version and controls")
        result["status"] = "fail"
        return result
    controls = wrapper.get("controls")
    if not isinstance(controls, list) or len(controls) != 1:
        result["errors"].append("each golden YAML must wrap exactly one control in controls[]")
        result["status"] = "fail"
        return result
    record = controls[0]
    if not isinstance(record, dict):
        result["errors"].append("controls[0] must be a mapping")
        result["status"] = "fail"
        return result

    result["parsed_prose_arrays"] = collect_parsed_prose_arrays(record)

    schema_errors = sorted(validator.iter_errors(wrapper), key=lambda e: list(e.absolute_path))
    result["schema_errors"] = [
        {"path": ".".join(map(str, error.absolute_path)) or "$", "message": error.message}
        for error in schema_errors
    ]
    if schema_errors:
        result["errors"].append(f"JSON Schema validation failed with {len(schema_errors)} error(s)")

    expected_id, expected_families = EXPECTED[path.stem]
    if record.get("id") != expected_id:
        result["errors"].append(f"record id must be {expected_id}")
    if not re.fullmatch(r"SASDLC-[A-Z][A-Z0-9]*-\d{3}", str(record.get("id", ""))):
        result["errors"].append("record id does not match SASDLC-[A-Z][A-Z0-9]*-NNN syntax")
    family_refs = extract_family_refs(record)
    result["family_refs_in_notes"] = sorted(family_refs)
    result["expected_family_refs"] = sorted(expected_families)
    if not family_refs:
        result["errors"].append("notes must explicitly cite at least one W1-C family reference")
    if any(not (1 <= int(n) <= 16) for n in family_refs):
        result["errors"].append("family reference in notes is outside W1-C01..W1-C16")
    if not expected_families.issubset(family_refs):
        result["errors"].append(f"notes must include expected primary family reference(s) {sorted(expected_families)}")
    result["additional_family_refs"] = sorted(family_refs - expected_families)

    # Explicitly check required ID uniqueness across all eight files.
    control_id = str(record.get("id", ""))
    if control_id in seen["controls"]:
        result["errors"].append(f"duplicate control id {control_id}")
    seen["controls"].add(control_id)
    predicates = record.get("property", {}).get("predicates", [])
    evidence = record.get("evidence", [])
    pred_ids = [str(p.get("id", "")) for p in predicates if isinstance(p, dict)]
    evid_ids = [str(e.get("id", "")) for e in evidence if isinstance(e, dict)]
    for kind, ids in (("predicates", pred_ids), ("evidence", evid_ids)):
        for item in ids:
            key = (kind, item)
            if key in seen[kind]:
                result["errors"].append(f"duplicate {kind[:-1]} id {item}")
            seen[kind].add(key)
    if len(set(pred_ids)) != len(pred_ids):
        result["errors"].append("duplicate predicate ID within record")
    if len(set(evid_ids)) != len(evid_ids):
        result["errors"].append("duplicate evidence ID within record")

    prefix = expected_id.split("-")[1]
    for item in pred_ids:
        if not re.fullmatch(re.escape(prefix) + r"-P[0-9]+", item):
            result["errors"].append(f"predicate id {item!r} must match {prefix}-P<number>")
    for item in evid_ids:
        if not re.fullmatch(re.escape(prefix) + r"-E[0-9]+", item):
            result["errors"].append(f"evidence id {item!r} must match {prefix}-E<number>")

    pred_set, evid_set = set(pred_ids), set(evid_ids)
    pred_to_evidence = {}
    for predicate in predicates:
        if not isinstance(predicate, dict):
            continue
        pid = str(predicate.get("id", ""))
        refs = [str(x).strip() for x in predicate.get("evidence_refs", [])]
        pred_to_evidence[pid] = set(refs)
        for eid in refs:
            if eid not in evid_set:
                result["errors"].append(f"predicate {pid} references unknown evidence id {eid}")
    for item in evidence:
        if not isinstance(item, dict):
            continue
        eid = str(item.get("id", ""))
        supports = [x.strip() for x in str(item.get("supports", "")).split(",") if x.strip()]
        if not supports:
            result["errors"].append(f"evidence {eid} has no comma-separated predicate IDs in supports")
        for pid in supports:
            if pid not in pred_set:
                result["errors"].append(f"evidence {eid} supports unknown predicate id {pid}")
            elif eid not in pred_to_evidence.get(pid, set()):
                result["errors"].append(f"reverse predicate/evidence mapping missing: {pid} does not list {eid}")
    for pid, refs in pred_to_evidence.items():
        for eid in refs:
            item = next((x for x in evidence if isinstance(x, dict) and str(x.get("id", "")) == eid), None)
            supported = {x.strip() for x in str(item.get("supports", "")).split(",")} if item else set()
            if pid not in supported:
                result["errors"].append(f"forward predicate/evidence mapping missing: {eid}.supports does not list {pid}")

    references = record.get("references", [])
    result["source_reference_checks"] = [
        check_reference_source(str(ref.get("source_id", "")), str(ref.get("url", "")), registry)
        for ref in references if isinstance(ref, dict)
    ]
    for check in result["source_reference_checks"]:
        if check["status"] == "unresolved_source_id":
            result["errors"].append(f"unresolved source id(s): {check['source_ids_expanded']}")
        elif check["status"] == "url_alias_or_mismatch":
            result["warnings"].append(f"source URL differs from registered URL(s) for {check['source_id']}; needs qualified alias review")

    try:
        result["direct_required_control_members"] = len(schema["$defs"]["control"]["required"])
        result["direct_required_wrapper_members"] = len(schema["required"])
        result["recursive_required_member_occurrences_control"] = recursive_required_occurrences(record, schema["$defs"]["control"], schema)
        result["recursive_required_member_occurrences_wrapper"] = recursive_required_occurrences(wrapper, schema, schema)
    except Exception as exc:
        result["warnings"].append(f"could not compute recursive required-member count: {exc}")

    result["record_id"] = control_id
    result["predicate_count"] = len(pred_ids)
    result["evidence_count"] = len(evid_ids)
    result["status"] = "fail" if result["errors"] else ("pass_with_warnings" if result["warnings"] else "pass")
    return result


def markdown_slug(text: str) -> str:
    text = re.sub(r"`([^`]*)`", r"\1", text.strip().lower())
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"[^\w\- ]", "", text, flags=re.UNICODE)
    return re.sub(r"\s", "-", text).strip("-")


def markdown_anchors(path: Path) -> set[str]:
    content = path.read_text(encoding="utf-8")
    anchors = set()
    counts: dict[str, int] = {}
    for heading in re.findall(r"(?m)^#{1,6}\s+(.+?)\s*#*\s*$", content):
        slug = markdown_slug(heading)
        suffix = counts.get(slug, 0)
        counts[slug] = suffix + 1
        anchors.add(slug if suffix == 0 else f"{slug}-{suffix}")
    anchors.update(re.findall(r"(?m)<a\s+(?:id|name)=['\"]([^'\"]+)['\"]", content, flags=re.I))
    return anchors


def check_markdown_links(paths: list[Path]) -> dict:
    issues = []
    checked = 0
    link_re = re.compile(r"(?<!!)\[[^\]]*\]\(<?([^\s)>]+)>?(?:\s+[^)]*)?\)")
    for md in paths:
        if not md.exists():
            continue
        text = md.read_text(encoding="utf-8")
        for match in link_re.finditer(text):
            target = match.group(1)
            parts = urlsplit(target)
            if parts.scheme or target.startswith("//"):
                continue
            checked += 1
            linked = (md.parent / unquote(parts.path)).resolve() if parts.path else md.resolve()
            if not linked.exists():
                issues.append({"file": str(md.relative_to(ROOT)), "target": target, "status": "missing_path"})
                continue
            if parts.fragment and linked.suffix.lower() == ".md":
                anchors = markdown_anchors(linked)
                fragment = unquote(parts.fragment)
                if fragment not in anchors:
                    issues.append({"file": str(md.relative_to(ROOT)), "target": target, "status": "missing_fragment"})
    return {"markdown_file_count": sum(1 for p in paths if p.exists()), "local_links_checked": checked, "issues": issues, "status": "pass" if not issues else "fail"}


def run_existing_shape_check() -> dict:
    if not SCHEMA_SHAPE_CHECK.exists():
        return {"status": "pending", "reason": "existing shape checker is missing"}
    proc = subprocess.run(
        [sys.executable, str(SCHEMA_SHAPE_CHECK), str(SCHEMA_PATH)],
        cwd=ROOT, capture_output=True, text=True,
    )
    has_14_negatives = bool(re.search(r"Rejected\s+14\s+invalid shapes:", proc.stdout))
    return {
        "status": "pass" if proc.returncode == 0 and has_14_negatives else "fail",
        "return_code": proc.returncode,
        "fourteen_negative_shapes_confirmed": has_14_negatives,
        "stdout": proc.stdout.strip(),
        "stderr": proc.stderr.strip(),
        "scope": "synthetic schema-shape checks only; no semantic or runtime validation",
    }


def reviewed_yaml_hashes() -> dict:
    if not ADVERSARIAL_REVIEW.exists():
        return {"status": "fail", "files": [], "errors": ["adversarial review report is missing"]}
    text = ADVERSARIAL_REVIEW.read_text(encoding="utf-8")
    marker = "Reviewed SHA-256 snapshots follow."
    section = text.split(marker, 1)[1] if marker in text else ""
    parsed = re.findall(r"(?m)^\|\s*([^|]+\.yaml)\s*\|\s*`([0-9a-f]{64})`\s*\|\s*$", section)
    expected_names = {f"{name}.yaml" for name in EXPECTED}
    actual_by_name = {name.strip(): digest for name, digest in parsed}
    errors = []
    if not section:
        errors.append("reviewed YAML snapshot section is missing")
    if len(parsed) != len(actual_by_name):
        errors.append("reviewed YAML snapshot table has duplicate filenames")
    missing = sorted(expected_names - set(actual_by_name))
    extra = sorted(set(actual_by_name) - expected_names)
    if missing:
        errors.append(f"reviewed YAML snapshot table is missing: {missing}")
    if extra:
        errors.append(f"reviewed YAML snapshot table has unexpected entries: {extra}")
    files = []
    for name in sorted(expected_names):
        path = ROOT / "controls/golden" / name
        expected_hash = actual_by_name.get(name)
        actual_hash = hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None
        status = "match" if expected_hash and actual_hash == expected_hash else "mismatch"
        if status != "match":
            errors.append(f"reviewed hash does not match final YAML: {name}")
        files.append({"path": str(path.relative_to(ROOT)), "reviewed_sha256": expected_hash, "actual_sha256": actual_hash, "status": status})
    return {"status": "pass" if not errors else "fail", "files": files, "errors": errors}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--require-complete", action="store_true", help="treat missing final outputs as failures")
    args = parser.parse_args()

    report = {
        "validator": "Wave 2 golden mechanical validation",
        "baseline": frozen_baseline_check(),
        "schema": {"path": str(SCHEMA_PATH.relative_to(ROOT))},
        "required_outputs": [],
        "controls": [],
        "markdown_links": {},
        "existing_schema_shape_check": {},
        "complete_mode": args.require_complete,
        "limitations": [
            "Schema shape and deterministic traceability checks do not establish semantic sufficiency, deployment conformance, or runtime security.",
            "Flow-style prose lists are warned because commas may create valid but unintended list fragments; reviewers must inspect parsed YAML and require block or safely quoted prose.",
            "External URLs are compared with registered URL(s) only; current online availability is outside this mechanical validator.",
        ],
    }

    output_states = []
    for path in EXPECTED_OUTPUTS:
        state = "present" if path.is_file() else "missing"
        output_states.append({"path": str(path.relative_to(ROOT)), "status": state})
    report["required_outputs"] = output_states

    try:
        schema = yaml.safe_load(SCHEMA_PATH.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(schema)
        if schema.get("$schema") != "https://json-schema.org/draft/2020-12/schema":
            raise ValueError("canonical schema $schema is not Draft 2020-12")
        validator = Draft202012Validator(schema, format_checker=FormatChecker())
        report["schema"].update({"status": "pass", "draft": schema["$schema"]})
    except Exception as exc:
        report["schema"].update({"status": "fail", "error": str(exc)})
        schema, validator = {}, None

    registry = source_register()
    report["registered_source_id_count"] = len(registry)
    seen = {"controls": set(), "predicates": set(), "evidence": set()}
    for name in EXPECTED:
        path = ROOT / f"controls/golden/{name}.yaml"
        if not path.is_file():
            report["controls"].append({"path": str(path.relative_to(ROOT)), "status": "pending", "reason": "draft file not present yet"})
            continue
        if validator is None:
            report["controls"].append({"path": str(path.relative_to(ROOT)), "status": "fail", "errors": ["canonical schema unavailable"]})
            continue
        report["controls"].append(validate_control(path, schema, validator, registry, seen))

    report["control_totals"] = {
        "predicate_count": sum(x.get("predicate_count", 0) for x in report["controls"]),
        "evidence_count": sum(x.get("evidence_count", 0) for x in report["controls"]),
        "yaml_line_count": sum(x.get("yaml_lines", 0) for x in report["controls"]),
        "source_reference_count": sum(len(x.get("source_reference_checks", [])) for x in report["controls"]),
    }

    md_paths = [FAMILY_MAP, HUMAN_GUIDE, SCHEMA_REVIEW, DECISION_RECORD, EVIDENCE_NOTE, ADVERSARIAL_REVIEW]
    md_paths += sorted((ROOT / "research/notes/wave2").glob("*.md"))
    # Deduplicate while retaining order.
    md_paths = list(dict.fromkeys(md_paths))
    report["markdown_links"] = check_markdown_links(md_paths)
    report["existing_schema_shape_check"] = run_existing_shape_check()
    report["reviewed_yaml_hashes"] = reviewed_yaml_hashes()
    report["supporting_artifacts"] = [
        {"path": str(VALIDATOR_PATH.relative_to(ROOT)), "status": "present" if VALIDATOR_PATH.is_file() else "missing"},
        {"path": str(RESULTS_PATH.relative_to(ROOT)), "status": "present" if RESULTS_PATH.is_file() else "missing"},
    ]
    if ADVERSARIAL_REVIEW.exists():
        review_text = ADVERSARIAL_REVIEW.read_text(encoding="utf-8")
        status_line = re.search(r"(?m)^\*\*Status:\s*(.*?)\*\*", review_text, re.I)
        status_text = status_line.group(1).strip().lower() if status_line else ""
        if "pending" in status_text:
            review_status = "pending_root_adjudication"
        elif "complete" in status_text or "final" in status_text:
            review_status = "complete"
        elif status_text:
            review_status = "in_progress_or_unrecognized"
        else:
            review_status = "unmarked_or_unrecognized"
        report["adversarial_review"] = {
            "path": str(ADVERSARIAL_REVIEW.relative_to(ROOT)),
            "status_marker": review_status,
        }
    else:
        report["adversarial_review"] = {"path": str(ADVERSARIAL_REVIEW.relative_to(ROOT)), "status_marker": "missing"}

    all_present = all(x["status"] == "present" for x in output_states)
    failures = []
    if report["baseline"]["status"] != "pass":
        failures.append("frozen tracked-file baseline changed or has unexpected file count")
    if not report["baseline"]["canonical_catalog_empty"]:
        failures.append("main canonical controls catalog is not the frozen empty catalog")
    if report["schema"].get("status") != "pass":
        failures.append("canonical schema check failed")
    if report["markdown_links"]["status"] != "pass":
        failures.append("Markdown local link/fragment check failed")
    if report["existing_schema_shape_check"]["status"] != "pass":
        failures.append("existing schema shape checker failed")
    for control in report["controls"]:
        if control["status"] == "fail":
            failures.append(f"control validation failed: {control['path']}")
    if sum(x["status"].startswith("pass") for x in report["controls"]) != 8:
        failures.append("exactly eight golden controls did not pass validation")
    if report["control_totals"]["predicate_count"] != 19 or report["control_totals"]["evidence_count"] != 18:
        failures.append("golden predicate/evidence totals differ from the approved 19/18 snapshot")
    if report["control_totals"]["source_reference_count"] != 19:
        failures.append("golden YAML source-reference total differs from the approved count of 19")
    if any(x["status"] != "present" for x in report["supporting_artifacts"]):
        failures.append("supporting validator or result artifact is missing")
    if report["reviewed_yaml_hashes"]["status"] != "pass":
        failures.append("final YAML bytes differ from adversarially reviewed SHA-256 snapshots")
    if args.require_complete and not all_present:
        failures.append("required final outputs are missing")
    review_complete = report["adversarial_review"]["status_marker"] == "complete"
    if args.require_complete and not review_complete:
        failures.append("adversarial review is missing, unmarked, or still in progress")
    controls_complete = all(x["status"].startswith("pass") for x in report["controls"])
    report["complete"] = all_present and review_complete and controls_complete and not failures
    report["status"] = "fail" if failures else ("pass" if report["complete"] else "incomplete")
    report["failures"] = failures

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    output_path = OUTPUT_DIR / "results.json"
    output_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({
        "status": report["status"],
        "complete": report["complete"],
        "tracked_baseline": report["baseline"]["status"],
        "controls_present": sum(x["status"] not in ("pending",) for x in report["controls"]),
        "controls_pending": sum(x["status"] == "pending" for x in report["controls"]),
        "controls_pass": sum(x["status"].startswith("pass") for x in report["controls"]),
        "controls_fail": sum(x["status"] == "fail" for x in report["controls"]),
        "schema": report["schema"].get("status"),
        "local_link_issues": len(report["markdown_links"].get("issues", [])),
        "required_output_missing": sum(x["status"] == "missing" for x in output_states),
        "results": str(output_path.relative_to(ROOT)),
    }, indent=2))
    return 1 if report["status"] == "fail" else 0


if __name__ == "__main__":
    raise SystemExit(main())
