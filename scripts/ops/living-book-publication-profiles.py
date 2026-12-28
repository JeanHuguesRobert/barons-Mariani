#!/usr/bin/env python3
"""Validate the shared instance configuration for resource delivery and audits.

Profiles describe existing operational layouts, not authority to publish them.
No code or paths outside the declared book are loaded from profile data.
"""
import json
from pathlib import Path
import re

PROFILE = Path(__file__).with_suffix('.json')
SLUG = re.compile(r'[a-z0-9][a-z0-9-]*\Z')
HOST = re.compile(r'(?:[a-z0-9](?:[a-z0-9-]*[a-z0-9])?\.)+[a-z]{2,}\Z')
HTML = re.compile(r'(?:[a-z0-9-]+/)*[a-z0-9-]+\.html\Z')
FIELDS = {'origin_slug', 'canonical_host', 'working_link_pages', 'home_page',
          'entry_route', 'navigation_container', 'bootstrap_site', 'composition_adapter', 'working_projection', 'managed_site_files', 'legacy_preview', 'legacy_working_revision', 'legacy_site_revision', 'editorial_readers'}
ADAPTERS = {'prepare-capable-composed-release'}


def unique_object(items):
    obj = {}
    for key, value in items:
        if key in obj:
            raise ValueError('Duplicate profile key: ' + key)
        obj[key] = value
    return obj


def matches(pattern, value):
    return isinstance(value, str) and pattern.fullmatch(value) is not None


def load_profiles(path=PROFILE):
    data = json.loads(path.read_text(), object_pairs_hook=unique_object)
    if not isinstance(data, dict) or set(data) != {'schema', 'books'} or data['schema'] != 'living-book.publication-profiles/v1':
        raise ValueError('Invalid publication profile schema')
    books = data['books']
    if not isinstance(books, dict) or not books:
        raise ValueError('No publication profiles')
    slugs, hosts = set(), set()
    for book, p in books.items():
        if not matches(SLUG, book) or not isinstance(p, dict) or set(p) - FIELDS:
            raise ValueError('Invalid publication profile: ' + book)
        slug, host = p.get('origin_slug'), p.get('canonical_host')
        if not matches(SLUG, slug) or not matches(HOST, host) or slug in slugs or host in hosts:
            raise ValueError('Invalid or duplicate publication origin: ' + book)
        slugs.add(slug); hosts.add(host)
        pages = p.get('working_link_pages', [])
        if not isinstance(pages, list) or not all(matches(HTML, x) for x in pages) or len(set(pages)) != len(pages):
            raise ValueError('Invalid managed working pages: ' + book)
        readers=p.get('editorial_readers',[])
        if (not isinstance(readers,list) or not all(isinstance(x,str) and x.startswith('/') and matches(HTML,x[1:]) and not x.startswith('/editions/') for x in readers)
                or len(set(readers))!=len(readers)):
            raise ValueError('Invalid EDIT reader routes: '+book)
        managed = p.get('managed_site_files', [])
        if (not isinstance(managed, list) or not all(isinstance(x, str) and
                (x == 'guide.js' or re.fullmatch(r'(?:[a-z0-9-]+/)*[a-z0-9-]+\.(?:html|css|json|xml|txt|svg)', x))
                and x.split('/')[0] not in ('editions', 'ressources', 'tract')
                and x not in ('book.html', 'book.pdf', 'book.epub', 'receipt.json')
                for x in managed) or len(set(managed)) != len(managed)
                or (managed and 'composition_adapter' in p)):
            raise ValueError('Invalid managed site files: ' + book)
        home = p.get('home_page', 'index.html')
        if not matches(HTML, home) or p.get('entry_route', '/') not in ('/', '/' + home):
            raise ValueError('Invalid homepage layout: ' + book)
        if p.get('navigation_container', 'nav') not in ('nav', 'header'):
            raise ValueError('Invalid navigation container: ' + book)
        if 'bootstrap_site' in p and p['bootstrap_site'] != f'projects/{book}/site':
            raise ValueError('Invalid bootstrap site: ' + book)
        if 'working_projection' in p:
            if p['working_projection'] is not True or 'composition_adapter' in p:
                raise ValueError('Invalid working projection or incompatible adapter: ' + book)
        if 'legacy_working_revision' in p and (not matches(re.compile(r'[a-f0-9]{40}\Z'), p['legacy_working_revision']) or p.get('working_projection') is not True):
            raise ValueError('Invalid historical working revision: ' + book)
        if 'legacy_site_revision' in p and (not matches(re.compile(r'[a-f0-9]{40}\Z'), p['legacy_site_revision']) or not managed or 'composition_adapter' in p or 'bootstrap_site' in p):
            raise ValueError('Invalid historical site revision: ' + book)
        if 'legacy_preview' in p and (p['legacy_preview'] is not True or 'working_projection' in p or 'composition_adapter' in p):
            raise ValueError('Invalid legacy preview or incompatible reader: ' + book)
        if 'composition_adapter' in p and (not isinstance(p['composition_adapter'], str) or p['composition_adapter'] not in ADAPTERS or 'bootstrap_site' in p):
            raise ValueError('Invalid composition adapter: ' + book)
    return books


def sites(profiles):
    return {book: (p['origin_slug'], p['canonical_host']) for book, p in profiles.items()}
