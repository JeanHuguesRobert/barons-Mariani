#!/usr/bin/env python3
"""Regression: tract release is atomic, idempotent and contribution-aware."""
import importlib.util
import json
from pathlib import Path
import subprocess
import tempfile

spec=importlib.util.spec_from_file_location('release',Path(__file__).with_name('prepare-living-book-resource-release.py'))
r=importlib.util.module_from_spec(spec);spec.loader.exec_module(r)
t=r.tract_layer()
def reject(f,part):
    try:f()
    except ValueError as e:assert part in str(e),e
    else:raise AssertionError('Expected rejection: '+part)
with tempfile.TemporaryDirectory(prefix='lbf-tract-release-') as td:
    root=Path(td);repo=root/'repo';repo.mkdir();base=root/'base';base.mkdir();build=root/'build';build.mkdir();out=root/'out';out.mkdir()
    def git(*args):return subprocess.check_output(['git','-C',str(repo),*args],stderr=subprocess.DEVNULL).decode().strip()
    git('init','-q')
    project=repo/'projects/fixture';(project/'projections').mkdir(parents=True)
    (project/'living-book.yml').write_text('schema: living-book/v1\nbook: {id: fixture, canonical_host: fixture.example}\n')
    selection=project/'projections/resources-working.yml';selection.write_text('resources: []\n')
    source=project/'source.md';source.write_text('public')
    git('add','.');git('-c','user.name=Test','-c','user.email=test@example.invalid','commit','-qm','fixture')
    rev=git('rev-parse','HEAD');git('update-ref','refs/remotes/origin/main',rev)
    (base/'index.html').write_text('<nav><a href="/">Accueil</a></nav>')
    (base/'sitemap.xml').write_text('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n  <url><loc>https://fixture.example/</loc></url>\n</urlset>\n')
    (base/'book.pdf').write_bytes(b'old frozen pdf')
    resources=build/'site/ressources';resources.mkdir(parents=True)
    (resources/'index.html').write_text('Index')
    rr={'schema':'living-book.resource-projection/v1','book_id':'fixture','input_sha256':'test','selection_revision':rev,'selection_sha256':r.digest(selection.read_bytes()),'resources':[],'artifacts':[{'route':'/ressources/index.html',**r.inventory(build/'site')['ressources/index.html']}]}
    (build/'receipt.json').write_bytes(r.canonical(rr))
    tract=build/'tract';tract.mkdir()
    model={'schema':'living-book.tract-model/v1','book_id':'fixture','model_id':'fixture:contribution','mission':{'kind':'contribute-to-living-book','book_id':'fixture','text':'Contribuer'},'canonical_url':'https://fixture.example/','contribution_url':'https://fixture.example/contribuer.html','state':'model-not-singularized','cartouche':{'qr_kind':'generic-contribution','original_code':None,'handwritten_code':None}}
    data={'index.html':b'Faire vivre ce Livre <a href="https://fixture.example/contribuer.html">Contribuer</a><a href="tract.pdf">PDF</a><a href="tract.html">HTML</a><a href="tract-qr.svg">QR</a><a href="tract.json">JSON</a>','tract.html':b'tract','tract.pdf':b'%PDF-1.4\n%%EOF','tract-qr.svg':b'<svg/>'}
    raw=json.dumps(model,ensure_ascii=False,separators=(',',':')).encode()
    model.update(model_sha256=t.digest(raw),files={n:t.metadata(b) for n,b in data.items()})
    for n,b in data.items():(tract/n).write_bytes(b)
    (tract/'tract.json').write_text(json.dumps(model,ensure_ascii=False))
    prepare=lambda b=base,previous=None:r.prepare(repo,rev,'fixture','fixture.example',b,build,out,previous)
    initial=r.inventory(base)
    blocked=prepare()
    assert blocked['tract_outcome']=='BLOCKED_CONTRIBUTION_ROUTE'
    assert not any(n.startswith('tract/') for n in blocked['files'])
    assert r.inventory(base)==initial
    (base/'contribuer.html').write_text('Contribuer')
    first=prepare();assert first['tract_outcome']=='TRACT_LAYER_PREPARED'
    dest=out/first['release'];site=dest/'site'
    assert len(first['tract_files'])==5
    assert (site/'index.html').read_text().count(t.NAV)==1
    assert (site/'sitemap.xml').read_text().count('https://fixture.example/tract/index.html')==1
    assert (site/'book.pdf').read_bytes()==b'old frozen pdf'
    assert prepare(site,dest/'receipt.json')['outcome']=='CURRENT_VERIFIED'
    # Upgrade legacy model from five to seven files, without rewriting the book.
    legacy_model=json.loads((tract/'tract.json').read_text())
    bio={'schema':'living-book.biography/v1','book_id':'fixture','coverage':'partial-reviewed-references','events':[],
         'indicators':[{'id':'corrections','total':None}]}
    newdata={**data,'index.html':data['index.html']+b'<a href="biographie.html">Biographie</a>',
             'biographie.html':b'Biographie contributive','biographie.json':json.dumps(bio).encode()}
    for name,value in newdata.items():(tract/name).write_bytes(value)
    upgraded={**legacy_model,'files':{n:t.metadata(b) for n,b in newdata.items()}}
    (tract/'tract.json').write_text(json.dumps(upgraded))
    newer=prepare(site,dest/'receipt.json');assert len(newer['tract_files'])==7
    upgraded_site=out/newer['release']/'site'
    assert prepare(upgraded_site,out/newer['release']/'receipt.json')['outcome']=='CURRENT_VERIFIED'
    assert (upgraded_site/'book.pdf').read_bytes()==b'old frozen pdf'
    # A transport receipt cannot invent a service observation.
    copy_id='aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa'
    binding={'schema':'living-book.contributive-bindings/v1','book_id':'fixture','copies':[{'copy_id':copy_id,'campaign_id':'bbbbbbbb-bbbb-bbbb-bbbb-bbbbbbbbbbbb','mission_id':None}]}
    event={'id':'cs-copy-'+copy_id,'kind':'copy.declared','date':'2026-12-09','summary':'Fixture only','source_url':'https://services.acorsica.org/3code/e/'+copy_id,'copy_ref':copy_id,'mission_ref':None}
    snapshot={'schema':'living-book.contributive-observation/v1','book_id':'fixture','service':'https://services.acorsica.org/3code','coverage':'explicit-copies-currently-public','collected_at':'2026-12-09T12:00:00Z','bindings_sha256':r.digest(json.dumps(binding,ensure_ascii=False,separators=(',',':')).encode()),'events':[event]}
    projected={**bio,'events':[{**event,'label':'Exemplaire déclaré','evidence_kind':'observed-public-service'}],'contributive_observed_at':snapshot['collected_at'],'sources':{'contributive_service':'public-observation'}}
    newdata['biographie.json']=json.dumps(projected).encode()
    (tract/'biographie.json').write_bytes(newdata['biographie.json'])
    (tract/'tract.json').write_text(json.dumps({**upgraded,'files':{n:t.metadata(b) for n,b in newdata.items()}}))
    reject(lambda:t.verify(repo,rev,'fixture','fixture.example',tract),'Unbacked')
    (project/'projections/contributive-bindings.json').write_text(json.dumps(binding))
    (project/'projections/contributive-observation.json').write_text(json.dumps(snapshot))
    git('add','.');git('-c','user.name=Test','-c','user.email=test@example.invalid','commit','-qm','observation fixture')
    observed_rev=git('rev-parse','HEAD')
    t.verify(repo,observed_rev,'fixture','fixture.example',tract)
    projected['events'][0]['summary']='Altered'
    newdata['biographie.json']=json.dumps(projected).encode()
    (tract/'biographie.json').write_bytes(newdata['biographie.json'])
    (tract/'tract.json').write_text(json.dumps({**upgraded,'files':{n:t.metadata(b) for n,b in newdata.items()}}))
    reject(lambda:t.verify(repo,observed_rev,'fixture','fixture.example',tract),'differs from committed service observation')
    for name in ('biographie.html','biographie.json'):(tract/name).unlink()
    for name,value in data.items():(tract/name).write_bytes(value)
    (tract/'tract.json').write_text(json.dumps(legacy_model))
    (tract/'tract.pdf').write_bytes(b'%PDF-tampered\n%%EOF')
    reject(prepare,'integrity mismatch')
    (tract/'tract.pdf').write_bytes(data['tract.pdf'])
    (site/'tract/tract.html').write_text('drift')
    reject(lambda:prepare(site,dest/'receipt.json'),'prior ownership receipt')
    (site/'tract/tract.html').write_bytes(data['tract.html'])
    (site/'contribuer.html').unlink()
    reject(lambda:prepare(site,dest/'receipt.json'),'destination disappeared')
    (base/'tract').mkdir();(base/'tract/other.html').write_text('unowned')
    reject(prepare,'prior ownership receipt')
# Editorial onboarding: a new manifest-only book is archived as a model,
# without implicitly enrolling it in resource publication or breaking CI.
spec=importlib.util.spec_from_file_location('models',Path(__file__).with_name('build-living-book-tract-models.py'))
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
with tempfile.TemporaryDirectory(prefix='lbf-tract-transport-') as td:
    root=Path(td); models=root/'models'; artifact=root/'artifact'
    for name in ('existing','new-book'):
        (models/name).mkdir(parents=True); (models/name/'tract.json').write_text(name)
    (artifact/'existing').mkdir(parents=True)
    identity={'corpus_revision':'source','factory_revision':'factory'}
    receipt={**identity,'models':[{'book_id':'existing'},{'book_id':'new-book'}]}
    br=artifact/'build-receipt.json'
    def setup(ids):br.write_text(json.dumps({**identity,'books':[{'book_id':b} for b in ids]}))
    setup(['existing','missing']); before=br.read_bytes()
    reject(lambda:m.attach_models(models,artifact,receipt),'missing its tract model')
    assert br.read_bytes()==before and not (artifact/'existing'/'tract').exists()
    setup(['existing','existing']); reject(lambda:m.attach_models(models,artifact,receipt),'Duplicate')
    setup(['existing']); assert m.attach_models(models,artifact,receipt)==['new-book']
    assert (artifact/'existing/tract/tract.json').read_text()=='existing'
    assert not (artifact/'new-book').exists()
    assert json.loads(br.read_text())['books']==[{'book_id':'existing','tract_model':{'book_id':'existing'}}]
print('LIVING_BOOK_TRACT_LAYER_TEST_PASS')
