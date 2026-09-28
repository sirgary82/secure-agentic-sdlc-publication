#!/usr/bin/env python3
"""Verify local assessment delivery integrity, not architecture truth or security."""
from pathlib import Path
import argparse,hashlib,importlib.util,json,re,subprocess
ROOT=Path(__file__).resolve().parents[4]
OUT=Path(__file__).resolve().parents[1]
PREFIX=OUT.relative_to(ROOT).as_posix()+'/'
def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
def load(path):
 def unique(pairs):
  result={}
  for key,value in pairs:
   if key in result:raise ValueError('Duplicate JSON key: '+key)
   result[key]=value
  return result
 return json.loads(path.read_text(),object_pairs_hook=unique)
def main():
 parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,required=True);args=parser.parse_args()
 errors=[];counts={}
 def check(ok,msg):
  if not ok:errors.append(msg)
 h=load(OUT/'HANDOFF.json');manifest=load(OUT/'input-hashes.json')
 check(h['stage']=='assessment','wrong stage')
 check(git('rev-parse',h['source_commit']+'^{tree}')==h['source_tree'],'source tree mismatch')
 check(git('merge-base',h['source_commit'],h['base_commit'])==h['merge_base'],'merge base mismatch')
 sourcepaths=set(git('ls-tree','-r','--name-only',h['source_commit']).splitlines())
 check({x['path'] for x in manifest}==sourcepaths,'input manifest differs from source file set')
 check(len(manifest)==len(sourcepaths),'duplicate input path')
 for x in manifest:
  p=x['path'];path=ROOT/p
  check(not p.startswith(PREFIX),'new output included as input: '+p)
  check(path.is_file() and hashlib.sha256(path.read_bytes()).hexdigest()==x['sha256'],'disk input changed: '+p)
  data=subprocess.check_output(['git','show',h['source_commit']+':'+p],cwd=ROOT)
  check(hashlib.sha256(data).hexdigest()==x['sha256'],'input hash not from source: '+p)
 counts['source_files_unchanged']=len(manifest)
 mdict={x['path']:x['sha256'] for x in manifest}
 for item in h['assessed_files']:check(mdict.get(item['path'])==item['sha256'],'material input hash mismatch: '+item['path'])
 counts['material_inputs']=len(h['assessed_files'])
 for path in h['report_paths']:check((OUT/path).is_file(),'missing report: '+path)
 for path in h['supporting_paths']:
  if path!='logs/output-checks.json':check((OUT/path).is_file(),'missing supporting artifact: '+path)
 parsed=[]
 for line in (OUT/'FINDINGS.md').read_text().splitlines():
  if re.match(r'^\| AE-\d{3} \|',line):
   cells=[v.strip() for v in line.strip('|').split('|')]
   parsed.append({'id':cells[0],'classification':cells[2],'disposition':cells[3]})
 check(parsed==h['findings'],'finding register and handoff differ')
 check(len({x['id'] for x in parsed})==len(parsed),'duplicate finding IDs')
 check(set(re.findall(r'^## (AE-\d{3}) ',(OUT/'FINDINGS.md').read_text(),re.M))=={x['id'] for x in parsed},'finding detail sections differ')
 check('**'+h['outcome']+'**' in (OUT/'RECOMMENDATION.md').read_text(),'outcome mismatch')
 check(h['required_missing_inputs']==[],'unexpected missing-input disposition')
 counts['findings']=len(parsed)
 spec=importlib.util.spec_from_file_location('wave3check',ROOT/'composition/validation/validate_wave3.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
 md=list(OUT.rglob('*.md'));link_errors=m._local_links(ROOT,md)
 errors.extend(str(x) for x in link_errors);counts['markdown_files_checked']=len(md)
 counts['local_links_checked']=sum(len(re.findall(r'!?\[[^]]*\]\(([^)]+)\)',p.read_text())) for p in md)
 for path in OUT.rglob('*.json'):load(path)
 probe=load(OUT/'experiments/probe-results.json')
 check(probe['fixture_state']=={'workflow_outcome':'PARTIALLY SUPPORTED','config_challenge_outcome':'SUPPORTED'},'probe scope drift')
 check([probe['l3'][k]['error_count'] for k in ['positive','adverse','boundary_witness']]==[0,0,7],'L3 measurement differs')
 check([probe['references'][k]['status'] for k in ['positive','unknown_reference','empty_parsed_references']]==['pass','fail','pass'],'reference measurement differs')
 for p,digest in probe['source_files_sha256'].items():check(mdict[p]==digest,'probe source differs: '+p)
 for p in git('diff','--name-only',h['source_commit']).splitlines():check(p.startswith(PREFIX),'out-of-scope tracked change: '+p)
 for p in git('ls-files','--others','--exclude-standard').splitlines():check(p.startswith(PREFIX),'out-of-scope untracked file: '+p)
 check(subprocess.run(['git','diff','--check'],cwd=ROOT,capture_output=True).returncode==0,'whitespace check failed')
 result={'source_commit':h['source_commit'],'scope':'Assessment output consistency and input integrity only; two documented probe expectations remain unsafe in current tools.','status':'PASS' if not errors else 'FAIL','counts':counts,'errors':errors}
 args.output.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2));return bool(errors)
if __name__=='__main__':raise SystemExit(main())
