#!/usr/bin/env python3
"""Extract a requirements graph from the frozen Wave 2 YAML and prose sources.

This structural extractor emits no deployment facts or assessment outcomes.
Generated identifiers are explicitly namespaced as generated structural IDs.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parents[2]
MANIFEST = ROOT / "research/notes/wave3/INPUT-MANIFEST.json"
OUT = ROOT / "composition/control-graph.yaml"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def derived_id(kind: str, source_pointer: str) -> str:
    token = hashlib.sha256(f"{kind}\0{source_pointer}".encode()).hexdigest()[:16]
    return f"generated:{kind}:{token}"


def json_pointer(base: str, *parts: object) -> str:
    def esc(x: object) -> str:
        return str(x).replace("~", "~0").replace("/", "~1")
    return base + "".join("/" + esc(p) for p in parts)


def strongly_connected_components(nodes: list[str], edges: list[dict[str, Any]]) -> list[list[str]]:
    adjacency = {n: [] for n in nodes}
    for edge in edges:
        adjacency[edge["source"]].append(edge["target"])
    index = 0
    stack: list[str] = []
    on_stack: set[str] = set()
    indices: dict[str, int] = {}
    low: dict[str, int] = {}
    components: list[list[str]] = []

    def visit(v: str) -> None:
        nonlocal index
        indices[v] = low[v] = index
        index += 1
        stack.append(v)
        on_stack.add(v)
        for w in adjacency[v]:
            if w not in indices:
                visit(w)
                low[v] = min(low[v], low[w])
            elif w in on_stack:
                low[v] = min(low[v], indices[w])
        if low[v] == indices[v]:
            component = []
            while True:
                w = stack.pop()
                on_stack.remove(w)
                component.append(w)
                if w == v:
                    break
            components.append(sorted(component))

    for node in nodes:
        if node not in indices:
            visit(node)
    return sorted(components, key=lambda xs: xs[0])


def build() -> dict[str, Any]:
    manifest = json.loads(MANIFEST.read_text())
    catalog_path = ROOT / "controls/controls.yaml"
    index_path = ROOT / "controls/catalog-index.yaml"
    controls = yaml.safe_load(catalog_path.read_text())["controls"]
    index = yaml.safe_load(index_path.read_text())["controls"]
    index_by_id = {item["id"]: item for item in index}
    ids = [control["id"] for control in controls]
    if len(ids) != len(set(ids)):
        raise ValueError("duplicate control ID")
    if set(ids) != set(index_by_id):
        raise ValueError("catalog/index control ID sets differ")

    control_nodes = []
    predicate_nodes = []
    evidence_nodes = []
    enforcement_points = []
    joins = []
    typed_refs = []
    evidence_ids_by_control: dict[str, set[str]] = {}

    for ci, control in enumerate(controls):
        cid = control["id"]
        ip = index_by_id[cid]
        src = f"controls/controls.yaml#/controls/{ci}"
        evidence_ids_by_control[cid] = {item["id"] for item in control["evidence"]}
        control_nodes.append({
            "id": cid,
            "domain": control["domain"],
            "title": control["title"],
            "source_pointer": src,
            "family_associations": {
                "primary": ip["primary_family"],
                "additional": ip.get("additional_families", []),
                "source_pointer": f"controls/catalog-index.yaml#/controls/{index.index(ip)}",
            },
            "classification": ip["classification"],
            "accountable_owner": control["ownership"]["accountable_owner"],
            "normative": control,
        })
        for pi, pred in enumerate(control["property"]["predicates"]):
            pptr = json_pointer(src, "property", "predicates", pi)
            predicate_nodes.append({"id": pred["id"], "control_id": cid, "source_pointer": pptr, "normative": pred})
            typed_refs.append({
                "id": derived_id("predicate-evidence-ref", pptr),
                "id_kind": "generated_structural_id",
                "type": "predicate_evidence_ref",
                "source": pred["id"],
                "target_ids": list(pred["evidence_refs"]),
                "source_pointer": json_pointer(pptr, "evidence_refs"),
                "relation_is_normative_text": True,
            })
        for ei, evidence in enumerate(control["evidence"]):
            eptr = json_pointer(src, "evidence", ei)
            evidence_nodes.append({"id": evidence["id"], "control_id": cid, "source_pointer": eptr, "normative": evidence})
        for fi, point in enumerate(control["enforcement"]["points"]):
            fptr = json_pointer(src, "enforcement", "points", fi)
            enforcement_points.append({
                "id": derived_id("enforcement-point", fptr),
                "id_kind": "generated_structural_id_no_normative_point_id_in_source",
                "control_id": cid,
                "source_pointer": fptr,
                "normative": point,
            })
        for di, dep in enumerate(ip.get("dependencies", [])):
            joins.append({
                "id": derived_id("dependency-join", f"controls/catalog-index.yaml#/controls/{index.index(ip)}/dependencies/{di}"),
                "id_kind": "generated_structural_id",
                "type": "conditional_control_dependency",
                "source": cid,
                "target": dep["control"],
                "kind": dep["kind"],
                "when": dep["when"],
                "source_pointer": f"controls/catalog-index.yaml#/controls/{index.index(ip)}/dependencies/{di}",
            })

    control_id_set = set(ids)
    for join in joins:
        if join["target"] not in control_id_set:
            raise ValueError(f"unresolved dependency target {join['target']}")
    pred_id_set = {p["id"] for p in predicate_nodes}
    ev_id_set = {e["id"] for e in evidence_nodes}
    if len(pred_id_set) != len(predicate_nodes) or len(ev_id_set) != len(evidence_nodes):
        raise ValueError("duplicate predicate/evidence identifier")
    for ref in typed_refs:
        owner_control = next(p["control_id"] for p in predicate_nodes if p["id"] == ref["source"])
        for target in ref["target_ids"]:
            if target not in evidence_ids_by_control[owner_control]:
                raise ValueError(f"unresolved predicate evidence reference {ref['source']} -> {target}")

    # The stages below reproduce the explanatory bootstrap/operation sequence
    # in the frozen human graph. They are not deployment actors or facts.
    source_text = (ROOT / "controls/CONTROL-DEPENDENCY-GRAPH.md").read_text()
    stage_section = source_text.split("## Cycles and secure bootstrap", 1)[1].split("## Shared enforcers", 1)[0]
    stages = []
    for i, raw in enumerate([line.strip() for line in stage_section.splitlines() if line.strip() and line.strip()[0].isdigit() and ". " in line], 1):
        text = raw.split(". ", 1)[1]
        stages.append({
            "id": f"EXPL-STAGE-{i:02d}",
            "id_kind": "explanatory_stage_id",
            "sequence": i,
            "text": text,
            "source_pointer": f"controls/CONTROL-DEPENDENCY-GRAPH.md#cycles-and-secure-bootstrap/{i}",
            "normative_status": "explanatory_guidance_not_an_independent_control_or_deployment_fact",
        })
    stage_relations = [{
        "id": derived_id("stage-sequence", f"{stages[i]['id']}->{stages[i+1]['id']}"),
        "id_kind": "generated_explanatory_relation_id",
        "type": "explanatory_sequence",
        "source": stages[i]["id"],
        "target": stages[i+1]["id"],
        "source_pointer": stages[i]["source_pointer"],
        "normative_status": "explanatory_only",
    } for i in range(len(stages)-1)]

    sccs = strongly_connected_components(ids, joins)
    cyclic = [component for component in sccs if len(component) > 1 or any(j["source"] == j["target"] and j["source"] in component for j in joins)]
    edge_types = {"prerequisite": sum(1 for j in joins if j["kind"] == "prerequisite"), "supporting": sum(1 for j in joins if j["kind"] == "supporting")}
    source_files = []
    for p in [catalog_path, index_path, ROOT / "controls/CONTROL-DEPENDENCY-GRAPH.md"]:
        source_files.append({"path": str(p.relative_to(ROOT)), "sha256": sha256(p)})
    return {
        "graph_version": "wave3-control-requirements-graph-1",
        "source_commit": manifest["source_commit"],
        "graph_boundary": "Normative contract requirements and mechanically explicit catalog relationships. This graph is not an instance of a deployed system, enforcement topology, assessment, or evidence outcome.",
        "identifier_rules": {
            "normative_ids": "Control, predicate and evidence IDs are copied exactly from the catalog. The current schema gives enforcement-point objects no IDs.",
            "generated_ids": "Values prefixed `generated:` are stable structural identifiers derived from source pointers; they have no normative authority.",
            "explanatory_ids": "EXPL-STAGE identifiers label numbered explanatory source prose only.",
        },
        "source_files": source_files,
        "counts": {
            "controls": len(control_nodes), "predicates": len(predicate_nodes), "evidence_procedures": len(evidence_nodes),
            "enforcement_points": len(enforcement_points), "conditional_joins": len(joins), "join_kinds": edge_types,
            "predicate_evidence_reference_groups": len(typed_refs), "strongly_connected_components": len(sccs), "cyclic_components": len(cyclic),
        },
        "controls": control_nodes,
        "predicates": predicate_nodes,
        "enforcement_points": enforcement_points,
        "evidence_procedures": evidence_nodes,
        "typed_reference_joins": typed_refs,
        "conditional_control_joins": joins,
        "cycle_metadata": {"components": sccs, "cyclic_components": cyclic, "interpretation": "Structural metadata only. Cyclic joins are preserved as authored; this is not a topological execution order."},
        "explanatory_stages": {"stages": stages, "relations": stage_relations},
        "assessment_binding_unknowns": [
            {"topic": "actual deployment scope, identities, mechanisms, routes, stores, providers and versions", "status": "unknown_until_deployment_assessment", "basis": "assessment/ASSESSMENT-MODEL-NOTES.md#instance-identity-and-scope"},
            {"topic": "whether a conditional join applies in a particular workflow", "status": "requires accountable scope and reach assessment; do not infer from graph structure", "basis": "controls/catalog-index.yaml dependency `when` text"},
            {"topic": "actual evidence collection, result, freshness and observer independence", "status": "not represented by normative procedures", "basis": "assessment/ASSESSMENT-MODEL-NOTES.md#evidence-instances"},
            {"topic": "which real components instantiate normative owner, enforcement-point and observer roles", "status": "deployment-specific; no actors invented", "basis": "controls/controls.yaml ownership, enforcement and evidence fields"},
        ],
        "coverage_boundary": "Counts, ID resolution and graph connectivity are structural checks. They do not establish security, adequate attack coverage, evidence sufficiency or assurance.",
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="fail if generated graph differs from the current sources")
    args = parser.parse_args()
    rendered = yaml.safe_dump(build(), sort_keys=False, allow_unicode=True, width=110)
    if args.check:
        if not OUT.exists() or OUT.read_text() != rendered:
            raise SystemExit("control-graph.yaml is stale; regenerate it")
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        OUT.write_text(rendered)
        print(f"wrote {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
