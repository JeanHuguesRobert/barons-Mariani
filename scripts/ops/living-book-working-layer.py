#!/usr/bin/env python3
"""Build and verify a declared working HTML/PDF/EPUB layer using the shared Factory.

The CI resource artifact carries only the three reader files and their receipt.
No live writes, frozen editions, or private source paths are part of this layer.
"""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
from xml.etree import ElementTree as ET
from zipfile import ZipFile


def sibling(name):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(name + '.py'))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m


NAMES = {'book.html', 'book.pdf', 'book.epub'}
SHA = re.compile(r'[a-f0-9]{64}\Z')


def digest(data):
    return hashlib.sha256(data).hexdigest()


def git(repo, *args):
    return subprocess.check_output(['git', '-C', str(repo), *args])


def verify(repo, revision, book, host, date, directory):
    if directory.is_symlink() or {p.name for p in directory.iterdir()} != {'site','receipt.json'}:
        raise ValueError('Unexpected working projection directory')
    site = directory/'site'; receipt = directory/'receipt.json'
    if site.is_symlink() or receipt.is_symlink() or {p.name for p in site.iterdir()} != NAMES:
        raise ValueError('Unexpected working projection files')
    raw = receipt.read_bytes(); d = json.loads(raw)
    if (d.get('schema'), d.get('book_id'), d.get('canonical_host'), d.get('status'), d.get('projection_date')) != (
        'living-book.working-projection/v1', book, host, 'working-non-frozen', date):
        raise ValueError('Invalid working projection receipt identity')
    prefix = f'projects/{book}/'
    inputs = d.get('inputs')
    if not isinstance(inputs, dict) or not inputs or not any(prefix+x in inputs for x in ('living-book.yml','manifest.yml')) or prefix+'site/index.html' not in inputs:
        raise ValueError('Incomplete working input provenance')
    for path, sha in inputs.items():
        if (not isinstance(path, str) or not path.startswith('projects/') or any(x in ('','.','..') for x in path.split('/')) or '\\' in path or ':' in path or not isinstance(sha,str) or not SHA.fullmatch(sha) or digest(git(repo,'show',revision+':'+path)) != sha):
            raise ValueError('Stale or invalid working projection input: '+str(path))
    files = {}
    for name in sorted(NAMES):
        p = site/name
        if p.is_symlink() or not p.is_file(): raise ValueError('Nonregular working file')
        b = p.read_bytes(); files[name] = {'sha256':digest(b),'size':len(b)}
    if files != d.get('files'): raise ValueError('Working projection artifact integrity mismatch')
    pdf = (site/'book.pdf').read_bytes()
    if not pdf.startswith(b'%PDF-') or not pdf.rstrip().endswith(b'%%EOF'):
        raise ValueError('Invalid PDF')
    streams = re.findall(rb'<< /Length (\d+) >>\nstream\n([\s\S]*?)\nendstream', pdf)
    if not streams or any(int(n)!=len(b) for n,b in streams): raise ValueError('Invalid PDF stream length')
    with ZipFile(site/'book.epub') as z:
        if z.namelist()[0]!='mimetype' or z.read('mimetype')!=b'application/epub+zip' or z.getinfo('mimetype').compress_type!=0 or z.testzip() is not None:
            raise ValueError('Invalid EPUB archive')
        for name in z.namelist():
            if name.endswith(('.xml','.xhtml','.opf','.ncx')): ET.fromstring(z.read(name))
    return d,digest(raw),files


def attach(repo, factory, artifact):
    profiles = sibling('living-book-publication-profiles').load_profiles()
    receipt_path = artifact/'build-receipt.json'; receipt = json.loads(receipt_path.read_bytes())
    revision = receipt['corpus_revision']
    if git(repo,'rev-parse','HEAD').decode().strip()!=revision or git(factory,'rev-parse','HEAD').decode().strip()!=receipt['factory_revision']:
        raise ValueError('Working render checkout differs from build identity')
    entries = {item['book_id']:item for item in receipt['books']}
    for book,p in profiles.items():
        if 'working_projection_date' not in p: continue
        date=p['working_projection_date']; dest=artifact/book/'working'
        if dest.exists(): raise ValueError('Working layer already exists')
        with tempfile.TemporaryDirectory(prefix='lbf-working-') as td:
            out=Path(td)/'render'
            subprocess.run(['node',str(factory/'scripts/living-book.js'),'render',str(repo/'projects'/book),'--out',str(out),'--date',date,'--json'],check=True,stdout=subprocess.DEVNULL)
            dest.mkdir(); shutil.copytree(out/'site',dest/'site'); shutil.copy2(out/'receipt.json',dest/'receipt.json')
            _,sha,files=verify(repo,revision,book,p['canonical_host'],date,dest)
            entries[book]['working_projection_sha256']=sha
            entries[book]['working_artifacts']=files
    receipt_path.write_text(json.dumps(receipt,sort_keys=True,ensure_ascii=False,separators=(',',':'))+'\n')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo',type=Path,required=True); parser.add_argument('--factory',type=Path,required=True); parser.add_argument('--artifact',type=Path,required=True)
    a=parser.parse_args(); attach(a.repo.resolve(strict=True),a.factory.resolve(strict=True),a.artifact.resolve(strict=True))
