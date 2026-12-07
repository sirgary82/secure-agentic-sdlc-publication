#!/usr/bin/env python3
"""Validate Wave 3 artifact structure and references, not security assurance."""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import re
import subprocess
import sys
from pathlib import Path
from typing import Any
from urllib.parse import unquote, urlsplit

import yaml
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "controls/validation"))
from history_provenance import resolve_revision
APPROVED_SOURCE_COMMIT = "68bac1543911dcaafe782852d9f0bb1ae6857bb1"
FREEZE_COMMIT = "5258fdd43110ebb9a43c8e8e47e6bc58fb925f3c"
PHASE0_SNAPSHOT_SHA256 = {
    "controls/catalog-freeze.yaml": "f2c6fae41dfb7b54bc7c8d4a439acb23a130c67df4908f5ccb6a83e930cd026e",
    "FRAMEWORK.md": "702b9654a97c7e357701c93f63fb5457ea62dc9388bdc7a2a76f8dc04e9105bd",
}
APPROVED_SOURCE_SHA256 = {"FRAMEWORK.md": "b7fa7db06dc3b624edbce14d8d73c9e1323e4727be27f4a840052b7da782026d"}

MANDATORY_CLASSES = {
    "identity_authorization_confusion", "private_read_public_write", "approved_domain_wrong_recipient",
    "indirect_execution", "toolchain_escape", "admitted_but_hostile_component", "admitted_state_substitution",
    "valid_provenance_harmful_semantics", "poisoned_shared_context", "irrelevant_independent_evidence",
    "stale_approval", "split_authority_composition", "descendant_authority_expansion", "cross_root_budget_abuse",
    "retry_unknown_outcome_double_effect", "revocation_survival", "persistent_state_reentry", "evidence_spoofing",
    "security_tool_privilege_bridge", "assurance_case_staleness", "provider_opacity",
    "recovery_reintroduces_compromise", "evidence_outage", "policy_configuration_split_brain",
}
FAILURE_CLASSES = {"IMPLEMENTATION_FAILURE", "ASSESSMENT_FAILURE", "CONTROL_DEFECT", "SCHEMA_DEFECT", "ARCHITECTURE_DEFECT", "EVIDENCE_LIMITATION"}
EXPECTED_CONTROLS = {f"SASDLC-{key}-001" for key in (
    "CONFIG", "ASSURE", "ACCEPT", "AUTH", "DELEG", "EGRESS", "EXEC", "REVOKE", "SUPPLY", "EVID",
    "IDENTITY", "SECRET", "DATA", "RETAIN", "BUILD", "VERIFY", "VULN")}
PROFILE_FILES = [
    "profiles/standard-enterprise-l1.md", "profiles/hardened-enterprise-l2.md",
    "profiles/high-security-product-l3.md", "profiles/local-isolated-development.md",
]
REQUIRED_FILES = [
    "composition/control-graph.yaml", "composition/security-properties.md", "composition/trust-boundaries.md",
    "composition/composition-invariants.md", "composition/invariants.yaml", "composition/CONTROL-COMPOSITION-COVERAGE.md",
    "composition/COMMON-CAUSE-FAILURES.md", "composition/attack-scenarios.yaml",
    "profiles/PROFILE-SELECTION-GUIDE.md", *PROFILE_FILES,
    "profiles/profile-index.yaml",
    "assessment/assessment-schema.yaml", "assessment/ASSESSMENT-GUIDE.md",
    "assessment/validate_instance.py",
    "assessment/AGENTIC-ASSESSMENT-FEASIBILITY.md", "assessment/ASSESSMENT-AGENT-THREAT-MODEL.md",
    "research/notes/wave3/COMPOSITION-ATTACK-REGISTER.md", "research/notes/wave3/COMPOSITION-VALIDATION.md",
    "research/notes/wave3/PROFILE-VALIDATION.md", "research/notes/wave3/ASSESSMENT-MODEL-VALIDATION.md",
    "research/notes/wave3/HUMAN-USABILITY-REVIEW.md", "research/notes/wave3/FINAL-COMPOSITION-RED-TEAM.md",
    "research/notes/wave3/WAVE3-DECISION.md",
]
PROVENANCE_DIRS = ("research/notes/wave1", "research/notes/wave1.5", "research/notes/wave2", "controls/golden",
                   "research/sources.md", "research/evidence-pack")


class UniqueKeyLoader(yaml.SafeLoader):
    pass


def _construct_unique_mapping(loader: UniqueKeyLoader, node: yaml.MappingNode, deep: bool = False) -> dict:
    mapping = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node, deep=deep)
        if key is None:
            raise ValueError(f"null YAML mapping key at line {key_node.start_mark.line + 1}")
        try:
            duplicate = key in mapping
        except TypeError as exc:
            raise ValueError(f"unhashable YAML key at line {key_node.start_mark.line + 1}") from exc
        if duplicate:
            raise ValueError(f"duplicate YAML key {key!r} at line {key_node.start_mark.line + 1}")
        mapping[key] = loader.construct_object(value_node, deep=deep)
    return mapping


UniqueKeyLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, _construct_unique_mapping)


def load_yaml(path: Path) -> Any:
    return yaml.load(path.read_text(encoding="utf-8"), Loader=UniqueKeyLoader)


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def canonical_record_hash(record: dict) -> str:
    return digest(json.dumps(record, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode("utf-8"))


def markdown_slug(text: str) -> str:
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"\[([^]]+)\]\([^)]*\)", r"\1", text).strip().lower()
    text = re.sub(r"[^a-z0-9 _-]", "", text)
    return re.sub(r"\s", "-", text).strip("-")


def _relative(path: Path, root: Path) -> str:
    try:
        return path.relative_to(root).as_posix()
    except ValueError:
        return str(path)


def _local_links(root: Path, md_paths: list[Path]) -> list[dict]:
    issues = []
    link_re = re.compile(r"!?\[[^]]*\]\(([^)]+)\)")
    for source in md_paths:
        if not source.is_file():
            continue
        text = source.read_text(encoding="utf-8")
        for match in link_re.finditer(text):
            target = match.group(1).strip().strip("<>")
            if not target or target.startswith(("http://", "https://", "mailto:", "data:", "#")):
                if target.startswith("#"):
                    destination = source
                    fragment = unquote(target[1:]).lower()
                else:
                    continue
            else:
                parts = urlsplit(target)
                if parts.scheme or parts.netloc:
                    continue
                destination = (source.parent / unquote(parts.path)).resolve() if parts.path else source.resolve()
                fragment = unquote(parts.fragment).lower()
            if not destination.exists():
                issues.append({"path": _relative(source, root), "target": target, "problem": "missing local file"})
                continue
            if fragment and destination.is_file() and destination.suffix.lower() in {".md", ".markdown"}:
                target_text = destination.read_text(encoding="utf-8", errors="replace")
                anchors = {a.lower() for a in re.findall(r"(?i)<a\s+(?:id|name)=['\"]([^'\"]+)", target_text)}
                headings = re.findall(r"(?m)^#{1,6}\s+(.+?)\s*#*\s*$", target_text)
                anchors.update(markdown_slug(h).lower() for h in headings)
                if fragment not in anchors:
                    issues.append({"path": _relative(source, root), "target": target, "problem": "missing local fragment"})
    return issues


def _find_profile_issues(root: Path, control_ids: set[str]) -> tuple[list[str], list[str]]:
    issues: list[str] = []
    pattern = re.compile(r"SASDLC-[A-Z][A-Z0-9]*-[0-9]{3}")
    na = re.compile(r"\b(?:N/A|not applicable)\b", re.IGNORECASE)
    reason = re.compile(r"\b(?:because|since|as|due to|only|when|scope|does not|cannot|excluded|outside|no permitted|not present|not used|not included)\b", re.IGNORECASE)
    profile_dir = root / "profiles"
    if not profile_dir.exists():
        return issues, ["profiles/ directory is absent"]
    profile_paths = sorted(profile_dir.rglob("*.md"))
    if not profile_paths:
        return issues, ["no profile markdown files are present"]
    for path in profile_paths:
        text = path.read_text(encoding="utf-8")
        for cid in pattern.findall(text):
            if cid not in control_ids:
                issues.append(f"{_relative(path, root)}: unknown control reference {cid}")
        for line_no, line in enumerate(text.splitlines(), 1):
            if not na.search(line):
                continue
            cells = [cell.strip() for cell in line.strip().strip("|").split("|")] if "|" in line else []
            has_table_rationale = len(cells) >= 3 and any(len(cell) >= 16 and reason.search(cell) for cell in cells[2:])
            cleaned = na.sub("", line)
            has_inline_rationale = bool(reason.search(cleaned)) or len(re.sub(r"[^A-Za-z]", "", cleaned)) >= 24
            if not (has_table_rationale or has_inline_rationale):
                issues.append(f"{_relative(path, root)}:{line_no}: N/A applicability has no clear rationale")
    return issues, []


def _check_profile_index(root: Path, control_ids: set[str], index: list[dict]) -> list[str]:
    path = root / "profiles/profile-index.yaml"
    if not path.is_file():
        return ["profiles/profile-index.yaml is absent"]
    data = load_yaml(path)
    errors: list[str] = []
    if data.get("schema_version") != "wave3-profile-index-1":
        errors.append("profile index has an unsupported schema_version")
    if data.get("catalog_freeze_commit") != FREEZE_COMMIT:
        errors.append("profile index does not pin the Phase 0 catalog freeze")
    profiles = data.get("profiles", [])
    expected_profile_ids = {Path(p).stem for p in PROFILE_FILES}
    profile_ids = {p.get("id") for p in profiles if isinstance(p, dict)}
    if len(profiles) != 4 or profile_ids != expected_profile_ids:
        errors.append("profile index must contain exactly the four named Wave 3 profiles")
    index_by_id = {item["id"]: item for item in index}
    for profile in profiles:
        if not isinstance(profile, dict):
            errors.append("profile index contains a non-mapping profile")
            continue
        pid = profile.get("id", "<unknown>")
        if profile.get("path") not in PROFILE_FILES or not (root / str(profile.get("path", ""))).is_file():
            errors.append(f"{pid}: profile path is missing or outside the four published profile views")
        controls = profile.get("controls", [])
        by_control = {item.get("control_id"): item for item in controls if isinstance(item, dict)}
        if len(controls) != 17 or set(by_control) != control_ids:
            errors.append(f"{pid}: profile decisions must contain each of the 17 control IDs exactly once")
        for cid, decision in by_control.items():
            if decision.get("applicability") not in {"APPLICABLE", "NOT APPLICABLE"}:
                errors.append(f"{pid}/{cid}: invalid or missing applicability")
            rationale = decision.get("rationale")
            if not isinstance(rationale, str) or len(rationale.strip()) < 16:
                errors.append(f"{pid}/{cid}: applicability decision needs a concrete rationale")
            dependencies = decision.get("activated_dependencies", [])
            if not isinstance(dependencies, list):
                errors.append(f"{pid}/{cid}: activated_dependencies must be a list")
                continue
            seen = set()
            for dep in dependencies:
                if not isinstance(dep, dict):
                    errors.append(f"{pid}/{cid}: dependency decision must be a mapping")
                    continue
                key = (dep.get("control_id"), dep.get("kind"), dep.get("when"))
                if key in seen:
                    errors.append(f"{pid}/{cid}: duplicate activated dependency {key}")
                seen.add(key)
                source_index = index_by_id.get(cid, {})
                expected = {(item.get("control"), item.get("kind"), item.get("when"))
                            for item in source_index.get("dependencies", [])}
                if key not in expected:
                    errors.append(f"{pid}/{cid}: activated dependency is not an exact catalog-index join: {key}")
                if dep.get("control_id") not in control_ids or dep.get("kind") not in {"prerequisite", "supporting"} or not isinstance(dep.get("when"), str) or not dep.get("when", "").strip():
                    errors.append(f"{pid}/{cid}: activated dependency has invalid control/kind/when fields")
    return errors


def _id_maps(controls: list[dict]) -> tuple[dict[str, str], dict[str, str]]:
    predicate_owner = {}
    evidence_owner = {}
    for control in controls:
        cid = control["id"]
        for item in control.get("property", {}).get("predicates", []):
            predicate_owner[item["id"]] = cid
        for item in control.get("evidence", []):
            evidence_owner[item["id"]] = cid
    return predicate_owner, evidence_owner


def _check_scenarios(root: Path, control_ids: set[str], predicate_owner: dict[str, str], evidence_owner: dict[str, str]) -> tuple[list[str], list[str], dict]:
    path = root / "composition/attack-scenarios.yaml"
    errors: list[str] = []
    pending: list[str] = []
    if not path.exists():
        return errors, ["composition/attack-scenarios.yaml is absent"], {"scenario_count": 0, "classes_present": [], "controls_exercised": []}
    data = load_yaml(path)
    source_controls = load_yaml(root / "controls/controls.yaml")["controls"]
    scenarios = data.get("scenarios", []) if isinstance(data, dict) else []
    if not isinstance(scenarios, list):
        return ["composition/attack-scenarios.yaml: scenarios must be a list"], pending, {}
    ids: set[str] = set()
    classes = set()
    exercised: set[str] = set()
    approved_invariant_ids = set()
    invariant_path = root / "composition/invariants.yaml"
    if invariant_path.exists():
        invariant_data = load_yaml(invariant_path)
        approved_invariant_ids = {row.get("id") for row in invariant_data.get("invariants", []) if isinstance(row, dict)}
    for scenario in scenarios:
        if not isinstance(scenario, dict):
            errors.append("scenario entry must be a mapping")
            continue
        allowed_scenario_keys = {"id", "invariants", "class", "title", "objective", "initial_valid_state",
                                 "satisfied_controls", "attack_path", "attacked_assumption", "expected_join_block",
                                 "requirements", "residual_effect", "mutant", "common_cause"}
        extra_keys = set(scenario) - allowed_scenario_keys
        if extra_keys:
            errors.append(f"{scenario.get('id', '<unknown>')}: unexpected scenario keys {sorted(map(str, extra_keys))}")
        sid = scenario.get("id")
        if not isinstance(sid, str) or not sid:
            errors.append("scenario has missing/invalid id")
        elif sid in ids:
            errors.append(f"duplicate scenario id {sid}")
        else:
            ids.add(sid)
        scenario_class = scenario.get("class")
        if not isinstance(scenario_class, str) or not scenario_class.strip():
            errors.append(f"{sid}: class must be a nonempty string")
        else:
            classes.add(scenario_class)
        invariants = scenario.get("invariants")
        if not isinstance(invariants, list) or not invariants:
            errors.append(f"{sid}: no composition invariant reference")
            invariants = []
        for iid in invariants:
            if iid not in approved_invariant_ids:
                errors.append(f"{sid}: unknown invariant reference {iid!r}")
        local_controls = set()
        satisfied_controls = scenario.get("satisfied_controls", [])
        if not isinstance(satisfied_controls, list):
            errors.append(f"{sid}: satisfied_controls must be a list")
            satisfied_controls = []
        for ref in satisfied_controls:
            if isinstance(ref, dict):
                cid = ref.get("id")
                if not isinstance(cid, str) or not cid.strip():
                    errors.append(f"{sid}: satisfied control id must be a nonempty string")
                if not isinstance(ref.get("limited_scope"), str) or not ref.get("limited_scope", "").strip():
                    errors.append(f"{sid}: satisfied control limited_scope must be a nonempty string")
                if set(ref) != {"id", "limited_scope"}:
                    errors.append(f"{sid}: satisfied control entry has unexpected or missing fields")
            else:
                cid = ref
                errors.append(f"{sid}: satisfied control entry must include id and limited_scope")
            if cid not in control_ids:
                errors.append(f"{sid}: unknown satisfied control {cid!r}")
            else:
                local_controls.add(cid)
        requirements = scenario.get("requirements", [])
        if not isinstance(requirements, list):
            errors.append(f"{sid}: requirements must be a list")
            requirements = []
        for requirement in requirements:
            if not isinstance(requirement, dict):
                errors.append(f"{sid}: requirement entry is not a mapping")
                continue
            if set(requirement) != {"predicate", "evidence", "witness"}:
                errors.append(f"{sid}: requirement entry has unexpected or missing fields")
            predicate = requirement.get("predicate")
            evidence = requirement.get("evidence")
            pc = predicate_owner.get(predicate)
            ec = evidence_owner.get(evidence)
            if pc is None:
                errors.append(f"{sid}: unknown predicate reference {predicate!r}")
            else:
                local_controls.add(pc)
            if ec is None:
                errors.append(f"{sid}: unknown evidence reference {evidence!r}")
            else:
                local_controls.add(ec)
            if pc and ec and pc != ec:
                errors.append(f"{sid}: predicate {predicate} and evidence {evidence} belong to different controls")
            if pc and predicate and evidence:
                predicate_object = next((p for c in source_controls if c["id"] == pc for p in c["property"]["predicates"] if p["id"] == predicate), None)
                if predicate_object and evidence not in predicate_object.get("evidence_refs", []):
                    errors.append(f"{sid}: evidence {evidence} is not an explicit evidence_ref of predicate {predicate}")
            if not isinstance(requirement.get("witness"), str) or not requirement.get("witness", "").strip():
                errors.append(f"{sid}: requirement {predicate}/{evidence} lacks witness text")
            for field in ("predicate", "evidence"):
                if not isinstance(requirement.get(field), str) or not requirement.get(field, "").strip():
                    errors.append(f"{sid}: requirement {field} must be a nonempty string")
        if len(local_controls) < 2:
            errors.append(f"{sid}: scenario must reference at least two controls")
        exercised.update(local_controls)
        mutant = scenario.get("mutant", {})
        if mutant and mutant.get("primary_classification") not in FAILURE_CLASSES:
            errors.append(f"{sid}: invalid primary failure classification {mutant.get('primary_classification')!r}")
        for required in ("objective", "initial_valid_state", "attack_path", "attacked_assumption", "expected_join_block", "residual_effect", "mutant"):
            if not scenario.get(required):
                errors.append(f"{sid}: missing required scenario field {required}")
        for field in ("objective", "initial_valid_state", "attacked_assumption", "expected_join_block", "residual_effect"):
            if scenario.get(field) is not None and (not isinstance(scenario[field], str) or not scenario[field].strip()):
                errors.append(f"{sid}: {field} must be a nonempty string")
        attack_path = scenario.get("attack_path")
        if not isinstance(attack_path, list) or not attack_path:
            errors.append(f"{sid}: attack_path must be a nonempty list")
        else:
            for position, step in enumerate(attack_path, 1):
                if not isinstance(step, dict) or not isinstance(step.get("step"), int) or any(
                    not isinstance(step.get(field), str) or not step.get(field, "").strip()
                    for field in ("transition", "boundary")
                ):
                    errors.append(f"{sid}: attack_path entry {position} must have integer step and nonempty transition/boundary")
                elif set(step) != {"step", "transition", "boundary"}:
                    errors.append(f"{sid}: attack_path entry {position} has unexpected or missing fields")
        mutant = scenario.get("mutant")
        if not isinstance(mutant, dict) or any(not isinstance(mutant.get(field), str) or not mutant.get(field, "").strip()
                                               for field in ("weakened_boundary", "successful_effect", "primary_classification")):
            errors.append(f"{sid}: mutant must include nonempty weakened_boundary, successful_effect, and primary_classification")
        elif set(mutant) != {"weakened_boundary", "successful_effect", "primary_classification"}:
            errors.append(f"{sid}: mutant has unexpected or missing fields")
        if not isinstance(scenario.get("common_cause"), str) or not scenario.get("common_cause", "").strip():
            errors.append(f"{sid}: common_cause must be a nonempty string")
    missing_classes = sorted(MANDATORY_CLASSES - classes)
    if missing_classes:
        pending.append("mandatory attack classes missing: " + ", ".join(missing_classes))
    missing_controls = sorted(control_ids - exercised)
    if missing_controls:
        pending.append("controls not exercised by a scenario: " + ", ".join(missing_controls))
    if not scenarios:
        pending.append("attack scenario list is empty")
    if len(scenarios) < 24:
        pending.append(f"at least 24 composition attack scenarios are required; found {len(scenarios)}")
    return errors, pending, {"scenario_count": len(scenarios), "classes_present": sorted(classes), "missing_classes": missing_classes, "controls_exercised": sorted(exercised), "missing_controls": missing_controls}


def _check_graph(root: Path, controls: list[dict], index: list[dict]) -> list[str]:
    errors: list[str] = []
    graph_path = root / "composition/control-graph.yaml"
    if not graph_path.exists():
        return ["composition/control-graph.yaml is absent"]
    graph = load_yaml(graph_path)
    control_map = {c["id"]: c for c in controls}
    index_map = {c["id"]: c for c in index}
    nodes = graph.get("controls", [])
    node_map = {n.get("id"): n for n in nodes if isinstance(n, dict)}
    if len(nodes) != 17 or set(node_map) != EXPECTED_CONTROLS or len(node_map) != len(nodes):
        errors.append("graph control nodes do not equal the 17 frozen control IDs")
    for cid, node in node_map.items():
        if node.get("normative") != control_map.get(cid):
            errors.append(f"graph normative control payload differs from frozen source: {cid}")
    expected_predicates = {(c["id"], p["id"]) for c in controls for p in c["property"]["predicates"]}
    actual_predicates = {(p.get("control_id"), p.get("id")) for p in graph.get("predicates", [])}
    if len(actual_predicates) != 37 or actual_predicates != expected_predicates:
        errors.append("graph predicate IDs/owners do not equal the 37 frozen predicates")
    expected_evidence = {(c["id"], e["id"]) for c in controls for e in c["evidence"]}
    actual_evidence = {(e.get("control_id"), e.get("id")) for e in graph.get("evidence_procedures", [])}
    if len(actual_evidence) != 36 or actual_evidence != expected_evidence:
        errors.append("graph evidence IDs/owners do not equal the 36 frozen evidence procedures")
    expected_points = [(c["id"], p) for c in controls for p in c["enforcement"]["points"]]
    actual_points = [(p.get("control_id"), p.get("normative")) for p in graph.get("enforcement_points", [])]
    if len(actual_points) != 37 or len(actual_points) != len(expected_points) or set(map(repr, actual_points)) != set(map(repr, expected_points)):
        errors.append("graph enforcement-point payloads do not match frozen source")
    expected_joins = {(c["id"], d["control"], d["kind"], d["when"]) for c in index for d in c.get("dependencies", [])}
    actual_joins = {(e.get("source"), e.get("target"), e.get("kind"), e.get("when")) for e in graph.get("conditional_control_joins", [])}
    if len(actual_joins) != 135 or actual_joins != expected_joins:
        errors.append("graph conditional joins do not equal the 135 frozen index relations")
    for join in graph.get("conditional_control_joins", []):
        if join.get("source") not in control_map or join.get("target") not in control_map:
            errors.append(f"graph join has unresolved control target: {join}")
    expected_refs = {(p["id"], e) for c in controls for p in c["property"]["predicates"] for e in p["evidence_refs"]}
    actual_refs = {(ref.get("source"), target) for ref in graph.get("typed_reference_joins", []) for target in ref.get("target_ids", [])}
    if actual_refs != expected_refs:
        errors.append("graph predicate-to-evidence references differ from frozen source")
    for ref in graph.get("typed_reference_joins", []):
        if ref.get("id_kind") != "generated_structural_id":
            errors.append("typed reference join does not label its generated identifier")
    stages = graph.get("explanatory_stages", {}).get("stages", [])
    stage_relations = graph.get("explanatory_stages", {}).get("relations", [])
    if len(stages) != 5 or [s.get("sequence") for s in stages] != [1, 2, 3, 4, 5]:
        errors.append("graph must retain the five ordered explanatory bootstrap stages")
    for stage in stages:
        if stage.get("normative_status") != "explanatory_guidance_not_an_independent_control_or_deployment_fact" or not stage.get("source_pointer", "").startswith("controls/CONTROL-DEPENDENCY-GRAPH.md#"):
            errors.append(f"stage is missing explanatory status/source pointer: {stage.get('id')}")
    if len(stage_relations) != max(0, len(stages) - 1) or any(r.get("normative_status") != "explanatory_only" for r in stage_relations):
        errors.append("explanatory stage sequence relations are incomplete or mislabeled")
    counts = graph.get("counts", {})
    if (counts.get("controls"), counts.get("predicates"), counts.get("evidence_procedures"), counts.get("conditional_joins")) != (17, 37, 36, 135):
        errors.append("graph summary counts disagree with required catalog totals")
    if counts.get("join_kinds") != {"prerequisite": 122, "supporting": 13}:
        errors.append("graph dependency-kind counts differ from frozen index")
    for source in graph.get("source_files", []):
        path = root / source.get("path", "")
        if not path.is_file() or digest(path.read_bytes()) != source.get("sha256"):
            errors.append(f"graph source hash mismatch: {source.get('path')}")
    return errors


def _check_invariants(root: Path, controls: list[dict]) -> list[str]:
    path = root / "composition/invariants.yaml"
    if not path.exists():
        return []
    data = load_yaml(path)
    errors = []
    if data.get("status") != "ASTRA_APPROVED_DERIVATION" or data.get("normative_change") is not False:
        errors.append("invariants must retain Astra-approved derivation metadata and no normative change")
    p_owner, e_owner = _id_maps(controls)
    ids = set()
    expected_ids = {f"I{i:02d}" for i in range(1, 17)}
    found_ids = {row.get("id") for row in data.get("invariants", []) if isinstance(row, dict)}
    if found_ids != expected_ids:
        errors.append("invariant IDs must be the approved set I01 through I16")
    for inv in data.get("invariants", []):
        iid = inv.get("id")
        if iid in ids:
            errors.append(f"duplicate invariant id {iid}")
        ids.add(iid)
        linked_controls = set(inv.get("controls", []))
        for cid in linked_controls:
            if cid not in EXPECTED_CONTROLS:
                errors.append(f"{iid}: unknown control reference {cid}")
        for pid in inv.get("predicate_refs", []):
            owner = p_owner.get(pid)
            if owner is None:
                errors.append(f"{iid}: unknown predicate reference {pid}")
            elif owner not in linked_controls:
                errors.append(f"{iid}: predicate {pid} owner {owner} absent from controls")
        for eid in inv.get("evidence_refs", []):
            owner = e_owner.get(eid)
            if owner is None:
                errors.append(f"{iid}: unknown evidence reference {eid}")
            elif owner not in linked_controls:
                errors.append(f"{iid}: evidence {eid} owner {owner} absent from controls")
    return errors


def _check_assessment(root: Path, controls: list[dict], index: list[dict], control_ids: set[str],
                      predicate_owner: dict[str, str], evidence_owner: dict[str, str]) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    pending: list[str] = []
    schema_path = root / "assessment/assessment-schema.yaml"
    example_paths = sorted(p for p in (root / "assessment/examples").rglob("*") if p.is_file() and p.suffix.lower() in {".yaml", ".yml", ".json"}) if (root / "assessment/examples").exists() else []
    if not schema_path.exists():
        pending.append("assessment/assessment-schema.yaml is not present yet")
        if example_paths:
            errors.append("assessment examples exist without their schema")
        return errors, pending
    try:
        schema = load_yaml(schema_path)
        Draft202012Validator.check_schema(schema)
    except Exception as exc:
        return [f"assessment schema parse/check failed: {exc}"], pending
    schema_text = json.dumps(schema, ensure_ascii=False)
    for ref in re.findall(r"SASDLC-[A-Z][A-Z0-9]*-[0-9]{3}", schema_text):
        if ref not in control_ids:
            errors.append(f"assessment schema refers to unknown control {ref}")
    for ref in re.findall(r"\b[A-Z][A-Z0-9]+-P\d+\b", schema_text):
        if ref not in predicate_owner:
            errors.append(f"assessment schema refers to unknown predicate {ref}")
    for ref in re.findall(r"\b[A-Z][A-Z0-9]+-E\d+\b", schema_text):
        if ref not in evidence_owner:
            errors.append(f"assessment schema refers to unknown evidence procedure {ref}")
    validator = Draft202012Validator(schema)
    full_instance_paths: list[Path] = []
    for path in example_paths:
        try:
            sample = json.loads(path.read_text(encoding="utf-8")) if path.suffix.lower() == ".json" else load_yaml(path)
        except Exception as exc:
            errors.append(f"{_relative(path, root)}: example parse failed: {exc}")
            continue
        is_full_instance = isinstance(sample, dict) and "schema_version" in sample
        if is_full_instance:
            full_instance_paths.append(path)
            for err in validator.iter_errors(sample):
                errors.append(f"{_relative(path, root)}: example schema error at {list(err.absolute_path)}: {err.message}")
            if not (isinstance(sample, dict) and (sample.get("synthetic") is True or sample.get("example_type") == "synthetic")):
                errors.append(f"{_relative(path, root)}: example must declare synthetic: true or example_type: synthetic")
        elif not (isinstance(sample, dict) and sample.get("status") == "SYNTHETIC_FIXTURE"):
            errors.append(f"{_relative(path, root)}: supporting fixture must declare status: SYNTHETIC_FIXTURE")
        rendered_sample = json.dumps(sample, ensure_ascii=False).lower()
        if re.search(r"real deployment evidence|production evidence (?:was )?(?:collected|observed)|actual production observation", rendered_sample):
            errors.append(f"{_relative(path, root)}: synthetic example claims real deployment evidence")
        for ref in re.findall(r"SASDLC-[A-Z][A-Z0-9]*-[0-9]{3}", json.dumps(sample, ensure_ascii=False)):
            if ref not in control_ids:
                errors.append(f"{_relative(path, root)}: unknown control reference {ref}")
        for ref in re.findall(r"\b[A-Z][A-Z0-9]+-P\d+\b", json.dumps(sample, ensure_ascii=False)):
            if ref not in predicate_owner:
                errors.append(f"{_relative(path, root)}: unknown predicate reference {ref}")
        for ref in re.findall(r"\b[A-Z][A-Z0-9]+-E\d+\b", json.dumps(sample, ensure_ascii=False)):
            if ref not in evidence_owner:
                errors.append(f"{_relative(path, root)}: unknown evidence reference {ref}")
    if not example_paths:
        pending.append("no synthetic assessment examples are present")
    expected_profile_ids = {Path(profile).stem for profile in PROFILE_FILES}
    instance_profile_ids = []
    for path in full_instance_paths:
        sample = json.loads(path.read_text(encoding="utf-8")) if path.suffix.lower() == ".json" else load_yaml(path)
        profile_id = sample.get("profile_decisions", {}).get("profile_id") if isinstance(sample, dict) else None
        if profile_id:
            instance_profile_ids.append(profile_id)
    if len(full_instance_paths) != 4 or set(instance_profile_ids) != expected_profile_ids or len(instance_profile_ids) != len(set(instance_profile_ids)):
        errors.append("assessment examples must include exactly one full synthetic instance for each of the four profiles")
    semantic_validator = root / "assessment/validate_instance.py"
    if semantic_validator.is_file() and full_instance_paths:
        spec = importlib.util.spec_from_file_location("_wave3_assessment_validate_instance", semantic_validator)
        if spec is None or spec.loader is None:
            errors.append("assessment semantic validator could not be loaded")
        else:
            module = importlib.util.module_from_spec(spec)
            try:
                spec.loader.exec_module(module)
                semantic_fn = getattr(module, "validate_instance")
                # Pass the complete pinned documents, including their version metadata.
                catalog = load_yaml(root / "controls/controls.yaml")
                catalog_index = load_yaml(root / "controls/catalog-index.yaml")
                for path in full_instance_paths:
                    sample = json.loads(path.read_text(encoding="utf-8")) if path.suffix.lower() == ".json" else load_yaml(path)
                    for message in semantic_fn(sample, catalog, catalog_index):
                        errors.append(f"{_relative(path, root)}: semantic assessment error: {message}")
            except Exception as exc:
                errors.append(f"assessment semantic validator failed: {type(exc).__name__}: {exc}")
    elif full_instance_paths:
        pending.append("assessment/validate_instance.py semantic validator is not present yet")
    return errors, pending


def _check_freeze(root: Path, check_git: bool) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    pending: list[str] = []
    freeze_path = root / "controls/catalog-freeze.yaml"
    manifest_path = root / "research/notes/wave3/INPUT-MANIFEST.json"
    if not freeze_path.is_file():
        return ["controls/catalog-freeze.yaml is absent"], pending
    freeze = load_yaml(freeze_path)
    pinned_freeze_hash = PHASE0_SNAPSHOT_SHA256["controls/catalog-freeze.yaml"]
    if digest(freeze_path.read_bytes()) != pinned_freeze_hash:
        errors.append("catalog-freeze manifest differs from the exact Phase 0 snapshot")
    if check_git:
        try:
            phase0_freeze = subprocess.check_output(["git", "show", f"{resolve_revision(root, FREEZE_COMMIT)}:controls/catalog-freeze.yaml"], cwd=root)
            if digest(phase0_freeze) != pinned_freeze_hash:
                errors.append("pinned catalog-freeze digest does not match Phase 0 commit")
        except subprocess.CalledProcessError:
            errors.append("Phase 0 catalog-freeze file is unavailable at pinned commit")
    framework_path = root / "FRAMEWORK.md"
    if framework_path.is_file() and digest(framework_path.read_bytes()) != PHASE0_SNAPSHOT_SHA256["FRAMEWORK.md"]:
        errors.append("FRAMEWORK.md differs from exact Phase 0 frozen snapshot")
    elif check_git and not framework_path.is_file():
        errors.append("FRAMEWORK.md is absent for Phase 0 snapshot verification")
    if freeze.get("approved_source_commit") != APPROVED_SOURCE_COMMIT:
        errors.append("freeze manifest approved source commit differs from required Phase 0 source")
    for rel, expected in freeze.get("files", {}).items():
        path = root / rel
        if not path.is_file() or digest(path.read_bytes()) != expected:
            errors.append(f"frozen file hash mismatch: {rel}")
    controls = load_yaml(root / "controls/controls.yaml")["controls"]
    by_id = {control.get("id"): control for control in controls}
    expected_records = freeze.get("records", {})
    if set(by_id) != set(expected_records) or len(by_id) != freeze.get("control_count"):
        errors.append("frozen control IDs/count differ from catalog-freeze manifest")
    for cid, expected in expected_records.items():
        if cid in by_id and canonical_record_hash(by_id[cid]) != expected:
            errors.append(f"frozen control record hash mismatch: {cid}")
    if manifest_path.is_file():
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        if manifest.get("source_commit") != APPROVED_SOURCE_COMMIT:
            errors.append("input manifest does not pin the approved prefreeze commit")
        for entry in manifest.get("files", []):
            rel = entry["path"]
            if check_git:
                try:
                    approved = subprocess.check_output(["git", "show", f"{resolve_revision(root, APPROVED_SOURCE_COMMIT)}:{rel}"], cwd=root)
                except subprocess.CalledProcessError:
                    errors.append(f"input manifest baseline file unavailable at approved commit: {rel}")
                    continue
                if digest(approved) != entry["sha256"]:
                    errors.append(f"input manifest baseline hash does not match approved commit: {rel}")
            current = root / rel
            if rel == "FRAMEWORK.md":
                if entry["sha256"] != APPROVED_SOURCE_SHA256[rel]:
                    errors.append("input manifest FRAMEWORK.md hash does not match the approved prefreeze source")
                if current.is_file() and digest(current.read_bytes()) != PHASE0_SNAPSHOT_SHA256["FRAMEWORK.md"]:
                    errors.append("working FRAMEWORK.md does not match the Phase 0 frozen snapshot")
            elif not current.is_file() or digest(current.read_bytes()) != entry["sha256"]:
                errors.append(f"frozen input source changed after inventory: {rel}")
    else:
        errors.append("Wave 3 input manifest is absent")
    if check_git:
        for directory in PROVENANCE_DIRS:
            try:
                subprocess.check_call(["git", "diff", "--quiet", resolve_revision(root, APPROVED_SOURCE_COMMIT), "--", directory], cwd=root)
            except subprocess.CalledProcessError:
                errors.append(f"historical provenance changed from approved source: {directory}")
            except FileNotFoundError as exc:
                errors.append(f"cannot verify historical provenance {directory}: {exc}")
    else:
        pending.append("git-backed historical provenance comparison was not run for this copied fixture")
    return errors, pending


def _check_complete_outputs(root: Path) -> list[str]:
    missing = [rel for rel in REQUIRED_FILES if not (root / rel).is_file()]
    scenario_dir = root / "composition/attack-scenarios"
    if not scenario_dir.is_dir() or not list(scenario_dir.glob("W3-X*.md")):
        missing.append("composition/attack-scenarios/W3-X*.md")
    examples_dir = root / "assessment/examples"
    if not examples_dir.is_dir() or not any(p.is_file() for p in examples_dir.iterdir()):
        missing.append("assessment/examples/*")
    return missing


def validate(root: Path = ROOT, require_complete: bool = False, check_git: bool = True) -> dict:
    root = root.resolve()
    errors: list[dict] = []
    pending: list[dict] = []
    checks: list[dict] = []

    def record(code: str, result_errors: list[str], result_pending: list[str] | None = None) -> None:
        for message in result_errors:
            errors.append({"code": code, "message": message})
        for message in result_pending or []:
            pending.append({"code": code, "message": message})
        checks.append({"code": code, "status": "fail" if result_errors else ("pending" if result_pending else "pass"), "error_count": len(result_errors), "pending_count": len(result_pending or [])})

    try:
        schema_path = root / "controls/control-schema.yaml"
        schema = load_yaml(schema_path)
        Draft202012Validator.check_schema(schema)
        catalog = load_yaml(root / "controls/controls.yaml")
        validator = Draft202012Validator(schema)
        schema_errors = [f"catalog schema error at {list(e.absolute_path)}: {e.message}" for e in validator.iter_errors(catalog)]
        record("frozen_catalog_schema", schema_errors)
        controls = catalog["controls"]
        control_ids = {c["id"] for c in controls}
        if control_ids != EXPECTED_CONTROLS or len(controls) != 17:
            errors.append({"code": "control_ids", "message": "catalog does not contain the exact 17 expected control IDs"})
            checks.append({"code": "control_ids", "status": "fail", "error_count": 1, "pending_count": 0})
        else:
            checks.append({"code": "control_ids", "status": "pass", "error_count": 0, "pending_count": 0})
        index_data = load_yaml(root / "controls/catalog-index.yaml")
        index = index_data["controls"]
        index_ids = {c["id"] for c in index}
        if index_ids != control_ids or len(index) != 17:
            errors.append({"code": "index_ids", "message": "catalog index IDs do not resolve exactly to frozen control IDs"})
            checks.append({"code": "index_ids", "status": "fail", "error_count": 1, "pending_count": 0})
        else:
            checks.append({"code": "index_ids", "status": "pass", "error_count": 0, "pending_count": 0})
        predicate_owner, evidence_owner = _id_maps(controls)
        record("freeze_snapshot", *_check_freeze(root, check_git))
        record("composition_graph", _check_graph(root, controls, index))
        record("composition_invariants", _check_invariants(root, controls))
        scenario_errors, scenario_pending, scenario_summary = _check_scenarios(root, control_ids, predicate_owner, evidence_owner)
        record("attack_scenarios", scenario_errors, scenario_pending)
        profile_errors, profile_pending = _find_profile_issues(root, control_ids)
        profile_errors.extend(_check_profile_index(root, control_ids, index))
        record("profiles", profile_errors, profile_pending)
        assessment_errors, assessment_pending = _check_assessment(root, controls, index, control_ids, predicate_owner, evidence_owner)
        record("assessment_schema_examples", assessment_errors, assessment_pending)
        generated_check = []
        generator = root / "composition/validation/extract_control_graph.py"
        if generator.is_file():
            try:
                subprocess.check_call(["python3", str(generator), "--check"], cwd=root, stdout=subprocess.DEVNULL)
            except subprocess.CalledProcessError:
                generated_check.append("control graph does not reproduce from its extractor")
        else:
            generated_check.append("control graph extractor is absent")
        scenario_generator = root / "composition/attack-scenarios/render_scenarios.py"
        if scenario_generator.is_file():
            try:
                subprocess.check_call(["python3", str(scenario_generator), "--check"], cwd=root, stdout=subprocess.DEVNULL)
            except subprocess.CalledProcessError:
                generated_check.append("attack scenario views/register do not reproduce from their renderer")
        else:
            generated_check.append("attack scenario renderer is absent")
        profile_generator = root / "profiles/render_profile_index.py"
        if profile_generator.is_file():
            try:
                subprocess.check_call(["python3", str(profile_generator), "--check"], cwd=root, stdout=subprocess.DEVNULL)
            except subprocess.CalledProcessError:
                generated_check.append("profile index does not reproduce from its renderer")
        else:
            generated_check.append("profile index renderer is absent")
        record("generated_graph_determinism", generated_check)
        md_paths = []
        for folder in ("composition", "profiles", "assessment", "research/notes/wave3"):
            base = root / folder
            if base.exists():
                md_paths.extend(base.rglob("*.md"))
        link_issues = _local_links(root, md_paths)
        record("wave3_internal_links", [f"{item['path']}: {item['target']} ({item['problem']})" for item in link_issues])
    except Exception as exc:
        errors.append({"code": "validator_internal", "message": f"validation could not complete: {type(exc).__name__}: {exc}"})
        checks.append({"code": "validator_internal", "status": "fail", "error_count": 1, "pending_count": 0})
        scenario_summary = {}

    missing_outputs = _check_complete_outputs(root)
    output_pending = [f"required output absent: {path}" for path in missing_outputs]
    record("complete_output_tree", [], output_pending)
    if require_complete:
        pending_by_code: dict[str, int] = {}
        for item in pending:
            errors.append({"code": item["code"], "message": f"required for complete run: {item['message']}"})
            pending_by_code[item["code"]] = pending_by_code.get(item["code"], 0) + 1
        for check in checks:
            if check["code"] in pending_by_code:
                check["status"] = "fail"
                check["error_count"] += pending_by_code[check["code"]]
                check["pending_count"] = 0
        pending = []
    status = "fail" if errors else ("incomplete" if pending else "pass")
    return {
        "validator": "wave3-structure-1",
        "status": status,
        "mode": "require_complete" if require_complete else "incremental",
        "catalog_freeze_commit": FREEZE_COMMIT,
        "approved_catalog_source_commit": APPROVED_SOURCE_COMMIT,
        "resolved_approved_catalog_source_commit": resolve_revision(root, APPROVED_SOURCE_COMMIT),
        "resolved_catalog_freeze_commit": resolve_revision(root, FREEZE_COMMIT),
        "checks": checks,
        "summary": {"check_count": len(checks), "passed_checks": sum(c["status"] == "pass" for c in checks),
                    "pending_checks": sum(c["status"] == "pending" for c in checks), "failed_checks": sum(c["status"] == "fail" for c in checks),
                    "error_count": len(errors), "pending_count": len(pending), "scenario_summary": scenario_summary},
        "errors": errors,
        "pending": pending,
        "claim_boundary": "Structural checks only. A clean result does not establish security, deployment correctness, evidence sufficiency, profile adequacy or assurance.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT, help="repository root (for fixture validation)")
    parser.add_argument("--require-complete", action="store_true", help="treat pending references and absent planned outputs as failures")
    parser.add_argument("--no-git-provenance", action="store_true", help="skip git-based provenance comparison; intended only for copied fixtures")
    parser.add_argument("--output", type=Path, help="optional JSON output path; default prints only")
    args = parser.parse_args()
    result = validate(args.root, args.require_complete, not args.no_git_provenance)
    rendered = json.dumps(result, indent=2, ensure_ascii=False) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    print(rendered, end="")
    return 1 if result["status"] == "fail" else 0


if __name__ == "__main__":
    raise SystemExit(main())
