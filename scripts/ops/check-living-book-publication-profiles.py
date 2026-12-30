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
assert set(m.MANAGED_SITE_FILES['musee']) == {'index.html','boutique.html','magazine.html','annexes.html','contribuer.html','mentions.html','guide.html','guide.js','styles.css','assistants.html','llms.txt'}
for book in ('commons','institut','musee','orta','rise-and-fall','school','village'):
    assert 'contribuer.html' in m.MANAGED_SITE_FILES[book]
assert {'orta', 'musee', 'privai'} <= m.WORKING_BOOKS and 'capable' not in m.WORKING_BOOKS
assert 'rise-and-fall' in m.WORKING_BOOKS
assert 'index.html' in m.MANAGED_SITE_FILES['rise-and-fall']
assert m.LAYOUTS['rise-and-fall']['legacy_working_revision'] == '1cb7940ccebb386ae9d7196cc48690b601501c98'
assert m.LAYOUTS['privai']['legacy_working_revision'] == 'be8b57f71066fbbb083c0889b50021cedd5dcf1b'
assert 'guide.html' in m.MANAGED_SITE_FILES['privai']
assert m.COMPOSERS['capable'] == 'prepare-capable-composed-release'
assert m.composition_adapter('capable').BOOK == 'capable'
assert m.LAYOUTS['diaspora'] == {'home_page': 'web/index.html', 'entry_route': '/web/index.html', 'legacy_site_revision': '400686bd69e22e4f6a7cef1b7f542489621ec0ad'}
assert {'data/seed.json','data/campaigns.json'} <= set(m.MANAGED_SITE_FILES['diaspora'])
assert {'web/contribute.html','web/campaigns.html','web/index.html'} <= set(m.MANAGED_SITE_FILES['diaspora'])
assert 'campaigns.html' in m.MANAGED_SITE_FILES['1755']
assert m.MANAGED_SITE_FILES['suicide-corse'] == ('contribuer.html',)
assert m.LAYOUTS['suicide-corse'] == {'navigation_container': 'header'}
assert set(m.WORKING_LINK_PAGES['capable']) == {'index.html','en-preparation.html','annexes.html','magazine.html','assistants.html','marche/index.html'}
with tempfile.TemporaryDirectory() as td:
    file = Path(td)/'profiles.json'
    data = {'schema':'living-book.publication-profiles/v1','books':books}
    # A new ordinary book is pure data and does not change the generic loader.
    extra = copy.deepcopy(data)
    extra['books']['new-book'] = {'origin_slug':'new-book','canonical_host':'new-book.example','bootstrap_site':'projects/new-book/site'}
    file.write_text(json.dumps(extra)); assert len(p.load_profiles(file)) == len(books) + 1
    for field, value in [('origin_slug','../other'),('canonical_host','capable.acorsica.org'),('working_link_pages',['../secret.html']),('home_page','../index.html'),('entry_route','//other.example'),('navigation_container','script'),('bootstrap_site','projects/capable/site'),('composition_adapter','../../other'),('working_projection','2026-02-31'),('managed_site_files',['editions/old.html']),('managed_site_files',['book.html']),('legacy_preview',False),('legacy_preview',True),('legacy_working_revision','bad'),('legacy_site_revision','bad'),('unknown',True)]:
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

# Enrollment is a projection of profiles, not an authority grant.
import os
spec = importlib.util.spec_from_file_location('enrollment',Path(__file__).with_name('plan-living-book-owner-enrollment.py'))
enrollment=importlib.util.module_from_spec(spec);spec.loader.exec_module(enrollment)
with tempfile.TemporaryDirectory() as td:
    root=Path(td);web=root/'www';receipts=root/'receipts'
    profile={'origin_slug':'different-slug','canonical_host':'new.example'}
    site=web/profile['origin_slug'];release='new-book-resources-'+'a'*64
    active=site/'releases'/release;active.mkdir(parents=True)
    (site/'current').symlink_to(active)
    r=receipts/release;r.mkdir(parents=True)
    (r/'receipt.json').write_text(json.dumps({'book_id':'new-book','canonical_host':'new.example','release':release,'status':'working-non-frozen','schema':'living-book.resource-release/v1','outcome':'RELEASE_PREPARED'}))
    assert enrollment.classify('new-book',profile,web,receipts,os.getuid())=='ELIGIBLE'
    initial_release='new-book-site-'+'c'*64
    initial=site/'releases'/initial_release;initial.mkdir()
    (site/'current').unlink();(site/'current').symlink_to(initial)
    initial_receipt=receipts/initial_release/'receipt.json';initial_receipt.parent.mkdir()
    initial_data={'book_id':'new-book','canonical_host':'new.example','release':initial_release,'status':'working-non-frozen','schema':'living-book.initial-site-release/v1','outcome':'RELEASE_PREPARED'}
    initial_receipt.write_text(json.dumps(initial_data))
    assert enrollment.classify('new-book',profile,web,receipts,os.getuid())=='ELIGIBLE'
    initial_receipt.write_text(json.dumps({**initial_data,'schema':'living-book.resource-release/v1'}))
    assert enrollment.classify('new-book',profile,web,receipts,os.getuid())=='RECEIPT_MISMATCH'
    (site/'current').unlink();(site/'current').symlink_to(active)

    assert enrollment.classify('new-book',profile,web,receipts,os.getuid()+1)==('OWNER_MIGRATION_REQUIRED' if os.getuid()==0 else 'UNEXPECTED_DIRECTORY')
    assert enrollment.classify('new-book',{**profile,'composition_adapter':'custom'},web,receipts,os.getuid())=='COMPOSITION_ADAPTER'
    assert enrollment.plan({'new-book':profile},['new-book'],{'new-book':'ELIGIBLE'})['books']=={'new-book':profile}
    proof={'expected_current':release,'receipt_sha256':'b'*64}
    migrated=enrollment.plan({'new-book':profile},['new-book'],{'new-book':'OWNER_MIGRATION_REQUIRED'},migrations={'new-book':proof})
    assert migrated['schema']=='living-book.owner-enrollment-plan/v2' and migrated['owner_migrations']=={'new-book':proof}

    try:enrollment.plan({'new-book':profile},['new-book'],{'new-book':'OWNER_MIGRATION_REQUIRED'})
    except ValueError:pass
    else:raise AssertionError('Migration not explicit')
print('LIVING_BOOK_ENROLLMENT_PLAN_TEST_PASS')
