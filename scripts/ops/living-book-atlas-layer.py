"""Public, opt-in atlas projection. No network, tiles, or inferred coordinates."""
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
.lbf-atlas-controls{display:flex;flex-wrap:wrap;gap:.65rem;align-items:end}.lbf-atlas-controls label{flex:1 1 11rem}.lbf-atlas-controls input,.lbf-atlas-controls select{display:block;width:100%}.lbf-atlas svg{display:block;width:100%;height:auto;background:#edf2eb;border:1px solid #b5c2b0;border-radius:8px;touch-action:pan-y}.lbf-atlas svg a circle{fill:#205744;stroke:white;stroke-width:2}.lbf-atlas svg a text{fill:white;font-weight:700;text-anchor:middle;dominant-baseline:central;pointer-events:none}.lbf-atlas svg a.is-selected circle,.lbf-atlas svg a:focus circle{fill:#9d4c16;stroke:#542200}.lbf-atlas svg a{cursor:pointer}
.lbf-atlas-tools{display:flex;flex-wrap:wrap;gap:.4rem;margin:.5rem 0}.lbf-atlas-hint{font-size:.87rem;color:#47594e}.lbf-atlas details{border-top:1px solid #dedfd8;padding:.5rem 0;scroll-margin-top:1rem}.lbf-atlas summary{cursor:pointer;font-weight:600}.lbf-atlas .atlas-tag{font-size:.78rem;color:#43594c;font-weight:400}.lbf-atlas details ul{padding-left:1.3rem}.lbf-atlas [hidden]{display:none!important}.lbf-atlas .atlas-selected{padding:.5rem .7rem;border-left:3px solid #9d4c16;background:#f9f2e8}.lbf-atlas .atlas-selected:empty{display:none}.lbf-atlas .atlas-catalog{max-height:34rem;overflow:auto;overscroll-behavior:contain}.lbf-atlas noscript+.atlas-catalog{max-height:none}
@media print{.lbf-atlas{break-inside:avoid}.lbf-atlas-controls,.lbf-atlas-tools,.lbf-atlas-catalog,.atlas-selected{display:none!important}}
</style>"""
JS="""<script id="lbf-atlas-js">
(()=>{const root=document.querySelector('[data-lbf-atlas]');if(!root)return;
const map=root.querySelector('svg'),records=[...root.querySelectorAll('details[data-place]')],pins=[...map.querySelectorAll('a[data-place]')],q=root.querySelector('[data-search]'),kind=root.querySelector('[data-type]'),loc=root.querySelector('[data-location]'),count=root.querySelector('[data-count]'),selected=root.querySelector('[data-selected]');let active=null,view=[0,0,800,520];
const norm=s=>s.normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').toLowerCase();
function setView(v){view=v;map.setAttribute('viewBox',v.join(' '));const k=v[2]/800;for(const p of pins){p.querySelector('circle').setAttribute('r',13*k);p.querySelector('circle').setAttribute('stroke-width',2*k);p.querySelector('text').setAttribute('font-size',12*k);}}
function zoom(f){const w=Math.min(800,Math.max(20,view[2]*f)),h=w*520/800;let x=view[0]+view[2]/2,y=view[1]+view[3]/2;const p=pins.find(p=>p.dataset.place===active);if(p){x=+p.dataset.x;y=+p.dataset.y}setView([x-w/2,y-h/2,w,h]);}
function choose(id,focus){const d=records.find(r=>r.id===id);if(!d)return;active=id;d.open=true;for(const p of pins){const yes=p.dataset.place===id;p.classList.toggle('is-selected',yes);p.setAttribute('aria-current',yes?'true':'false');}selected.replaceChildren();const strong=document.createElement('strong');strong.textContent=d.querySelector('summary').textContent;selected.append(strong);const a=document.createElement('a');a.href='#'+id;a.textContent=' — Lire la notice';a.addEventListener('click',()=>d.open=true);selected.append(a);if(focus){d.scrollIntoView({block:'nearest'});d.querySelector('summary').focus({preventScroll:true});}}
function filter(){let n=0,m=0;for(const r of records){const yes=norm(r.dataset.label).includes(norm(q.value.trim()))&&(!kind.value||r.dataset.type===kind.value)&&(!loc.value||r.dataset.loc===loc.value);r.hidden=!yes;if(yes){n++;if(r.dataset.loc==='yes')m++;}const p=pins.find(p=>p.dataset.place===r.id);if(p)p.style.display=yes?'':'none';}count.textContent=n+' notices · '+m+' points visibles';if(active&&records.find(r=>r.id===active).hidden){active=null;selected.replaceChildren();pins.forEach(p=>{p.classList.remove('is-selected');p.setAttribute('aria-current','false')});}}
for(const p of pins)p.addEventListener('click',e=>{e.preventDefault();choose(p.dataset.place,false);});
for(const r of records)r.querySelector('summary').addEventListener('click',()=>{if(!r.open){choose(r.id,false);requestAnimationFrame(()=>r.open=true);}});
q.addEventListener('input',filter);kind.addEventListener('change',filter);loc.addEventListener('change',filter);
root.querySelector('[data-in]').addEventListener('click',()=>zoom(.5));root.querySelector('[data-out]').addEventListener('click',()=>zoom(2));root.querySelector('[data-reset]').addEventListener('click',()=>setView([0,0,800,520]));root.querySelector('[data-focus]').addEventListener('click',()=>{if(active&&pins.some(p=>p.dataset.place===active)){setView([0,0,800,520]);zoom(.125);}});
root.querySelector('[data-clear]').addEventListener('click',()=>{q.value=kind.value=loc.value='';filter();setView([0,0,800,520]);});
for(const b of root.querySelectorAll('[data-js]'))b.hidden=false;
function hash(){const id=location.hash.slice(1);if(records.some(r=>r.id===id)){q.value=kind.value=loc.value='';filter();choose(id,true);}}
window.addEventListener('hashchange',hash);filter();hash();
})();
</script>"""

def render(raw, cfg, places, chronology, reader, working, book, route_map):
    require(cfg.get('schema')=='living-book.atlas-projection/v1' and cfg.get('visibility')=='public','Atlas projection must be explicitly public')
    require(places.get('status')=='working' and chronology.get('status')=='working','Expected working atlas data')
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
            points.append((anchor,name,lon,lat))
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
    for a,n,lon,lat in points:
        x=400+(lon*c-cx)*scale;y=260-(lat-cy)*scale
        pins.append(f'<a href="#{esc(a)}" data-place="{esc(a)}" data-x="{x:.4f}" data-y="{y:.4f}" aria-label="{esc(n)}"><title>{esc(n)}</title><circle cx="{x:.4f}" cy="{y:.4f}" r="13"/><text x="{x:.4f}" y="{y:.4f}" font-size="12">{labels[a]}</text></a>')
    detail=[]
    chrono_route=route_map[cfg['chronology_page']]
    for p,a,n,t,g in records:
        status='point '+str(labels[a]) if g else 'non localisé'
        items=[]
        if g:
            lon,lat=g['coordinates'];pr=p['geometry_provenance'];src=sources[pr['source']]
            items.append(f'<p>Repère WGS84 : {lat:.6f}, {lon:.6f}. <a href="{esc(safe_url(src["url"]))}">{esc(src["label"])}</a> · {esc(pr["observed_at"])}. <a href="https://www.openstreetmap.org/?mlat={lat:.7f}&amp;mlon={lon:.7f}#map=18/{lat:.7f}/{lon:.7f}">Voir sur le fond de carte OpenStreetMap</a>.</p>')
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
        if p.get('sources'):items.append('<h4>Sources de la notice</h4><ul>'+refs(p['sources'])+'</ul>')
        detail.append(f'<details id="{esc(a)}" data-place="" data-label="{esc(n+" "+t)}" data-type="{esc(t)}" data-loc="{"yes" if g else "no"}"><summary>{esc(n)} <span class="atlas-tag">· {esc(status)}</span></summary>'+''.join(items)+'</details>')
    options=''.join('<option>'+esc(t)+'</option>' for t in sorted({r[3] for r in records}))
    grid=''.join(f'<path d="M{x} 0V520" stroke="#cbd8cc" stroke-width="1"/>' for x in range(0,801,100))+''.join(f'<path d="M0 {y}H800" stroke="#cbd8cc" stroke-width="1"/>' for y in range(0,521,100))
    section=f"""<section class="lbf-atlas" data-lbf-atlas aria-labelledby="atlas-interactive-title"><h2 id="atlas-interactive-title">Explorer les lieux</h2><p>{len(rows)} notices documentaires · {len(points)} points sourcés. La carte ne représente que les lieux géolocalisés ; les autres restent dans le catalogue.</p>
<div class="lbf-atlas-controls" data-js hidden><label>Rechercher<input data-search type="search" placeholder="Nom, type de lieu"></label><label>Nature<select data-type><option value="">Toutes</option>{options}</select></label><label>Localisation<select data-location><option value="">Toutes les notices</option><option value="yes">Points sourcés</option><option value="no">Non localisés</option></select></label></div>
<p class="lbf-atlas-hint" data-count aria-live="polite">{len(rows)} notices · {len(points)} points visibles</p>
<svg viewBox="0 0 800 520" aria-label="Carte des positions documentées, nord en haut" role="group"><title>Carte des positions documentées</title>{grid}<path d="M35 64V22L28 36M35 22L42 36" stroke="#345342" stroke-width="2" fill="none"/><text x="35" y="82" text-anchor="middle" fill="#345342" font-size="14">N</text>{''.join(pins)}</svg>
<div class="lbf-atlas-tools" data-js hidden><button type="button" data-in>Zoom +</button><button type="button" data-out>Zoom −</button><button type="button" data-focus>Zoom sur le lieu</button><button type="button" data-reset>Vue générale</button><button type="button" data-clear>Effacer les filtres</button></div>
<p class="lbf-atlas-hint">Carte relative des positions WGS84, sans fond de rues ni limites cadastrales ; chaque notice localisée propose un lien vers OpenStreetMap. Les numéros correspondent aux notices.</p><div class="atlas-selected" data-selected aria-live="polite"></div><h3>Catalogue des lieux</h3><noscript><p>La carte et les notices restent consultables ; activez JavaScript pour les filtres et le zoom.</p></noscript><div class="atlas-catalog">{''.join(detail)}</div></section>"""
    s=raw.decode();require('data-lbf-atlas' not in s and s.count('</h1>')==1 and s.count('</body>')==1,'Unexpected atlas resource layout')
    s=s.replace('</h1>','</h1>'+section,1).replace('</body>',JS+'</body>',1)
    pos=re.search(r'</head\s*>|<body\b',s,re.I);require(pos is not None,'Missing atlas head')
    return (s[:pos.start()]+STYLE+s[pos.start():]).encode(),{'places':len(rows),'points':len(points),'chapter_links':sum('/book.html#' in x for x in detail)}
