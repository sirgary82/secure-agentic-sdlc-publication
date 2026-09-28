#!/usr/bin/env python3
"""Release checks; preserve historical validators and constrain status exceptions."""
from pathlib import Path
import argparse,hashlib,importlib.metadata,importlib.util,json,os,re,subprocess,sys,tempfile
import yaml
ROOT=Path(__file__).resolve().parents[3]
REVIEW=ROOT/'research/release-review/v0.2'
ENTRY='143be8b4725f3448603d7ea88bc6609ffc0ad2ad'
BASE='7f57d0e39e3c3336e796558d5edc14c67f35941b'
def git(*a):return subprocess.check_output(['git',*a],cwd=ROOT,text=True).strip()
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 p=argparse.ArgumentParser();p.add_argument('--output-dir',type=Path,required=True);p.add_argument('--critical-only',action='store_true');a=p.parse_args();out=a.output_dir.resolve();out.mkdir(parents=True,exist_ok=True)
 results=[];env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1')
 head_before=git('rev-parse','HEAD')
 def committed_inputs():
  changed=git('diff','--name-only','HEAD')
  if changed:raise RuntimeError('Tracked working/staged input differs from tested HEAD: '+changed)
  for path in git('ls-files','--others','--exclude-standard').splitlines():
   if not (path.startswith('research/release-review/v0.2/') and Path(path).suffix in {'.md','.json','.log'}):
    raise RuntimeError('Uncommitted non-report input: '+path)
  if git('rev-parse','HEAD')!=head_before:raise RuntimeError('HEAD moved during validation')
 committed_inputs()
 def run(name,cmd,cwd=ROOT):
  x=subprocess.run(cmd,cwd=cwd,env=env,capture_output=True,text=True);(out/(name+'.log')).write_text(x.stdout+x.stderr);results.append({'name':name,'command':cmd,'exit_code':x.returncode,'result':'PASS' if x.returncode==0 else 'FAIL','log':name+'.log'});return x
 meta=json.loads((REVIEW/'release-metadata.json').read_text());errors=[]
 assert set(meta['files'])=={'README.md','CONTRIBUTING.md','docs/README.md'}
 for path in git('ls-tree','-r','--name-only',ENTRY).splitlines():
  original=subprocess.check_output(['git','show',ENTRY+':'+path],cwd=ROOT);current=(ROOT/path).read_bytes()
  if path in meta['files']:
   rule=meta['files'][path]
   if sha(original)!=rule['before_sha256'] or sha(current)!=rule['after_sha256']:errors.append('metadata mismatch: '+path)
  elif original!=current:errors.append('pre-existing input changed: '+path)
 spec=importlib.util.spec_from_file_location('w3',ROOT/'composition/validation/validate_wave3.py');w3=importlib.util.module_from_spec(spec);spec.loader.exec_module(w3)
 paths=sorted(set(git('ls-files').splitlines()+git('ls-files','--others','--exclude-standard').splitlines()))
 for path in paths:
  if path.endswith(('.yaml','.yml')):
   try:yaml.load((ROOT/path).read_text(),Loader=w3.UniqueKeyLoader)
   except Exception as e:errors.append(path+': '+str(e))
 roots=['controls','composition','profiles','assessment','docs','research/architecture-evolution','research/release-review']
 md=[ROOT/p for p in ['README.md','FRAMEWORK.md','CONTRIBUTING.md']]
 for directory in roots:md+=list((ROOT/directory).rglob('*.md'))
 errors += [str(x) for x in w3._local_links(ROOT,md)]
 records=yaml.safe_load((ROOT/'controls/controls.yaml').read_text())['controls']
 for c in records:
  for pred in c['property']['predicates']:
   if not {v.strip() for x in pred['evidence_refs'] for v in x.split(',') if v.strip()}:errors.append('empty current predicate refs: '+pred['id'])
  for ev in c['evidence']:
   if not {v.strip() for v in ev['supports'].split(',') if v.strip()}:errors.append('empty current evidence refs: '+ev['id'])
 (out/'release-integrity.json').write_text(json.dumps({'entry_commit':ENTRY,'errors':errors,'scope':'Every entry file retained except exact three metadata deltas; current YAML duplicate keys, reading links and nonempty actual catalog joins.'},indent=2)+'\n')
 results.append({'name':'release-integrity','result':'PASS' if not errors else 'FAIL','errors':errors})
 commands=[]
 if not a.critical_only:
  commands += [('unit-'+d.split('/')[0],['python3','-m','unittest','discover','-s',d,'-p','test_*.py']) for d in ['controls/validation','composition/validation','assessment']]
 commands += [('catalog',['python3','controls/validation/validate_catalog.py','--require-complete','--skip-baseline','--results',str(out/'catalog.json')]),('freeze',['python3','composition/validation/verify_phase0_snapshot.py']),('finite',['python3','composition/validation/finite_models.py','--check']),('replay',['python3','composition/validation/replay_assessment_redteam.py','--check']),('graph',['python3','composition/validation/extract_control_graph.py','--check']),('scenarios',['python3','composition/attack-scenarios/render_scenarios.py','--check']),('coverage',['python3','composition/validation/render_coverage.py','--check']),('profiles',['python3','profiles/render_profile_index.py','--check']),('examples',['python3','assessment/examples/build_examples.py','--check']),('wave3',['python3','composition/validation/validate_wave3.py','--require-complete','--output',str(out/'wave3.json')])]
 for name,cmd in commands:
  x=run(name,cmd);print(name,x.returncode,flush=True)
 with tempfile.TemporaryDirectory(prefix='sasdlc-release-') as temp:
  td=Path(temp);render=td/'render';render.mkdir()
  run('catalog-render',['python3','controls/validation/render_catalog.py','--out-dir',str(render)])
  render_errors=[]
  for f in render.rglob('*.md'):
   dest=ROOT/'controls'/f.relative_to(render)
   if not dest.exists() or dest.read_bytes()!=f.read_bytes():render_errors.append(str(f.relative_to(render)))
  results.append({'name':'catalog-render-equality','result':'PASS' if not render_errors else 'FAIL','errors':render_errors})
  clone=td/'tree';subprocess.run(['git','clone','--shared','--no-checkout',str(ROOT),str(clone)],check=True,capture_output=True)
  subprocess.run(['git','checkout','--detach',git('rev-parse','HEAD')],cwd=clone,check=True,capture_output=True)
  x=run('mapping-raw',['python3','research/notes/post-wave3-mapping/validate_mapping.py'],cwd=clone)
  mapping=json.loads((clone/'research/notes/post-wave3-mapping/documentation-checks.json').read_text())
  permitted=[];unexpected=[]
  entry_new=set(git('diff','--name-only','1217dc05e801ae241b07d955f3005c154e7ea34f',ENTRY).splitlines())
  for err in mapping['errors']:
   permitted_error=False
   for prefix in ['Changed baseline file: ','Out-of-scope tracked baseline diff: ']:
    if err.startswith(prefix):
     path=err[len(prefix):]
     permitted_error=(path in {'README.md','CONTRIBUTING.md'} or (prefix.startswith('Out-of-scope') and ((path in entry_new and path.startswith('research/architecture-evolution/')) or path.startswith('research/release-review/v0.2/'))))
   (permitted if permitted_error else unexpected).append(err)
  # Keep raw FAIL and the exact exception list visible. All other mapping assertions still apply.
  results[-1]['result']='EXPECTED_HISTORICAL_SCOPE_FAILURE' if mapping['errors'] and not unexpected else ('PASS' if x.returncode==0 else 'FAIL')
  (out/'mapping.json').write_text(json.dumps({'raw':mapping,'exact_scope_exceptions':permitted,'unexpected_errors':unexpected},indent=2)+'\n')
  results.append({'name':'mapping-current-semantics','result':'PASS' if not unexpected else 'FAIL','errors':unexpected,'condition':'Exact metadata integrity independently checked; no frozen-file exception allowed.'})
  run('traceability-render',['python3','controls/validation/render_traceability.py'],cwd=clone)
  target='research/notes/wave2/CONTROL-TRACEABILITY.md'
  same=(clone/target).read_bytes()==(ROOT/target).read_bytes();results.append({'name':'traceability-equality','result':'PASS' if same else 'FAIL'})
 committed_inputs()
 result={'tested_commit':head_before,'tested_tree':git('rev-parse','HEAD^{tree}'),'python':sys.version,'PyYAML':importlib.metadata.version('PyYAML'),'jsonschema':importlib.metadata.version('jsonschema'),'mode':'critical' if a.critical_only else 'full','status':'PASS' if not any(x['result']=='FAIL' for x in results) else 'FAIL','checks':results,'limits':'Structural/synthetic/reference validation only. Known AE-001/002 are not fixed or treated as security passes.'}
 (out/'results.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({'status':result['status'],'checks':len(results),'tested_commit':result['tested_commit']},indent=2));return result['status']!='PASS'
if __name__=='__main__':raise SystemExit(main())
