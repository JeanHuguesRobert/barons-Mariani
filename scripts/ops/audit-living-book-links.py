#!/usr/bin/env python3
"""Deterministic bounded live audit; JSON output for CI and agents."""
import argparse
import ast
import concurrent.futures as cf
import json
from collections import defaultdict
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit, urldefrag
from urllib.request import Request, urlopen
from urllib.error import HTTPError

class Anchors(HTMLParser):
    def __init__(self):
        super().__init__(); self.links = []
    def handle_starttag(self, tag, attrs):
        if tag == 'a': self.links.extend(v for k, v in attrs if k == 'href' and v)

def fetch(url):
    try:
        with urlopen(Request(url, headers={'User-Agent':'Cogentia-Link-Audit/1'}), timeout=10) as r:
            return r.status, r.geturl(), r.read(4000000) if 'html' in r.headers.get('Content-Type','') else b''
    except HTTPError as e: return e.code, url, b''
    except Exception as e: return str(e), url, b''

def audit(item, depth, limit):
    book, (_, host) = item; root = 'https://' + host + '/'
    pending = {root}; seen = {}; targets = defaultdict(set); candidates = set()
    with cf.ThreadPoolExecutor(max_workers=8) as pool:
        for _ in range(depth):
            batch = sorted(pending - seen.keys())[:max(0, limit-len(seen))]
            if not batch: break
            for url, (status, final, body) in zip(batch, pool.map(fetch, batch)):
                seen[url] = status
                if urlsplit(final).netloc != host: continue
                parser = Anchors(); parser.feed(body.decode(errors='replace'))
                for href in parser.links:
                    dest = urldefrag(urljoin(final, href))[0]; q = urlsplit(dest)
                    if q.netloc == 'github.com' and q.path.startswith('/JeanHuguesRobert/') and '/blob/' in q.path:
                        candidates.add((url, dest))
                    if q.scheme == 'https' and q.netloc == host:
                        targets[dest].add(url)
                        if q.path.endswith(('.html','/')) or not Path(q.path).suffix: pending.add(dest)
        unchecked = sorted(targets.keys()-seen.keys())
        for url, (status, _, _) in zip(unchecked, pool.map(fetch, unchecked)): seen[url] = status
    return {'book':book,'host':host,'checked':len(seen),'remaining_pages':len(pending-set(seen)),
            'failures':[{'url':u,'status':s,'referrers':sorted(targets[u])} for u,s in sorted(seen.items()) if s != 200],
            'github_candidates':[{'page':p,'url':u} for p,u in sorted(candidates)]}

def main():
    parser=argparse.ArgumentParser(); parser.add_argument('--depth',type=int,default=3); parser.add_argument('--max-pages',type=int,default=100); parser.add_argument('--book',action='append'); args=parser.parse_args()
    tree=ast.parse(Path(__file__).with_name('prepare-living-book-ci-releases.py').read_text())
    sites=next(ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='SITES' for t in n.targets))
    with cf.ThreadPoolExecutor(max_workers=5) as pool:
        result=list(pool.map(lambda item:audit(item,args.depth,args.max_pages),[(k,v) for k,v in sites.items() if not args.book or k in args.book]))
    print(json.dumps(result,ensure_ascii=False,indent=2))

if __name__=='__main__': main()
