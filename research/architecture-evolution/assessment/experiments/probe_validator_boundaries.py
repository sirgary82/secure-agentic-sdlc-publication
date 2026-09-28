from pathlib import Path
import argparse,copy,hashlib,importlib.util,json,tempfile,sys
import yaml

def module(path,name):
 spec=importlib.util.spec_from_file_location(name,path); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

def run(root):
 m=module(root/'assessment/test_validate_instance.py','assessment_tests')
 base=m.supported_config_l3_fixture(); ch=next(x for x in base['l3_challenges'] if x['control_id']=='SASDLC-CONFIG-001')
 bad=copy.deepcopy(base); bad['actual_scope']['compromised_functions'].append(ch['surviving_root_refs'][0])
 witness=copy.deepcopy(base); witness['actual_scope']['compromised_functions'].append('obs-issuer')
 l3={name:{'errors':m.validate_instance(obj,m.CATALOG,m.INDEX)} for name,obj in [('positive',base),('adverse',bad),('boundary_witness',witness)]}
 for v in l3.values():
  v['errors']=sorted(v['errors']);v['error_count']=len(v['errors'])
 v=module(root/'controls/validation/validate_catalog.py','catalog_validator')
 data=yaml.safe_load((root/'controls/controls.yaml').read_text())
 config=next(x for x in data['controls'] if x['id']=='SASDLC-CONFIG-001')
 unknown=copy.deepcopy(data); next(x for x in unknown['controls'] if x['id']=='SASDLC-CONFIG-001')['property']['predicates'][0]['evidence_refs']=['DOES-NOT-EXIST']
 blank=copy.deepcopy(data); bc=next(x for x in blank['controls'] if x['id']=='SASDLC-CONFIG-001')
 for p in bc['property']['predicates']:p['evidence_refs']=[' , ']
 for e in bc['evidence']:e['supports']=' , '
 catalog={}
 with tempfile.TemporaryDirectory(prefix='sasdlc-ae-') as temp:
  for name,obj in [('positive',data),('unknown_reference',unknown),('empty_parsed_references',blank)]:
   path=Path(temp)/f'{name}.yaml';path.write_text(yaml.safe_dump(obj,sort_keys=False))
   args=argparse.Namespace(catalog=path,index=root/'controls/catalog-index.yaml',golden_dir=root/'controls/golden',allow_partial=False,require_complete=True,skip_baseline=True)
   result=v.validate(args);result['catalog']=f'<temporary>/{name}.yaml';catalog[name]=result
 return {'scope':'Synthetic assessment and temporary authoring fixtures; no frozen files changed. Actual fixture outcomes are recorded in fixture_state. This tests a challenge record, not a complete L3 workflow bypass.','fixture_state':{'workflow_outcome':base['claim']['outcome'],'config_challenge_outcome':ch['outcome']},'source_files_sha256':{str(p):hashlib.sha256((root/p).read_bytes()).hexdigest() for p in ['assessment/test_validate_instance.py','assessment/validate_instance.py','assessment/assessment-schema.yaml','controls/validation/validate_catalog.py','controls/control-schema.yaml','controls/controls.yaml']},'l3_survivor_id':ch['surviving_root_refs'][0],'l3':l3,'references':catalog}
if __name__=='__main__':
 parser=argparse.ArgumentParser();parser.add_argument('--root',type=Path,required=True);parser.add_argument('--output',type=Path,required=True);a=parser.parse_args();r=run(a.root.resolve());a.output.write_text(json.dumps(r,indent=2)+'\n');print(json.dumps({'l3':{k:v['error_count'] for k,v in r['l3'].items()},'references':{k:{field:v.get(field) for field in ['status','issues','errors']} for k,v in r['references'].items()}},indent=2))
