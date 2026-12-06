#!/usr/bin/env python3
"""Render a navigable framework map and control dependency explorer from structured data.

The output is a navigation aid. It joins the frozen architecture documents, the
normative catalog and its conditional index; it does not add obligations, decide
applicability or establish implementation effectiveness.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_CATALOG = ROOT / "controls/controls.yaml"
DEFAULT_INDEX = ROOT / "controls/catalog-index.yaml"
DEFAULT_TEMPLATE = Path(__file__).resolve().parent / "explorer.template.html"
DEFAULT_OUT = Path("/tmp/sasdlc-explorer")
PLACEHOLDER = "/*__GRAPH_DATA__*/null"

# Workflow traits simplify each control's applicability rule into a toggle. This is
# a reviewed reading of `applicability.rule`, not a normative applicability decision.
TRAITS = [
    {"id": "grant", "label": "Restricted operations under a task grant",
     "detail": "Restricted observation, modification, execution or effects under an existing grant, including via later consumers."},
    {"id": "execute", "label": "Executable behaviour, now or downstream",
     "detail": "Agent state or arguments can select commands, tools, tests, hooks or a later consumer's behaviour."},
    {"id": "external", "label": "Data reaches providers, tools or recipients",
     "detail": "Data, output or metadata reaches a model provider, tool, log, endpoint or other consumer whose visibility matters."},
    {"id": "sensitive", "label": "Sensitive data or assembled context",
     "detail": "Reads sensitive data, assembles model or tool context, or imports mixed-trust retained content."},
    {"id": "retained", "label": "Sensitive copies outlive the task",
     "detail": "Sensitive source or derived data is stored beyond immediate observation, including evidence, backups and memory."},
    {"id": "secrets", "label": "Secrets, signing keys or privileged brokers",
     "detail": "The workflow or its automatic consumers can reach or invoke privileged credentials."},
    {"id": "delegation", "label": "Delegation, shared budgets or async work",
     "detail": "Authority is delegated or combined, several roots share a resource, effects retry, or work continues asynchronously."},
    {"id": "release", "label": "Produces or transfers a release",
     "detail": "A release object, build output, image, package or configuration whose derivation justifies promotion."},
    {"id": "verification", "label": "Claims security verification",
     "detail": "The workflow asserts verification of security requirements or named threats to support acceptance."},
]

# None = baseline: the rule is met by any named AI-influenced workflow that asserts a scoped claim.
CONTROL_TRAIT = {
    "SASDLC-CONFIG-001": None,
    "SASDLC-ASSURE-001": None,
    "SASDLC-ACCEPT-001": None,
    "SASDLC-EVID-001": None,
    "SASDLC-IDENTITY-001": None,
    "SASDLC-SUPPLY-001": None,
    "SASDLC-REVOKE-001": None,
    "SASDLC-VULN-001": None,
    "SASDLC-AUTH-001": "grant",
    "SASDLC-EXEC-001": "execute",
    "SASDLC-EGRESS-001": "external",
    "SASDLC-DATA-001": "sensitive",
    "SASDLC-RETAIN-001": "retained",
    "SASDLC-SECRET-001": "secrets",
    "SASDLC-DELEG-001": "delegation",
    "SASDLC-BUILD-001": "release",
    "SASDLC-VERIFY-001": "verification",
}

# Layer by how many other controls list a control as a prerequisite (lowest layer first).
LAYERS = [
    {"min": 12, "label": "Prerequisite of 12+ controls"},
    {"min": 6, "label": "Prerequisite of 6–11"},
    {"min": 2, "label": "Prerequisite of 2–5"},
    {"min": 0, "label": "Prerequisite of 0–1"},
]

LINK = re.compile(r"\[([^\]]+)\]\([^)]+\)")
CODE = re.compile(r"`([^`]*)`")


def load(path: Path):
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def plain(text: str) -> str:
    return CODE.sub(r"\1", LINK.sub(r"\1", text)).replace("**", "").strip()


def md_table(path: Path, first_header: str) -> list[list[str]]:
    rows, active = [], False
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith(f"| {first_header} |"):
            active = True
            continue
        if active:
            if not line.startswith("|"):
                break
            if set(line.replace("|", "").strip()) <= {"-", " "}:
                continue
            rows.append([plain(c) for c in line.strip().strip("|").split("|")])
    if not rows:
        raise ValueError(f"no table starting with '{first_header}' in {path}")
    return rows


def framework_text(root: Path) -> dict:
    fw = (root / "FRAMEWORK.md").read_text(encoding="utf-8")
    principles = [
        {"name": plain(m.group(1)).rstrip("."), "text": plain(m.group(2))}
        for m in re.finditer(r"(?m)^\d+\. \*\*(.+?)\*\* (.+)$", fw)
    ]
    record = next((plain(p) for p in fw.split("\n\n") if p.startswith("A named workflow owner")), "")
    domains = []
    for did, name, definition in md_table(root / "framework/domains.md", "ID"):
        domains.append({"id": did, "name": name, "definition": definition})
    lifecycle = [{"stage": s, "focus": f} for s, f in md_table(root / "framework/lifecycle.md", "Stage")]
    capability = [{"level": l.split(" ", 1)[0], "name": l.split(" ", 1)[1], "meaning": m}
                  for l, m in md_table(root / "framework/capability-levels.md", "Level")]
    assurance = [{"level": l.split(" ", 1)[0], "name": l.split(" ", 1)[1], "meaning": m}
                 for l, m in md_table(root / "framework/assurance-levels.md", "Level")]
    if len(principles) != 8 or not record:
        raise ValueError("FRAMEWORK.md principles or joined-record paragraph not found")
    return {"principles": principles, "joined_record": record, "domains": domains,
            "lifecycle": lifecycle, "capability": capability, "assurance": assurance}


def composition(root: Path, controls: set[str], predicates: dict[str, str], evidence: dict[str, str]) -> dict:
    """Wave 3 composition views: derived, non-normative readings of the frozen catalog."""
    inv_doc = load(root / "composition/invariants.yaml")
    scen_doc = load(root / "composition/attack-scenarios.yaml")
    cc_doc = load(root / "composition/common-cause.yaml")

    def check(ids, known, where):
        missing = sorted(set(ids) - set(known))
        if missing:
            raise ValueError(f"{where} references unknown {missing}")

    invariants = []
    for i in inv_doc["invariants"]:
        check(i["controls"], controls, i["id"])
        check(i.get("predicate_refs", []), predicates, i["id"])
        check(i.get("evidence_refs", []), evidence, i["id"])
        invariants.append({"id": i["id"], "title": i["title"], "requirement": i["derived_requirement"],
                           "limit": i.get("scope_and_limit", ""), "controls": i["controls"],
                           "predicates": i.get("predicate_refs", []), "evidence": i.get("evidence_refs", [])})
    inv_ids = {i["id"] for i in invariants}

    scenarios = []
    for x in scen_doc["scenarios"]:
        check(x["invariants"], inv_ids, x["id"])
        sat = [{"control": c["id"], "scope": c["limited_scope"]} for c in x["satisfied_controls"]]
        check([c["control"] for c in sat], controls, x["id"])
        reqs = [{"predicate": r["predicate"], "evidence": r["evidence"], "witness": r["witness"]} for r in x["requirements"]]
        check([r["predicate"] for r in reqs], predicates, x["id"])
        check([r["evidence"] for r in reqs], evidence, x["id"])
        involved = sorted({c["control"] for c in sat} | {predicates[r["predicate"]] for r in reqs})
        scenarios.append({
            "id": x["id"], "title": x["title"], "class": x["class"].replace("_", " "), "invariants": x["invariants"],
            "objective": x["objective"], "initial": x["initial_valid_state"], "satisfied": sat,
            "path": [{"step": a["step"], "transition": a["transition"], "boundary": a["boundary"]} for a in x["attack_path"]],
            "assumption": x["attacked_assumption"], "block": x["expected_join_block"], "requirements": reqs,
            "residual": x["residual_effect"], "mutant": {"weakened": x["mutant"]["weakened_boundary"],
            "effect": x["mutant"]["successful_effect"], "classification": x["mutant"]["primary_classification"]},
            "common_cause": x.get("common_cause", ""), "controls": involved,
        })

    roots = []
    for r in cc_doc["roots"]:
        check(r["controls"], controls, r["id"])
        roots.append({"id": r["id"], "root": r["root"], "controls": r["controls"], "failure": r["coupled_failure"],
                      "baseline": r.get("baseline_hardened", ""), "l3": r.get("high_assurance_test", "")})

    tb = root / "composition/trust-boundaries.md"
    boundaries = [{"id": b, "transition": t, "facts": f, "witness": w} for b, t, f, w in md_table(tb, "ID")]
    states = re.search(r"`(UNBOUND[^`]+)`", tb.read_text(encoding="utf-8"))
    return {"status": {"invariants": inv_doc["status"], "scenarios": scen_doc["status"], "common_cause": cc_doc["status"]},
            "interpretation": scen_doc.get("interpretation", {}), "invariants": invariants, "scenarios": scenarios,
            "common_cause": roots, "boundaries": boundaries,
            "states": [s.strip() for s in states.group(1).split("→")] if states else []}


def profiles(root: Path, controls: set[str], edges: list[dict]) -> list[dict]:
    doc = load(root / "profiles/profile-index.yaml")
    edge_keys = {(e["from"], e["to"], e["kind"]) for e in edges}
    out = []
    for p in doc["profiles"]:
        md = (root / p["path"]).read_text(encoding="utf-8")
        title = re.search(r"(?m)^# (.+)$", md).group(1)
        decisions, active = {}, []
        for c in p["controls"]:
            decisions[c["control_id"]] = {"applicable": c["applicability"] == "APPLICABLE", "rationale": plain(c["rationale"])}
            for d in c.get("activated_dependencies", []):
                key = (c["control_id"], d["control_id"], d["kind"])
                if key not in edge_keys:
                    raise ValueError(f"profile {p['id']} names a dependency missing from the index: {key}")
                active.append(f"{key[0]}>{key[1]}")
        if set(decisions) != controls:
            raise ValueError(f"profile {p['id']} does not decide every control")
        out.append({"id": p["id"], "title": title.split(" — ")[0], "subtitle": title.split(" — ")[1] if " — " in title else "",
                    "path": p["path"], "assurance": p["target_assurance"], "capability": p["effective_capability"],
                    "decisions": decisions, "named_dependencies": active})
    return out


def release(root: Path) -> list[dict]:
    notes = sorted((root / "docs/releases").glob("v*.md"))
    if not notes:
        return []
    return [{"component": c, "version": v, "source": notes[-1].relative_to(root).as_posix()}
            for c, v in md_table(notes[-1], "Component")]


def commit(root: Path) -> str | None:
    try:
        return subprocess.run(["git", "-C", str(root), "rev-parse", "--short", "HEAD"],
                              capture_output=True, text=True, check=True).stdout.strip()
    except Exception:
        return None


def build(catalog: Path, index: Path, root: Path = ROOT) -> dict:
    records = {c["id"]: c for c in load(catalog)["controls"]}
    entries = {c["id"]: c for c in load(index)["controls"]}
    if set(records) != set(entries):
        raise ValueError(f"catalog/index mismatch: {sorted(set(records) ^ set(entries))}")
    if set(CONTROL_TRAIT) != set(records):
        raise ValueError(f"CONTROL_TRAIT out of date: {sorted(set(CONTROL_TRAIT) ^ set(records))}")
    trait_ids = {t["id"] for t in TRAITS}
    if not set(filter(None, CONTROL_TRAIT.values())) <= trait_ids:
        raise ValueError("CONTROL_TRAIT names an unknown trait")

    edges = []
    for cid, entry in entries.items():
        for dep in entry.get("dependencies", []):
            if dep["control"] not in records:
                raise ValueError(f"{cid} depends on unknown {dep['control']}")
            edges.append({"from": cid, "to": dep["control"], "kind": dep["kind"], "when": dep["when"]})
    indeg = Counter(e["to"] for e in edges if e["kind"] == "prerequisite")

    fw = framework_text(root)
    predicates = {p["id"]: cid for cid, r in records.items() for p in r["property"]["predicates"]}
    evidence = {e["id"]: cid for cid, r in records.items() for e in r["evidence"]}
    known_domains = {d["id"] for d in fw["domains"]}
    controls = []
    for cid, r in records.items():
        if r["domain"] not in known_domains:
            raise ValueError(f"{cid} has domain {r['domain']} missing from domains.md")
        e = entries[cid]
        n = indeg[cid]
        layer = next(i for i, l in enumerate(LAYERS) if n >= l["min"])
        controls.append({
            "id": cid,
            "short": cid.removeprefix("SASDLC-").rsplit("-", 1)[0],
            "domain": r["domain"],
            "title": r["title"],
            "objective": r["objective"],
            "statement": r["statement"],
            "classification": r["enforcement"]["classification"],
            "applies_when": r["applicability"]["rule"],
            "capabilities": r["applicability"]["capabilities"],
            "lifecycle": r["applicability"]["lifecycle"],
            "trait": CONTROL_TRAIT[cid],
            "accountable_owner": r["ownership"]["accountable_owner"],
            "predicates": [{"id": p["id"], "kind": p["kind"], "condition": p["condition"]}
                           for p in r["property"]["predicates"]],
            "enforcement": [{"boundary": p["boundary"], "transition": p["guarded_transition"]}
                            for p in r["enforcement"]["points"]],
            "failure": r["enforcement"]["failure_behavior"],
            "families": [e["primary_family"], *e.get("additional_families", [])],
            "prerequisite_of": n,
            "layer": layer,
        })
    return {
        "meta": {"commit": commit(root), "controls": len(controls), "edges": len(edges),
                 "prerequisite_edges": sum(e["kind"] == "prerequisite" for e in edges)},
        **fw,
        "release": release(root),
        "traits": TRAITS,
        "profiles": profiles(root, set(records), edges),
        "composition": composition(root, set(records), predicates, evidence),
        "layers": LAYERS,
        "controls": controls,
        "edges": edges,
    }


def render(catalog: Path, index: Path, template: Path, out_dir: Path) -> dict:
    data = build(catalog, index)
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "graph.json").write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    html = template.read_text(encoding="utf-8")
    if PLACEHOLDER not in html:
        raise ValueError(f"template lacks {PLACEHOLDER}")
    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    (out_dir / "explorer.html").write_text(html.replace(PLACEHOLDER, payload), encoding="utf-8")
    return {"graph": str(out_dir / "graph.json"), "explorer": str(out_dir / "explorer.html"), **data["meta"]}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog", type=Path, default=DEFAULT_CATALOG)
    parser.add_argument("--index", type=Path, default=DEFAULT_INDEX)
    parser.add_argument("--template", type=Path, default=DEFAULT_TEMPLATE)
    parser.add_argument("--out-dir", type=Path, default=DEFAULT_OUT)
    args = parser.parse_args()
    try:
        result = render(args.catalog, args.index, args.template, args.out_dir)
    except Exception as exc:
        print(f"render failed: {exc}", file=sys.stderr)
        return 1
    print(yaml.safe_dump(result, sort_keys=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
