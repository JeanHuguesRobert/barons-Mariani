"""Public, opt-in atlas projection. No build-time network or inferred coordinates."""
import hashlib
import json
import math
import re
from html import escape
from pathlib import Path
from urllib.parse import urlsplit

def sha(b): return hashlib.sha256(b).hexdigest()
def esc(s): return escape(str(s), quote=True)
def require(ok, msg):
    if not ok: raise ValueError(msg)
def text(v):
    require(isinstance(v,str) and bool(v.strip()), 'Missing atlas label')
    return v
def safe_url(v):
    u=urlsplit(text(v))
    require(u.scheme in ('https','http') and bool(u.netloc) and not u.username and not u.password, 'Unsafe atlas source URL')
    return v

STYLE="""<style id="lbf-atlas-css">
.lbf-atlas{border:1px solid #c9c5b9;border-radius:12px;padding:clamp(.65rem,2vw,1.25rem);margin:1rem 0 2rem;background:#fff;color:#24342c}
.lbf-atlas h2,.lbf-atlas h3{line-height:1.3}.lbf-atlas h2{margin-top:0}.lbf-atlas label{display:block;font-weight:600}.lbf-atlas input,.lbf-atlas select,.lbf-atlas button{font:inherit;max-width:100%;box-sizing:border-box;border:1px solid #a8b5a7;border-radius:6px;padding:.42rem .65rem;background:white;color:#24342c}.lbf-atlas button{cursor:pointer}.lbf-atlas button:focus-visible,.lbf-atlas a:focus-visible,.lbf-atlas summary:focus-visible{outline:3px solid #ab6500;outline-offset:3px}
.lbf-atlas-controls{display:flex;flex-wrap:wrap;gap:.65rem;align-items:end}.lbf-atlas-controls label{flex:1 1 11rem}.lbf-atlas-controls input,.lbf-atlas-controls select{display:block;width:100%}.lbf-atlas svg[data-schematic]{display:block;width:100%;height:auto;background:#edf2eb;border:1px solid #b5c2b0;border-radius:8px;touch-action:pan-y}.lbf-atlas svg[data-schematic] a circle{fill:#205744;stroke:white;stroke-width:2}.lbf-atlas svg[data-schematic] a text{fill:white;font-weight:700;text-anchor:middle;dominant-baseline:central;pointer-events:none}.lbf-atlas svg[data-schematic] a.is-selected circle,.lbf-atlas svg[data-schematic] a:focus circle{fill:#9d4c16;stroke:#542200}.lbf-atlas svg[data-schematic] a{cursor:pointer}
.lbf-atlas-tools{display:flex;flex-wrap:wrap;gap:.4rem;margin:.5rem 0}.lbf-atlas-hint{font-size:.87rem;color:#47594e}.lbf-atlas details{border-top:1px solid #dedfd8;padding:.5rem 0;scroll-margin-top:1rem}.lbf-atlas summary{cursor:pointer;font-weight:600}.lbf-atlas .atlas-tag{font-size:.78rem;color:#43594c;font-weight:400}.lbf-atlas details ul{padding-left:1.3rem}.lbf-atlas [hidden]{display:none!important}.lbf-atlas .atlas-selected{padding:.5rem .7rem;border-left:3px solid #9d4c16;background:#f9f2e8}.lbf-atlas .atlas-selected:empty{display:none}.lbf-atlas .atlas-catalog{max-height:34rem;overflow:auto;overscroll-behavior:contain}.lbf-atlas noscript+.atlas-catalog{max-height:none}
.lbf-atlas [data-leaflet]{height:clamp(20rem,56vw,34rem);width:100%;border:1px solid #b5c2b0;border-radius:8px;box-sizing:border-box;z-index:0;background:#edf2eb}.lbf-atlas .atlas-marker{display:grid;place-items:center;box-sizing:border-box;border:2px solid white;border-radius:50%;background:#205744;color:white;font:700 12px/1 system-ui,sans-serif;box-shadow:0 1px 3px #0008}.lbf-atlas .atlas-marker.approx{background:#fff;color:#205744;border:2px dashed #205744}.lbf-atlas .atlas-marker.active{background:#9d4c16;color:white;border:2px solid white}.lbf-atlas svg[data-schematic] a[data-approx="yes"] circle{fill:#fff;stroke:#205744;stroke-dasharray:3 2}.lbf-atlas svg[data-schematic] a[data-approx="yes"] text{fill:#205744}.lbf-atlas svg[data-schematic] a.is-selected circle{fill:#9d4c16;stroke:white;stroke-dasharray:none}.lbf-atlas svg[data-schematic] a.is-selected text{fill:white}.lbf-atlas .leaflet-control-attribution{font-size:.65rem;overflow-wrap:anywhere;white-space:normal}.lbf-atlas .atlas-base-controls{display:flex;flex-wrap:wrap;gap:.5rem;align-items:center;margin:.6rem 0}.lbf-atlas .atlas-base-controls label{font-size:.9rem}.lbf-atlas .atlas-base-controls input{vertical-align:middle}.lbf-atlas .atlas-base-controls select{margin-left:.5rem}
.lbf-atlas .atlas-marker.hypothesis{background:#fff;color:#65388a;border:3px dotted #65388a;border-radius:4px}.lbf-atlas .atlas-marker.hypothesis.active{background:#65388a;color:white}.lbf-atlas svg[data-schematic] a[data-hypothesis="yes"] circle{fill:#fff;stroke:#65388a;stroke-width:3;stroke-dasharray:1 3}.lbf-atlas svg[data-schematic] a[data-hypothesis="yes"] text{fill:#65388a}.lbf-atlas svg[data-schematic] a[data-hypothesis="yes"].is-selected circle{fill:#65388a}.lbf-atlas svg[data-schematic] a[data-hypothesis="yes"].is-selected text{fill:white}
.lbf-atlas .atlas-coordinates{display:flex;align-items:center;flex-wrap:wrap;gap:.4rem;margin:.5rem 0}.lbf-atlas .atlas-coordinates label{font-size:.85rem;font-weight:600}.lbf-atlas .atlas-coordinates input{width:24ch;max-width:100%;font:inherit;font-variant-numeric:tabular-nums;padding:.3rem .4rem}.lbf-atlas .atlas-coordinates button{display:inline-flex;align-items:center;justify-content:center;padding:.35rem;min-width:36px;min-height:36px}.lbf-atlas .atlas-coordinates svg{width:19px;height:19px}.lbf-atlas .atlas-copy-status{font-size:.8rem;color:#47594e;min-width:4rem}
@media print{.lbf-atlas .atlas-coordinates{display:none!important}.lbf-atlas [data-leaflet],.lbf-atlas .atlas-base-controls,.lbf-atlas [data-parcel-controls],.lbf-atlas [data-history-controls]{display:none!important}.lbf-atlas svg[data-schematic]{display:block!important}.lbf-atlas{break-inside:avoid}.lbf-atlas-controls,.lbf-atlas-tools,.lbf-atlas-catalog,.atlas-selected{display:none!important}}
</style>"""
JS="""<script id="lbf-atlas-js">
(()=>{const root=document.querySelector('[data-lbf-atlas]');if(!root)return;
const map=root.querySelector('svg[data-schematic]'),records=[...root.querySelectorAll('details[data-place]')],pins=[...map.querySelectorAll('a[data-place]')],q=root.querySelector('[data-search]'),kind=root.querySelector('[data-type]'),loc=root.querySelector('[data-location]'),count=root.querySelector('[data-count]'),selected=root.querySelector('[data-selected]');let active=null,view=[0,0,800,520];
const fade=root.querySelector('[data-history-opacity]'),fadeHost=root.querySelector('[data-history-controls]'),fadeValue=root.querySelector('[data-history-value]');let comparisonLayer=null;const baseSelect=root.querySelector('[data-base]'),cadastreCheck=root.querySelector('[data-cadastre]'),leafletHost=root.querySelector('[data-leaflet]'),baseStatus=root.querySelector('[data-base-status]');const parcelFade=root.querySelector('[data-parcel-opacity]'),parcelValue=root.querySelector('[data-parcel-value]'),parcelControls=root.querySelector('[data-parcel-controls]'),parcelStatus=root.querySelector('[data-parcel-status]');let lm=null,baseLayer=null,baseName='schematic',parcelLayer=null,loadPromise=null,switchSerial=0;let lastCamera=null;const marks=new Map();
const coordInput=root.querySelector('[data-center-coordinates]'),copyCenter=root.querySelector('[data-copy-center]'),copyStatus=root.querySelector('[data-copy-status]');
let copyTimer;
function centerCoordinates(){if(lm&&baseName!=='schematic'){const c=lm.getCenter();return [c.lat,c.lng];}const x=view[0]+view[2]/2,y=view[1]+view[3]/2;return [+map.dataset.projCy-(y-260)/+map.dataset.projScale,(+map.dataset.projCx+(x-400)/+map.dataset.projScale)/+map.dataset.projCos];}
function updateCoordinates(){if(!coordInput)return;const [lat,lon]=centerCoordinates(),wrapped=((lon+180)%360+360)%360-180;const value=lat.toFixed(6)+', '+wrapped.toFixed(6);if(coordInput.value!==value){coordInput.value=value;copyStatus.textContent='';clearTimeout(copyTimer);}}
async function copyCoordinates(){updateCoordinates();const value=coordInput.value;let ok=false;try{if(navigator.clipboard&&navigator.clipboard.writeText){await navigator.clipboard.writeText(value);ok=true;}}catch(e){}if(!ok){coordInput.focus();coordInput.select();try{ok=document.execCommand('copy');}catch(e){}}copyStatus.textContent=ok?'Copié':'Sélectionné : copiez manuellement.';clearTimeout(copyTimer);if(ok)copyTimer=setTimeout(()=>{copyStatus.textContent='';},2000);}
const wmts=(layer,format,matrix='PM',style='normal')=>'https://data.geopf.fr/wmts?SERVICE=WMTS&REQUEST=GetTile&VERSION=1.0.0&LAYER='+layer+'&STYLE='+style+'&FORMAT='+format+'&TILEMATRIXSET='+matrix+'&TILEMATRIX={z}&TILEROW={y}&TILECOL={x}';
const bases={'ign-plan':[wmts('GEOGRAPHICALGRIDSYSTEMS.PLANIGNV2','image/png'),'© <a href="https://cartes.gouv.fr/">IGN – Géoplateforme</a>'],'ign-ortho':[wmts('ORTHOIMAGERY.ORTHOPHOTOS','image/jpeg'),'© <a href="https://cartes.gouv.fr/">IGN – Géoplateforme</a>'],'osm':['https://tile.openstreetmap.org/{z}/{x}/{y}.png','© <a href="https://www.openstreetmap.org/copyright">OpenStreetMap contributors</a>']};
const history={
 'ign-terrier-v1':{url:wmts('GEOGRAPHICALGRIDSYSTEMS.TERRIER_V1','image/png','PM_6_18','nolegend'),min:6,max:18,under:'ign-plan'},
 'ign-terrier-v2':{url:wmts('GEOGRAPHICALGRIDSYSTEMS.TERRIER_V2','image/png','PM_6_18','nolegend'),min:6,max:18,under:'ign-plan'},
 'ign-etatmajor':{url:wmts('GEOGRAPHICALGRIDSYSTEMS.ETATMAJOR40','image/jpeg','PM_6_15'),min:6,max:15,under:'ign-plan'},
 'ign-scan50':{url:wmts('GEOGRAPHICALGRIDSYSTEMS.MAPS.SCAN50.1950','image/jpeg','PM_3_15'),min:3,max:15,under:'ign-plan'},
 'ign-ortho-historique':{url:wmts('ORTHOIMAGERY.ORTHOPHOTOS.1950-1965','image/png','PM_0_18'),min:0,max:18,under:'ign-ortho'}
};
for(const [key,h] of Object.entries(history))bases[key]=[h.url,'© <a href="https://cartes.gouv.fr/">IGN – Géoplateforme, archives</a>'];
function removeComparison(){if(comparisonLayer&&lm)lm.removeLayer(comparisonLayer);comparisonLayer=null;if(fadeHost)fadeHost.hidden=true;}
function updateFade(){if(!fade||!history[baseName]||!baseLayer)return;const value=Number(fade.value);baseLayer.setOpacity(value/100);fadeValue.textContent=value+' %';}
function leafletLoad(){if(!loadPromise){loadPromise=Promise.all([['link','leaflet.css','sha256-p4NxAoJBhIIN+hmNHrzRCf9tD/miZyoHS5obTRR9BMY='],['script','leaflet.js','sha256-20nQCchB9co0qIjJZRGuk2/Z9VM+kNiyxNV1lvTlZBo=']].map(([tag,file,integrity])=>new Promise((resolve,reject)=>{const el=document.createElement(tag);el.integrity=integrity;el.crossOrigin='anonymous';el.onload=resolve;el.onerror=()=>reject(new Error(file));if(tag==='link'){el.rel='stylesheet';el.href='https://cdn.jsdelivr.net/npm/leaflet@1.9.4/dist/'+file;}else el.src='https://cdn.jsdelivr.net/npm/leaflet@1.9.4/dist/'+file;document.head.append(el);}))).then(()=>{if(!window.L||L.version!=='1.9.4')throw Error('Leaflet version');return L;});}return loadPromise;}
const geo=p=>[+p.dataset.lat,+p.dataset.lon];
function markIcon(p){return L.divIcon({className:'atlas-marker'+(p.dataset.approx==='yes'?' approx':'')+(p.dataset.hypothesis==='yes'?' hypothesis':'')+(p.dataset.place===active?' active':''),html:p.querySelector('text').textContent,iconSize:[26,26],iconAnchor:[13,13]});}
function syncMarks(){if(!lm)return;for(const p of pins){const m=marks.get(p.dataset.place),show=p.style.display!=='none';if(show&&!lm.hasLayer(m))m.addTo(lm);else if(!show&&lm.hasLayer(m))lm.removeLayer(m);if(show){m.setIcon(markIcon(p));m.setZIndexOffset(p.dataset.place===active?1000:0);}}}
function fitAll(){if(lm&&baseName!=='schematic'){lm.invalidateSize();lm.fitBounds(pins.map(geo),{padding:[35,35],maxZoom:17});}}
function updateCadastre(activate=false){if(!lm||!cadastreCheck)return;const enabled=cadastreCheck.checked&&baseName!=='schematic';parcelControls.hidden=!enabled;if(!enabled){if(parcelLayer&&lm.hasLayer(parcelLayer))lm.removeLayer(parcelLayer);parcelStatus.textContent='';return;}if(activate&&lm.getZoom()<16)lm.setZoom(16,{animate:false});if(!parcelLayer){parcelLayer=L.tileLayer(wmts('CADASTRALPARCELS.PARCELLAIRE_EXPRESS','image/png','PM_0_19'),{minZoom:16,maxZoom:19,maxNativeZoom:19,opacity:Number(parcelFade.value)/100,zIndex:300,attribution:'Cadastre © <a href="https://cartes.gouv.fr/">IGN – DGFiP</a>'});parcelLayer.on('tileerror',()=>{if(cadastreCheck.checked&&baseName!=='schematic'&&lm.getZoom()>=16)parcelStatus.textContent='Certaines tuiles cadastrales sont indisponibles.';});}parcelStatus.textContent=lm.getZoom()<16?'Zoomez au niveau 16 ou plus pour afficher les parcelles.':'Limites et numéros des parcelles actuelles.';if(!lm.hasLayer(parcelLayer))parcelLayer.addTo(lm);}
function updateParcelOpacity(){if(!parcelFade)return;parcelValue.textContent=parcelFade.value+' %';if(parcelLayer)parcelLayer.setOpacity(Number(parcelFade.value)/100);}
function schematic(){if(lm&&baseName!=='schematic'){lastCamera={center:lm.getCenter(),zoom:lm.getZoom()};lm.stop();}removeComparison();baseName='schematic';map.removeAttribute('hidden');if(leafletHost)leafletHost.hidden=true;if(baseLayer&&lm){lm.removeLayer(baseLayer);baseLayer=null;}updateCadastre();if(cadastreCheck)cadastreCheck.disabled=true;updateCoordinates();}
async function switchBase(){const name=baseSelect.value,serial=++switchSerial;if(name==='schematic'){schematic();baseStatus.textContent='Vue autonome, sans fond externe.';return;}if(!bases[name])return;baseStatus.textContent='Chargement du fond cartographique…';try{await leafletLoad();if(serial!==switchSerial)return;const was=baseName,camera=lm?(was==='schematic'?lastCamera:{center:lm.getCenter(),zoom:lm.getZoom()}):null;if(lm)lm.stop();leafletHost.hidden=false;map.setAttribute('hidden','');baseName=name;if(!lm){lm=L.map(leafletHost,{scrollWheelZoom:false,minZoom:0,maxZoom:19,zoomControl:false});L.control.scale({imperial:false}).addTo(lm);lm.on('zoomend',()=>updateCadastre());if(root.dataset.osm==='yes')lm.attributionControl.addAttribution('Données © <a href="https://www.openstreetmap.org/copyright">OpenStreetMap contributors</a>');if(root.dataset.merimee==='yes')lm.attributionControl.addAttribution('Repères Mérimée');for(const p of pins){const m=L.marker(geo(p),{icon:markIcon(p),title:p.getAttribute('aria-label'),alt:p.getAttribute('aria-label'),keyboard:true});const tip=document.createElement('span');tip.textContent=p.getAttribute('aria-label');m.bindTooltip(tip,{direction:'top',offset:[0,-12]});m.on('click',()=>choose(p.dataset.place,false));marks.set(p.dataset.place,m);}fitAll();lm.on('move zoom moveend zoomend',updateCoordinates);}else if(was==='schematic'){lm.invalidateSize({pan:false,animate:false});}if(baseLayer)lm.removeLayer(baseLayer);removeComparison();let failed=false;const [url,attr]=bases[name],h=history[name];if(h){const [u,a]=bases[h.under];comparisonLayer=L.tileLayer(u,{maxZoom:19,attribution:a,zIndex:100}).addTo(lm);if(fadeHost){fadeHost.hidden=false;fade.value=100;fadeValue.textContent='100 %';}}baseLayer=L.tileLayer(url,{maxZoom:19,attribution:attr,zIndex:200,...(h?{minNativeZoom:h.min,maxNativeZoom:h.max}: {})});const current=baseLayer;current.on('tileerror',()=>{if(current===baseLayer){failed=true;baseStatus.textContent='Certaines tuiles sont indisponibles ; vous pouvez choisir un autre fond ou la vue autonome.';}});current.on('load',()=>{if(current===baseLayer&&!failed)baseStatus.textContent='Fond cartographique chargé.';});current.addTo(lm);if(camera){lm.setView(camera.center,camera.zoom,{animate:false,reset:true});lastCamera=camera;}syncMarks();if(cadastreCheck)cadastreCheck.disabled=false;updateCadastre();updateCoordinates();}catch(e){if(serial!==switchSerial)return;schematic();baseSelect.value='schematic';baseStatus.textContent='Fond indisponible : la vue autonome reste utilisable.';}}
const norm=s=>s.normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').toLowerCase();
function setView(v){view=v;map.setAttribute('viewBox',v.join(' '));const k=v[2]/800;for(const p of pins){p.querySelector('circle').setAttribute('r',13*k);p.querySelector('circle').setAttribute('stroke-width',2*k);p.querySelector('text').setAttribute('font-size',12*k);}updateCoordinates();}
function zoom(f){const w=Math.min(800,Math.max(20,view[2]*f)),h=w*520/800;let x=view[0]+view[2]/2,y=view[1]+view[3]/2;const p=pins.find(p=>p.dataset.place===active);if(p){x=+p.dataset.x;y=+p.dataset.y}setView([x-w/2,y-h/2,w,h]);}
function choose(id,focus){const d=records.find(r=>r.id===id);if(!d)return;active=id;d.open=true;for(const p of pins){const yes=p.dataset.place===id;p.classList.toggle('is-selected',yes);p.setAttribute('aria-current',yes?'true':'false');}selected.replaceChildren();const strong=document.createElement('strong');strong.textContent=d.querySelector('summary').textContent;selected.append(strong);const a=document.createElement('a');a.href='#'+id;a.textContent=' — Lire la notice';a.addEventListener('click',()=>d.open=true);selected.append(a);syncMarks();if(lm&&baseName!=='schematic'){const p=pins.find(p=>p.dataset.place===id);if(p)lm.panInside(geo(p),{padding:[35,35]});}if(focus){d.scrollIntoView({block:'nearest'});d.querySelector('summary').focus({preventScroll:true});}}
function filter(){let n=0,m=0;for(const r of records){const yes=norm(r.dataset.label).includes(norm(q.value.trim()))&&(!kind.value||r.dataset.type===kind.value)&&(!loc.value||r.dataset.loc===loc.value);r.hidden=!yes;if(yes){n++;if(r.dataset.loc==='yes')m++;}const p=pins.find(p=>p.dataset.place===r.id);if(p)p.style.display=yes?'':'none';}count.textContent=n+' notices · '+m+' points visibles';if(active&&records.find(r=>r.id===active).hidden){active=null;selected.replaceChildren();pins.forEach(p=>{p.classList.remove('is-selected');p.setAttribute('aria-current','false')});}syncMarks();}
for(const p of pins)p.addEventListener('click',e=>{e.preventDefault();choose(p.dataset.place,false);});
for(const r of records)r.querySelector('summary').addEventListener('click',()=>{if(!r.open){choose(r.id,false);requestAnimationFrame(()=>r.open=true);}});
q.addEventListener('input',filter);kind.addEventListener('change',filter);loc.addEventListener('change',filter);
root.querySelector('[data-in]').addEventListener('click',()=>lm&&baseName!=='schematic'?lm.zoomIn():zoom(.5));root.querySelector('[data-out]').addEventListener('click',()=>lm&&baseName!=='schematic'?lm.zoomOut():zoom(2));root.querySelector('[data-reset]').addEventListener('click',()=>{setView([0,0,800,520]);fitAll();});root.querySelector('[data-focus]').addEventListener('click',()=>{const p=pins.find(p=>p.dataset.place===active);if(p){if(lm&&baseName!=='schematic')lm.setView(geo(p),18);else{setView([0,0,800,520]);zoom(.125);}}});
root.querySelector('[data-clear]').addEventListener('click',()=>{q.value=kind.value=loc.value='';filter();setView([0,0,800,520]);fitAll();});
for(const b of root.querySelectorAll('[data-js]'))b.hidden=false;
function hash(){const id=location.hash.slice(1);if(records.some(r=>r.id===id)){q.value=kind.value=loc.value='';filter();choose(id,true);}}
window.addEventListener('hashchange',hash);if(copyCenter)copyCenter.addEventListener('click',copyCoordinates);updateCoordinates();filter();hash();if(baseSelect){baseSelect.addEventListener('change',switchBase);if(cadastreCheck)cadastreCheck.addEventListener('change',()=>updateCadastre(true));if(parcelFade)parcelFade.addEventListener('input',updateParcelOpacity);if(fade)fade.addEventListener('input',updateFade);switchBase();}
})();
</script>"""

def render(raw, cfg, places, chronology, reader, working, book, route_map):
    require(cfg.get('schema')=='living-book.atlas-projection/v1' and cfg.get('visibility')=='public','Atlas projection must be explicitly public')
    require(places.get('status')=='working' and chronology.get('status')=='working','Expected working atlas data')
    basemap=cfg.get('basemap')
    base_controls='';layer_controls=''
    if basemap is not None:
        choices={'ign-plan':'Plan IGN','ign-ortho':'Photographies aériennes IGN','osm':'OpenStreetMap','ign-terrier-v1':'Plan Terrier (1770–1795) · V1','ign-terrier-v2':'Plan Terrier (1770–1795) · V2, archives militaires','ign-etatmajor':'État-major (1820–1866)','ign-scan50':'Carte IGN (1950)','ign-ortho-historique':'Photographies aériennes (1950–1965)'}
        require(isinstance(basemap,dict) and set(basemap)=={'default','layers','cadastre'},'Invalid basemap declaration')
        layers=basemap['layers']; default=basemap['default']
        require(isinstance(layers,list) and layers and all(x in choices for x in layers) and len(layers)==len(set(layers)) and default in ['schematic',*layers] and type(basemap['cadastre']) is bool,'Invalid basemap layers')
        opts=''.join(f'<option value="{x}"'+(' selected' if x==default else '')+'>'+esc(choices.get(x,'Vue autonome'))+'</option>' for x in ['schematic',*layers])
        cadastral='<label><input type="checkbox" data-cadastre disabled> Cadastre actuel (superposition)</label>' if basemap['cadastre'] else ''
        parcel_controls='<div data-parcel-controls hidden><label>Opacité du cadastre : <output data-parcel-value>90 %</output><input data-parcel-opacity type="range" min="0" max="100" step="5" value="90" aria-label="Opacité du cadastre"></label><p class="lbf-atlas-hint" data-parcel-status aria-live="polite"></p></div>' if basemap['cadastre'] else ''
        compare='<div data-history-controls hidden><label>Opacité du fond historique : <output data-history-value>100 %</output><input data-history-opacity type="range" min="0" max="100" step="5" value="100" aria-label="Opacité du fond historique"></label><p class="lbf-atlas-hint">0 % : fond actuel ; 100 % : fond ancien. Les dates désignent les collections, pas nécessairement la date exacte du document local.</p>'+('<p class="lbf-atlas-hint">Pour le Terrier, la <a href="https://draaf.corse.agriculture.gouv.fr/le-plan-terrier-geo-reference-disponible-a648.html">DRAAF</a> signale des décalages de 50 à 100 m selon les secteurs ; le recalage local reste à vérifier.</p>' if any(x in layers for x in ('ign-terrier-v1','ign-terrier-v2')) else '')+'</div>' if any(x in layers for x in ('ign-terrier-v1','ign-terrier-v2','ign-etatmajor','ign-scan50','ign-ortho-historique')) else ''
        base_controls='<div class="atlas-base-controls" data-js hidden><label>Fond de carte <select data-base>'+opts+'</select></label>'+cadastral+'</div><div data-leaflet role="region" aria-label="Carte interactive avec fond géographique" hidden></div>'
        layer_controls=parcel_controls+compare+'<p class="lbf-atlas-hint" data-base-status aria-live="polite"></p>'
    sources=chronology['sources']; events={e['id']:e for e in chronology['events']}
    require(len(events)==len(chronology['events']),'Duplicate atlas event')
    rows=places['places']; require(0<len(rows)<=2000,'Unexpected atlas size')
    ids=set(); points=[]; records=[]
    # Stable anchors derive from the same exact path as the verified Factory.
    chapter_links={}
    for ch in working.get('sources',[]):
        path=ch['path']; key='source-'+sha(('projects/'+book+'/'+path).encode())[:12]
        match=re.search(r'<span id="'+key+r'"></span>[\s\S]*?<h2>([\s\S]*?)</h2>',reader)
        if match:
            from html import unescape
            chapter_links[path]=(key,unescape(re.sub('<[^>]*>','',match[1])))
    def refs(keys):
        require(isinstance(keys,list),'Invalid atlas source links')
        return ''.join('<li><a href="'+esc(safe_url(sources[k]['url']))+'">'+esc(text(sources[k]['label']))+'</a></li>' for k in dict.fromkeys(keys))
    for p in rows:
        ident=text(p['id']); require(ident not in ids and re.fullmatch(r'[a-zA-Z0-9:_-]+',ident),'Invalid or duplicate place id');ids.add(ident)
        anchor='atlas-'+ident.replace(':','-'); name=text(p['name']); typ=text(p['type']);g=p.get('geometry')
        if g is not None:
            require(g.get('type')=='Point' and len(g.get('coordinates',[]))==2,'Only sourced WGS84 points admitted')
            lon,lat=g['coordinates'];require(all(type(v) in (float,int) and math.isfinite(v) for v in (lon,lat)) and -180<=lon<=180 and -85<=lat<=85,'Invalid WGS84 point')
            prov=p.get('geometry_provenance',{});require(prov.get('source') in sources and prov.get('observed_at'),'Missing point provenance')
            points.append((anchor,name,lon,lat,prov.get('precision')=='representative-area',prov.get('precision')=='hypothesis'))
        records.append((p,anchor,name,typ,g))
    # Keep cartography distinct from textual-only and hypothetical records.
    require(len({x[1] for x in records})==len(records),'Colliding atlas anchors')
    require(points,'No sourced atlas points')
    center=sum(p[3] for p in points)/len(points);c=math.cos(math.radians(center))
    xs=[p[2]*c for p in points];ys=[p[3] for p in points]
    scale=min(690/max(max(xs)-min(xs),.0005),410/max(max(ys)-min(ys),.0005))
    cx=(min(xs)+max(xs))/2;cy=(min(ys)+max(ys))/2
    labels={a:i+1 for i,(a,*_) in enumerate(points)}
    pins=[]
    for a,n,lon,lat,approx,hyp in points:
        x=400+(lon*c-cx)*scale;y=260-(lat-cy)*scale
        pins.append(f'<a href="#{esc(a)}" data-place="{esc(a)}" data-x="{x:.4f}" data-y="{y:.4f}" data-lat="{lat}" data-lon="{lon}" data-approx="{"yes" if approx else "no"}" data-hypothesis="{"yes" if hyp else "no"}" aria-label="{esc(n)}"><title>{esc(n)}</title><circle cx="{x:.4f}" cy="{y:.4f}" r="13"/><text x="{x:.4f}" y="{y:.4f}" font-size="12">{labels[a]}</text></a>')
    detail=[]
    chrono_route=route_map[cfg['chronology_page']]
    for p,a,n,t,g in records:
        status=('point '+str(labels[a])+(' · hypothèse personnelle, non attestée' if p.get('geometry_provenance',{}).get('precision')=='hypothesis' else ' · repère approximatif' if p.get('geometry_provenance',{}).get('precision')=='representative-area' else '')) if g else 'non localisé'
        items=[]
        if g:
            lon,lat=g['coordinates'];pr=p['geometry_provenance'];src=sources[pr['source']]
            items.append(f'<p>Repère WGS84 : {lat:.6f}, {lon:.6f}. <a href="{esc(safe_url(src["url"]))}">{esc(src["label"])}</a> · {esc(pr["observed_at"])}. <a href="https://www.openstreetmap.org/?mlat={lat:.7f}&amp;mlon={lon:.7f}#map=18/{lat:.7f}/{lon:.7f}">Voir sur le fond de carte OpenStreetMap</a>.</p>')
            if pr.get('role'):items.append('<p>Nature du repère : '+esc(pr['role'])+'.</p>')
            if pr.get('coordinate_method'):items.append('<p>Méthode : '+esc(pr['coordinate_method'])+'.</p>')
            if pr.get('license')=='ODbL-1.0':items.append('<p>Données : © <a href="https://www.openstreetmap.org/copyright">OpenStreetMap contributors</a>, ODbL 1.0.</p>')
        else: items.append('<p>Localisation non qualifiée dans cet atlas ; aucun point affiché.</p>')
        if p.get('protection'):
            pr=p['protection'];items.append('<p>Protection : '+esc(pr['status'])+' · '+esc(pr['date'])+'.</p>')
        for k in ('note','notes'):
            if p.get(k):items.append('<p>'+esc(p[k])+'</p>')
        ev=[]
        for k in p.get('events',[]):
            e=events[k];ev.append('<li><strong>'+esc(e['start']+(' – '+e['end'] if e.get('end') else ''))+'</strong> · '+esc(e['label'])+'</li>')
        if ev:items.append('<h4>Repères chronologiques</h4><ul>'+''.join(ev)+'</ul><p><a href="'+esc(chrono_route)+'">Lire la chronologie complète</a></p>')
        links=[]
        for path in dict.fromkeys(p.get('manuscript_chapters',[])):
            if path in chapter_links:
                anchor,title=chapter_links[path];links.append('<li><a href="/book.html#'+anchor+'">'+esc(title)+'</a></li>')
        if links:items.append('<h4>Dans le livre</h4><ul>'+''.join(links)+'</ul>')
        related=p.get('related_links',[])
        require(isinstance(related,list),'Invalid atlas related links')
        if related:
            items.append('<h4>Découvrir aussi</h4><ul>'+''.join('<li><a href="'+esc(safe_url(x['url']))+'">'+esc(text(x['label']))+'</a></li>' for x in related)+'</ul>')
        if p.get('sources'):items.append('<h4>Sources de la notice</h4><ul>'+refs(p['sources'])+'</ul>')
        detail.append(f'<details id="{esc(a)}" data-place="" data-label="{esc(n+" "+t)}" data-type="{esc(t)}" data-loc="{"yes" if g else "no"}"><summary>{esc(n)} <span class="atlas-tag">· {esc(status)}</span></summary>'+''.join(items)+'</details>')
    options=''.join('<option>'+esc(t)+'</option>' for t in sorted({r[3] for r in records}))
    grid=''.join(f'<path d="M{x} 0V520" stroke="#cbd8cc" stroke-width="1"/>' for x in range(0,801,100))+''.join(f'<path d="M0 {y}H800" stroke="#cbd8cc" stroke-width="1"/>' for y in range(0,521,100))
    osm_credit='yes' if any(p.get('geometry_provenance',{}).get('license')=='ODbL-1.0' for p in rows) else 'no'
    merimee_credit='yes' if any(p.get('geometry_provenance',{}).get('source')=='merimee-open-data' for p in rows) else 'no'
    section=f"""<section class="lbf-atlas" data-lbf-atlas data-osm="{osm_credit}" data-merimee="{merimee_credit}" aria-labelledby="atlas-interactive-title"><h2 id="atlas-interactive-title">Explorer les lieux</h2><p>{len(rows)} notices documentaires · {len(points)} repères cartographiques. La carte distingue les repères documentaires et les points candidats hypothétiques ; les lieux sans coordonnées restent dans le catalogue.</p>
<div class="lbf-atlas-controls" data-js hidden><label>Rechercher<input data-search type="search" placeholder="Nom, type de lieu"></label><label>Nature<select data-type><option value="">Toutes</option>{options}</select></label><label>Localisation<select data-location><option value="">Toutes les notices</option><option value="yes">Repères cartographiques</option><option value="no">Non localisés</option></select></label></div>
<p class="lbf-atlas-hint" data-count aria-live="polite">{len(rows)} notices · {len(points)} points visibles</p>
{base_controls}
<svg data-schematic data-proj-cx="{cx}" data-proj-cy="{cy}" data-proj-scale="{scale}" data-proj-cos="{c}" viewBox="0 0 800 520" aria-label="Carte des positions documentées, nord en haut" role="group"><title>Carte des positions documentées</title>{grid}<path d="M35 64V22L28 36M35 22L42 36" stroke="#345342" stroke-width="2" fill="none"/><text x="35" y="82" text-anchor="middle" fill="#345342" font-size="14">N</text>{''.join(pins)}</svg>
<div class="atlas-coordinates" data-js hidden><label for="atlas-center-coordinates">Centre (WGS84)</label><input id="atlas-center-coordinates" data-center-coordinates type="text" readonly aria-label="Latitude, longitude du centre de la carte" value="{cy:.6f}, {cx/c:.6f}"><button type="button" data-copy-center title="Copier les coordonnées" aria-label="Copier les coordonnées du centre"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="8" y="8" width="12" height="12" rx="2"/><path d="M16 8V6a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v8a2 2 0 0 0 2 2h2"/></svg></button><span class="atlas-copy-status" data-copy-status role="status"></span></div>
{layer_controls}
<div class="lbf-atlas-tools" data-js hidden><button type="button" data-in>Zoom +</button><button type="button" data-out>Zoom −</button><button type="button" data-focus>Zoom sur le lieu</button><button type="button" data-reset>Vue générale</button><button type="button" data-clear>Effacer les filtres</button></div>
<p class="lbf-atlas-hint">La vue autonome représente les positions WGS84 sans fond de rues. Les fonds contemporains et historiques sont distingués ; un marqueur ne prouve pas la présence du lieu à la date du fond. Les repères approximatifs sont évidés ; les hypothèses non attestées sont en violet pointillé. Les numéros correspondent aux notices.</p><div class="atlas-selected" data-selected aria-live="polite"></div><h3>Catalogue des lieux</h3><noscript><p>La carte et les notices restent consultables ; activez JavaScript pour les filtres et le zoom.</p></noscript><div class="atlas-catalog">{''.join(detail)}</div></section>"""
    s=raw.decode();require('data-lbf-atlas' not in s and s.count('</h1>')==1 and s.count('</body>')==1,'Unexpected atlas resource layout')
    s=s.replace('</h1>','</h1>'+section,1).replace('</body>',JS+'</body>',1)
    pos=re.search(r'</head\s*>|<body\b',s,re.I);require(pos is not None,'Missing atlas head')
    return (s[:pos.start()]+STYLE+s[pos.start():]).encode(),{'places':len(rows),'points':len(points),'chapter_links':sum('/book.html#' in x for x in detail)}
