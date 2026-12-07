#!/usr/bin/env python3
"""Verify Wave 3's Phase 0 catalog freeze without changing historical validators."""
from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "controls/validation"))
from history_provenance import resolve_revision
FREEZE_PATH = ROOT / "controls/catalog-freeze.yaml"
FREEZE_COMMIT = "5258fdd43110ebb9a43c8e8e47e6bc58fb925f3c"
EXPECTED_PHASE0_HASHES = {
    "controls/catalog-freeze.yaml": "f2c6fae41dfb7b54bc7c8d4a439acb23a130c67df4908f5ccb6a83e930cd026e",
    "FRAMEWORK.md": "702b9654a97c7e357701c93f63fb5457ea62dc9388bdc7a2a76f8dc04e9105bd",
}


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def canonical_record_hash(record: dict[str, Any]) -> str:
    encoded = json.dumps(record, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    return sha(encoded)


def git_blob(commit: str, path: str) -> bytes:
    return subprocess.check_output(["git", "show", f"{resolve_revision(ROOT, commit)}:{path}"], cwd=ROOT)


def verify() -> dict[str, Any]:
    freeze = yaml.safe_load(FREEZE_PATH.read_text())
    commit = freeze["approved_source_commit"]
    checks: list[dict[str, Any]] = []
    errors: list[str] = []

    for rel, expected in EXPECTED_PHASE0_HASHES.items():
        try:
            committed_hash = sha(git_blob(FREEZE_COMMIT, rel))
            current_hash = sha((ROOT / rel).read_bytes())
            ok = committed_hash == expected and current_hash == expected
            checks.append({"kind": "phase0_metadata_snapshot", "path": rel, "expected_sha256": expected,
                           "phase0_commit_sha256": committed_hash, "working_tree_sha256": current_hash, "ok": ok})
            if not ok:
                errors.append(f"Phase 0 metadata snapshot mismatch: {rel}")
        except (subprocess.CalledProcessError, OSError) as exc:
            errors.append(f"could not verify Phase 0 metadata snapshot {rel}: {exc}")

    for path, expected in freeze["files"].items():
        try:
            approved = git_blob(commit, path)
            approved_hash = sha(approved)
            current_hash = sha((ROOT / path).read_bytes())
            ok = approved_hash == expected and current_hash == expected
            checks.append({"kind": "frozen_file", "path": path, "expected_sha256": expected,
                           "approved_commit_sha256": approved_hash, "working_tree_sha256": current_hash, "ok": ok})
            if not ok:
                errors.append(f"frozen file digest mismatch: {path}")
        except (subprocess.CalledProcessError, OSError) as exc:
            errors.append(f"could not read frozen file {path}: {exc}")

    source_controls = yaml.safe_load(git_blob(commit, "controls/controls.yaml"))["controls"]
    current_controls = yaml.safe_load((ROOT / "controls/controls.yaml").read_text())["controls"]
    source_by_id = {c["id"]: c for c in source_controls}
    current_by_id = {c["id"]: c for c in current_controls}
    if len(source_by_id) != freeze["control_count"] or len(current_by_id) != freeze["control_count"]:
        errors.append("control count differs from freeze manifest")
    if set(source_by_id) != set(current_by_id) or set(source_by_id) != set(freeze["records"]):
        errors.append("control ID set differs from approved snapshot")
    for cid, expected in freeze["records"].items():
        source_record = source_by_id.get(cid)
        current_record = current_by_id.get(cid)
        sh = canonical_record_hash(source_record) if source_record else None
        ch = canonical_record_hash(current_record) if current_record else None
        ok = sh == expected and ch == expected
        checks.append({"kind": "control_record", "id": cid, "expected_sha256": expected,
                       "approved_commit_sha256": sh, "working_tree_sha256": ch, "ok": ok})
        if not ok:
            errors.append(f"frozen control record digest mismatch: {cid}")

    return {
        "verifier": "wave3-phase0-snapshot-1",
        "approved_source_commit": commit,
        "resolved_approved_source_commit": resolve_revision(ROOT, commit),
        "resolved_freeze_commit": resolve_revision(ROOT, FREEZE_COMMIT),
        "freeze_manifest": "controls/catalog-freeze.yaml",
        "checks": checks,
        "summary": {"file_checks": sum(c["kind"] == "frozen_file" for c in checks),
                    "control_record_checks": sum(c["kind"] == "control_record" for c in checks),
                    "passed": len(checks) - len(errors), "failed": len(errors)},
        "errors": errors,
        "scope": "Exact Phase 0 frozen-file and canonical per-record hash verification. This is catalog-integrity evidence only; it does not validate composition, deployment, security, or assurance.",
    }


def main() -> None:
    result = verify()
    print(json.dumps(result, indent=2, ensure_ascii=False))
    if result["errors"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
