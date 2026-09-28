#!/usr/bin/env python3
"""Render proposal/family lineage tables from frozen Wave 1 and accepted Wave 2 data."""
from __future__ import annotations
import re
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[2]
SYNTHESIS = ROOT / "research/notes/wave1/SYNTHESIS.md"
INDEX = ROOT / "controls/catalog-index.yaml"
OUTPUT = ROOT / "research/notes/wave2/CONTROL-TRACEABILITY.md"


def fam_groups(text: str) -> list[str]:
    result=[]
    for group in re.findall(r"C\d{2}(?:/\d{2})*", text):
        nums=re.findall(r"\d{2}", group)
        result.extend(f"C{n}" for n in nums)
    return result


def records_by_family(entries):
    result={f"C{i:02d}":[] for i in range(1,17)}
    for entry in entries:
        for family in [entry["primary_family"], *entry.get("additional_families",[])]:
            result[family[-3:]].append(entry["id"])
    return result


def record_union(families, by_family):
    return sorted({control for family in families for control in by_family[family]})


def fmt_ids(ids):
    return ", ".join(f"`{x}`" for x in ids) or "—"


def render():
    synthesis=SYNTHESIS.read_text(encoding="utf-8")
    entries=yaml.safe_load(INDEX.read_text(encoding="utf-8"))["controls"]
    by_family=records_by_family(entries)
    out=[
      "# Wave 2 control traceability", "",
      "This is a derived navigation and lineage report. The original Wave 1 synthesis mappings remain authoritative for historical proposal-to-family lineage; `controls/controls.yaml` is the normative Wave 2 record set, and `controls/catalog-index.yaml` supplies the accepted family associations. A family association does not imply that every historical proposal was adopted as a separate requirement. The Wave 2 records consolidate, refine, or reject proposal-level wording as recorded in the [derivation log](CONTROL-DERIVATION-LOG.md) and decision.", "",
      "See the frozen [Wave 1 proposal traceability table](../wave1/SYNTHESIS.md#traceability-and-rejected-interpretations), [seven invariants and F2 cases](../wave1/SYNTHESIS.md#reconciliation-invariants-and-f2-coverage), and [former D3 owner assignments](../wave1/SYNTHESIS.md#redistribute-every-d3-responsibility-without-losing-accountability).", "",
      "## All 16 families and accepted records", "",
      "Primary/additional roles below are copied from the accepted catalog index. A record can appear in multiple families; do not sum these rows to infer a control count.", "",
      "| Family | Primary records | Additional records |", "|---|---|---|"
    ]
    for i in range(1,17):
        fam=f"C{i:02d}"; primary=[]; additional=[]
        for entry in entries:
            if entry["primary_family"]==f"W1-{fam}": primary.append(entry["id"])
            if f"W1-{fam}" in entry.get("additional_families",[]): additional.append(entry["id"])
        out.append(f"| W1-{fam} | {fmt_ids(primary)} | {fmt_ids(additional)} |")
    out += ["", "## Original 50 proposals to current records", "",
      "Wave 1’s reverse map is preserved below. “Historical destination” is copied from the Wave 1 synthesis; “current records” is mechanically expanded from those families using the current index. This expansion is navigation, not a claim that each record fully satisfies an original proposal.", "",
      "| Original proposal | Wave 1 family destination(s) | Current indexed record(s) |", "|---|---|---|"]
    section=synthesis.split("### Traceability and rejected interpretations",1)[1].split("### Reconciliation invariants and F2 coverage",1)[0]
    proposal_count=0
    for row in section.splitlines():
        if not row.startswith("|") or row.startswith("|---") or "Original proposals" in row or "Synthesis destinations" in row: continue
        cells=[x.strip() for x in row.strip().strip("|").split("|")]
        if len(cells)!=2: continue
        props=[x.strip() for x in cells[0].split(";")]
        dests=[x.strip() for x in cells[1].split(";")]
        if len(props)!=len(dests): continue
        for prop,dest in zip(props,dests):
            fams=([f"C{n}" for n in re.findall(r"\d{2}",dest)]
                  if re.fullmatch(r"\d{2}(?:/\d{2})*",dest) else fam_groups(dest))
            if not fams: raise ValueError(f"no family in proposal destination: {dest}")
            ids=record_union(fams,by_family)
            out.append(f"| {prop} | {', '.join('W1-'+f for f in fams)} | {fmt_ids(ids)} |")
            proposal_count+=1
    out += ["", "## Seven reconciliation invariants", "",
      "Invariant family destinations below are copied from the Wave 1 synthesis. Record IDs are expanded from those destination families.", "",
      "| Invariant | Historical families | Current indexed records |", "|---|---|---|"]
    section=synthesis.split("### Reconciliation invariants and F2 coverage",1)[1].split("| Case | Classification",1)[0]
    invariant_count=0
    for row in section.splitlines():
        if not row.startswith("|") or row.startswith("|---") or "Reconciliation invariant" in row: continue
        cells=[x.strip() for x in row.strip().strip("|").split("|")]
        if len(cells)!=2: continue
        m=re.search(r"\b(I[1-7])\b",cells[0]); fams=fam_groups(cells[1])
        if not m or not fams: continue
        out.append(f"| {m.group(1)} | {', '.join('W1-'+f for f in fams)} | {fmt_ids(record_union(fams,by_family))} |")
        invariant_count+=1
    out += ["", "## Twelve F2 counterexamples", "",
      "Case names, classifications, historical family destinations, and the statement that Wave 1 fixtures were not executed are retained from the synthesis. Current records are the index expansion of the named families. This trace does not claim that the finite Wave 2 models execute these cases.", "",
      "| Case | Classification and decision | Wave 1 family destinations | Current indexed records |", "|---|---|---|---|"]
    section=synthesis.split("| Case | Classification and decision | Families / required closure |",1)[1].split("| Candidate interpretation",1)[0]
    f2_count=0
    for row in section.splitlines():
        if not row.startswith("|") or row.startswith("|---"): continue
        cells=[x.strip() for x in row.strip().strip("|").split("|")]
        if len(cells)!=3: continue
        m=re.match(r"(F2-X\d+)",cells[0]); fams=fam_groups(cells[2])
        if not m or not fams: continue
        out.append(f"| {m.group(1)} | {cells[1]} | {', '.join('W1-'+f for f in fams)} | {fmt_ids(record_union(fams,by_family))} |")
        f2_count+=1
    out += ["", "## Former D3 responsibilities and accountable ownership", "",
      "Wave 1 retired D3 as a mandatory peer and explicitly assigned its responsibilities to named owners. Historical responsibility and owner wording below comes from Wave 1; the current control mapping is the Astra-approved trace of core properties and named handoffs, not a claim that Wave 1 assigned those current IDs. See the [derivation log](CONTROL-DERIVATION-LOG.md) and the [adversarial coverage report](CONTROL-ADVERSARIAL-REVIEW.md) for the current boundaries and predicate coverage.", "",
      "**Boundary note:** the historical ‘D6 admission/loader owner’ is source wording. The frozen architecture assigns admission to D6 while D4 owns materialization and actual loading and D7 owns composition acceptance; use the current [derivation log](CONTROL-DERIVATION-LOG.md) and [adversarial coverage report](CONTROL-ADVERSARIAL-REVIEW.md) for current decisions and predicate coverage. ‘D8b’ denotes the historical D8 response function, not a new domain.", "",
      "| Former responsibility | Wave 1 assigned owner | Wave 1 handoff | Astra-approved current mapping of core property and named handoffs |", "|---|---|---|---|"]
    current_duties=[
      ["SASDLC-SUPPLY-001","SASDLC-DATA-001","SASDLC-AUTH-001","SASDLC-CONFIG-001"],
      ["SASDLC-CONFIG-001","SASDLC-SUPPLY-001","SASDLC-DATA-001","SASDLC-AUTH-001","SASDLC-EGRESS-001","SASDLC-EVID-001"],
      ["SASDLC-SUPPLY-001","SASDLC-CONFIG-001","SASDLC-EXEC-001"],
      ["SASDLC-CONFIG-001","SASDLC-AUTH-001","SASDLC-EXEC-001","SASDLC-EVID-001"],
      ["SASDLC-DELEG-001","SASDLC-EXEC-001","SASDLC-EVID-001"],
      ["SASDLC-DELEG-001","SASDLC-AUTH-001","SASDLC-EVID-001"],
      ["SASDLC-DATA-001","SASDLC-RETAIN-001","SASDLC-EXEC-001","SASDLC-EGRESS-001"],
      ["SASDLC-ACCEPT-001","SASDLC-AUTH-001","SASDLC-EXEC-001","SASDLC-EVID-001"],
      ["SASDLC-CONFIG-001","SASDLC-ASSURE-001","SASDLC-ACCEPT-001"],
      ["SASDLC-REVOKE-001","SASDLC-AUTH-001","SASDLC-EXEC-001","SASDLC-EGRESS-001","SASDLC-SUPPLY-001","SASDLC-RETAIN-001","SASDLC-EVID-001","SASDLC-VULN-001"],
    ]
    duty_section=synthesis.split("### Redistribute every D3 responsibility without losing accountability",1)[1].split("**RECOMMENDATION:**",1)[0]
    source_duties=[]
    for row in duty_section.splitlines():
        if not row.startswith("|") or row.startswith("|---") or "Former D3 responsibility" in row: continue
        cells=[x.strip() for x in row.strip().strip("|").split("|")]
        if len(cells)==3: source_duties.append(cells)
    if len(source_duties)!=10: raise ValueError(f"expected ten historical D3 duties, found {len(source_duties)}")
    for (responsibility,owner,handoff),ids in zip(source_duties,current_duties):
        out.append(f"| {responsibility} | {owner} | {handoff} | {fmt_ids(ids)} |")
    out += ["", "## Reading limits", "",
      "- Primary-family ownership and additional-family associations are navigational metadata; conditional dependencies in the index apply only under each stated `when` condition.",
      "- Family and proposal lineage does not establish product implementation, test completion, or assessment findings.",
      "- The Wave 1 synthesis’s F2 cases were hypothetical counterexamples; this report does not convert them into observed incidents.",
      "- “Current records” in this file means exact ID joins from the accepted catalog and index at generation time. Regenerate it after any approved index or record change.", ""]
    if (proposal_count,invariant_count,f2_count,len(source_duties))!=(50,7,12,10):
        raise ValueError(f"unexpected table counts: proposals={proposal_count}, invariants={invariant_count}, F2={f2_count}, duties={len(source_duties)}")
    OUTPUT.write_text("\n".join(out),encoding="utf-8")
    return {"proposal_mappings":proposal_count,"invariants":invariant_count,"f2_cases":f2_count,"d3_duties":len(source_duties),"families":16,"records":len(entries)}

if __name__=="__main__":
    print(yaml.safe_dump(render(),sort_keys=False))
