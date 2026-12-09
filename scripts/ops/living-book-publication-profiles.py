#!/usr/bin/env python3
"""Validate the shared instance configuration for resource delivery and audits.

Profiles describe existing operational layouts, not authority to publish them.
No code or paths outside the declared book are loaded from profile data.
"""
import json
from datetime import date
from pathlib import Path
import re

PROFILE = Path(__file__).with_suffix('.json')
SLUG = re.compile(r'[a-z0-9][a-z0-9-]*\Z')
HOST = re.compile(r'(?:[a-z0-9](?:[a-z0-9-]*[a-z0-9])?\.)+[a-z]{2,}\Z')
HTML = re.compile(r'(?:[a-z0-9-]+/)*[a-z0-9-]+\.html\Z')
FIELDS = {'origin_slug', 'canonical_host', 'working_link_pages', 'home_page',
          'entry_route', 'navigation_container', 'bootstrap_site', 'composition_adapter', 'working_projection_date'}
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
        home = p.get('home_page', 'index.html')
        if not matches(HTML, home) or p.get('entry_route', '/') not in ('/', '/' + home):
            raise ValueError('Invalid homepage layout: ' + book)
        if p.get('navigation_container', 'nav') not in ('nav', 'header'):
            raise ValueError('Invalid navigation container: ' + book)
        if 'bootstrap_site' in p and p['bootstrap_site'] != f'projects/{book}/site':
            raise ValueError('Invalid bootstrap site: ' + book)
        if 'working_projection_date' in p:
            value = p['working_projection_date']
            if not isinstance(value, str) or not re.fullmatch(r'\d{4}-\d{2}-\d{2}', value) or date.fromisoformat(value).isoformat() != value or 'composition_adapter' in p:
                raise ValueError('Invalid working projection date or incompatible adapter: ' + book)
        if 'composition_adapter' in p and (not isinstance(p['composition_adapter'], str) or p['composition_adapter'] not in ADAPTERS or 'bootstrap_site' in p):
            raise ValueError('Invalid composition adapter: ' + book)
    return books


def sites(profiles):
    return {book: (p['origin_slug'], p['canonical_host']) for book, p in profiles.items()}
