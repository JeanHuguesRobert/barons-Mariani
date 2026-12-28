#!/usr/bin/env python3
"""Read-only projection of canonical publication profiles for owner review.

No grant is created. Only existing ordinary origins with a verified release
receipt and compatible owner are eligible. Composition and owner migrations
remain separate operations.
"""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import pwd
import re
import stat


def sibling(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m


def classify(book,p,webroot,receipts,uid):
    if p.get('composition_adapter'):return 'COMPOSITION_ADAPTER'
    site=webroot/p['origin_slug']
    current=site/'current'
    if not current.is_symlink():return 'NO_EXISTING_ORIGIN'
    try:
        active=current.resolve(strict=True)
        if active.parent!=site/'releases' or not active.is_dir():return 'UNEXPECTED_CURRENT'
        migration=False
        for path in (site,site/'releases'):
            st=path.lstat()
            if not stat.S_ISDIR(st.st_mode) or st.st_mode & 0o022:return 'UNEXPECTED_DIRECTORY'
            if st.st_uid not in (0,uid):return 'UNEXPECTED_DIRECTORY'
            migration |= st.st_uid!=uid
        lock=site/'.living-book-deploy.lock'
        if lock.is_symlink():return 'UNEXPECTED_LOCK'
        if lock.exists():
            st=lock.lstat()
            if not stat.S_ISREG(st.st_mode) or st.st_uid not in (0,uid) or st.st_mode & 0o077:return 'UNEXPECTED_LOCK'
            migration |= st.st_uid!=uid
        if not re.fullmatch(re.escape(book)+r'-(?:resources|site)-[0-9a-f]{64}',active.name):return 'LEGACY_RELEASE'
        receipt=json.loads((receipts/active.name/'receipt.json').read_bytes())
        if (receipt.get('book_id'),receipt.get('canonical_host'),receipt.get('release'),receipt.get('status'))!=(book,p['canonical_host'],active.name,'working-non-frozen'):
            return 'RECEIPT_MISMATCH'
        kind={'living-book.resource-release/v1':'resources','living-book.initial-site-release/v1':'site'}.get(receipt.get('schema'))
        if kind is None or not active.name.startswith(book+'-'+kind+'-') or receipt.get('outcome')!='RELEASE_PREPARED':
            return 'RECEIPT_MISMATCH'
    except (OSError,ValueError):return 'RECEIPT_OR_ORIGIN_UNAVAILABLE'
    return 'OWNER_MIGRATION_REQUIRED' if migration else 'ELIGIBLE'


def plan(profiles,books,status,*,migrations=None):
    selected={}
    migrations=migrations or {}
    proofs={}
    for b in sorted(set(books)):
        if b not in profiles:raise ValueError('Unknown book: '+b)
        if status[b]=='OWNER_MIGRATION_REQUIRED' and b in migrations:proofs[b]=migrations[b]
        elif status[b]!='ELIGIBLE':raise ValueError(b+': '+status[b])
        selected[b]={k:profiles[b][k] for k in ('origin_slug','canonical_host')}
    if not selected:raise ValueError('Select at least one book explicitly')
    if proofs:return {'schema':'living-book.owner-enrollment-plan/v2','books':selected,'owner_migrations':proofs}
    return {'schema':'living-book.owner-enrollment-plan/v1','books':selected}


def migration_proof(book,p,webroot,receipts):
    current=(webroot/p['origin_slug']/'current').resolve(strict=True)
    raw=(receipts/current.name/'receipt.json').read_bytes()
    receipt=json.loads(raw)
    if (receipt.get('book_id'),receipt.get('canonical_host'),receipt.get('release'),receipt.get('status'),receipt.get('outcome'))!=(book,p['canonical_host'],current.name,'working-non-frozen','RELEASE_PREPARED'):
        raise ValueError('Receipt identity mismatch: '+book)
    # Use the same byte inventory as the actual activation kernel.
    kernel=Path('/srv/cogentia/repos/operium/scripts/ops/activate-living-book-release.py')
    spec=importlib.util.spec_from_file_location('kernel',kernel)
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    kind={'living-book.resource-release/v1':'resources','living-book.initial-site-release/v1':'site'}.get(receipt.get('schema'))
    if kind is None or m.inventory(current)!=receipt['files'] or m.tree(receipt['files'])!=receipt['tree_sha256'] or current.name!=book+'-'+kind+'-'+receipt['tree_sha256'] or (kind=='site' and (receipt.get('base_tree_sha256')!=m.tree({}) or 'index.html' not in receipt['files'])):
        raise ValueError('Receipt inventory mismatch: '+book)
    return {'expected_current':current.name,'receipt_sha256':hashlib.sha256(raw).hexdigest()}


def main():
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('--profiles',type=Path,help='Explicit operational profile registry for another source repository')
    a.add_argument('--book',action='append',help='Explicit book selection; omit for read-only inventory')
    a.add_argument('--migrate-owner',action='store_true',help='Include explicit receipt-bound legacy owner migrations for selected books')
    args=a.parse_args()
    if args.migrate_owner and not args.book:a.error('--migrate-owner requires explicit book selection')
    loader=sibling('living-book-publication-profiles')
    profiles=loader.load_profiles(args.profiles) if args.profiles else loader.load_profiles()
    webroot=Path('/srv/www'); receipts=Path('/var/lib/cogentia/state/living-book-resource-receipts')
    status={b:classify(b,p,webroot,receipts,pwd.getpwnam('www-data').pw_uid) for b,p in profiles.items()}
    migrations={b:migration_proof(b,profiles[b],webroot,receipts) for b in (args.book or []) if args.migrate_owner and status.get(b)=='OWNER_MIGRATION_REQUIRED'}
    print(json.dumps(plan(profiles,args.book,status,migrations=migrations) if args.book else status,indent=2,sort_keys=True))


if __name__=='__main__':main()
