#!/usr/bin/env python3
"""Render traceability, not a security score. Interpretations reviewed by Astra."""
import argparse
from collections import Counter
from pathlib import Path
import yaml
ROOT=Path(__file__).resolve().parents[2]
ADJACENT={
'CONFIG': 'Correct settings can faithfully apply a policy that authorizes the wrong target. AUTH and substantive owner decisions must still guard use.',
'ASSURE': 'A perfectly joined package can refer to a missing receiver. Effective CONFIG/EXEC scope and origin observations remain substantive prerequisites.',
'ACCEPT': 'An independent decision about h1 cannot admit h2. BUILD identity and AUTH final-operation binding must persist through effect.',
'AUTH': 'Two locally valid grants can compose a forbidden release or aggregate effect. DATA history and DELEG combination/accounting must survive grant changes.',
'DELEG': 'An atomic ledger can bound an operation whose resolved target was never authorized. AUTH and recipient-specific EGRESS still apply.',
'EGRESS': 'A permitted recipient can receive content the current context was never authorized to observe. DATA observation and retained-state lineage remain required.',
'EXEC': 'An isolated worker can create code later consumed by privileged CI. CONFIG path coverage and AUTH/ACCEPT at the later transition remain required.',
'REVOKE': 'A stopped process can leave usable remote state or poisoned recovery material. RETAIN, SECRET lineage and SUPPLY re-entry rules must compose.',
'SUPPLY': 'The exact admitted component can be hostile. EXEC and AUTH must bound it; VERIFY/ACCEPT must assess the relevant behavior separately.',
'EVID': 'Authentic records from an incomplete observer do not establish the actual receiver effect. Relevant ACCEPT predicates and ASSURE coverage must join them.',
'IDENTITY': 'A valid audience-bound principal can still request another tenant resource. AUTH resolves and governs the actual effect.',
'SECRET': 'Perfect credential custody can proxy an excessive operation. AUTH constrains brokered use and DELEG preserves aggregate authority.',
'DATA': 'Correct observation policy does not by itself constrain later transmission. EGRESS release rules and RETAIN lineage must survive context changes.',
'RETAIN': 'Correct expiry on a backing object can leave live context or restored copies. DATA and CONFIG inventory must include active consumers and all re-entry paths.',
'BUILD': 'An artifact can exactly match malicious reviewed source. VERIFY requirements and ACCEPT predicate-specific judgment remain necessary.',
'VERIFY': 'A passing bounded test does not admit a deployment or prove every semantic behavior. ACCEPT establishes relevant scope; AUTH binds the actual transition.',
'VULN': 'A correct advisory cannot restrict a missing live consumer. SUPPLY/CONFIG inventory, REVOKE bounded response and ASSURE invalidation must cover actual use.'}
def load(p): return yaml.safe_load((ROOT/p).read_text())
def render():
 cs=load('controls/controls.yaml')['controls']; ix=load('controls/catalog-index.yaml')['controls']
 attacks=load('composition/attack-scenarios.yaml')['scenarios']; inv=load('composition/invariants.yaml')['invariants']
 roots=load('composition/common-cause.yaml')['roots']; profiles=load('profiles/profile-index.yaml')['profiles']
 incoming=Counter(d['control'] for c in ix for d in c['dependencies'])
 out=['# Control composition coverage','', 'Derived traceability over the frozen seventeen controls. Scenarios are constructed adversarial traces; finite tests cover selected projections only. Each row names a locally plausible result that cannot establish the system property alone. No dependency count is a security ranking.','', '## Reading the joins','', 'The complete conditional join text is preserved in [control-graph.yaml](control-graph.yaml). Prerequisite edges activate when their stated condition holds; supporting edges retain their declared role. Profile summaries select important joins; assessment instances must account for applicable conditions. Reciprocal dependencies are resolved by constrained staging, observation, independent acceptance, activation and revalidation, not topological sorting.','']
 for c,index in zip(cs,ix):
  cid=c['id'];short=cid.split('-')[1]
  touched=[a['id'] for a in attacks if any(s['id']==cid for s in a['satisfied_controls']) or any(r['predicate'].startswith(short+'-') for r in a['requirements'])]
  assert touched,cid
  ps=[]
  for p in profiles:
   a=next(a for a in p['controls'] if a['control_id']==cid);ps.append(p['id']+': '+a['applicability'])
  deps=', '.join(d['control'].replace('SASDLC-','')+' ('+d['kind']+')' for d in index['dependencies'])
  out += ['## '+cid+' — '+c['title'],'', '- **Attacks:** '+', '.join('['+a+'](attack-scenarios/'+a+'.md)' for a in touched)+'.', '- **Joins:** '+deps+'.', '- **Invariants:** '+', '.join(i['id'] for i in inv if cid in i['controls'])+'.', '- **Profiles:** '+'; '.join(ps)+'.', '- **Shared compromise roots:** '+', '.join(r['id'] for r in roots if cid in r['controls'])+'.', '- **Adjacent boundary absent / paper-pass trap:** '+ADJACENT[short], '- **Evidence contribution:**']
  for e in c['evidence']:
   out += ['  - `'+e['id']+'`: '+e['subject_binding']+' Freshness: '+e['freshness']]
  out += ['']
 out += ['## Dependency hubs','', '| Control | Incoming conditional edges | Outgoing conditional edges |','|---|---:|---:|']
 for c in sorted(ix,key=lambda c:(-incoming[c['id']],c['id'])):
  out += ['| '+c['id']+' | '+str(incoming[c['id']])+' | '+str(len(c['dependencies']))+' |']
 out += ['', 'All seventeen controls belong to one strongly connected component. EVID/IDENTITY/AUTH and other highly referenced controls are useful places to inspect fan-out and correlated failures, but one missing low-degree boundary can be decisive. An independent local pass is never permission to ignore an activated adjacent prerequisite.', '', '## Scope and assessment consequences','', 'Every profile uses these joins to bound a named workflow, not to earn seventeen badges. A profile N/A decision concerns demonstrated absence of a path; it cannot conceal a standing trigger or shared service. If a control is correctly implemented only for resource A while the actual effect reaches resource B, the local result remains scoped to A and the system result is unsupported or unknown. Accepted residual business risk cannot convert an absent mandatory boundary into a supported property.', '']
 return '\n'.join(out)
def main():
 p=argparse.ArgumentParser();p.add_argument('--check',action='store_true');a=p.parse_args();target=ROOT/'composition/CONTROL-COMPOSITION-COVERAGE.md';text=render()
 if a.check:
  if not target.exists() or target.read_text()!=text: raise SystemExit('coverage rendering is stale')
 else: target.write_text(text)
 print('coverage: 17 controls mapped')
if __name__=='__main__':main()
