"""Compose one local extension over an exact, pinned ODE glossary; no network."""
import copy, hashlib, json, re, html
from pathlib import Path
from jsonschema import Draft202012Validator

def compose(base, extension=None, *, base_bytes=None, known_kinds=()):
    out=copy.deepcopy(base);ns=base.get('namespace','ode')
    def validate(g):
        schema=json.loads((Path(__file__).resolve().parents[2]/'spec/glossary.schema.json').read_text())
        Draft202012Validator(schema).validate(g)
        ids=[t['id'] for t in g['terms']];groups=[x['id'] for x in g['groups']]
        if len(ids)!=len(set(ids)) or len(groups)!=len(set(groups)):raise ValueError('Duplicate glossary identity')
        for t in g['terms']:
            if t['group'] not in groups:raise ValueError('Unknown glossary group')
            if known_kinds and not set(t['modelKinds'])<=set(known_kinds):raise ValueError('Unknown model kind')
            for v in t['locales'].values():
                if v['basedOnRevision']>t['revision']:raise ValueError('Translation refers to a future revision')
                if v['status']=='approved' and (v['basedOnRevision']!=t['revision'] or v.get('reviewedRevision')!=t['revision']):raise ValueError('Approved translation is stale')
                if t['status']=='approved' and v['status']!='approved':raise ValueError('Approved term needs reviewed translations')
            for m in t['externalMappings']:
                if not m.get('url') and not m.get('locator'):raise ValueError('Mapping has no source locator')
    validate(base)
    if base.get('extends'):raise ValueError('Base must be standalone; chained/cyclic inheritance is not supported')
    known={t['id'] for t in base['terms']}
    if extension:
        validate(extension);e=extension.get('extends',{});ens=extension['namespace']
        if ens==ns:raise ValueError('Extension cannot override base namespace')
        if e.get('namespace')!=ns or e.get('version')!=base['version']:raise ValueError('Wrong glossary base edition')
        if base_bytes is None or e.get('sha256')!=hashlib.sha256(base_bytes).hexdigest():raise ValueError('Glossary base digest mismatch')
        local={t['id'] for t in extension['terms']}
        def ref(value):
            if ':' not in value:
                if value not in local:raise ValueError('Unknown local glossary reference')
                return ens+'-'+value
            prefix,tid=value.split(':',1)
            if prefix==ns and tid in known:return tid
            if prefix==ens and tid in local:return ens+'-'+tid
            raise ValueError('Unresolved qualified glossary reference')
        for g in extension['groups']:
            row=copy.deepcopy(g);row['id']=ens+'-'+row['id']
            if row['id'] in {x['id'] for x in out['groups']}:raise ValueError('Composed group collision')
            out['groups'].append(row)
        for t in extension['terms']:
            row=copy.deepcopy(t);row['id']=ens+'-'+row['id'];row['group']=ens+'-'+row['group'];row['seeAlso']=[ref(x) for x in row['seeAlso']]
            if row['id'] in known:raise ValueError('Composed glossary collision')
            out['terms'].append(row);known.add(row['id'])
    for t in out['terms']:
        if not set(t['seeAlso'])<=known:raise ValueError('Unknown glossary term reference')
    return out

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('base',type=Path);p.add_argument('--extension',type=Path);p.add_argument('--output-json',type=Path);p.add_argument('--output-html',type=Path);a=p.parse_args()
    catalog=json.loads((Path(__file__).resolve().parents[2]/'spec/schema/type-catalog.json').read_text())
    # Proposed person/workflow terms are informative, not current core kinds.
    kinds={t['kind'] for t in catalog['types']}|{'Person','PersonModel','RoleState','Consent','Workflow','WorkflowBinding'}
    b=a.base.read_bytes();result=compose(json.loads(b),json.loads(a.extension.read_bytes()) if a.extension else None,base_bytes=b,known_kinds=kinds)
    if a.output_json:a.output_json.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    if a.output_html:
        e=html.escape
        rows=''.join('<tr><td>'+e(t['id'])+'</td><td>'+e(t['locales']['en']['preferred'])+'<p>'+e(t['locales']['en']['definition'])+'</p></td><td>'+e(t['locales']['ru']['preferred'])+'<p>'+e(t['locales']['ru']['definition'])+'</p></td><td>'+e(t['status'])+'</td></tr>' for t in result['terms'])
        a.output_html.write_text('<!doctype html><html lang="ru"><meta charset="utf-8"><title>ODE — glossary composition</title><style>body{font:16px/1.5 system-ui;margin:2rem}table{border-collapse:collapse}td,th{padding:1rem;border:1px solid #bbb;vertical-align:top}</style><h1>ODE — составной глоссарий / Composed glossary</h1><p>Проверены структура и ссылки. Смысловая эквивалентность и работоспособность не удостоверены.</p><table><tr><th>ID</th><th>English</th><th>Русский</th><th>Status</th></tr>'+rows+'</table></html>')
    print(json.dumps({'terms':len(result['terms']),'networkAccess':False,'semanticsCertified':False}))
