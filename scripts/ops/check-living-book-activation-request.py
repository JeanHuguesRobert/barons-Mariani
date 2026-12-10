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
    assert capable['owner_entrypoint']=='/usr/local/sbin/deploy-capable-working'
    assert capable['owner_arguments']==['--composed-candidate',str(candidate),
        '--expected-current','old','--receipt-sha256',request['receipt_sha256'],'--apply']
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
print('LIVING_BOOK_ACTIVATION_REQUEST_TEST_PASS')
