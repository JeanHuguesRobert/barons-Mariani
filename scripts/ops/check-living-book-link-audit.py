#!/usr/bin/env python3
"""Deterministic, network-independent regression for the public link auditor."""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location('link_audit', Path(__file__).with_name('audit-living-book-links.py'))
audit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(audit)

for book in ('alpha', 'beta'):
    root = f'https://{book}.example/'
    pages = {
        root: (200, root, b'''<a href="#home">home</a><h1 id="home">Book</h1>
            <a href="#top">top</a><a href="chapter.html#caf%C3%A9">chapter</a>
            <a href="chapter.html#old">legacy named anchor</a>
            <a href="chapter.html#absent">missing</a>
            <a href="chapter.html#caf%C3%A9:~:text=test">text directive</a>
            <a href="chapter.html#:~:text=test">text only</a>
            <a href="missing.html#also-missing">404</a>
            <a href="book.pdf#page=2">PDF</a>
            <a href="large.html#unknown">truncated HTML</a>
            <a href="redirect.html#dest">redirect</a>
            <a href="https://github.com/JeanHuguesRobert/example/blob/main/a.md#b">source</a>'''),
        root+'chapter.html': (200, root+'chapter.html', '<h2 id="café">Chapter</h2><a name="old"></a>'.encode()),
        root+'missing.html': (404, root+'missing.html', None),
        root+'book.pdf': (200, root+'book.pdf', None),
        root+'large.html': (200, root+'large.html', b'<p>partial', False),
        root+'redirect.html': (200, root+'new.html', b'<h1 id="dest">Redirected</h1>'),
    }
    def fetch(url):
        return audit.FetchResult(*pages[url])
    item = (book, (book, book+'.example'))
    result = audit.audit(item, 1, 1, fetch)
    assert result == audit.audit(item, 1, 1, fetch)
    assert result['checked'] == 6 and result['crawled_pages'] == 1
    assert result['remaining_pages'] == 4
    assert result['anchors_verified'] == 5, result
    assert result['anchors_checked'] == 9
    assert [r['fragment'] for r in result['anchor_failures']] == ['absent']
    assert [r['status'] for r in result['failures']] == [404]
    assert {r['reason'] for r in result['anchor_unverified']} == {'non_html','truncated_html','http_failure'}
    assert len(result['github_candidates']) == 1
    assert result['truncated_pages'] == [root+'large.html']
    assert audit.audit(item, 3, 100, fetch)['remaining_pages'] == 0
print('LIVING_BOOK_LINK_AUDIT_TEST_PASS')
