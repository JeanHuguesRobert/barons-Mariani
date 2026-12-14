#!/usr/bin/env python3
"""Compare the same public selection across the two reader chains, without publication."""
import argparse
import hashlib
import importlib.util
import json
import os
from html.parser import HTMLParser
from pathlib import Path
import re
import subprocess
from xml.etree import ElementTree as ET
from zipfile import ZipFile

class Anchors(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:self.ids.append(a['id'])

def sha(data):
    return hashlib.sha256(data).hexdigest()

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo',type=Path,required=True)
    parser.add_argument('--factory',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    a=parser.parse_args()
    repo=a.repo.resolve();factory=a.factory.resolve();out=a.out.resolve()
    # The legacy reader also consumes the pinned Factory (Edit and indexes).
    os.environ["LIVING_BOOK_FACTORY_REPO"]=str(factory)
    out.mkdir()
    project=repo/'projects/capable'
    spec=importlib.util.spec_from_file_location('legacy',repo/'scripts/build-living-books-news-previews.py')
    legacy=importlib.util.module_from_spec(spec);spec.loader.exec_module(legacy)
    legacy.OUT=out/'legacy';legacy.main()
    item=next(b for b in json.loads((legacy.OUT/'manifest.json').read_text())['books'] if b['id']=='capable')
    selection=json.loads((project/'projections/reader-working.yml').read_text())
    expected=[{'path':p,'part':part,'sha256':sha((repo/p).read_bytes())}
        for key,part in [('chapters','Livre'),('magazine','Magazine'),('cases','Cas du Réel'),('annexes','Annexes')]
        for p in selection[key]]
    controls=[{'path':p,'sha256':sha((repo/p).read_bytes())} for p in selection['editorial_notes']]
    assert item['editorial_inputs']==controls
    assert [{'path':p['path'],'sha256':p['sha256']} for p in expected]==[p for p in item['inputs'] if p['path'].endswith('.md') and p not in controls]
    legacy_html=(legacy.OUT/'capable.html').read_text()
    for control in controls:
        assert legacy.source_anchor(control['path']) not in legacy_html
    assert "plan de composition et de navigation vérifiable" not in legacy_html
    date=selection['updated']
    for name in ('common','repeat'):
        result=json.loads(subprocess.check_output(['node',str(factory/'scripts/living-book.js'),'render',str(project),'--out',str(out/name),'--date',date,'--json']))
        assert result['sourceCount']==len(expected)
        assert not result['linkWarnings'],result['linkWarnings']
    common=out/'common'
    receipt=json.loads((common/'receipt.json').read_text())
    assert receipt['sources']==expected
    assert receipt['editorial_inputs']==controls
    assert receipt['edition_identity']==item['edition_identity']
    for p in ('receipt.json','site/book.html','site/book.pdf','site/book.epub'):
        assert (common/p).read_bytes()==(out/'repeat'/p).read_bytes(),p
    for name,meta in receipt['files'].items():
        b=(common/'site'/name).read_bytes()
        assert sha(b)==meta['sha256'] and len(b)==meta['size']
    html=(common/'site/book.html').read_text()
    assert 'plan de composition et de navigation vérifiable' not in html
    anchors=Anchors();anchors.feed(html)
    assert len(set(anchors.ids))==len(anchors.ids)
    assert all(legacy.source_anchor(p['path']) in anchors.ids for p in expected)
    assert all(legacy.source_anchor(p['path']) not in anchors.ids for p in controls)
    assert item['edition_identity']['code'] in html
    with ZipFile(common/'site/book.epub') as z:
        assert z.namelist()[0]=='mimetype' and z.testzip() is None
        for n in z.namelist():
            if n.endswith(('.xml','.xhtml','.opf','.ncx')):ET.fromstring(z.read(n))
        assert all(b'plan de composition et de navigation' not in z.read(n) for n in z.namelist() if n.endswith('.xhtml'))
        opf=ET.fromstring(z.read('OEBPS/content.opf'))
        assert opf.find('.//{http://purl.org/dc/elements/1.1/}identifier').text=='urn:uuid:'+item['edition_identity']['edition_id']
        assert item['edition_identity']['code'].encode() in z.read('OEBPS/cover.xhtml')
    pdf=(common/'site/book.pdf').read_bytes()
    assert b'plan de composition et de navigation' not in pdf
    assert pdf.startswith(b'%PDF-') and pdf.rstrip().endswith(b'%%EOF')
    assert item['edition_identity']['code'].encode() in pdf
    assert len(re.findall(b'SOMMAIRE DU MANUSCRIT',pdf))>1
    tract=json.loads((common/'projections/tract.json').read_text())
    assert tract['mission']['kind']=='contribute-to-living-book'
    assert tract['edition_identity']['code']==item['edition_identity']['code']
    assert tract['cartouche']['original_code'] is None and tract['cartouche']['handwritten_code'] is None
    assert 'id="living-back-cover"' in html
    assert tract['mission']['text'] in html
    with ZipFile(common/'site/book.epub') as z:
        assert tract['mission']['text'].encode() in z.read('OEBPS/tract.xhtml')
        ET.fromstring(z.read('OEBPS/tract-qr.svg'))
    pages=lambda b:re.findall(rb'<< /Length (\d+) >>\nstream\n([\s\S]*?)\nendstream',b)
    detached=(common/'projections/tract.pdf').read_bytes()
    assert len(pages(detached))==1 and pages(pdf)[-1]==pages(detached)[0]
    assert receipt['tract_model']==tract
    print(json.dumps({'status':'READER_CONVERGENCE_PASS','sources':len(expected),'stable_identity':item['edition_identity']['edition_id'],
          'source_anchors':len(expected),'deterministic':True,'publication':'not_attempted','output':str(common)}))

if __name__=='__main__':main()
