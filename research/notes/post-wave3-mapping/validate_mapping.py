#!/usr/bin/env python3
"""Bounded documentation checks; no deployment assessment or normative edits."""
from pathlib import Path
import hashlib,json,re,subprocess,sys,urllib.parse,yaml
ROOT=Path(__file__).resolve().parents[3]
OUT=ROOT/'research/notes/post-wave3-mapping'; DOC=ROOT/'docs/explanatory'
errors=[]; counts={}
def check(cond,msg):
 if not cond: errors.append(msg)
manifest=json.loads((OUT/'baseline-hashes.json').read_text())
for p,h in manifest['tracked_files'].items():
 f=ROOT/p;check(f.is_file() and hashlib.sha256(f.read_bytes()).hexdigest()==h,'Changed baseline file: '+p)
counts['unchanged_tracked_files']=len(manifest['tracked_files'])
tracked=subprocess.check_output(['git','diff','--name-only',manifest['revision']],cwd=ROOT,text=True).splitlines()
# Authorized mapping additions remain valid after staging or committing them.
# Every pre-existing file is still pinned by the hash checks above.
for p in tracked:
 check(p not in manifest['tracked_files'] and p.startswith(('docs/','research/notes/post-wave3-mapping/')), 'Out-of-scope tracked baseline diff: '+p)
untracked=subprocess.check_output(['git','ls-files','--others','--exclude-standard'],cwd=ROOT,text=True).splitlines()
for p in untracked:check(p.startswith(('docs/','research/notes/post-wave3-mapping/')),'Out-of-scope new file: '+p)
cs=yaml.safe_load((ROOT/'controls/controls.yaml').read_text())['controls']; ids={c['id'] for c in cs}
check(len(ids)==17,'Expected 17 frozen IDs');counts['controls']=len(ids)
required=['README.md','SDLC-TO-SASDLC.md','ANTHROPIC-SDLC-TO-SASDLC.md','HUMAN-VS-AGENT-CONTROLS.md','CONTROL-MAPPING-INDEX.md','WORKED-WALKTHROUGH.md','SOURCES.md']
for p in required:
 check((DOC/p).exists(),'Missing guide '+p)
 if (DOC/p).exists():check((DOC/p).read_text().startswith('> Explanatory mapping.'),'Missing nonnormative banner '+p)
for p in ['BASELINE.md','VALIDATION.md','DECISION.md']:check((OUT/p).exists(),'Missing task record '+p)
def anchors(p):
 if not p.is_file() or p.suffix!='.md': return set()
 s=re.sub(r'```.*?```','',p.read_text(),flags=re.S)
 out=set(re.findall(r'<a\s+(?:id|name)=[\"\']([^\"\']+)',s)); seen={}
 for h in re.findall(r'^#{1,6}\s+(.+)',s,re.M):
  h=re.sub(r'\[([^]]+)\]\([^)]*\)',r'\1',h);h=re.sub(r'<[^>]+>','',h)
  h=re.sub(r'[^\w\- ]','',h.lower()).replace(' ','-')
  n=seen.get(h,0);seen[h]=n+1;out.add(h+('-'+str(n) if n else ''))
 return out
mds=list((ROOT/'docs').rglob('*.md'))+list(OUT.glob('*.md')); local=0; external=set()
for p in mds:
 s=p.read_text()
 for cid in re.findall(r'\bSASDLC-[A-Z]+-\d{3}\b',s):check(cid in ids,f'Invalid control {cid} in {p.name}')
 for target in re.findall(r'\[[^\]\n]+\]\(([^)]+)\)',s):
  if target.startswith(('https://','http://')):external.add(target);continue
  if target.startswith(('mailto:',)):continue
  path,_,a=target.partition('#'); f=(p.parent/urllib.parse.unquote(path)).resolve() if path else p
  check(f.exists(),f'Broken local link {p.relative_to(ROOT)} -> {target}');local+=1
  if a and f.exists():check(urllib.parse.unquote(a) in anchors(f),f'Broken anchor {p.relative_to(ROOT)} -> {target}')
counts['local_links_checked']=local;counts['external_link_targets']=len(external)
def blocks(s,prefix):
 pat=r'<a id="('+prefix+r'[^\"]+)"></a>\n#{2,3} [^\n]+\n(.*?)(?=\n(?:<a id=|##? )|\Z)'
 return dict(re.findall(pat,s,re.S))
reverse=blocks((DOC/'CONTROL-MAPPING-INDEX.md').read_text(),'map-')
check(len(reverse)==17,'Expected 17 reverse blocks')
forward={}
for name,prefix,n in [('SDLC-TO-SASDLC.md','trad-',12),('ANTHROPIC-SDLC-TO-SASDLC.md','ant-',12),('HUMAN-VS-AGENT-CONTROLS.md','hva-',17),('WORKED-WALKTHROUGH.md','walk-',9)]:
 bs=blocks((DOC/name).read_text(),prefix);counts[prefix+'rows']=len(bs);check(len(bs)==n,f'{name}: expected {n} rows, got {len(bs)}')
 for row,body in bs.items():
  rids=set(re.findall(r'\bSASDLC-[A-Z]+-001\b',body));check(bool(rids),'Empty control map '+row);forward[row]=rids
  for cid in rids:
   key='map-'+cid.split('-')[1].lower();check('#'+row+')' in reverse.get(key,''),f'Missing reverse {cid} -> {row}')
for key,body in reverse.items():
 cid='SASDLC-'+key[4:].upper()+'-001'
 for row in re.findall(r'#((?:trad|ant|hva|walk)-[a-z0-9-]+)\)',body):check(cid in forward.get(row,set()),f'False reverse {cid} -> {row}')
 c=next((x for x in cs if x['id']==cid),None)
 if c:
  full=(DOC/'CONTROL-MAPPING-INDEX.md').read_text();check('## '+cid+' — '+c['title'] in full,'Title mismatch '+cid)
  check('['+c['domain']+']' in body,'Domain mismatch '+cid)
  check('**Lifecycle:** '+', '.join(x.title() for x in c['applicability']['lifecycle'])+'.' in body,'Lifecycle mismatch '+cid)
counts['bidirectional_control_row_edges']=sum(map(len,forward.values()))
for stage in ['Plan','Design','Build','Test','Deploy','Maintain']:check('\n## '+stage+'\n' in (DOC/'SDLC-TO-SASDLC.md').read_text(),'Missing stage '+stage)
check('Unmapped' in reverse.get('map-retain',''),'No explicit external retention gap')
sources=json.loads((OUT/'source-fingerprints.json').read_text())['sources'];counts['official_sources_fingerprinted']=len(sources)
for k,v in sources.items():check(v.get('status')==200 and len(v.get('sha256_response_bytes',''))==64,'Source retrieval failure '+k)
check(len([k for k in sources if k.startswith('ant-')])==12,'Source inventory differs from 12 plays')
for k in sources:check(k in anchors(DOC/'SOURCES.md'),'Missing source register '+k)
# Validate exact Wave 3 scenario identifiers cited by reverse navigation.
sc=yaml.safe_load((ROOT/'composition/attack-scenarios.yaml').read_text())['scenarios']
valid_scenarios={str(x.get('id','')).replace('W3-','') for x in sc}
for x in re.findall(r'\bX\d{2}\b',(DOC/'CONTROL-MAPPING-INDEX.md').read_text()):check(x in valid_scenarios,'Unknown Wave 3 scenario '+x)
result={'scope':'Documentation integrity and traceability only; semantic/source fidelity is recorded separately in VALIDATION.md.','baseline_revision':manifest['revision'],'status':'pass' if not errors else 'fail','counts':counts,'errors':errors}
(OUT/'documentation-checks.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2));sys.exit(bool(errors))
