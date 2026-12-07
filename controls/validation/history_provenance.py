#!/usr/bin/env python3
"""Resolve recorded pre-privacy commit IDs to verified sanitized counterparts.

Historical documents keep their original identifiers and result digests. This
module does not pretend a rewritten commit has the original Git object ID.
It translates only explicit Git provenance lookups; frozen content hashes still
have to pass unchanged. No replace refs or original private objects are needed.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess


ROOT = Path(__file__).resolve().parents[2]
MANIFEST = Path("provenance/privacy-history-map.json")
FORMAT = "sasdlc-privacy-provenance-1"
MANIFEST_SHA256 = "46e7eca74e44516ec8789d0df03bce1f01d7523111aca8c8b8f2a2a2188fcfd2"
OID = re.compile(r"[0-9a-f]{40}\Z")


def load_manifest(root: Path) -> dict | None:
    path = root / MANIFEST
    if not path.exists():
        return None
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != MANIFEST_SHA256:
        raise ValueError("privacy manifest digest differs from the reviewed migration")
    data = json.loads(raw)
    if data.get("format") != FORMAT or not isinstance(data.get("commit_map"), dict):
        raise ValueError("unsupported privacy provenance manifest")
    for old, new in data["commit_map"].items():
        if not OID.fullmatch(old) or not isinstance(new, str) or not OID.fullmatch(new):
            raise ValueError("privacy mapping requires full hexadecimal commit IDs")
    if len(set(data["commit_map"].values())) != len(data["commit_map"]):
        raise ValueError("duplicate target in privacy commit mapping")
    return data


def resolve_revision(root: Path, revision: str) -> str:
    data = load_manifest(root)
    if data is None:
        return revision
    mapping = data["commit_map"]
    if revision in mapping:
        return mapping[revision]
    if re.fullmatch(r"[0-9a-f]{7,39}", revision):
        matches = [old for old in mapping if old.startswith(revision)]
        if len(matches) > 1:
            raise ValueError(f"ambiguous historical commit prefix: {revision}")
        if matches:
            return mapping[matches[0]]
    return revision


def _git(root: Path, *args: str) -> bytes:
    return subprocess.check_output(["git", "-C", str(root), *args],
                                   env={**os.environ, "GIT_NO_REPLACE_OBJECTS": "1"},
                                   stderr=subprocess.DEVNULL)


def verify(root: Path) -> dict:
    data = load_manifest(root)
    if data is None:
        return {"status": "original checkout; no privacy mapping", "commits": 0}
    mapping = data["commit_map"]
    if len(mapping) != data["verification"]["commits"]:
        raise ValueError("privacy mapping commit count differs from the verified migration")
    for original, sanitized in mapping.items():
        try:
            if _git(root, "cat-file", "-t", sanitized).strip() != b"commit":
                raise ValueError("mapped object is not a commit")
        except subprocess.CalledProcessError as exc:
            raise ValueError(f"mapped commit unavailable for historical ID {original}") from exc
        if "identity" in data:
            expected = data["identity"]
            identity = _git(root, "show", "-s", "--format=%an%x00%ae", sanitized).decode().strip().split("\0")
            if identity != [expected["author_name"], expected["author_email"]]:
                raise ValueError(f"normalized author mismatch for historical ID {original}")
    for relative, expected in data["preserved_files_sha256"].items():
        path = (root / relative).resolve()
        if not path.is_relative_to(root.resolve()) or not path.is_file():
            raise ValueError(f"preserved source is unavailable: {relative}")
        if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
            raise ValueError(f"preserved source digest mismatch: {relative}")
    for item in data["redacted_blobs"]:
        try:
            clean = _git(root, "cat-file", "blob", item["sanitized_blob"])
        except subprocess.CalledProcessError as exc:
            raise ValueError("sanitized evidence blob is unavailable") from exc
        if hashlib.sha256(clean).hexdigest() != item["sanitized_sha256"]:
            raise ValueError("sanitized evidence digest mismatch")
    return {"status": "pass", "commits": len(mapping),
            "preserved_files": len(data["preserved_files_sha256"]),
            "redacted_historical_blobs": len(data["redacted_blobs"])}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["verify", "resolve"])
    parser.add_argument("revision", nargs="?")
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args()
    if args.command == "resolve":
        if not args.revision:
            parser.error("resolve requires a historical commit ID")
        print(resolve_revision(args.root, args.revision))
    else:
        print(json.dumps(verify(args.root), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
