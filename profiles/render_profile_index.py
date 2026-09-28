#!/usr/bin/env python3
"""Derive non-normative profile metadata from worked views and exact catalog edges."""
from pathlib import Path
import re
import sys
import yaml

ROOT=Path(__file__).resolve().parents[1]
INDEX=ROOT/'controls/catalog-index.yaml'
OUT=ROOT/'profiles/profile-index.yaml'
SPECS=[
 ('standard-enterprise-l1.md','standard-enterprise-l1','L1',[{'level':'A3','effect':'scoped PR creation'},{'level':'A2','effect':'isolated tests and CI'}]),
 ('hardened-enterprise-l2.md','hardened-enterprise-l2','L2',[{'level':'A3','effect':'autonomous scoped PR creation'},{'level':'A2','effect':'agent tools and low-trust CI'}]),
 ('high-security-product-l3.md','high-security-product-l3','L3',[{'level':'A3','effect':'bounded PR, signing, release and deployment under separate grants'},{'level':'A2','effect':'confined build and security tests'}]),
 ('local-isolated-development.md','local-isolated-development','L2',[{'level':'A2','effect':'local tests'},{'level':'A1','effect':'non-authoritative draft edits'}])]

def main():
 idx=yaml.safe_load(INDEX.read_text())['controls']
 idmap={x['id'].split('-')[1]:x['id'] for x in idx}
 catalog={x['id']:x for x in idx}
 profiles=[]
 for filename,pid,level,capability in SPECS:
  path=ROOT/'profiles'/filename
  doc=path.read_text()
  rationale={}
  for line in doc.splitlines():
   m=re.match(r'\| ([A-Z]+) \| (.*?) \|(?: .*? \|)?$',line)
   if m and m.group(1) in idmap:
    rationale[idmap[m.group(1)]]=m.group(2).strip()
  assert set(rationale)==set(catalog),(filename,set(catalog)-set(rationale))
  active={cid for cid,text in rationale.items() if 'Not applicable' not in text}
  links={cid:[] for cid in catalog}
  for source,targets in re.findall(r'([A-Z]+)→([A-Z]+(?:/[A-Z]+)*)',doc):
   src=idmap[source]
   for short in targets.split('/'):
    target=idmap[short]
    matches=[d for d in catalog[src]['dependencies'] if d['control']==target]
    assert len(matches)==1,(filename,source,short)
    assert src in active and target in active,(filename,source,short,'inactive')
    d=matches[0]
    link={'control_id':target,'kind':d['kind'],'when':d['when']}
    if link not in links[src]: links[src].append(link)
  controls=[{'control_id':cid,'applicability':'APPLICABLE' if cid in active else 'NOT APPLICABLE','rationale':rationale[cid],'activated_dependencies':links[cid]} for cid in catalog]
  profiles.append({'id':pid,'path':'profiles/'+filename,'target_assurance':level,'effective_capability':capability,'controls':controls})
 payload={'schema_version':'wave3-profile-index-1','status':'draft_review','catalog_freeze_commit':'5258fdd43110ebb9a43c8e8e47e6bc58fb925f3c','scope_note':'Constructed profile decisions; listed conditional joins are the material paths named in the human views. Actual deployments must evaluate every catalog condition.','profiles':profiles}
 content=yaml.safe_dump(payload,sort_keys=False,allow_unicode=True)
 if sys.argv[1:]==['--check']:
  assert OUT.read_text()==content,OUT
 elif not sys.argv[1:]: OUT.write_text(content)
 else: raise SystemExit('Usage: render_profile_index.py [--check]')

if __name__=='__main__':main()
