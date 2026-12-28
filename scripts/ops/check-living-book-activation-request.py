#!/usr/bin/env python3
"""Activation handoffs bind a receipt and an observed current, not authority."""
import importlib.util
import json
from pathlib import Path
import tempfile
spec=importlib.util.spec_from_file_location('transfer',Path(__file__).with_name('prepare-living-book-ci-releases.py'))
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
with tempfile.TemporaryDirectory() as td:
    root=Path(td); site=root/'book'; base=site/'releases'/'old'; base.mkdir(parents=True); current=site/'current'; current.symlink_to(base); out=root/'out'; out.mkdir()
    result={'outcome':'RELEASE_PREPARED','release':'book-resources-'+'a'*64,'tree_sha256':'a'*64}
    candidate=out/result['release']; candidate.mkdir(); raw=json.dumps(result).encode();(candidate/'receipt.json').write_bytes(raw)
    args=('book','book.example',current,base,out,result,None)
    request=m.activation_request(*args)
    assert request['expected_current']=='old' and request['candidate']==str(candidate) and request['receipt_sha256']==m.release.digest(raw) and request['grants_authority'] is False
    composed=m.activation_request(*args[:-1],object())
    assert composed['status']=='EXISTING_OWNER_REQUIRED'
    assert composed['candidate']==request['candidate'] and composed['receipt_sha256']==request['receipt_sha256']
    assert composed['expected_current']==request['expected_current'] and composed['grants_authority'] is False
    capable=m.activation_request('capable','capable.acorsica.org',current,base,out,result,object())
    assert capable['composition_adapter']==m.COMPOSERS['capable']
    assert 'owner_entrypoint' not in capable and 'owner_arguments' not in capable
    assert m.activation_request(*args[:5],{'outcome':'CURRENT_VERIFIED'},None) is None
    fresh=root/'fresh'/'current'
    initial={**result,'schema':'living-book.initial-site-release/v1','release':'fresh-site-'+'a'*64}
    init_dir=out/initial['release']; init_dir.mkdir()
    (init_dir/'receipt.json').write_bytes(json.dumps(initial).encode())
    observed={**initial,'outcome':'BOOTSTRAP_PREPARED','publication':'origin_not_provisioned'}
    req=m.activation_request('fresh','fresh.example',fresh,None,out,observed,None)
    assert req['expected_current']=='@absent' and req['site_owner_uid']==root.stat().st_uid and not req['grants_authority']
    fresh.parent.mkdir(); fresh.symlink_to(base)
    try: m.activation_request('fresh','fresh.example',fresh,None,out,observed,None)
    except ValueError: pass
    else: raise AssertionError('Accepted a competing initial current')

    (candidate/'receipt.json').write_text('{}')
    try: m.activation_request(*args)
    except ValueError: pass
    else: raise AssertionError('Accepted changed receipt')
# Reader-only sites still carry an immutable working-release receipt.
with tempfile.TemporaryDirectory() as td:
    root=Path(td);receipts=root/'receipts';receipts.mkdir()
    seed=root/'seed';seed.mkdir();(seed/'index.html').write_text('working')
    files=m.release.inventory(seed);tree=m.release.digest(m.release.canonical(files))
    base=root/('book-site-'+tree);seed.rename(base)
    previous=receipts/base.name/'receipt.json';previous.parent.mkdir()
    previous.write_text(json.dumps({'book_id':'book','schema':'living-book.initial-site-release/v1',
        'release':base.name,'files':files,'tree_sha256':tree}))
    assert m.previous_receipt(base,'book',receipts,None)==previous
    (base/'index.html').write_text('tampered')
    try:m.previous_receipt(base,'book',receipts,None)
    except ValueError:pass
    else:raise AssertionError('Accepted tampered reader-only release')
print('LIVING_BOOK_ACTIVATION_REQUEST_TEST_PASS')

# Explicit publish opt-in: the exact handoff reaches the fixed client, not sudo.
with tempfile.TemporaryDirectory() as td:
    inbox=Path(td).resolve()
    old_inbox=m.PUBLICATION_INBOX
    m.PUBLICATION_INBOX=inbox
    try:
        release_name='test-resources-'+'a'*64
        handoff={'status':'PREPARED_NOT_AUTHORIZED','expected_current':'old',
                 'candidate':str(inbox/release_name),'receipt_sha256':'b'*64}
        item={'book_id':'test','release':release_name,'outcome':'RELEASE_PREPARED',
              'activation_request':handoff}
        calls=[]
        from types import SimpleNamespace
        def fake(args,**kw):
            calls.append(args)
            return SimpleNamespace(returncode=0,stdout='{"ok":true}\nSTAGING_CLEANED\n')
        results=m.publish_prepared({'books':[item]},inbox,run=fake)
        assert results[0]['ok'] and results[0]['staging_cleaned']
        assert calls[0][-6:]==['--release',release_name,'--expected-current','old','--receipt-sha256','b'*64]
        calls.clear()
        for bad in ({**handoff,'expected_current':'@absent'},
                    {**handoff,'status':'EXISTING_OWNER_REQUIRED'},
                    {**handoff,'candidate':'/tmp/other'}):
            assert not m.publish_prepared({'books':[{**item,'activation_request':bad}]},inbox,run=fake)[0]['ok']
        assert not calls
        composed={**item,'book_id':'capable','activation_request':{**handoff,
                  'status':'EXISTING_OWNER_REQUIRED','composition_adapter':m.COMPOSERS['capable']}}
        assert m.publish_prepared({'books':[composed]},inbox,run=fake)[0]['ok']
        assert calls[0][3:5]==['--book','capable']
        calls.clear()
        assert m.publish_prepared({'books':[{'book_id':'test','outcome':'CURRENT_VERIFIED'}]},inbox,run=fake)[0]['ok']
        assert not calls
    finally:
        m.PUBLICATION_INBOX=old_inbox
print('LIVING_BOOK_OWNER_ROUTE_TEST_PASS')

# Local custody is selected by the exact canonical revision, not a mutable
# latest pointer. Keep the existing producer lock while reading the artifact.
import os
if os.name == 'posix':
    import fcntl
    with tempfile.TemporaryDirectory() as td:
        root=Path(td)
        rev='a'*40
        result=root/'builds'/rev
        artifact=result/'artifact'
        artifact.mkdir(parents=True)
        (root/'build.lock').touch()
        adapter=root/'fixture_adapter.py'
        adapter.write_text(
            'def directory(path):\n    assert path.is_dir()\n'
            'def verified_result(path, revision, pin):\n'
            '    return {"receipt_sha256":"b"*64} if (path/"artifact").is_dir() else None\n')
        pin=m.pinned_factory; verify=m.verify_local_artifact
        m.pinned_factory=lambda repo, revision:'c'*40
        m.verify_local_artifact=lambda repo, revision, path, digest:(revision,path,digest)
        try:
            with m.receive_local_build(root,rev,root=root,adapter=adapter) as (path, proof):
                assert path==artifact and proof==(rev,artifact,'b'*64)
                with (root/'build.lock').open('rb') as lock:
                    try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
                    except BlockingIOError:pass
                    else:raise AssertionError('Producer lock was not held')
            try:
                with m.receive_local_build(root,'d'*40,root=root,adapter=adapter):pass
            except ValueError as e:assert 'not verified' in str(e)
            else:raise AssertionError('Accepted missing exact result')
        finally:
            m.pinned_factory=pin;m.verify_local_artifact=verify
    print('LIVING_BOOK_LOCAL_CUSTODY_TEST_PASS')
