#!/usr/bin/env python3
"""Render a human-readable catalog and compact family views from structured data."""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_CATALOG = ROOT / "controls/controls.yaml"
DEFAULT_INDEX = ROOT / "controls/catalog-index.yaml"
DEFAULT_FAMILY_MAP = ROOT / "controls/CONTROL-FAMILY-MAP.md"
DEFAULT_OUT = Path("/tmp/wave2-catalog-render")


def load(path: Path):
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def esc(value) -> str:
    return str(value).replace("|", "\\|").replace("\n", " ").strip()


def bullet(lines: list[str], label: str, value, level=0):
    indent = "  " * level
    if value is None or value == "" or value == []:
        return
    if isinstance(value, list):
        if not value:
            return
        lines.append(f"{indent}- **{label}:**")
        for item in value:
            lines.append(f"{indent}  - {esc(item)}")
    elif isinstance(value, dict):
        lines.append(f"{indent}- **{label}:**")
        for key, item in value.items():
            if item in (None, "", []):
                continue
            lines.append(f"{indent}  - **{esc(key)}:** {esc(item)}")
    else:
        lines.append(f"{indent}- **{label}:** {esc(value)}")


def prose_list(lines: list[str], values):
    for item in values or []:
        lines.append(f"- {esc(item)}")
    if not values:
        lines.append("- —")


def family_titles(path: Path) -> dict[str, tuple[str, str]]:
    text = path.read_text(encoding="utf-8") if path.is_file() else ""
    # The frozen family map's linked headings carry the historical family name.
    pattern = re.compile(r"(?m)^### \[W1-(C\d{2}) — (.+?)\]\(([^)]+)\)\s*$")
    return {f"W1-{m.group(1)}": (m.group(2), m.group(3)) for m in pattern.finditer(text)}


def render_control(lines: list[str], record: dict, entry: dict):
    cid = record["id"]
    prop = record.get("property", {})
    app = record.get("applicability", {})
    owner = record.get("ownership", {})
    enforcement = record.get("enforcement", {})
    lines.extend(["", f'<a id="control-{cid.lower()}"></a>', f"## {cid} — {esc(record.get('title', ''))}", "", "### Normative statement", "", str(record.get("statement", "")), "", "### Why it matters", "", str(record.get("rationale", "")), "", "### Applicability", "", f"{esc(app.get('rule',''))} **Capabilities:** {', '.join(app.get('capabilities', [])) or '—'}; **lifecycle:** {', '.join(app.get('lifecycle', [])) or '—'}.", "", "### Assurance relevance", ""])
    assurance = record.get("assurance", {})
    for level in ("L1", "L2"):
        data = assurance.get(level, {})
        if data:
            delta = data.get("protection_delta") or "; ".join(data.get("requirements", []))
            lines.append(f"- **{level}:** {esc(delta)}")
    l3 = assurance.get("L3", {})
    if l3:
        changed = "; ".join(esc(x) for x in l3.get("changed_assumptions", []))
        lines.append(f"- **L3 changed assumptions:** {changed} **Evidence:** {esc(l3.get('evidence_delta',''))}")
    lines += ["", "### Enforcement expectation", "", f"**Accountable owner:** {esc(owner.get('accountable_owner',''))}", ""]
    for point in enforcement.get("points", []):
        lines.append(f"- **{esc(point.get('owner',''))} — boundary:** {esc(point.get('boundary',''))} **Contract:** {esc(point.get('mechanism_contract',''))}")
    if not enforcement.get("points"):
        lines.append("- No enforcement point recorded.")
    lines += ["", "### Evidence expectation", ""]
    for ev in record.get("evidence", []):
        lines.append(f"- **{esc(ev.get('id'))}:** {esc(ev.get('observation_origin',''))} **Acceptance:** {esc(ev.get('acceptance_criteria',''))} **Freshness:** {esc(ev.get('freshness',''))}")
    if not record.get("evidence"):
        lines.append("- No evidence expectation recorded.")
    lines += ["", "### Failure and recovery", "", f"**Failure behavior:** {esc(enforcement.get('failure_behavior',''))}", "", f"**Recovery:** {esc(enforcement.get('recovery',''))}", "", "### Important dependencies", ""]
    deps = entry.get("dependencies", [])
    if deps:
        for dep in deps:
            when = f" — {esc(dep['when'])}" if dep.get("when") else ""
            lines.append(f"- `{dep['control']}` ({dep['kind']}){when}")
    else:
        lines.append("- No catalog dependency is indexed.")
    lines += ["", "### Residuals and notes", ""]
    prose_list(lines, prop.get("residuals", []))
    if record.get("notes"):
        lines += ["", esc(record["notes"])]
    lines += ["", f"**Full machine-readable record:** [`{cid}`](controls.yaml) in `controls/controls.yaml`.", "", "### References", ""]
    for ref in record.get("references", []):
        sid = esc(ref.get("source_id"))
        url = str(ref.get("url", ""))
        lines.append(f"- **[{sid}]({url})** — {esc(ref.get('locator'))}; {esc(ref.get('relationship'))}. Limit: {esc(ref.get('limits'))}")
    if not record.get("references"):
        lines.append("- No source references recorded.")


def render(catalog_path: Path, index_path: Path, family_map: Path, out_dir: Path) -> dict:
    catalog = load(catalog_path)
    index = load(index_path)
    records = {str(record["id"]): record for record in catalog.get("controls", [])}
    entries = {str(entry["id"]): entry for entry in index.get("controls", [])}
    family_controls: dict[str, list[str]] = {f"W1-C{i:02d}": [] for i in range(1, 17)}
    titles = family_titles(family_map)
    out_dir.mkdir(parents=True, exist_ok=True)

    lines = [
        "# Wave 2 Control Catalog", "",
        "This is the human-facing view of the Wave 2 normative catalog. `controls/controls.yaml` is authoritative; the catalog index adds navigation and conditional dependency metadata and cannot override a control's applicability or statement. The [frozen architecture](../FRAMEWORK.md) remains unchanged. This catalog makes no claim of implementation conformance, certification, or framework release.", "",
        "Profiles and risk choices belong to the human decision layer; actual systems, evidence and findings belong to separate assessment instances ([assessment boundary](../assessment/README.md)). Read L1/L2/L3 cumulatively as defined by the [assurance model](../framework/assurance-levels.md); the levels are conditional on each control's applicability.", "",
        "The full machine-readable records are linked from each entry below. This reading view exposes selected fields for normal use.", "",
        "## Control index", "", "| Control | Title |", "|---|---|"]
    for cid in sorted(set(records) | set(entries)):
        record, entry = records.get(cid), entries.get(cid)
        if record is None or entry is None:
            lines.append(f"| `{cid}` | Pending record/index integration | — | — | — |")
            continue
        primary = entry["primary_family"]
        additional = entry.get("additional_families", [])
        family_controls.setdefault(primary, []).append(cid)
        for fam in additional:
            family_controls.setdefault(fam, []).append(cid)
        lines.append(f"| [`{cid}`](#control-{cid.lower()}) | {esc(record.get('title',''))} |")
    lines += ["", "## Family index", ""]
    for fam in sorted(family_controls):
        label = titles.get(fam, (fam, ""))[0]
        lines.append(f"- [{fam} — {label}](families/{fam}.md)")
    for cid in sorted(set(records) & set(entries)):
        render_control(lines, records[cid], entries[cid])
    (out_dir / "CONTROL-CATALOG.md").write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")

    family_dir = out_dir / "families"
    family_dir.mkdir(parents=True, exist_ok=True)
    for fam in sorted(family_controls):
        label, map_target = titles.get(fam, (fam, ""))
        fam_lines = [f"# {fam} — {label}", "", "This family page is generated from the catalog index. See the [family map](../CONTROL-FAMILY-MAP.md) for proposal lineage and family rationale.", "", "## Mapped controls", ""]
        ids = sorted(set(family_controls[fam]))
        if not ids:
            fam_lines += ["No catalog control is currently mapped to this family.", ""]
        for cid in ids:
            record, entry = records.get(cid), entries.get(cid)
            if not record or not entry:
                continue
            role = "primary" if entry["primary_family"] == fam else "additional"
            fam_lines += [f"### [{cid} — {esc(record.get('title',''))}](../CONTROL-CATALOG.md#control-{cid.lower()})", "", esc(record.get("rationale", "")), ""]
        (family_dir / f"{fam}.md").write_text("\n".join(fam_lines).rstrip()+"\n",encoding="utf-8")
    return {"catalog": str(out_dir / "CONTROL-CATALOG.md"), "family_docs": len(family_controls), "mapped_family_docs": sum(bool(v) for v in family_controls.values()), "controls_rendered": len(set(records) & set(entries))}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog", type=Path, default=DEFAULT_CATALOG)
    parser.add_argument("--index", type=Path, default=DEFAULT_INDEX)
    parser.add_argument("--family-map", type=Path, default=DEFAULT_FAMILY_MAP)
    parser.add_argument("--out-dir", type=Path, default=DEFAULT_OUT)
    args = parser.parse_args()
    try:
        result = render(args.catalog, args.index, args.family_map, args.out_dir)
    except Exception as exc:
        print(f"render failed: {exc}", file=sys.stderr)
        return 1
    print(yaml.safe_dump(result, sort_keys=False))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
