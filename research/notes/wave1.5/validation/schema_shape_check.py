"""Synthetic shape checks only; writes temporary fixtures/results under /tmp."""
from pathlib import Path
from copy import deepcopy
import yaml
from jsonschema import Draft202012Validator, FormatChecker
import sys
path=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'control-schema-fragment.yaml'
schema=yaml.safe_load(path.read_text())
Draft202012Validator.check_schema(schema)
validator=Draft202012Validator(schema,format_checker=FormatChecker())
empty={'schema_version':'wave1.5-proposed','controls':[]}
validator.validate(empty)
def sample(n):
    if '$ref' in n:
        return sample(schema['$defs'][n['$ref'].split('/')[-1]])
    if 'allOf' in n:
        result=sample(n['allOf'][0])
        for child in n['allOf'][1:]:
            for key,value in child.get('properties',{}).items():
                result[key]=sample(value)
        return result
    if 'const' in n:return n['const']
    if 'enum' in n:return n['enum'][0]
    typ=n.get('type')
    if typ=='object':return {k:sample(v) for k,v in n['properties'].items() if k in n.get('required',[])}
    if typ=='array':return [sample(n['items']) for _ in range(n.get('minItems',0))]
    if typ=='null':return None
    if typ=='string':
        if n.get('format')=='uri':return 'https://example.invalid/source'
        return 'synthetic shape only'
    raise ValueError(n)
record=sample(schema['$defs']['control'])
record['id']='SASDLC-SYNTHETIC-001'
instance={'schema_version':'wave1.5-proposed','controls':[record]}
validator.validate(instance)
negative=[]
def bad(label,change):
    candidate=deepcopy(instance)
    change(candidate['controls'][0])
    assert list(validator.iter_errors(candidate)),label
    negative.append(label)
bad('missing accountable owner',lambda r:r['ownership'].pop('accountable_owner'))
bad('multiple accountable owners',lambda r:r['ownership'].update(accountable_owner=['role-a','role-b']))
bad('missing trusted base',lambda r:r['property'].pop('trusted_base'))
bad('optional relied-on boundary',lambda r:r['applicability'].update(required_when_relied_on=False))
bad('incorrect L3 inheritance',lambda r:r['assurance']['L3'].update(inherits='L1'))
bad('mandatory boundary waiver',lambda r:r['enforcement']['exceptions'].update(mandatory_boundary_waiver=True))
bad('historical D3 new record',lambda r:r.update(domain='D3'))
bad('legacy conflicting capability flags',lambda r:r.update(capabilities={'A2':'required'}))
bad('empty evidence',lambda r:r.update(evidence=[]))
bad('missing property',lambda r:r.pop('property'))
bad('missing applicability',lambda r:r.pop('applicability'))
bad('conflicting optional L1 flag',lambda r:r['assurance'].update(L1='optional'))
bad('missing evidence procedure',lambda r:r['evidence'][0].pop('procedure'))
bad('missing evidence acceptance criteria',lambda r:r['evidence'][0].pop('acceptance_criteria'))
Path('/tmp/wave15-synthetic-valid.json').write_text(__import__('json').dumps(instance,indent=2))
Path('/tmp/wave15-schema-shape-results.json').write_text(__import__('json').dumps({
    'schema_valid':True,'accepted':['empty catalog','synthetic complete control shape'],
    'rejected':negative,'scope':'Synthetic schema shape checks only; no semantic or runtime validation',
    'catalog_created':False},indent=2))
print('Draft 2020-12 schema valid; empty catalog and synthetic control shape accepted.')
print('Rejected',len(negative),'invalid shapes:',', '.join(negative))
print('Shape validation only; no semantic, authority or runtime guarantees tested.')
