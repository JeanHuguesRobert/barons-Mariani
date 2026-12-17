#!/usr/bin/env python3
"""Read-only projection of canonical publication profiles for owner review.

No grant is created. Only existing ordinary origins with a verified release
receipt and compatible owner are eligible. Composition and owner migrations
remain separate operations.
"""
import argparse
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
        for path in (site,site/'releases'):
            st=path.lstat()
            if not stat.S_ISDIR(st.st_mode) or st.st_mode & 0o022:return 'UNEXPECTED_DIRECTORY'
            if st.st_uid!=uid:return 'OWNER_MIGRATION_REQUIRED'
        lock=site/'.living-book-deploy.lock'
        if lock.is_symlink():return 'UNEXPECTED_LOCK'
        if lock.exists():
            st=lock.lstat()
            if not stat.S_ISREG(st.st_mode) or st.st_uid!=uid or st.st_mode & 0o077:return 'OWNER_MIGRATION_REQUIRED'
        if not re.fullmatch(re.escape(book)+r'-resources-[0-9a-f]{64}',active.name):return 'LEGACY_RELEASE'
        receipt=json.loads((receipts/active.name/'receipt.json').read_bytes())
        if (receipt.get('book_id'),receipt.get('canonical_host'),receipt.get('release'),receipt.get('status'))!=(book,p['canonical_host'],active.name,'working-non-frozen'):
            return 'RECEIPT_MISMATCH'
        if receipt.get('schema')!='living-book.resource-release/v1' or receipt.get('outcome')!='RELEASE_PREPARED':
            return 'RECEIPT_MISMATCH'
    except (OSError,ValueError):return 'RECEIPT_OR_ORIGIN_UNAVAILABLE'
    return 'ELIGIBLE'


def plan(profiles,books,status):
    selected={}
    for b in sorted(set(books)):
        if b not in profiles:raise ValueError('Unknown book: '+b)
        if status[b]!='ELIGIBLE':raise ValueError(b+': '+status[b])
        selected[b]={k:profiles[b][k] for k in ('origin_slug','canonical_host')}
    if not selected:raise ValueError('Select at least one book explicitly')
    return {'schema':'living-book.owner-enrollment-plan/v1','books':selected}


def main():
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('--book',action='append',help='Explicit book selection; omit for read-only inventory')
    args=a.parse_args()
    profiles=sibling('living-book-publication-profiles').load_profiles()
    status={b:classify(b,p,Path('/srv/www'),Path('/var/lib/cogentia/state/living-book-resource-receipts'),pwd.getpwnam('www-data').pw_uid) for b,p in profiles.items()}
    print(json.dumps(plan(profiles,args.book,status) if args.book else status,indent=2,sort_keys=True))


if __name__=='__main__':main()
