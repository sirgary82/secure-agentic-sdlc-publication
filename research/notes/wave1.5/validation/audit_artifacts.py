"""Audit artifact completeness, links, registered references and preserved inputs."""
from pathlib import Path
import hashlib,json,re,subprocess,html
from urllib.parse import unquote
root=Path(__file__).resolve().parents[4]
w=root/'research/notes/wave1.5'
m=json.loads((w/'INPUT-MANIFEST.json').read_text())
errors=[]
for name,digest in m['protected_files'].items():
 p=root/name
 if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest()!=digest: errors.append('protected input changed: '+name)
required=['A-authority-model.md','B-acceptance-independence.md','C-effective-execution-boundary.md','D-assurance-profiles.md','E-taxonomy-bakeoff.md','F-adversarial-validation.md','ARCHITECTURE-DECISION.md','README.md']
for name in required:
 if not (w/name).is_file():errors.append('missing: '+name)
source_ids=set(re.findall(r'\b(?:[A-F]|RI|RL|RP)-S\d+\b',(root/'research/sources.md').read_text()))
def slugs(p):
 seen={};out=set()
 for h in re.findall(r'^#{1,6} (.*)$',p.read_text(),re.M):
  h=re.sub(r'\[([^\]]+)\]\([^)]*\)',r'\1',h)
  s=re.sub(r'[^\w\- ]','',html.unescape(h).lower()).replace(' ','-')
  n=seen.get(s,0);seen[s]=n+1;out.add(s if n==0 else s+'-'+str(n))
 return out
links=0
for p in w.rglob('*.md'):
 t=p.read_text()
 if len(re.findall(r'^```',t,re.M))%2:errors.append('unbalanced fences: '+str(p.relative_to(w)))
 for sid in set(re.findall(r'\b(?:[A-F]|RI|RL|RP)-S\d+\b',t))-source_ids:errors.append('unregistered source '+sid+' in '+p.name)
 if re.search(r'\ue200|turn\d+(?:search|view|fetch)\d+',t):errors.append('tool citation token: '+p.name)
 targets=re.findall(r'(?<!!)\[[^\]\n]+\]\(([^)\n]+)\)',t)+re.findall(r'^\[[^\]]+\]:\s*(\S+)',t,re.M)
 for target in targets:
  target=target.strip('<>')
  if target.startswith(('http:','https:','mailto:')):continue
  name,_,anchor=unquote(target).partition('#');dst=p.parent/name if name else p
  links+=1
  if not dst.exists(): errors.append('broken target '+p.name+': '+target)
  elif anchor and dst.is_file() and dst.suffix=='.md' and anchor not in slugs(dst):errors.append('broken anchor '+p.name+': '+target)
arch=w/'ARCHITECTURE-DECISION.md'
if arch.exists():
 t=arch.read_text(); decisions=re.findall(r'^(READY_TO_FREEZE_V0\.1_ARCHITECTURE|NOT_READY_TO_FREEZE)$',t,re.M)
 if len(decisions)!=1:errors.append('architecture decision must occur exactly once as a standalone line')
 if decisions==['READY_TO_FREEZE_V0.1_ARCHITECTURE']:
  for name in ['FRAMEWORK.md','framework/domains.md','framework/lifecycle.md','framework/capability-levels.md','framework/assurance-levels.md','framework/threat-model.md','controls/control-schema.yaml']:
   if not (w/'proposed-framework'/name).is_file():errors.append('missing freeze candidate: '+name)
  if not (w/'WAVE2-PLAN.md').is_file():errors.append('missing WAVE2-PLAN.md')
changed=subprocess.run(['git','diff','--name-only',m['base_commit']],cwd=root,text=True,capture_output=True,check=True).stdout.splitlines()
untracked=subprocess.run(['git','ls-files','--others','--exclude-standard'],cwd=root,text=True,capture_output=True,check=True).stdout.splitlines()
for name in changed+untracked:
 if not name.startswith('research/notes/wave1.5/'):errors.append('out-of-scope change: '+name)
check=subprocess.run(['git','diff',m['base_commit'],'--check'],cwd=root,text=True,capture_output=True)
if check.returncode:errors.append(check.stdout+check.stderr)
print(json.dumps({'protected_files':len(m['protected_files']),'markdown_files':len(list(w.rglob('*.md'))),'local_links_checked':links,'errors':errors},indent=2))
raise SystemExit(bool(errors))
