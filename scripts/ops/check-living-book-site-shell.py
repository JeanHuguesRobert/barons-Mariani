#!/usr/bin/env python3
"""Contract tests for the opt-in common public navigation."""
import importlib.util
from pathlib import Path
import re
spec=importlib.util.spec_from_file_location('shell',Path(__file__).with_name('living-book-site-shell.py'))
s=importlib.util.module_from_spec(spec);spec.loader.exec_module(s)
inventory={n:{} for n in ('index.html','book.html','book.pdf','book.epub','ressources/index.html','ressources/revue.html','ressources/atlas.html','contribuer.html','mentions.html','tract/index.html','editions/n1/book.html')}
host='book.example'
base={'name':'Livre & mémoire','canonical_base':'https://'+host,'navigation':[s.item('Atlas','ressources/atlas.html')],'footer':{'text':'Éditeur & licence','links':[s.item('Corpus','https://corpus.example/')]}}
assert s.model(base,inventory,host) is None
cfg={**base,'site_shell':{}}
m=s.model(cfg,inventory,host)
assert len(m['primary'])==4
assert not any(x[2]=='guide.html' for _,xs in m['groups'] for x in xs)
raw=b'<!doctype html><html><meta charset="utf-8"><body><nav aria-label="Navigation"><a href="/">Old</a></nav><main><p>Exact body</p></main><footer><p>Local credit</p></footer></body></html>'
out=s.render(raw,'ressources/atlas.html',m).decode()
assert '<main><p>Exact body</p></main>' in out and 'Local credit' in out
assert 'href="/ressources/atlas.html" aria-current="page"' in out
assert 'href="/book.pdf"' in out and 'href="https://corpus.example/"' in out
assert 'Livre &amp; mémoire' in out and 'Éditeur &amp; licence' in out
assert out.count('class="lbf-primary-nav"')==1 and out.count('class="lbf-site-footer"')==1
assert s.render(raw,'ressources/atlas.html',m).decode()==out
custom={**base,'site_shell':{'keep_original_footer':False,'primary':[s.item('Accueil','/')],'groups':[{'title':'Lire','links':[s.item('A4','book.pdf'),s.item('Revue','ressources/revue.html')]}],'exclude_pages':['mentions.html']}}
m=s.model(custom,inventory,host)
assert m['exclude']=={'mentions.html'}
out=s.render(raw,'index.html',m).decode()
assert 'Local credit' not in out and 'href="/" aria-current="page"' in out
def reject(fn,expected):
    try:fn()
    except ValueError as ex:assert expected in str(ex),str(ex)
    else:raise AssertionError(expected)
reject(lambda:s.model({**base,'site_shell':{'primary':[s.item('Broken','missing.html')]}},inventory,host),'missing from release')
reject(lambda:s.model({**base,'site_shell':{'primary':[s.item('Unsafe','javascript:alert(1)')]}},inventory,host),'Unsafe')
reject(lambda:s.model({**base,'site_shell':{'groups':[{'title':'A','links':[s.item('Home','/') ]},{'title':'B','links':[s.item('Home','index.html')]}]}},inventory,host),'Duplicate footer')
reject(lambda:s.render(raw.replace(b'</nav>',b'</nav><nav aria-label="Navigation">x</nav>'),'index.html',m),'one identifiable')
reject(lambda:s.render(out.encode(),'index.html',m),'already composed')
print('LIVING_BOOK_SITE_SHELL_TEST_PASS')
