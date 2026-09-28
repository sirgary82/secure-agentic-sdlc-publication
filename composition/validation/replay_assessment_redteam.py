#!/usr/bin/env python3
"""Replay the fresh reviewer's synthetic attacks and root closure checks."""
import copy,hashlib,importlib.util,json,pathlib,subprocess,sys
import yaml
ROOT=pathlib.Path(__file__).resolve().parents[2]
import tempfile
_workspace=tempfile.TemporaryDirectory(prefix='wave3-redteam-')
OUT=pathlib.Path(_workspace.name)
BASE='544ceee'
def baseline(path):
 return subprocess.check_output(['git','show',BASE+':'+path],cwd=ROOT).decode()
for name in ('validate_instance.py','assessment-schema.yaml'):
 (OUT/('before-'+name)).write_text(baseline('assessment/'+name))
def loadmod(path,name):
 spec=importlib.util.spec_from_file_location(name,path);mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);return mod
before=loadmod(OUT/'before-validate_instance.py','before');before.ROOT=ROOT;before.SCHEMA=OUT/'before-assessment-schema.yaml';before.CATALOG=ROOT/'controls/controls.yaml';before.INDEX=ROOT/'controls/catalog-index.yaml'
after=loadmod(ROOT/'assessment/validate_instance.py','after')
def example(stage,profile):
 path='assessment/examples/'+profile+'.yaml'
 return yaml.safe_load(baseline(path) if stage=='before' else (ROOT/path).read_text())
def mutate(x,case):
 if case=='F01':
  c=next(c for c in x['l3_challenges'] if c['control_id']=='SASDLC-CONFIG-001');c.update(outcome='SUPPORTED',test_refs=['test-identity'],challenge_evidence_refs=['ev-config-stale']); c.update({'gaps':['The configuration challenge has not been executed.']} if 'gaps' in c else {'gap':'The configuration challenge has not been executed.'})
 elif case=='F02':x['catalog_revision']='unrecognized-new-catalog'
 elif case=='F03':
  c=next(c for c in x['control_assessments'] if c['control_id']=='SASDLC-BUILD-001');c.update(applicability='NOT APPLICABLE',absence_evidence_refs=['ev-identity-e1'])
  for p in c['predicate_results']:p['outcome']='NOT APPLICABLE'
 elif case=='F04':
  for c in x['control_assessments']:
   c.update(applicability='NOT APPLICABLE',absence_evidence_refs=['ev-identity-e1'])
   for p in c['predicate_results']:p['outcome']='NOT APPLICABLE'
   for d in c['dependency_decisions']:d.update(decision='NOT ACTIVATED',evidence_refs=['ev-identity-e1'])
  x['actual_scope']['unknown_edges']=[];x['findings']=[];x['claim'].update(outcome='SUPPORTED',accepted_by_decision_ref='dec-profile')
 elif case=='F05':next(e for e in x['registries']['enforcers'] if e['id']=='enf-identity-receiver')['version']='wrong-version'
 elif case=='F06-direct':x['actual_scope']['compromised_functions'].append('enf-identity-receiver')
 elif case=='F06-root':x['common_roots'][0].update(affected_enforcer_refs=['enf-identity-receiver'],affected_observer_refs=[],compromised_at_target_level=True)
 elif case=='finite-as-real':x['synthetic']=False
 return x
records=[]
for stage,mod in [('before',before),('after',after)]:
 for case in ['baseline-standard','baseline-high','F01','F02','F03','F04','F05','F06-direct','F06-root','finite-as-real']:
  profile='high-security-product-l3' if case in ['F01','baseline-high'] else 'standard-enterprise-l1'
  x=mutate(example(stage,profile),case)
  errors=sorted(mod.validate_instance(x))
  records.append({'stage':stage,'case':case,'error_count':len(errors),'errors':errors})

sys.path.insert(0,str(ROOT/'assessment'))
from test_validate_instance import supported_graph_scope_fixture, supported_config_l3_fixture
for case in ('closed-absence-positive','closed-condition-positive','l3-positive','F03-adaptive','F04-adaptive','F07-direct','F07-root','F08-state','F08-edge','F08-grant'):
 x=supported_config_l3_fixture() if case=='l3-positive' else supported_graph_scope_fixture('CONDITION_NONACTIVATION' if case in ('closed-condition-positive','F04-adaptive') else 'ABSENCE')
 if case in ('F03-adaptive','F04-adaptive'):
  ev=next(e for e in x['evidence'] if e['id']=='ev-graph-scope');ev.update(target_ref='identity-repo-service',operation_ref='op-identity-enroll')
 if case.startswith('F07'):
  ev=next(e for e in x['evidence'] if e['id']=='ev-graph-scope');obs=copy.deepcopy(next(o for o in x['registries']['observers'] if o['id']==ev['observer_ref']));obs['id']='obs-scope-only';x['registries']['observers'].append(obs);ev['observer_ref']=obs['id']
  if case=='F07-direct':x['actual_scope']['compromised_functions'].append(obs['id'])
  else:x['common_roots'][0].update(affected_observer_refs=[obs['id']],affected_enforcer_refs=[],compromised_at_target_level=True)
 if case.startswith('F08'):
  records_list=x['retained_state'] if case=='F08-state' else x['authority_graph']['edges' if case=='F08-edge' else 'grants']
  added=copy.deepcopy(records_list[0]);added['id']='unexamined-'+case;records_list.append(added)
 errors=sorted(after.validate_instance(x))
 records.append({'stage':'after','case':case,'error_count':len(errors),'errors':errors})
for r in records:
 expected_rejection=(r['case']=='finite-as-real' or (r['stage']=='after' and r['case'].startswith('F')))
 if bool(r['errors']) != expected_rejection:raise SystemExit('Unexpected red-team result: '+str(r))
report={'baseline_commit':BASE,'scope':'Synthetic record mutations only. Seven original false acceptances reproduced at the baseline; schema-aware and adaptive corrections checked with positive counterparts. No deployment execution. F07 was found and corrected during root closure. F08 inventory variants were added during the user-requested instruction recheck.',
 'after_sha256':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in ['assessment/validate_instance.py','assessment/assessment-schema.yaml']},'cases':records}
output=ROOT/'research/notes/wave3/validation/assessment-redteam-results.json'
rendered=json.dumps(report,indent=2)+'\n'
if '--check' in sys.argv:
 if not output.exists() or output.read_text()!=rendered:raise SystemExit('Red-team result artifact differs')
else:output.write_text(rendered)
print('PASS: '+str(len(records))+' baseline/current/adaptive records; expected rejections and positive counterparts match.')
