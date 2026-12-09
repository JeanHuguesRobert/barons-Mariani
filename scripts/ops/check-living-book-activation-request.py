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
    assert m.activation_request(*args[:-1],object())['status']=='EXISTING_OWNER_REQUIRED'
    assert m.activation_request(*args[:5],{'outcome':'CURRENT_VERIFIED'},None) is None
    (candidate/'receipt.json').write_text('{}')
    try: m.activation_request(*args)
    except ValueError: pass
    else: raise AssertionError('Accepted changed receipt')
print('LIVING_BOOK_ACTIVATION_REQUEST_TEST_PASS')
