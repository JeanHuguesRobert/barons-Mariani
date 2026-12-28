#!/usr/bin/env python3
"""Contract tests for the reusable, public-only static atlas layer."""
import importlib.util
import copy
from pathlib import Path

spec=importlib.util.spec_from_file_location('atlas',Path(__file__).with_name('living-book-atlas-layer.py'))
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
cfg={'schema':'living-book.atlas-projection/v1','visibility':'public','chronology_page':'projects/test/chronology.md'}
path='manuscript/chapter.md'
anchor='source-'+m.sha(('projects/test/'+path).encode())[:12]
places={'status':'working','places':[
 {'id':'place:one','name':'A & B','type':'monument','geometry':{'type':'Point','coordinates':[9.15,42.3]},'geometry_provenance':{'source':'s','observed_at':'2026-12-28'},'events':['e'],'sources':['s'],'manuscript_chapters':[path]},
 {'id':'place:unknown','name':'Hypothèse <script>','type':'site','geometry':None,'sources':['s'],'manuscript_chapters':[]}
]}
chrono={'status':'working','sources':{'s':{'label':'Source & preuve','url':'https://example.org/source'}},'events':[{'id':'e','start':'1755','label':'Un événement'}]}
raw='<!doctype html><html><meta charset="utf-8"><body><nav aria-label="Navigation">A</nav><main><h1>Atlas</h1><p>Texte source</p></main><footer>Crédits</footer></body></html>'.encode()
reader='<span id="'+anchor+'"></span><h2>Chapitre &amp; preuve</h2>'
def render(cfg=cfg,places=places,chrono=chrono,raw=raw):
    return m.render(raw,cfg,places,chrono,reader,{'sources':[{'path':path}]},'test',{cfg['chronology_page']:'/ressources/chronologie.html'})
out,stats=render()
assert stats=={'places':2,'points':1,'chapter_links':1}
assert b'Texte source' in out and b'Cr\xc3\xa9dits' in out
assert b'data-place="atlas-place-one"' in out and b'data-place="atlas-place-unknown"' not in out
assert b'Hypoth\xc3\xa8se &lt;script&gt;' in out
assert b'/book.html#'+anchor.encode() in out and b'/ressources/chronologie.html' in out
assert b'Chapitre &amp; preuve' in out and b'https://example.org/source' in out
assert out==render()[0]
def reject(fn,msg):
    try:fn()
    except ValueError as ex:assert msg in str(ex),str(ex)
    else:raise AssertionError(msg)
reject(lambda:render(cfg={**cfg,'visibility':'private'}),'explicitly public')
p=copy.deepcopy(places);p['places'][0].pop('geometry_provenance')
reject(lambda:render(places=p),'Missing point provenance')
p=copy.deepcopy(places);p['places'][0]['geometry']['coordinates']=[181,42]
reject(lambda:render(places=p),'Invalid WGS84')
p=copy.deepcopy(places);p['places'][1]['id']='place:one'
reject(lambda:render(places=p),'duplicate place')
c=copy.deepcopy(chrono);c['sources']['s']['url']='javascript:alert(1)'
reject(lambda:render(chrono=c),'Unsafe atlas source URL')
reject(lambda:render(raw=out),'Unexpected atlas resource layout')
base={"default":"ign-plan","layers":["ign-plan","ign-ortho","osm"],"cadastre":True}
with_base=render(cfg={**cfg,"basemap":base})[0]
assert b'data-base' in with_base and b'value="ign-plan" selected' in with_base
assert b'data-cadastre' in with_base and b'data-leaflet' in with_base
assert b'leaflet@1.9.4/dist/' in with_base and b'sha256-20nQCchB' in with_base
reject(lambda:render(cfg={**cfg,"basemap":{**base,"default":"unknown"}}),'Invalid basemap layers')
reject(lambda:render(cfg={**cfg,"basemap":{**base,"layers":["https://bad.example"]}}),'Invalid basemap layers')
reject(lambda:render(cfg={**cfg,"basemap":{**base,"cadastre":"yes"}}),'Invalid basemap layers')
p=copy.deepcopy(places);p['places'][0]['geometry_provenance'].update(precision='representative-area',license='ODbL-1.0')
approx=render(places=p)[0]
assert b'data-approx="yes"' in approx and b'data-osm="yes"' in approx and b'ODbL 1.0' in approx
historical={**base,"layers":[*base["layers"],"ign-etatmajor","ign-scan50","ign-ortho-historique"]}
h=render(cfg={**cfg,"basemap":historical})[0]
assert b'data-history-opacity' in h and b'data-history-controls hidden' in h
for layer in historical["layers"]:assert ('value="'+layer+'"').encode() in h
for matrix in (b'PM_6_15',b'PM_3_15',b'PM_0_18'):assert matrix in h
assert b'data-history-opacity type="range" min="0" max="100"' in h
assert b'data-history-opacity type="range"' not in with_base
terrier={**historical,"layers":[*historical["layers"],"ign-terrier-v1","ign-terrier-v2"]}
t=render(cfg={**cfg,"basemap":terrier})[0]
for k in (b'value="ign-terrier-v1"',b'value="ign-terrier-v2"',b'GEOGRAPHICALGRIDSYSTEMS.TERRIER_V1',b'GEOGRAPHICALGRIDSYSTEMS.TERRIER_V2',b'PM_6_18',b'nolegend'):assert k in t
assert '50 à 100 m'.encode() in t and '50 à 100 m'.encode() not in h
assert b"map.setAttribute('hidden','')" in with_base and b"map.removeAttribute('hidden')" in with_base
assert b'map.hidden=true' not in with_base
assert b'data-parcel-opacity type="range"' in with_base and b'data-parcel-value>90 %' in with_base
assert b'PM_0_19' in with_base and b'minZoom:16' in with_base
assert b'data-parcel-opacity type="range"' not in render(cfg={**cfg,"basemap":{**base,"cadastre":False}})[0]
assert t.index(b'<div data-leaflet role=') < t.index(b'<div data-history-controls hidden>')
assert b'lastCamera=camera' in t and b'lm.setView(camera.center,camera.zoom,{animate:false,reset:true})' in t
p=copy.deepcopy(places);p['places'][0]['related_links']=[{'label':'Musée & livre','url':'https://example.org/book'}]
rel=render(places=p)[0]
assert 'Musée &amp; livre'.encode() in rel and b'href="https://example.org/book"' in rel
p['places'][0]['related_links'][0]['url']='javascript:alert(1)'
reject(lambda:render(places=p),'Unsafe atlas source URL')
for projection in (out,with_base,t):
    assert b'data-center-coordinates' in projection and b'data-copy-center' in projection
    assert b'data-proj-cx' in projection and b'data-proj-scale' in projection
    assert b'navigator.clipboard.writeText(value)' in projection
assert b"lm.on('move zoom moveend zoomend',updateCoordinates)" in t
assert t.index(b'<svg data-schematic') < t.index(b'<div class="atlas-coordinates"')
p=copy.deepcopy(places);p['places'][0]['geometry_provenance']['precision']='hypothesis'
hyp=render(places=p)[0]
assert b'data-hypothesis="yes"' in hyp and 'hypothèse personnelle, non attestée'.encode() in hyp
print('LIVING_BOOK_ATLAS_LAYER_TEST_PASS')
