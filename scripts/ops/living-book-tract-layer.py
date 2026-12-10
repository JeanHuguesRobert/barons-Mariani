#!/usr/bin/env python3
"""Verify a tract layer and project its public entry point, without activation."""
import hashlib
from html import escape
import json
from pathlib import Path
import re
import subprocess
from urllib.parse import urlsplit

LEGACY_NAMES={"index.html","tract.html","tract.pdf","tract-qr.svg","tract.json"}
NAMES=LEGACY_NAMES|{"biographie.html","biographie.json"}
NAV='<a data-lbf-tract="true" href="/tract/index.html" style="font-weight:700">Faire vivre ce Livre</a>'
ROUTE='/tract/index.html'
SHA=re.compile(r'[a-f0-9]{64}\Z')

def digest(b):return hashlib.sha256(b).hexdigest()
def metadata(b):return {"sha256":digest(b),"size":len(b)}
def git(repo,rev,name):
    return subprocess.check_output(['git','-C',str(repo),'show',rev+':'+name],stderr=subprocess.DEVNULL)

def verify(repo,revision,book,host,directory,record=None):
    if directory.is_symlink() or not directory.is_dir() or {p.name for p in directory.iterdir()} not in (NAMES,LEGACY_NAMES):
        raise ValueError('Unexpected tract layer entries')
    files={}
    for name in sorted(p.name for p in directory.iterdir()):
        p=directory/name
        if p.is_symlink() or not p.is_file():raise ValueError('Nonregular tract file')
        files[name]=p.read_bytes()
    model=json.loads(files['tract.json'])
    mission=model.get('mission',{})
    cartouche=model.get('cartouche',{})
    url=urlsplit(model['contribution_url'])
    if (model.get('schema')!='living-book.tract-model/v1' or model.get('book_id')!=book or
        model.get('model_id')!=book+':contribution' or model.get('state')!='model-not-singularized' or
        model.get('canonical_url')!='https://'+host+'/' or mission.get('book_id')!=book or
        mission.get('kind')!='contribute-to-living-book' or not mission.get('text') or
        cartouche.get('qr_kind')!='generic-contribution' or
        'original_code' not in cartouche or cartouche['original_code'] is not None or
        'handwritten_code' not in cartouche or cartouche['handwritten_code'] is not None or
        not SHA.fullmatch(model.get('model_sha256','')) or
        url.scheme!='https' or url.netloc!=host or url.query or url.fragment or
        not re.fullmatch(r'/(?:[a-zA-Z0-9_-]+/)*[a-zA-Z0-9_-]+\.html',url.path)):
        raise ValueError('Invalid public tract identity or destination')
    model_body={k:v for k,v in model.items() if k not in ('files','model_sha256')}
    encoded=json.dumps(model_body,ensure_ascii=False,separators=(',',':')).encode()
    if digest(encoded)!=model['model_sha256']:raise ValueError('Tract model identity digest mismatch')
    if model['files']!={n:metadata(b) for n,b in files.items() if n!='tract.json'}:
        raise ValueError('Tract artifact integrity mismatch')
    if not files['tract.pdf'].startswith(b'%PDF-') or not files['tract.pdf'].rstrip().endswith(b'%%EOF'):
        raise ValueError('Invalid tract PDF')
    html=files['index.html'].decode()
    for marker in ('Faire vivre ce Livre',escape(model['contribution_url']), 'href="tract.pdf"', 'href="tract.html"', 'href="tract-qr.svg"', 'href="tract.json"'):
        if marker not in html:raise ValueError('Incomplete tract participation page')
    if 'biographie.json' in files:
        biography=json.loads(files['biographie.json'])
        if (biography.get('schema')!='living-book.biography/v1' or biography.get('book_id')!=book or
            biography.get('coverage')!='partial-reviewed-references' or
            any(i.get('total') is not None for i in biography['indicators']) or
            'href="biographie.html"' not in html):
            raise ValueError('Invalid biography projection')
        if 'Biographie contributive' not in files['biographie.html'].decode():
            raise ValueError('Missing biography surface')
    inputs={}
    for name in ('living-book.yml','manifest.yml','projections/back-cover.json','projections/edition-identity.json','projections/biography-references.json','projections/contributive-bindings.json','projections/contributive-observation.json'):
        p=f'projects/{book}/{name}'
        try: inputs[p]=digest(git(repo,revision,p))
        except subprocess.CalledProcessError: pass
    if not any(n.endswith(('/living-book.yml','/manifest.yml')) for n in inputs):raise ValueError('Tract manifest missing')
    if 'biographie.json' in files:
        name=f'projects/{book}/projections/biography-references.json'
        references=json.loads(git(repo,revision,name))['events'] if name in inputs else []
        keys={'id','kind','date','summary','source_url'}
        source_keys=keys|{'copy_ref','mission_ref'}
        events=biography['events']
        if len({event['id'] for event in events})!=len(events):
            raise ValueError('Duplicate biography identity')
        projected=[{k:v for k,v in event.items() if k in keys} for event in events if event.get('evidence_kind')=='reviewed-public-reference']
        if sorted(projected,key=lambda e:e['id'])!=sorted(references,key=lambda e:e['id']):
            raise ValueError('Biography differs from committed public references')
        binding_name=f'projects/{book}/projections/contributive-bindings.json'
        observation_name=f'projects/{book}/projections/contributive-observation.json'
        if (binding_name in inputs)!=(observation_name in inputs):
            raise ValueError('Unpaired contributive observation')
        observed=[{k:v for k,v in event.items() if k in source_keys} for event in events if event.get('evidence_kind')=='observed-public-service']
        if len(projected)+len(observed)!=len(events):
            raise ValueError('Unknown biography evidence kind')
        if observation_name in inputs:
            snapshot=json.loads(git(repo,revision,observation_name))
            binding=json.loads(git(repo,revision,binding_name))
            canonical_binding=json.dumps(binding,ensure_ascii=False,separators=(',',':')).encode()
            if (snapshot.get('book_id')!=book or binding.get('book_id')!=book or
                snapshot.get('bindings_sha256')!=digest(canonical_binding) or
                snapshot.get('collected_at')!=biography.get('contributive_observed_at') or
                biography.get('sources',{}).get('contributive_service')!='public-observation' or
                sorted(observed,key=lambda e:e['id'])!=sorted(snapshot['events'],key=lambda e:e['id'])):
                raise ValueError('Biography differs from committed service observation')
        elif observed or biography.get('contributive_observed_at') or biography.get('sources',{}).get('contributive_service')=='public-observation':
            raise ValueError('Unbacked contributive observation')

    actual={'book_id':book,'model_sha256':model['model_sha256'],'receipt_sha256':digest(files['tract.json']),
            'contribution_url':model['contribution_url'],'inputs':inputs}
    if record is not None and record!=actual:raise ValueError('Tract provenance or build receipt mismatch')
    return model,actual,files

def navigation(data,container='nav'):
    if container not in ('nav','header'):raise ValueError('Unsupported navigation container')
    text=data.decode('utf-8')
    if NAV in text:
        if text.count(NAV)!=1:raise ValueError('Duplicate tract navigation')
        return data
    if 'data-lbf-tract=' in text or ROUTE in text:raise ValueError('Unowned tract navigation')
    m=re.search(r'<'+container+r'\b[^>]*>[\s\S]*?</'+container+r'\s*>',text,re.I)
    if not m:raise ValueError('Homepage lacks tract navigation container')
    end=text.lower().rfind('</'+container,m.start(),m.end())
    return (text[:end]+'  '+NAV+'\n'+text[end:]).encode()

def plan(repo,revision,book,host,base,build,inherited,expected,changes,old,home_page,container):
    """Update a single, owned namespace in the existing immutable release plan."""
    prior={k:v for k,v in inherited.items() if k.startswith('tract/')}
    owned=(old or {}).get('tract_files',{})
    if prior!=owned or ((base/'tract').exists() and not prior):
        raise ValueError('Existing tract namespace differs from prior ownership receipt')
    directory=build/'tract'
    if not directory.exists():
        if prior:raise ValueError('Prior tract layer requires new verified artifact')
        return {}
    model,record,files=verify(repo,revision,book,host,directory)
    target=urlsplit(model['contribution_url']).path[1:]
    if target not in expected:
        if prior:raise ValueError('Existing tract contribution destination disappeared')
        return {'tract_outcome':'BLOCKED_CONTRIBUTION_ROUTE','contribution_url':model['contribution_url']}
    if target.startswith('tract/'):raise ValueError('Contribution must not target its own tract')
    for name,data in files.items():
        dest='tract/'+name
        expected[dest]=metadata(data);changes[dest]=data
    data=navigation(changes.get(home_page,(base/home_page).read_bytes()),container)
    changes[home_page]=data;expected[home_page]=metadata(data)
    return {'tract_outcome':'TRACT_LAYER_PREPARED','tract_files':{k:expected[k] for k in sorted(expected) if k.startswith('tract/')},
            'tract_receipt_sha256':record['receipt_sha256'],'contribution_url':record['contribution_url']}
