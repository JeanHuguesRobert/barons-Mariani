#!/usr/bin/env python3
"""Test the profile contract without network or publication."""
import copy
import importlib.util
import json
from pathlib import Path
import tempfile

spec = importlib.util.spec_from_file_location('transfer', Path(__file__).with_name('prepare-living-book-ci-releases.py'))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
p = m.profiles_module
books = p.load_profiles()
assert {"orta", "capable", "diaspora", "suicide-corse"} <= books.keys()
assert m.SITES['orta'] == ('orta', 'orta.acorsica.org')
assert m.BOOTSTRAP['orta'] == 'projects/orta/site'
assert 'parution/index.html' in m.MANAGED_SITE_FILES['corti']
assert set(m.MANAGED_SITE_FILES['musee']) == {'boutique.html','magazine.html','annexes.html'}
assert {'orta', 'musee', 'privai'} <= m.WORKING_BOOKS and 'capable' not in m.WORKING_BOOKS
assert m.LAYOUTS['privai']['legacy_working_revision'] == 'be8b57f71066fbbb083c0889b50021cedd5dcf1b'
assert m.COMPOSERS['capable'] == 'prepare-capable-composed-release'
assert m.composition_adapter('capable').BOOK == 'capable'
assert m.LAYOUTS['diaspora'] == {'home_page': 'web/index.html', 'entry_route': '/web/index.html'}
assert m.LAYOUTS['suicide-corse'] == {'navigation_container': 'header'}
assert set(m.WORKING_LINK_PAGES['capable']) == {'index.html','en-preparation.html','annexes.html','magazine.html','assistants.html','marche/index.html'}
with tempfile.TemporaryDirectory() as td:
    file = Path(td)/'profiles.json'
    data = {'schema':'living-book.publication-profiles/v1','books':books}
    # A new ordinary book is pure data and does not change the generic loader.
    extra = copy.deepcopy(data)
    extra['books']['new-book'] = {'origin_slug':'new-book','canonical_host':'new-book.example','bootstrap_site':'projects/new-book/site'}
    file.write_text(json.dumps(extra)); assert len(p.load_profiles(file)) == len(books) + 1
    for field, value in [('origin_slug','../other'),('canonical_host','capable.acorsica.org'),('working_link_pages',['../secret.html']),('home_page','../index.html'),('entry_route','//other.example'),('navigation_container','script'),('bootstrap_site','projects/capable/site'),('composition_adapter','../../other'),('working_projection','2026-02-31'),('managed_site_files',['editions/old.html']),('managed_site_files',['book.html']),('legacy_preview',False),('legacy_preview',True),('legacy_working_revision','bad'),('unknown',True)]:
        bad = copy.deepcopy(data); bad['books']['orta'][field] = value
        file.write_text(json.dumps(bad))
        try: p.load_profiles(file)
        except ValueError: pass
        else: raise AssertionError('Accepted '+field)
    file.write_text('{"schema":"living-book.publication-profiles/v1","books":{},"books":{}}')
    try: p.load_profiles(file)
    except ValueError: pass
    else: raise AssertionError('Accepted duplicate key')
print('LIVING_BOOK_PUBLICATION_PROFILES_TEST_PASS')
