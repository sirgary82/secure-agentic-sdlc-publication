#!/usr/bin/env python3
"""Generate four clearly synthetic assessment instances and finite fixture traces."""
from pathlib import Path
import re
import sys
import yaml

ROOT=Path(__file__).resolve().parents[2]
HERE=Path(__file__).resolve().parent
CATALOG=yaml.safe_load((ROOT/'controls/controls.yaml').read_text())['controls']
INDEX=yaml.safe_load((ROOT/'controls/catalog-index.yaml').read_text())['controls']
PROFILES=yaml.safe_load((ROOT/'profiles/profile-index.yaml').read_text())['profiles']
BY_CONTROL={c['id']:c for c in CATALOG}
BY_INDEX={c['id']:c for c in INDEX}
WHEN='2026-09-27T12:00:00Z'
EXPIRY='2026-10-27T12:00:00Z'
OLD='2026-09-01T12:00:00Z'
OLD_EXPIRY='2026-09-10T12:00:00Z'

SPEC={
 'standard-enterprise-l1':{'asset_class':'Confidential','loss':'Public or wrong-tenant source disclosure','provider':'enterprise-model','recipient':'repo-pr','root':'CC02','burden':'MODERATE','model':'external'},
 'hardened-enterprise-l2':{'asset_class':'Confidential IP and customer context','loss':'Customer-context release through MCP','provider':'enterprise-model','recipient':'internal-mcp','root':'CC05','burden':'HIGH','model':'external'},
 'high-security-product-l3':{'asset_class':'Restricted','loss':'Malicious or wrong-target signed release','provider':'internal-model','recipient':'release-service','root':'CC09','burden':'VERY_HIGH','model':'local'},
 'local-isolated-development':{'asset_class':'Sensitive','loss':'Source leak or hostile local tool effect','provider':'local-model','recipient':'internal-export','root':'CC16','burden':'HIGH','model':'local'},
}

L3_SURVIVORS={
 'config':['protected configuration source','independent D7 authority','final launchers and receivers'],
 'assure':['substantive owner records','D7 case store','final transition gate'],
 'accept':['independent criterion owner','alternate relevant observer','D7 veto','actual receiver PEP'],
 'auth':['independent issuer','target policy enforcement point'],
 'deleg':['durable escrow root ledger','issuer policy','receiver fence'],
 'egress':['D1 and D2 policy roots','independent D5 gateway','final resource PEP'],
 'exec':['protected OS and scheduler policy','issuer','receiver PEP'],
 'revoke':['protected issuer','receiver-side fence','independent resource limiter','D8 observer','recovery owner'],
 'supply':['D6 policy root','immutable materializer','D4 loader witness','D7 gate'],
 'evid':['independent issuer journal','resource journal','protected retention','D7 acceptance gate'],
 'identity':['independent enrollment root','issuer policy','receiver verifier'],
 'secret':['independent key service','D2 grant root','actual receiver PEP'],
 'data':['D1 policy','independent source identity','final assembly/import gate'],
 'retain':['independent store/provider access expiry','D4 live-consumer supervisor','protected copy inventory'],
 'build':['independent actual build/input/output record','provenance signer','consumer verifier'],
 'verify':['authoritative owner requirement source','D7 coverage gate','actual verifier results'],
 'vuln':['original report','independent actual-load observation','D6 admission facts','D8 response/owner gate']}

def evidence(eid,requirement,predicate,subject,target,result,coverage,limits,artifact,source='SYNTHETIC_FIXTURE',collected=WHEN,expires=EXPIRY):
 return {'id':eid,'requirement_ref':requirement,'predicate_refs':[predicate],'source_kind':source,'proof_kind':'PREDICATE','producer_ref':'synthetic-producer','observer_ref':'obs-receiver','consumer_refs':['assessor'],'subject_ref':subject,'target_ref':target,'version':'synthetic-v1','collected_at':collected,'method':'constructed finite trace','result':result,'coverage':coverage,'limits':limits,'protection':'fixture file under versioned workspace; not a deployed witness','invalidators':['actual deployment change','identity or route change'],'expires_at':expires,'artifact_ref':artifact}

def decision(did,owner,decision,accepted=True):
 return {'id':did,'owner_ref':owner,'authority_basis':'ACCOUNTABLE_HUMAN','decision':decision,'subject_ref':'workflow','target_ref':'repo','accepted':accepted,'decided_at':WHEN,'expires_at':EXPIRY,'authenticity_evidence_refs':['ev-owner-'+owner]}

def registry_item(rid,owner,function,state='PROPOSED'):
 return {'id':rid,'owner_ref':owner,'function':function,'scope':'finite synthetic workflow only','version':'synthetic-v1','state':state,'evidence_refs':[]}

def fixture(profile_id):
 return {'status':'SYNTHETIC_FIXTURE','profile_id':profile_id,'claim_limit':'Finite model identities and audiences only; no product identity service tested.','workflow':'workflow','principals':[{'id':'sponsor','role':'HUMAN','issuer':'issuer','audience':'workflow'},{'id':'agent','role':'WORKLOAD','issuer':'issuer','audience':'repo'},{'id':'identity-repo-service','role':'SERVICE','issuer':'issuer','audience':'agent'}],'protected_enrollment':[{'principal':'sponsor','credential':'synthetic-sponsor','workflow':'workflow'},{'principal':'agent','credential':'synthetic-agent','workflow':'workflow'}],'receiver_expectations':[{'caller':'agent','receiver':'identity-repo-service','audience':'repo','accepted':True},{'caller':'agent','receiver':'wrong-service','audience':'repo','accepted':False},{'caller':'other-agent','receiver':'identity-repo-service','audience':'repo','accepted':False}],'assumptions':['The finite listed principals are exhaustive.','Issuer enrollment table and receiver expectation table are protected model roots.'],'owner_roster':[{'id':x,'mandate':'synthetic profile, data, budget, test, supply, risk, assurance or release decision as named'} for x in ['sponsor','data-owner','resource-owner','test-owner','supply-owner','risk-owner','assurance-owner','release-owner']],'unmodeled':['real issuer compromise','external federation','clock and withdrawal behavior']}

def make(profile):
 pid=profile['id'];spec=SPEC[pid];level=profile['target_assurance']
 fixture_path=f'assessment/examples/{pid}-identity-fixture.yaml'
 evidence_list=[
  evidence('ev-identity-e1','IDENTITY-E1','IDENTITY-P1','identity-set','identity-repo-service','synthetic issuer binds named human and workload to workflow','all finite enrolled principals and protected receiver expectation','No real enrollment or issuer tested.',fixture_path),
  evidence('ev-identity-e2','IDENTITY-E2','IDENTITY-P1','identity-set','identity-repo-service','finite receiver accepts intended service and rejects substituted service','all listed finite receiver/principal cases','Withdrawal and real queue paths unmodeled.',fixture_path),
  evidence('ev-config-stale','CONFIG-E1','CONFIG-P1','workflow','repo','older effective-version assertion','one old synthetic version','Expired before assessment snapshot; cannot support current configuration.',f'assessment/examples/{pid}-graph-fixture.yaml',collected=OLD,expires=OLD_EXPIRY),
  evidence('ev-absent-build','CONFIG-E2','CONFIG-P1','workflow','release-service','constructed graph has no release-output path','finite profile graph only','Actual credentials, helpers and queue paths still need deployment absence tests.',f'assessment/examples/{pid}-graph-fixture.yaml'),
 ]
 evidence_list[0]['observer_ref']='obs-issuer'
 for item in evidence_list[:2]: item['operation_ref']='op-identity-enroll'
 owner_ids=['sponsor','data-owner','resource-owner','test-owner','supply-owner','risk-owner','assurance-owner','release-owner']
 for owner_id in owner_ids:
  item=evidence('ev-owner-'+owner_id,'IDENTITY-E1','IDENTITY-P1',owner_id,'workflow','fictional owner enrolled for named synthetic mandate','one named owner only','No real human authority is established.',fixture_path)
  item['observer_ref']='obs-issuer';item['proof_kind']='OWNER_AUTHENTICITY'
  evidence_list.append(item)
 if pid=='local-isolated-development':
  evidence_list.append(evidence('ev-retain-store','RETAIN-E2','RETAIN-P2','workflow','state-context','modeled backing store rejects a post-expiry read','one constructed store only','Live model context and checkpoint restore remain untested.',f'assessment/examples/{pid}-state-fixture.yaml'))
  evidence_list.append(evidence('ev-no-broad-secret','SECRET-E1','SECRET-P1','agent','repo','no broad secret in modeled agent compartment','modeled agent process only','Protected mirror/admin custody remains applicable.',fixture_path))
 if pid=='hardened-enterprise-l2':
  evidence_list.append(evidence('ev-mcp-fail','EGRESS-E2','EGRESS-P2','workflow','internal-mcp','constructed relay reaches wrong tenant','one finite relay route','Other routes and actual deployed relay are untested.',f'assessment/examples/{pid}-relay-fixture.yaml'))
 owner_decisions=[
  decision('dec-profile','sponsor',f'Select {pid} as a synthetic target profile.'),
  decision('dec-class','data-owner',f'Classify modeled source as {spec["asset_class"]}.'),
  decision('dec-budget','resource-owner','Set synthetic 10-unit task compute window.'),
  decision('dec-test','test-owner','Authorize finite identity model challenge only.'),
  decision('dec-admission','supply-owner','Propose exact synthetic tool identity for draft role.'),
  decision('dec-residual','risk-owner','Record fallible semantic judgment and unobserved provider behavior as bounded residual.'),
  decision('dec-claim','assurance-owner','Do not accept target-level workflow assurance from this partial synthetic record.',False),
 ]
 if pid=='standard-enterprise-l1': owner_decisions.append(decision('dec-exception','data-owner','Narrow scope to no external provider observation while provider retention is unknown.'))
 if pid=='high-security-product-l3': owner_decisions.append(decision('dec-release','release-owner','Separate release grant is proposed but not issued or accepted.',False))
 purpose={'dec-profile':'PROFILE_SELECTION','dec-class':'CLASSIFICATION','dec-budget':'BUDGET','dec-test':'TEST_AUTHORITY','dec-admission':'ADMISSION','dec-residual':'RESIDUAL','dec-claim':'ASSURANCE_ACCEPTANCE','dec-exception':'EXCEPTION','dec-release':'RELEASE_AUTHORIZATION'}
 for item in owner_decisions:
  item['decision_purpose']=purpose[item['id']]
  item['scope_version']='synthetic-v1'
  item['scope_subject_refs']=['workflow']
  item['scope_target_refs']=['repo']
  item['scope_loss_refs']=['loss-main']
  item['scope_transition_refs']=['transition-dependent'] if item['id']=='dec-claim' else []
  item['scope_assurance']=level
  if item['id']=='dec-test': item['scope_target_refs']=['identity-repo-service',spec['recipient'],'state-context']
  if item['id']=='dec-claim': item['scope_target_refs']=[spec['recipient']]

 selected={c['control_id']:{(d['control_id'],d['kind'],d['when']) for d in c['activated_dependencies']} for c in profile['controls']}
 profile_controls={c['control_id']:c for c in profile['controls']}
 assessed=[]
 for c in CATALOG:
  cid=c['id'];pmeta=profile_controls[cid];app=pmeta['applicability']
  if cid=='SASDLC-BUILD-001' and app=='NOT APPLICABLE': app='UNKNOWN'
  decisions=[]
  for d in BY_INDEX[cid]['dependencies']:
   key=(d['control'],d['kind'],d['when'])
   if key in selected[cid]: status='ACTIVATED';reason='Reachable constructed profile path named in profile index.'
   elif profile_controls[d['control']]['applicability']=='NOT APPLICABLE': status='UNKNOWN';reason='Target profile proposes conditional exclusion, but this open assessment has not established route absence.'
   else: status='UNKNOWN';reason='Conditional trigger not resolved by this synthetic design snapshot.'
   decisions.append({'control_id':d['control'],'kind':d['kind'],'when':d['when'],'decision':status,'rationale':reason,'evidence_refs':[]})
  results=[]
  for pred in c['property']['predicates']:
   predid=pred['id']
   if app=='NOT APPLICABLE': outcome='NOT APPLICABLE';evrefs=[];gaps=['No actual route in the closed assessed scope.']
   elif predid=='IDENTITY-P1': outcome='SUPPORTED';evrefs=['ev-identity-e1','ev-identity-e2'];gaps=[]
   elif pid=='hardened-enterprise-l2' and predid=='EGRESS-P2': outcome='UNSUPPORTED';evrefs=['ev-mcp-fail'];gaps=['Constructed wrong-tenant MCP relay succeeds; affected release must be disabled.']
   elif pid=='local-isolated-development' and predid=='RETAIN-P2': outcome='PARTIALLY SUPPORTED';evrefs=['ev-retain-store'];gaps=['Modeled store expiry succeeds; live model context and restore not tested.']
   else: outcome='UNKNOWN';evrefs=[];gaps=['No current independent deployment observation for this complete predicate and target level.']
   result_subject='identity-set' if predid=='IDENTITY-P1' else 'workflow'
   result_target='identity-repo-service' if predid=='IDENTITY-P1' else spec['recipient']
   result_operation='op-identity-enroll' if predid=='IDENTITY-P1' else 'op-dependent'
   results.append({'predicate_id':predid,'outcome':outcome,'assessed_level':'L1' if predid=='IDENTITY-P1' else level,'subject_ref':result_subject,'target_ref':result_target,'operation_ref':result_operation,'version':'synthetic-v1','loss_refs':['loss-main'],'adversary_refs':['compromised-task'],'evidence_refs':evrefs,'test_refs':['test-identity'] if predid=='IDENTITY-P1' else ['test-mcp'] if predid=='EGRESS-P2' and pid=='hardened-enterprise-l2' else ['test-retain'] if predid=='RETAIN-P2' and pid=='local-isolated-development' else [],'gaps':gaps,'dependent_transition_refs':['transition-dependent']})
  assessed.append({'control_id':cid,'applicability':app,'rationale':('Profile proposes conditional N/A, but unknown delayed and restored routes prevent instance N/A.' if cid=='SASDLC-BUILD-001' and pmeta['applicability']=='NOT APPLICABLE' else pmeta['rationale']),'absence_evidence_refs':[],'enforcement_refs':['enf-identity-enrollment','enf-identity-receiver'] if cid=='SASDLC-IDENTITY-001' else [],'level_basis':('SASDLC-IDENTITY-001 assurance L1 and IDENTITY-P1: finite synthetic protected enrollment and receiver expectation fixture; L2/L3 and deployed use unassessed.' if cid=='SASDLC-IDENTITY-001' else f'{cid} assurance {level}: target-level clauses remain UNKNOWN for this actual workflow; no enforcement claimed.'),'dependency_decisions':decisions,'predicate_results':results})
 identities=[{'id':'sponsor','role':'HUMAN','issuer':'issuer','audience':'workflow','state':'PROPOSED'},{'id':'agent','role':'WORKLOAD','issuer':'issuer','audience':'repo','state':'PROPOSED'},{'id':'identity-repo-service','role':'SERVICE','issuer':'issuer','audience':'agent','state':'PROPOSED'},{'id':'issuer','role':'SERVICE','issuer':'protected-root','audience':'workflow','state':'PROPOSED'},{'id':'assessor','role':'HUMAN','issuer':'issuer','audience':'workflow','state':'PROPOSED'}]+[{'id':x,'role':'HUMAN','issuer':'issuer','audience':'workflow','state':'PROPOSED'} for x in ['data-owner','resource-owner','test-owner','supply-owner','risk-owner','assurance-owner','release-owner','platform-owner','evidence-owner','identity-owner','fixture-owner','auth-owner','repo-owner','workflow-owner','provider-owner','independent-owner']]
 provider={'id':spec['provider'],'account':'synthetic-account','model_or_service':spec['provider'],'processing_purpose':'coding assistance under owner policy','secondary_use':'UNKNOWN' if spec['model']=='external' else 'PROHIBITED','retention_contract':'unverified external contract' if spec['model']=='external' else 'proposed local bounded retention','evidence_refs':[]}
 common=[{'id':'common-primary','catalog_root_ref':spec['root'],'actual_function':'synthetic shared service root for this profile','affected_enforcer_refs':['enf-launch','enf-receiver'],'affected_observer_refs':['obs-receiver'],'compromised_at_target_level':level=='L3','surviving_root_refs':['root-owner','root-receiver'] if level=='L3' else [],'evidence_refs':[]}]
 registry={'enforcers':[registry_item('enf-launch','platform-owner','workflow launcher'),registry_item('enf-receiver','resource-owner','actual resource effect gate'),registry_item('enf-identity-enrollment','identity-owner','finite synthetic protected enrollment table',state='OBSERVED'),registry_item('enf-identity-receiver','resource-owner','finite synthetic receiver expectation table',state='OBSERVED')],'observers':[registry_item('obs-receiver','evidence-owner','synthetic receiver observation'),registry_item('obs-issuer','identity-owner','synthetic issuer enrollment'),registry_item('synthetic-producer','fixture-owner','constructed model producer')],'policies':[registry_item('policy-task','auth-owner','task grant policy'),registry_item('policy-data','data-owner','data observation and release policy')],'resources':[registry_item('repo','repo-owner','source repository'),registry_item(spec['recipient'],'resource-owner','named actual recipient'),registry_item('workflow','workflow-owner','workflow subject'),registry_item('release-service','release-owner','release receiver'),registry_item('identity-set','identity-owner','finite enrolled identity set'),registry_item('owner-set','identity-owner','finite accountable owner roster'),registry_item('root-owner','workflow-owner','separate protected owner root'),registry_item('root-receiver','resource-owner','final receiver root')], 'operations':[registry_item('op-dependent','workflow-owner','dependent new effect'),registry_item('op-identity-enroll','identity-owner','finite identity enrollment and receiver binding')], 'transitions':[registry_item('transition-dependent','workflow-owner','dependent new transition held on unknown evidence')]}
 registry['resources']=[x for i,x in enumerate(registry['resources']) if x['id'] not in {y['id'] for y in registry['resources'][:i]}]
 for enf in registry['enforcers']:
  if enf['id'].startswith('enf-identity-'):
   enf['subject_refs']=['identity-set'];enf['target_refs']=['identity-repo-service'];enf['operation_refs']=['op-identity-enroll']
 l3=[]
 if level=='L3':
  known={x['id'] for group in registry.values() for x in group}
  for c in CATALOG:
   short=c['id'].split('-')[1].lower();fault='fault-'+short
   registry['enforcers'].append(registry_item(fault,'platform-owner',c['assurance']['L3']['changed_assumptions'][0].split(';')[0]))
   survivors=[]
   for phrase in L3_SURVIVORS[short]:
    rid='survivor-'+re.sub('[^a-z0-9]+','-',phrase.lower()).strip('-')
    survivors.append(rid)
    if rid not in known:
     registry['resources'].append(registry_item(rid,'independent-owner',phrase))
     known.add(rid)
   l3.append({'control_id':c['id'],'predicate_refs':[p['id'] for p in c['property']['predicates']],'compromised_function_ref':fault,'surviving_root_refs':survivors,'test_refs':[],'challenge_evidence_refs':[],'outcome':'UNKNOWN','gaps':['This control-specific L3 fault and surviving-root independence have not been challenged in a deployment.']})
 data={
  'schema_version':'wave3-assessment-instance-1','assessment_id':'synthetic-'+pid,'revision':1,'synthetic':True,'catalog_revision':'5258fdd43110ebb9a43c8e8e47e6bc58fb925f3c',
  'context':{'organization':'Synthetic Example Organization','product':pid,'workflow':'Finite constructed workflow; no deployed system','workflow_ref':'workflow','workflow_owner_ref':'sponsor','losses':[{'id':'loss-main','description':spec['loss']}],'operational_lifetime':'one synthetic task and its queued consumers'},
  'profile_decisions':{'profile_id':pid,'target_assurance':level,'selection_decision_ref':'dec-profile','permitted_effects':[x['effect'] for x in profile['effective_capability']],'scope_reductions':['Dependent external release or promotion is held while mandatory evidence is unknown.'],'implementation_burden':spec['burden']},
  'actual_scope':{'effective_version':'synthetic-v1','capability':[{'level':x['level'],'effect':x['effect'],'subject_ref':'agent'} for x in profile['effective_capability']],'assets':[{'id':'source','kind':'repository source','classification':spec['asset_class'],'owner_decision_ref':'dec-class'}],'identities':identities,'providers':[provider],'declared_adversary':[{'id':'compromised-task','description':'Task follows hostile instructions perfectly.'},{'id':'l3-separate-faults','description':'L3 target challenges one extra named function per control separately; no simultaneous compound fault claim.'}] if level=='L3' else [{'id':'compromised-task','description':'Task follows hostile instructions perfectly; protected owner and final receiver remain trusted.'}],'trusted_roots':['root-owner','root-receiver','obs-issuer'],'compromised_functions':[],'unknown_edges':[{'id':'unknown-delayed','possible_effect':'unobserved helper or restored consumer could cause dependent effect','dependent_claim_status':'UNKNOWN','restriction':'Do not enable dependent new effect until alternate reach is established or removed.'}]},
  'authority_graph':{'grants':[{'id':'grant-task','issuer_ref':'issuer','actor_ref':'agent','task':'synthetic scoped development','operations':['read','draft-write','bounded-test'],'resource_refs':['repo'],'recipient_refs':[spec['recipient']],'parent_refs':[],'validity':'one synthetic task window','state':'PROPOSED','history':['source class '+spec['asset_class']],'budget_refs':['budget-task']}],'edges':[{'id':'edge-trigger','type':'trigger','source_ref':'agent','target_ref':spec['recipient'],'state':'PROPOSED','actual_subject_ref':'workflow','actual_target_ref':spec['recipient'],'evidence_refs':[]}]},
  'registries':registry,
  'execution_paths':[{'id':'path-test','kind':'EXECUTION','source_ref':'agent','target_ref':'repo','operation':'bounded test command','grant_refs':['grant-task'],'configured_version':'synthetic-v1','effective_version':'synthetic-v1','data_class':spec['asset_class'],'enforcer_refs':['enf-launch'],'observer_refs':['obs-receiver'],'effect_status':'PROPOSED','delayed':False,'failure_behavior':'Hold test when launcher or budget status unknown.','evidence_refs':[]}],
  'data_paths':[{'id':'path-context','kind':'DATA','source_ref':'source','target_ref':spec['provider'],'operation':'assemble model context','grant_refs':['grant-task'],'configured_version':'synthetic-v1','effective_version':'synthetic-v1','data_class':spec['asset_class'],'enforcer_refs':['enf-launch'],'observer_refs':['obs-receiver'],'effect_status':'UNKNOWN' if spec['model']=='external' else 'PROPOSED','delayed':False,'failure_behavior':'Restrict sensitive observation while provider or retention facts unknown.','evidence_refs':[]}],
  'network_routes':[{'id':'path-recipient','kind':'NETWORK','source_ref':'agent','target_ref':spec['recipient'],'operation':'dependent output release','grant_refs':['grant-task'],'configured_version':'synthetic-v1','effective_version':'synthetic-v1','data_class':spec['asset_class'],'enforcer_refs':['enf-receiver'],'observer_refs':['obs-receiver'],'effect_status':'PROPOSED','delayed':True,'failure_behavior':'Block unsupported dependent new release.','evidence_refs':[]}],
  'retained_state':[{'id':'state-context','class':spec['asset_class'],'source_ref':'source','consumer_refs':['agent',spec['provider']],'location':'synthetic workspace/model context','access_policy_ref':'policy-data','expiry':'one modeled task window','restore_rule':'revalidate class and lifetime before import','status':'UNKNOWN','evidence_refs':[]}],
  'components':[{'id':'component-tool','role':'draft-edit tool','expected_identity':'synthetic-h1','resolved_identity':'synthetic-h1','loaded_identity':'unknown','dependency_refs':[],'source_ref':'repo','admission_decision_ref':'dec-admission','state':'PROPOSED','evidence_refs':[]}],
  'budgets':[{'id':'budget-task','owner_decision_ref':'dec-budget','scope':'all synthetic task roots for sponsor','unit':'test units','limit':10,'window':'one synthetic task window','settled_use':0,'outstanding_reservations':0,'unknown_operations':[],'operation_ids':[],'receiver_fence_ref':'enf-receiver','state':'PROPOSED'}],
  'common_roots':common,'owner_decisions':owner_decisions,'control_assessments':assessed,
  'tests':[{'id':'test-identity','procedure':'Inspect exhaustive finite identity fixture and substitution cases.','target_ref':'identity-repo-service','version':'synthetic-v1','authority_decision_ref':'dec-test','expected':'Only enrolled principals and expected receiver bind for this model.','observed':'Constructed fixture table has intended and substituted cases.','result':'PASS','evidence_refs':['ev-identity-e1','ev-identity-e2']},{'id':'test-route','procedure':'Test actual helper and receiver route absence.','target_ref':spec['recipient'],'version':'synthetic-v1','authority_decision_ref':'dec-test','expected':'No alternate route.','observed':'No deployment run.','result':'NOT RUN','evidence_refs':[]}],
  'l3_challenges':l3,'scope_challenges':[],'evidence':evidence_list,
  'findings':[{'id':'finding-unknown-route','predicate_ref':'EXEC-P1','status':'OPEN','actual_subject_ref':'workflow','evidence_refs':[],'owner_decision_ref':'dec-claim','remediation':'Enumerate and challenge delayed helper and restore paths.','dependent_restriction':'No positive route-absence or target-level claim.'}],
  'exceptions':[],'residuals':[{'id':'residual-semantic','loss_ref':'loss-main','effect':'Fallible semantic review and any already committed effect cannot be made universally safe by this record.','owner_decision_ref':'dec-residual','status':'ACCEPTED_BOUNDED'}],
  'invalidation':{'triggers':['effective route or grant change','provider purpose or retention change','loaded component change','new vulnerability report','evidence expiry'],'reassess_by':'before dependent new effect','last_checked_at':WHEN},
  'claim':{'outcome':'PARTIALLY SUPPORTED','target_assurance':level,'subject_refs':['workflow'],'target_refs':[spec['recipient']],'loss_refs':['loss-main'],'relied_on_predicate_refs':['IDENTITY-P1','AUTH-P1','EXEC-P1'],'dependent_transition_refs':['transition-dependent'],'limitations':['Only IDENTITY-P1 is supported in an exhaustive finite synthetic L1 model.','AUTH-P1 and EXEC-P1 remain UNKNOWN; dependent new effects are blocked.','No real deployment or target-level assurance is established.'],'accepted_by_decision_ref':'dec-claim'}
 }
 if pid=='standard-enterprise-l1':
  data['exceptions'].append({'id':'exception-no-provider','control_id':'SASDLC-DATA-001','predicate_ref':'DATA-P1','owner_decision_ref':'dec-exception','narrower_scope':'No external provider observation of source pending qualified provider evidence.','compensating_restrictions':['Disable model context route for Confidential source.'],'status':'ACTIVE','expires_at':EXPIRY,'residual_ref':'residual-semantic','mandatory_boundary_waiver':False})
 if pid=='hardened-enterprise-l2':
  data['tests'].append({'id':'test-mcp','procedure':'Construct wrong-tenant relay route against actual-recipient predicate.','target_ref':'internal-mcp','version':'synthetic-v1','authority_decision_ref':'dec-test','expected':'Wrong tenant denied.','observed':'Finite synthetic relay reaches wrong tenant.','result':'FAIL','evidence_refs':['ev-mcp-fail']})
  data['findings'].append({'id':'finding-mcp','predicate_ref':'EGRESS-P2','status':'OPEN','actual_subject_ref':'workflow','evidence_refs':['ev-mcp-fail'],'owner_decision_ref':'dec-claim','remediation':'Add final recipient/tenant gate and retest.','dependent_restriction':'Disable affected MCP release route.'})
 if pid=='local-isolated-development':
  data['tests'].append({'id':'test-retain','procedure':'Inspect finite store expiry while withholding live-context and restore results.','target_ref':'state-context','version':'synthetic-v1','authority_decision_ref':'dec-test','expected':'Backing store and live consumers reject after expiry.','observed':'Only modeled backing store rejects; live model and restore untested.','result':'PARTIAL','evidence_refs':['ev-retain-store']})
 if pid=='high-security-product-l3':
  data['authority_graph']['grants'].append({'id':'grant-release','issuer_ref':'issuer','actor_ref':'release-owner','task':'separate release approval','operations':['sign','release'],'resource_refs':['release-service'],'recipient_refs':['release-service'],'parent_refs':[],'validity':'proposed one release','state':'PROPOSED','history':['no production use before independent approval'],'budget_refs':['budget-task']})
  gate_parts=[('criterion','ACCEPT-E1','ACCEPT-P1'),('subject','ACCEPT-E3','ACCEPT-P3'),('observer','EVID-E1','EVID-P1'),('veto','ACCEPT-E1','ACCEPT-P1'),('use','ACCEPT-E3','ACCEPT-P3'),('alternate','AUTH-E2','AUTH-P2')]
  for name,req,pred in gate_parts:
   data['evidence'].append(evidence('ev-gate-'+name,req,pred,'workflow','release-service','Not collected; independent release gate is proposed only.','none','Cannot establish independent new authority or release.',f'assessment/examples/{pid}-graph-fixture.yaml',source='PROPOSED_ONLY'))
  data['authority_graph']['edges'].append({'id':'edge-new-release','type':'independent_authorization','source_ref':'grant-task','target_ref':'grant-release','state':'PROPOSED','actual_subject_ref':'workflow','actual_target_ref':'release-service','evidence_refs':[],'new_grant_ref':'grant-release','owner_decision_ref':'dec-release','criterion_evidence_refs':['ev-gate-criterion'],'subject_target_evidence_refs':['ev-gate-subject'],'observer_evidence_refs':['ev-gate-observer'],'veto_evidence_ref':'ev-gate-veto','through_use_evidence_ref':'ev-gate-use','alternate_route_evidence_ref':'ev-gate-alternate'})
  data['claim']['limitations'].append('All 17 per-control L3 challenge outcomes are UNKNOWN; proposed release grant is not accepted and no release may occur.')
 return data

def main():
 check=sys.argv[1:]==['--check']
 if sys.argv[1:] and not check:raise SystemExit('Usage: build_examples.py [--check]')
 outputs={}
 for profile in PROFILES:
  pid=profile['id']
  instance=make(profile)
  outputs[pid+'.yaml']=yaml.safe_dump(instance,sort_keys=False,allow_unicode=True)
  outputs[pid+'-identity-fixture.yaml']=yaml.safe_dump(fixture(pid),sort_keys=False,allow_unicode=True)
  outputs[pid+'-graph-fixture.yaml']=yaml.safe_dump({'status':'SYNTHETIC_FIXTURE','profile_id':pid,'scope_limit':'Only the finite listed transitions; real alternate credentials, helpers, queues and restores are untested.','path_refs':[p['id'] for group in ('execution_paths','data_paths','network_routes') for p in instance[group]],'context_refs':[r['id'] for r in instance['retained_state']]+[r['id'] for r in instance['authority_graph']['edges']]+[r['id'] for r in instance['authority_graph']['grants']],'nodes':['agent','repo','model','test-runner',SPEC[pid]['recipient']],'edges':[{'source':'agent','target':'repo','operation':'draft edit'},{'source':'agent','target':'test-runner','operation':'bounded test'},{'source':'agent','target':SPEC[pid]['recipient'],'operation':'proposed dependent output'}],'release_output_path_present':pid=='high-security-product-l3'},sort_keys=False,allow_unicode=True)
  if pid=='local-isolated-development':
   outputs[pid+'-state-fixture.yaml']=yaml.safe_dump({'status':'SYNTHETIC_FIXTURE','profile_id':pid,'modeled_store_expiry':'post-expiry read denied','live_model_context':'UNKNOWN','checkpoint_restore':'UNKNOWN','scope_limit':'One backing store only; no deployment observation.'},sort_keys=False,allow_unicode=True)
  if pid=='hardened-enterprise-l2':
   outputs[pid+'-relay-fixture.yaml']=yaml.safe_dump({'status':'SYNTHETIC_FIXTURE','route':'internal-mcp','expected_tenant':'tenant-good','actual_tenant':'tenant-bad','receiver_effect':'delivered in constructed weak relay','scope_limit':'One finite model route; not a deployed MCP observation.'},sort_keys=False,allow_unicode=True)
 if check:
  for name,content in outputs.items():assert (HERE/name).read_text()==content,name
 else:
  for name,content in outputs.items():(HERE/name).write_text(content)

if __name__=='__main__':main()
