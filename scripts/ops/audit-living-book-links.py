#!/usr/bin/env python3
"""Deterministic bounded live audit; JSON output for CI and agents."""
import argparse
import importlib.util
import concurrent.futures as cf
import json
from collections import defaultdict
from typing import NamedTuple
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit, urldefrag, unquote
from urllib.request import Request, urlopen
from urllib.error import HTTPError

MAX_HTML_BYTES = 4_000_000


class FetchResult(NamedTuple):
    status: object
    final: str
    html: bytes | None = None
    complete: bool = True


class Anchors(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.ids = set()

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if values.get('id'):
            self.ids.add(values['id'])
        if tag == 'a':
            if values.get('name'):
                self.ids.add(values['name'])
            if values.get('href'):
                self.links.append(values['href'])


def fetch(url):
    try:
        with urlopen(Request(url, headers={'User-Agent':'Cogentia-Link-Audit/1'}), timeout=10) as r:
            if 'html' not in r.headers.get('Content-Type','').lower():
                return FetchResult(r.status, r.geturl())
            body = r.read(MAX_HTML_BYTES + 1)
            return FetchResult(r.status, r.geturl(), body[:MAX_HTML_BYTES], len(body) <= MAX_HTML_BYTES)
    except HTTPError as e:
        return FetchResult(e.code, url)
    except Exception as e:
        return FetchResult(str(e), url)


def audit(item, depth, limit, fetcher=fetch):
    book, (_, host) = item
    root = 'https://' + host + '/'
    pending = {root}
    seen, parsed = {}, {}
    crawled = set()
    targets, fragments = defaultdict(set), defaultdict(set)
    candidates = set()

    def remember(url, result):
        seen[url] = result
        if result.status == 200 and result.html is not None:
            parser = Anchors()
            parser.feed(result.html.decode(errors='replace'))
            parsed[url] = parser

    with cf.ThreadPoolExecutor(max_workers=8) as pool:
        for _ in range(depth):
            batch = sorted(pending - crawled)[:max(0, limit-len(crawled))]
            if not batch:
                break
            for url, result in zip(batch, pool.map(fetcher, batch)):
                remember(url, result)
                crawled.add(url)
                if urlsplit(result.final).netloc != host or url not in parsed:
                    continue
                for href in parsed[url].links:
                    dest, fragment = urldefrag(urljoin(result.final, href))
                    q = urlsplit(dest)
                    if q.netloc == 'github.com' and q.path.startswith('/JeanHuguesRobert/') and '/blob/' in q.path:
                        candidates.add((url, dest))
                    if q.scheme == 'https' and q.netloc == host:
                        targets[dest].add(url)
                        # Browser text directives do not designate DOM IDs.
                        anchor = unquote(fragment.split(':~:', 1)[0])
                        if anchor:
                            fragments[dest, anchor].add(url)
                        if q.path.endswith(('.html','/')) or not Path(q.path).suffix:
                            pending.add(dest)
        unchecked = sorted(targets.keys()-seen.keys())
        for url, result in zip(unchecked, pool.map(fetcher, unchecked)):
            remember(url, result)

    anchor_failures, anchor_unverified = [], []
    verified = 0
    for (url, anchor), referrers in sorted(fragments.items()):
        result = seen[url]
        entry = {'url':url, 'fragment':anchor, 'referrers':sorted(referrers)}
        if result.status != 200:
            anchor_unverified.append({**entry, 'reason':'http_failure'})
        elif url not in parsed:
            anchor_unverified.append({**entry, 'reason':'non_html'})
        elif anchor in parsed[url].ids or anchor.lower() == 'top':
            verified += 1
        elif not result.complete:
            anchor_unverified.append({**entry, 'reason':'truncated_html'})
        else:
            anchor_failures.append({**entry, 'reason':'missing_anchor'})

    return {'book':book,'host':host,'checked':len(seen),
            'crawled_pages':len(crawled),'remaining_pages':len(pending-crawled),
            'truncated_pages':sorted(url for url,r in seen.items() if not r.complete),
            'failures':[{'url':u,'status':r.status,'referrers':sorted(targets[u])} for u,r in sorted(seen.items()) if r.status != 200],
            'anchors_checked':len(fragments), 'anchors_verified':verified,
            'anchor_failures':anchor_failures, 'anchor_unverified':anchor_unverified,
            'github_candidates':[{'page':p,'url':u} for p,u in sorted(candidates)]}


def main():
    parser=argparse.ArgumentParser(); parser.add_argument('--depth',type=int,default=3); parser.add_argument('--max-pages',type=int,default=100); parser.add_argument('--book',action='append'); parser.add_argument('--fail-on-errors',action='store_true',help='Exit nonzero for observed HTTP or missing-anchor failures'); args=parser.parse_args()
    if args.depth < 1 or args.max_pages < 1: parser.error('depth and max-pages must be positive')
    spec=importlib.util.spec_from_file_location('publication_profiles',Path(__file__).with_name('living-book-publication-profiles.py'))
    profiles=importlib.util.module_from_spec(spec); spec.loader.exec_module(profiles)
    sites=profiles.sites(profiles.load_profiles())
    if args.book and not set(args.book) <= sites.keys(): parser.error('unknown book: '+', '.join(sorted(set(args.book)-sites.keys())))
    with cf.ThreadPoolExecutor(max_workers=5) as pool:
        result=list(pool.map(lambda item:audit(item,args.depth,args.max_pages),[(k,v) for k,v in sites.items() if not args.book or k in args.book]))
    print(json.dumps(result,ensure_ascii=False,indent=2))
    return int(args.fail_on_errors and any(r['failures'] or r['anchor_failures'] for r in result))

if __name__=='__main__': raise SystemExit(main())
