"""Common, opt-in navigation for composed public working HTML.

The reader/resource/tract builders keep their own receipts. This presentation
layer runs after their verification, records its input and output digests, and
never modifies a frozen edition or the checksummed tract namespace.
"""
from html import escape
import re
from urllib.parse import urlsplit

NAV = re.compile(r'<nav\b[^>]*\baria-label="(?:Navigation principale|Navigation)"[^>]*>[\s\S]*?</nav>', re.I)
FOOT = re.compile(r'<footer\b[^>]*>([\s\S]*?)</footer>', re.I)
STYLE = """<style id="lbf-site-shell-css">
.lbf-primary-nav{display:flex;flex-wrap:wrap;gap:.3rem .85rem;align-items:center;font: .94rem/1.5 system-ui,sans-serif}
header.site .lbf-primary-nav a,.lbf-primary-nav a{margin:0;padding:.28rem .15rem;text-decoration:underline;text-underline-offset:.2em;color:inherit}
.lbf-primary-nav a[aria-current=page]{font-weight:700;text-decoration-thickness:2px}
.lbf-site-footer{margin:3rem auto 0;padding:1.2rem clamp(.8rem,3vw,2rem);border-top:1px solid #bbb;text-align:left;font:.9rem/1.5 system-ui,sans-serif;overflow-wrap:anywhere;box-sizing:border-box;max-width:100%}
.lbf-site-footer .lbf-footer-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,11rem),1fr));gap:1rem}
.lbf-site-footer section{min-width:0}.lbf-site-footer h2{font:600 .94rem/1.4 system-ui,sans-serif;margin:0 0 .4rem;border:0;color:inherit}
.lbf-site-footer ul{padding:0;margin:0;list-style:none}.lbf-site-footer li{margin:.25rem 0}.lbf-site-footer a{text-decoration:underline;color:inherit}.lbf-site-footer p{margin:.5rem 0}
.lbf-site-footer .lbf-credit{border-top:1px solid #bbb;padding-top:.7rem;font-size:.85rem}
.lbf-site-footer a:focus-visible,.lbf-primary-nav a:focus-visible{outline:2px solid currentColor;outline-offset:3px}
@media print{.lbf-primary-nav,.lbf-site-footer{display:none!important}}
</style>"""

def route(href, inventory, host):
    """Normalize book-local targets to root-relative URLs, fail if not built."""
    if not isinstance(href,str) or not href or any(c in href for c in ('\\','\r','\n')):
        raise ValueError('Invalid shell link')
    u=urlsplit(href)
    if u.scheme or u.netloc:
        if u.scheme!='https' or not u.netloc or u.username or u.password:
            raise ValueError('Unsafe external shell link: '+href)
        if u.netloc!=host:
            return href,None
    if u.query or u.fragment:
        raise ValueError('Local shell links must name a page or file: '+href)
    name=u.path.lstrip('/')
    if not name or name.endswith('/'):name+='index.html'
    if not re.fullmatch(r'(?:[a-zA-Z0-9_-]+/)*[a-zA-Z0-9_-]+\.[a-zA-Z0-9]+',name) or name not in inventory:
        raise ValueError('Shell target missing from release: '+href)
    return ('/' if name=='index.html' else '/'+name),name

def links(items, inventory, host, optional=False):
    if not isinstance(items,list):raise ValueError('Expected shell links list')
    seen=set(); result=[]
    for item in items:
        if not isinstance(item,dict) or set(item)!={'label','href'} or not isinstance(item['label'],str) or not item['label'].strip():
            raise ValueError('Invalid shell link declaration')
        try:href,page=route(item['href'],inventory,host)
        except ValueError as ex:
            if optional and str(ex).startswith('Shell target missing from release:'):continue
            raise
        if href in seen:raise ValueError('Duplicate shell destination: '+href)
        seen.add(href);result.append((item['label'],href,page))
    return result

def item(label,href):return {'label':label,'href':href}

def defaults(inventory):
    return [
        ('Lire',[item('Accueil','index.html'),item('Le livre','book.html'),item('PDF','book.pdf'),item('EPUB','book.epub'),item('Éditions et papier','parution/index.html'),item('Magazine','magazine/index.html')]),
        ('Explorer',[item('Ressources documentaires','ressources/index.html'),item('Avec votre IA','assistants.html'),item('Guide','guide.html')]),
        ('Participer',[item('Contribuer','contribuer.html'),item('Campagnes et missions','campaigns.html'),item('Tract Vivant','tract/index.html')]),
        ('Comprendre le projet',[item('Revue et transparence','ressources/revue.html'),item('Mentions et responsabilité éditoriale','mentions.html')])
    ]

def model(cfg,inventory,host):
    opt=cfg.get('site_shell')
    if opt is None:return None
    if not isinstance(opt,dict) or set(opt)-{'primary','groups','keep_original_footer','exclude_pages'}:
        raise ValueError('Invalid site_shell directives')
    if cfg.get('canonical_base')!='https://'+host or not isinstance(cfg.get('name'),str):
        raise ValueError('Site shell identity mismatch')
    if type(opt.get('keep_original_footer',True)) is not bool:raise ValueError('Invalid footer retention directive')
    declared=links(cfg.get('navigation',[]),inventory,host)
    footer=cfg.get('footer',{})
    if not isinstance(footer,dict) or not isinstance(footer.get('text',''),str):raise ValueError('Invalid footer identity')
    more=links(footer.get('links',[]),inventory,host)
    community=cfg.get('community',{})
    if community.get('enabled'):
        more+=links([item(community.get('label','Communauté'),community['url'])],inventory,host)
    primary=links(opt['primary'],inventory,host) if 'primary' in opt else links(
        [item('Accueil','index.html'),item('Livre','book.html'),item('Ressources','ressources/index.html'),item('Magazine','magazine/index.html'),item('Contribuer','contribuer.html')],inventory,host,optional=True)
    if not primary:raise ValueError('Empty primary navigation')
    if 'groups' in opt:
        groups=[]
        for g in opt['groups']:
            if not isinstance(g,dict) or set(g)!={'title','links'} or not isinstance(g['title'],str) or not g['title'].strip():raise ValueError('Invalid footer group')
            groups.append((g['title'],links(g['links'],inventory,host)))
    else:
        groups=[(title,links(values,inventory,host,optional=True)) for title,values in defaults(inventory)]
    used=set()
    for title,values in groups:
        for _,href,_ in values:
            if href in used:raise ValueError('Duplicate footer destination: '+href)
            used.add(href)
    extra=[]
    for x in declared+more+primary:
        if x[1] not in used:extra.append(x);used.add(x[1])
    if extra:groups.append(('Autres liens',extra))
    exclude=opt.get('exclude_pages',[])
    if not isinstance(exclude,list) or not all(isinstance(n,str) and n in inventory and n.endswith('.html') for n in exclude) or len(exclude)!=len(set(exclude)):
        raise ValueError('Invalid excluded shell page')
    return {'name':cfg['name'],'tagline':footer.get('text',''),'primary':primary,'groups':groups,'keep':opt.get('keep_original_footer',True),'exclude':set(exclude)}

def render(data,page,m):
    text=data.decode('utf-8')
    if 'id="lbf-site-shell-css"' in text:raise ValueError('Shell input already composed')
    def anchor(x):
        label,href,target=x
        active=' aria-current="page"' if target==page else ''
        return f'<a href="{escape(href,quote=True)}"{active}>{escape(label)}</a>'
    nav='<nav class="lbf-primary-nav" aria-label="Navigation principale">'+''.join(map(anchor,m['primary']))+'</nav>'
    text,n=NAV.subn(lambda _:nav,text)
    if n!=1:raise ValueError('Expected one identifiable primary navigation: '+page)
    groups=''.join('<section><h2>'+escape(title)+'</h2><ul>'+''.join('<li>'+anchor(x)+'</li>' for x in values)+'</ul></section>' for title,values in m['groups'] if values)
    def footer(match):
        extra='<div class="lbf-original-credit">'+match[1]+'</div>' if m['keep'] else ''
        return '<footer class="lbf-site-footer" aria-label="Navigation et informations du livre"><div class="lbf-footer-grid">'+groups+'</div><p class="lbf-credit"><strong>'+escape(m['name'])+'</strong> · '+escape(m['tagline'])+'</p>'+extra+'</footer>'
    text,n=FOOT.subn(footer,text)
    if n!=1:raise ValueError('Expected one footer: '+page)
    # Resource pages have an implicit head; insert before body in that case.
    where=re.search(r'</head\s*>|<body\b',text,re.I)
    if not where:raise ValueError('No document head or body: '+page)
    return (text[:where.start()]+STYLE+text[where.start():]).encode('utf-8')
