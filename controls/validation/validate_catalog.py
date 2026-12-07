#!/usr/bin/env python3
"""Validate Wave 2 catalog records and the separate navigation index.

This checks shape and cross-reference consistency. It cannot establish that a
control is secure, applicable, sufficient, or correctly interpreted.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import subprocess
from pathlib import Path
from urllib.parse import unquote, urlsplit, urlunsplit

import yaml
from jsonschema import Draft202012Validator, FormatChecker

from history_provenance import resolve_revision

ROOT = Path(__file__).resolve().parents[2]
CONTROL_SCHEMA = ROOT / "controls/control-schema.yaml"
DEFAULT_INDEX = ROOT / "controls/catalog-index.yaml"
DEFAULT_CATALOG = ROOT / "controls/controls.yaml"
DEFAULT_GOLDEN_DIR = ROOT / "controls/golden"
REQUIRED_OUTPUTS = [
    ROOT / "controls/CONTROL-CATALOG.md",
    ROOT / "controls/CONTROL-FAMILY-MAP.md",
    ROOT / "controls/CONTROL-DEPENDENCY-GRAPH.md",
    *(ROOT / f"controls/families/W1-C{i:02d}.md" for i in range(1, 17)),
    ROOT / "research/notes/wave2/CONTROL-DERIVATION-LOG.md",
    ROOT / "research/notes/wave2/CONTROL-EVIDENCE-REGISTER.md",
    ROOT / "research/notes/wave2/CONTROL-ADVERSARIAL-REVIEW.md",
    ROOT / "research/notes/wave2/CONTROL-TRACEABILITY.md",
    ROOT / "research/notes/wave2/WAVE2-DECISION.md",
    ROOT / "assessment/README.md",
    ROOT / "assessment/ASSESSMENT-MODEL-NOTES.md",
]
FAMILIES = {f"W1-C{i:02d}" for i in range(1, 17)}
CONTROL_ID = re.compile(r"^SASDLC-[A-Z][A-Z0-9]*-[0-9]{3}$")
LOCAL_ID = re.compile(r"^[A-Z][A-Z0-9]*(?:-[A-Z0-9]+)*$")
BASELINE_HEAD = "7f57d0e39e3c3336e796558d5edc14c67f35941b"
GOLDEN_COMMIT = "5fd34ad"
APPROVED_GOLDEN_COMMIT = GOLDEN_COMMIT
MUTABLE_BASELINE_PATHS = {
    "controls/controls.yaml", "controls/CONTROL-FAMILY-MAP.md",
}
STATUS_ONLY_PATHS = {"README.md", "FRAMEWORK.md", "CONTRIBUTING.md"}
ROOT_REVIEWED_STATUS_HASHES = {
    "README.md": "c217f29d0d97c05d25386be1d9a6b887da2c38c7be1171d33415f5d27619db20",
    "FRAMEWORK.md": "b7fa7db06dc3b624edbce14d8d73c9e1323e4727be27f4a840052b7da782026d",
    "CONTRIBUTING.md": "a64096ba6733c87c9664aa0685b46d84746d7c3280c233d48fd1380b72f5d9b6",
}
APPEND_ONLY_PATHS = {"research/sources.md"}
APPROVED_GOLDEN_IDS = {
    "SASDLC-AUTH-001", "SASDLC-DELEG-001", "SASDLC-EXEC-001", "SASDLC-EGRESS-001",
    "SASDLC-SUPPLY-001", "SASDLC-ACCEPT-001", "SASDLC-EVID-001", "SASDLC-REVOKE-001",
}
SOURCE_ID = re.compile(r"\b(?:RI|RL|RP)-S\d{2}\b|\b[A-F]-S\d{2}\b")
LINK_RE = re.compile(r"\[[^\]]*\]\((https?://[^)\s]+)\)")
BARE_RE = re.compile(r"https?://[^\s)>]+")


def norm_url(value: str) -> str:
    p = urlsplit(value.strip())
    host = (p.hostname or "").lower()
    port = p.port
    netloc = host
    if port and not ((p.scheme.lower() == "https" and port == 443) or (p.scheme.lower() == "http" and port == 80)):
        netloc = f"{host}:{port}"
    path = unquote(p.path).rstrip("/") or "/"
    return urlunsplit((p.scheme.lower(), netloc, path, p.query, ""))


def git_blob(revision: str, path: str) -> bytes:
    return subprocess.check_output(["git", "show", f"{resolve_revision(ROOT, revision)}:{path}"], cwd=ROOT)


def tree_blobs(revision: str) -> dict[str, bytes]:
    raw = subprocess.check_output(["git", "ls-tree", "-r", "-z", "--full-tree", resolve_revision(ROOT, revision)], cwd=ROOT)
    result = {}
    for item in raw.split(b"\0"):
        if not item:
            continue
        meta, path_bytes = item.split(b"\t", 1)
        _mode, kind, oid = meta.decode("ascii").split(" ", 2)
        if kind == "blob":
            path = path_bytes.decode("utf-8", "surrogateescape")
            result[path] = subprocess.check_output(["git", "cat-file", "blob", oid], cwd=ROOT)
    return result


def status_only_change(before: bytes, after: bytes) -> bool:
    try:
        old = before.decode("utf-8").splitlines(keepends=True)
        new = after.decode("utf-8").splitlines(keepends=True)
    except UnicodeDecodeError:
        return False
    pattern = re.compile(r"^\s*(?:\*\*)?Status(?:\*\*)?\s*:", re.IGNORECASE)
    def strip_status(lines):
        return [line for line in lines if not pattern.match(line)]
    return strip_status(old) == strip_status(new) and old != new


def preservation_check() -> dict:
    checks = []
    errors = []
    for revision, label in ((BASELINE_HEAD, "pre-golden"), (GOLDEN_COMMIT, "golden-approval")):
        try:
            blobs = tree_blobs(revision)
        except Exception as exc:
            errors.append(f"cannot read {label} baseline {revision}: {exc}")
            continue
        changed = []
        for path, expected in blobs.items():
            live = ROOT / path
            if not live.is_file():
                changed.append({"path": path, "status": "missing"})
                errors.append(f"{path} is missing from the working tree; cannot establish preservation of {label} baseline")
                continue
            actual = live.read_bytes()
            if actual == expected:
                continue
            if path in MUTABLE_BASELINE_PATHS:
                changed.append({"path": path, "status": "authorized catalog/family-map update"})
                continue
            if path in APPEND_ONLY_PATHS and actual.startswith(expected):
                changed.append({"path": path, "status": "append-only source-register update"})
                continue
            if path in STATUS_ONLY_PATHS and hashlib.sha256(actual).hexdigest() == ROOT_REVIEWED_STATUS_HASHES.get(path):
                changed.append({"path": path, "status": "exact root-reviewed status/catalog workflow update"})
                continue
            changed.append({"path": path, "status": "unexpected change"})
            errors.append(f"{path} differs from {label} baseline outside its allowed change rule")
        checks.append({"name": label, "revision": revision, "tracked_blob_count": len(blobs), "changed_count": len(changed), "changed": changed})
    return {"status": "pass" if not errors else "fail", "errors": errors, "checks": checks}


def source_registry() -> dict[str, set[str]]:
    files = [ROOT / "research/sources.md"]
    files += sorted((ROOT / "research/notes/wave1/sources").glob("*.md"))
    files += sorted((ROOT / "research/notes/wave1/reconciliation").glob("*-sources.md"))
    result: dict[str, set[str]] = {}
    for path in files:
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8")
        headings = list(re.finditer(r"(?m)^#{2,4}\s+(.+?)\s*$", text))
        for i, heading in enumerate(headings):
            ids = set(SOURCE_ID.findall(heading.group(1)))
            if not ids:
                continue
            end = headings[i + 1].start() if i + 1 < len(headings) else len(text)
            body = text[heading.end():end]
            urls = set(LINK_RE.findall(body)) | set(BARE_RE.findall(body))
            for sid in ids:
                result.setdefault(sid, set()).update(norm_url(url) for url in urls)
    return result


class UniqueKeyLoader(yaml.SafeLoader):
    pass


def _construct_mapping(loader, node, deep=False):
    mapping = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node, deep=deep)
        if key in mapping:
            raise ValueError(f"duplicate YAML key {key!r} at line {key_node.start_mark.line + 1}")
        mapping[key] = loader.construct_object(value_node, deep=deep)
    return mapping


UniqueKeyLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, _construct_mapping)


def load_yaml(path: Path):
    try:
        return yaml.load(path.read_text(encoding="utf-8"), Loader=UniqueKeyLoader)
    except Exception as exc:
        raise ValueError(f"{path}: YAML parse error: {exc}") from exc


def load_catalog(path: Path) -> tuple[dict, list[dict]]:
    data = load_yaml(path)
    if not isinstance(data, dict) or not isinstance(data.get("controls"), list):
        raise ValueError(f"{path}: expected object with a controls array")
    return data, data["controls"]


def load_golden_records(directory: Path) -> tuple[list[dict], list[str]]:
    records: list[dict] = []
    problems: list[str] = []
    for path in sorted(directory.glob("*.yaml")):
        try:
            data = load_yaml(path)
            if not isinstance(data, dict) or data.get("schema_version") != "wave1.5-proposed" or not isinstance(data.get("controls"), list):
                problems.append(f"{path.relative_to(ROOT)}: expected wave1.5-proposed wrapper")
                continue
            if len(data["controls"]) != 1:
                problems.append(f"{path.relative_to(ROOT)}: expected exactly one record, found {len(data['controls'])}")
                continue
            records.append(data["controls"][0])
        except ValueError as exc:
            problems.append(str(exc))
    return records, problems


def load_index(path: Path) -> tuple[dict, list[dict]]:
    data = load_yaml(path)
    if not isinstance(data, dict) or data.get("schema_version") != "wave2-index-1" or not isinstance(data.get("controls"), list):
        raise ValueError(f"{path}: expected wave2-index-1 object with controls array")
    return data, data["controls"]


def split_ids(value) -> set[str]:
    if isinstance(value, str):
        return {x.strip() for x in value.split(",") if x.strip()}
    if isinstance(value, list):
        out = set()
        for item in value:
            out.update(x.strip() for x in str(item).split(",") if x.strip())
        return out
    return set()


def markdown_slug(text: str) -> str:
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"\[([^]]+)\]\([^)]*\)", r"\1", text)
    text = text.strip().lower()
    text = re.sub(r"[^a-z0-9 _-]", "", text)
    # GitHub's heading slugger replaces each space before punctuation removal;
    # spaces on both sides of an em dash therefore leave a double hyphen.
    return re.sub(r"\s", "-", text).strip("-")


def check_local_markdown_links(paths: list[Path], allowed_pending_fragments: set[str] | None = None) -> list[dict]:
    issues = []
    allowed_pending_fragments = allowed_pending_fragments or set()
    link_re = re.compile(r"!?\[[^]]*\]\(([^)]+)\)")
    for source in paths:
        if not source.is_file():
            continue
        text = source.read_text(encoding="utf-8")
        for match in link_re.finditer(text):
            target = match.group(1).strip().strip("<>")
            if not target or target.startswith(("http://", "https://", "mailto:", "data:")):
                continue
            parts = urlsplit(target)
            path_text = unquote(parts.path)
            destination = (source.parent / path_text).resolve() if path_text else source.resolve()
            if not destination.exists():
                issues.append({"path": str(source.relative_to(ROOT)) if source.is_relative_to(ROOT) else str(source), "target": target, "problem": "missing local file"})
                continue
            if parts.fragment:
                target_text = destination.read_text(encoding="utf-8", errors="replace")
                anchors = set(re.findall(r"(?i)<a\s+(?:id|name)=['\"]([^'\"]+)", target_text))
                headings = re.findall(r"(?m)^#{1,6}\s+(.+?)\s*#*\s*$", target_text)
                anchors.update(markdown_slug(h) for h in headings)
                fragment = unquote(parts.fragment).lower()
                if fragment not in {a.lower() for a in anchors} and fragment not in allowed_pending_fragments:
                    issues.append({"path": str(source.relative_to(ROOT)) if source.is_relative_to(ROOT) else str(source), "target": target, "problem": "missing local fragment"})
    return issues


def validate(args) -> dict:
    issues: list[dict] = []
    warnings: list[dict] = []
    pending: list[str] = []

    def issue(code, message):
        issues.append({"code": code, "message": message})

    def warn(code, message):
        warnings.append({"code": code, "message": message})

    schema = load_yaml(CONTROL_SCHEMA)
    Draft202012Validator.check_schema(schema)
    schema_validator = Draft202012Validator(schema, format_checker=FormatChecker())
    index_data, index_entries = load_index(args.index)
    catalog_data, records = load_catalog(args.catalog)
    for err in schema_validator.iter_errors(catalog_data):
        where = "/".join(str(part) for part in err.absolute_path)
        issue("catalog_schema", f"{where or '<root>'}: {err.message}")
    golden_records, golden_issues = load_golden_records(args.golden_dir)
    for msg in golden_issues:
        issue("golden_wrapper", msg)

    id_to_record: dict[str, dict] = {}
    record_origin: dict[str, str] = {}
    for record in records:
        if not isinstance(record, dict):
            issue("record_type", "catalog controls must be objects")
            continue
        cid = str(record.get("id", ""))
        if not CONTROL_ID.fullmatch(cid):
            issue("control_id", f"invalid control ID: {cid!r}")
        if cid in id_to_record:
            issue("duplicate_control", f"duplicate catalog control ID {cid}")
        else:
            id_to_record[cid] = record
            record_origin[cid] = "controls/controls.yaml"
        for err in schema_validator.iter_errors({"schema_version": "wave1.5-proposed", "controls": [record]}):
            where = "/".join(str(part) for part in err.absolute_path)
            issue("schema", f"{cid or '<missing id>'} {where}: {err.message}")

    golden_by_id: dict[str, dict] = {}
    golden_hashes: dict[str, str] = {}
    for path in sorted(args.golden_dir.glob("*.yaml")):
        try:
            data = load_yaml(path)
        except ValueError:
            continue
        if isinstance(data, dict) and isinstance(data.get("controls"), list) and len(data["controls"]) == 1:
            record = data["controls"][0]
            cid = str(record.get("id", "")) if isinstance(record, dict) else ""
            if cid in golden_by_id:
                issue("duplicate_golden", f"duplicate golden control ID {cid}")
            golden_by_id[cid] = record
            golden_hashes[path.name] = hashlib.sha256(path.read_bytes()).hexdigest()
            for err in schema_validator.iter_errors({"schema_version": "wave1.5-proposed", "controls": [record]}):
                where = "/".join(str(part) for part in err.absolute_path)
                issue("golden_schema", f"{path.name} {where}: {err.message}")
            if cid in id_to_record and id_to_record[cid] != record:
                issue("golden_mismatch", f"catalog record {cid} differs from approved golden YAML")
            elif cid not in id_to_record:
                if args.allow_partial:
                    pending.append(f"approved golden record {cid} is not yet integrated into controls/controls.yaml")
                else:
                    issue("golden_missing", f"approved golden record {cid} is absent from controls/controls.yaml")

    if set(golden_by_id) != APPROVED_GOLDEN_IDS:
        issue("golden_set", f"approved Golden ID set changed: {sorted(set(golden_by_id))}")
    if len(list(args.golden_dir.glob("*.yaml"))) != len(APPROVED_GOLDEN_IDS):
        issue("golden_file_count", "expected exactly eight approved Golden YAML files")
    if args.golden_dir.resolve() == DEFAULT_GOLDEN_DIR.resolve():
        for path in sorted(DEFAULT_GOLDEN_DIR.glob("*.yaml")):
            rel = path.relative_to(ROOT).as_posix()
            try:
                expected = git_blob(APPROVED_GOLDEN_COMMIT, rel)
                if path.read_bytes() != expected:
                    issue("golden_history", f"approved Golden file changed since {APPROVED_GOLDEN_COMMIT}: {rel}")
            except Exception as exc:
                issue("golden_history", f"could not verify Golden history for {rel}: {exc}")

    idx: dict[str, dict] = {}
    family_coverage: set[str] = set()
    for entry in index_entries:
        if not isinstance(entry, dict):
            issue("index_entry", "index controls entries must be objects")
            continue
        cid = str(entry.get("id", ""))
        allowed_entry_keys = {"id", "primary_family", "additional_families", "classification", "dependencies", "shared_enforcement", "shared_evidence"}
        unknown_entry_keys = set(entry) - allowed_entry_keys
        missing_entry_keys = allowed_entry_keys - set(entry)
        if unknown_entry_keys:
            issue("index_unknown_key", f"{cid}: unknown index keys {sorted(unknown_entry_keys)}")
        if missing_entry_keys:
            issue("index_missing_key", f"{cid}: missing index keys {sorted(missing_entry_keys)}")
        if cid in idx:
            issue("duplicate_index_id", f"duplicate index control ID {cid}")
        idx[cid] = entry
        if not CONTROL_ID.fullmatch(cid):
            issue("index_control_id", f"invalid index control ID: {cid!r}")
        primary = entry.get("primary_family")
        additional = entry.get("additional_families", [])
        if primary not in FAMILIES:
            issue("primary_family", f"{cid}: invalid primary family {primary!r}")
        else:
            family_coverage.add(primary)
        if not isinstance(additional, list):
            issue("additional_families", f"{cid}: additional_families must be an array")
            additional = []
        for family in additional:
            if family not in FAMILIES:
                issue("additional_family", f"{cid}: invalid additional family {family!r}")
            family_coverage.add(family)
        if entry.get("classification") not in {"CONVENTIONAL", "AGENTIC", "MIXED"}:
            issue("classification", f"{cid}: classification must be CONVENTIONAL, AGENTIC, or MIXED")
        for field in ("shared_enforcement", "shared_evidence"):
            value = entry.get(field)
            if not isinstance(value, list) or any(not isinstance(item, str) or not item.strip() for item in value):
                issue("index_text_array", f"{cid}: {field} must be an array of non-empty strings")
        deps = entry.get("dependencies")
        if not isinstance(deps, list):
            issue("dependencies", f"{cid}: dependencies must be an array")
            continue
        seen_deps = set()
        for dep in deps:
            dep_keys = {"control", "kind", "when"}
            if not isinstance(dep, dict) or set(dep) != dep_keys or dep.get("kind") not in {"prerequisite", "supporting"} or not CONTROL_ID.fullmatch(str(dep.get("control", ""))) or not isinstance(dep.get("when"), str) or not dep.get("when", "").strip():
                issue("dependency_shape", f"{cid}: malformed dependency {dep!r}")
                continue
            target = dep["control"]
            if target == cid:
                issue("self_dependency", f"{cid}: self-dependency")
            if target in seen_deps:
                issue("duplicate_dependency", f"{cid}: duplicate dependency on {target}")
            seen_deps.add(target)
            if "when" in dep and (not isinstance(dep["when"], str) or not dep["when"].strip()):
                issue("dependency_when", f"{cid}: when must be a non-empty condition if present")
            if target not in id_to_record:
                if args.allow_partial:
                    pending.append(f"dependency target {target} referenced by {cid} is not yet in controls/controls.yaml")
                else:
                    issue("dependency_target", f"{cid}: unresolved dependency target {target}")

    catalog_ids = set(id_to_record)
    index_ids = set(idx)
    if catalog_ids - index_ids:
        absent = sorted(catalog_ids - index_ids)
        if args.allow_partial:
            pending.append(f"{len(absent)} catalog controls lack index metadata: {', '.join(absent)}")
        else:
            issue("index_missing", f"catalog records missing index metadata: {', '.join(absent)}")
    if index_ids - catalog_ids:
        absent = sorted(index_ids - catalog_ids)
        if args.allow_partial:
            pending.append(f"{len(absent)} index controls are not yet in controls/controls.yaml: {', '.join(absent)}")
        else:
            issue("catalog_missing", f"index controls missing catalog records: {', '.join(absent)}")
    missing_families = sorted(FAMILIES - family_coverage)
    if missing_families:
        if args.allow_partial:
            pending.append(f"families not yet represented in index: {', '.join(missing_families)}")
        else:
            issue("family_coverage", f"index does not account for all 16 families: {', '.join(missing_families)}")

    # Check global local identifier uniqueness and reciprocal predicate/evidence links.
    global_local_ids: dict[str, str] = {}
    for cid, record in id_to_record.items():
        predicates = record.get("property", {}).get("predicates", [])
        evidence = record.get("evidence", [])
        pred_ids = set()
        evidence_ids = set()
        for pred in predicates:
            pid = str(pred.get("id", ""))
            if not LOCAL_ID.fullmatch(pid):
                issue("predicate_id", f"{cid}: invalid predicate ID {pid!r}")
            if pid in global_local_ids:
                issue("duplicate_local_id", f"{pid} occurs in {global_local_ids[pid]} and {cid}")
            global_local_ids[pid] = cid
            pred_ids.add(pid)
        for ev in evidence:
            eid = str(ev.get("id", ""))
            if not LOCAL_ID.fullmatch(eid):
                issue("evidence_id", f"{cid}: invalid evidence ID {eid!r}")
            if eid in global_local_ids:
                issue("duplicate_local_id", f"{eid} occurs in {global_local_ids[eid]} and {cid}")
            global_local_ids[eid] = cid
            evidence_ids.add(eid)
        pred_links: dict[str, set[str]] = {}
        for pred in predicates:
            pid = str(pred.get("id", ""))
            refs = split_ids(pred.get("evidence_refs", []))
            if not refs:
                issue("empty_predicate_evidence_refs",
                      f"{cid}/{pid}: evidence_refs must resolve to at least one evidence ID")
            pred_links[pid] = refs
            unknown = refs - evidence_ids
            if unknown:
                issue("predicate_evidence_ref", f"{cid}/{pid}: unknown evidence refs {sorted(unknown)}")
        evidence_links: dict[str, set[str]] = {}
        for ev in evidence:
            eid = str(ev.get("id", ""))
            supports = split_ids(ev.get("supports", []))
            if not supports:
                issue("empty_evidence_predicate_refs",
                      f"{cid}/{eid}: supports must resolve to at least one predicate ID")
            evidence_links[eid] = supports
            unknown = supports - pred_ids
            if unknown:
                issue("evidence_predicate_ref", f"{cid}/{eid}: unknown predicate refs {sorted(unknown)}")
        for pid, refs in pred_links.items():
            for eid in refs:
                if pid not in evidence_links.get(eid, set()):
                    issue("nonreciprocal_reference", f"{cid}: {pid} references {eid}, but {eid} does not support {pid}")
        for eid, supports in evidence_links.items():
            for pid in supports:
                if eid not in pred_links.get(pid, set()):
                    issue("nonreciprocal_reference", f"{cid}: {eid} supports {pid}, but {pid} does not reference {eid}")

    registry = source_registry()
    alias_warnings = []
    for cid, record in id_to_record.items():
        for ref in record.get("references", []):
            sid, url = str(ref.get("source_id", "")), str(ref.get("url", ""))
            if sid not in registry:
                issue("source_id", f"{cid}: source ID {sid!r} not found in source register")
                continue
            normalized = norm_url(url)
            if normalized not in registry[sid]:
                alias_warnings.append({"control": cid, "source_id": sid, "url": url, "registered_urls": sorted(registry[sid])})
    for row in alias_warnings:
        issue("source_url_mismatch", f"{row['control']}: {row['source_id']} URL does not match a registered canonical URL")

    link_paths = [path for path in REQUIRED_OUTPUTS if path.suffix.lower() == ".md"]
    link_paths += [ROOT / name for name in ("README.md", "FRAMEWORK.md", "CONTRIBUTING.md")]
    link_paths += [ROOT / "controls/GOLDEN-CONTROL-SCHEMA-REVIEW.md", ROOT / "research/sources.md"]
    link_paths = [path for path in link_paths if path.is_file()]
    if args.require_complete:
        missing_outputs = [str(path.relative_to(ROOT)) for path in REQUIRED_OUTPUTS if not path.is_file()]
        for path in missing_outputs:
            issue("required_output", f"required output missing: {path}")
    dependency_targets = {dep.get("control") for entry in index_entries if isinstance(entry, dict) for dep in entry.get("dependencies", []) if isinstance(dep, dict)}
    missing_ids = (index_ids | dependency_targets) - catalog_ids
    pending_fragments = {f"control-{cid.lower()}" for cid in missing_ids} if args.allow_partial else set()
    local_link_issues = check_local_markdown_links(link_paths, pending_fragments)
    baseline = preservation_check() if not getattr(args, "skip_baseline", False) else {"status":"skipped","checks":[],"errors":[]}
    if baseline["status"] == "fail":
        for msg in baseline["errors"]:
            issue("preservation", msg)
    for link in local_link_issues:
        issue("local_link", f"{link['path']}: {link['target']} ({link['problem']})")

    return {
        "status": "fail" if issues else ("partial" if args.allow_partial else "pass"),
        "mode": "partial" if args.allow_partial else "strict",
        "catalog": str(args.catalog.relative_to(ROOT) if args.catalog.is_relative_to(ROOT) else args.catalog),
        "index": str(args.index.relative_to(ROOT) if args.index.is_relative_to(ROOT) else args.index),
        "counts": {
            "catalog_controls": len(records),
            "index_controls": len(index_entries),
            "golden_records": len(golden_by_id),
            "families_covered": len(family_coverage),
            "dependencies": sum(len(e.get("dependencies", [])) for e in index_entries if isinstance(e, dict)),
            "source_references": sum(len(r.get("references", [])) for r in records if isinstance(r, dict)),
            "predicates": sum(len(r.get("property", {}).get("predicates", [])) for r in records if isinstance(r, dict)),
            "evidence": sum(len(r.get("evidence", [])) for r in records if isinstance(r, dict)),
        },
        "golden_sha256": golden_hashes,
        "pending": sorted(set(pending)),
        "required_outputs_missing": [str(path.relative_to(ROOT)) for path in REQUIRED_OUTPUTS if args.require_complete and not path.is_file()],
        "local_markdown_link_issues": local_link_issues,
        "preservation": baseline,
        "warnings": warnings,
        "issues": issues,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog", type=Path, default=DEFAULT_CATALOG)
    parser.add_argument("--index", type=Path, default=DEFAULT_INDEX)
    parser.add_argument("--golden-dir", type=Path, default=DEFAULT_GOLDEN_DIR)
    parser.add_argument("--allow-partial", action="store_true", help="report absent integrations/families as pending")
    parser.add_argument("--require-complete", action="store_true", help="require all requested final outputs and no pending integrations")
    parser.add_argument("--skip-baseline", action="store_true", help="skip history comparisons for isolated unit-test fixtures")
    parser.add_argument("--results", type=Path, default=Path("/tmp/wave2-catalog-results.json"))
    args = parser.parse_args()
    if args.require_complete:
        args.allow_partial = False
    try:
        result = validate(args)
        if args.require_complete and result.get("pending"):
            result["issues"].append({"code":"pending_integration","message":"complete run has pending catalog integrations"})
            result["status"] = "fail"
    except Exception as exc:
        result = {"status": "fail", "mode": "partial" if args.allow_partial else "strict", "issues": [{"code": "validator_error", "message": str(exc)}], "warnings": [], "pending": []}
    args.results.parent.mkdir(parents=True, exist_ok=True)
    args.results.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    summary = {k: result.get(k) for k in ("status", "mode", "counts", "pending", "required_outputs_missing", "local_markdown_link_issues", "preservation", "warnings")}
    summary["issue_count"] = len(result.get("issues", []))
    summary["issues"] = result.get("issues", [])[:20]
    print(json.dumps(summary, indent=2, ensure_ascii=False))
    return 0 if result.get("status") in {"pass", "partial"} else 1

if __name__ == "__main__":
    raise SystemExit(main())
