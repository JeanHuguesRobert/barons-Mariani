#!/usr/bin/env python3
"""Build and verify a declared working HTML/PDF/EPUB layer using the shared Factory.

The CI resource artifact carries only the three reader files and their receipt.
No live writes, frozen editions, or private source paths are part of this layer.
"""
import argparse
from datetime import date as calendar_date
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


def converge_reader_routes(payload, *, legacy_prefix='candidate'):
    """Publish the same working bytes at canonical and compatibility routes.

    Call only on a verified, explicitly non-frozen reader payload. No
    historical edition or unrelated path can be replaced by this function.
    """
    if legacy_prefix != 'candidate':
        raise ValueError('Unsupported compatibility reader prefix')
    aliases = {name: legacy_prefix + name[4:] for name in sorted(NAMES)}
    if any(alias not in payload for alias in aliases.values()):
        raise ValueError('Incomplete working reader trio')
    if any(name in payload and payload[name] != payload[alias]
           for name, alias in aliases.items()):
        raise ValueError('Conflicting working reader routes')
    return {**payload, **{name: payload[alias] for name, alias in aliases.items()}}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def git(repo, *args):
    return subprocess.check_output(['git', '-C', str(repo), *args])


def selection_identity(repo, revision, book):
    """Resolve the canonical manifest/selection from committed Git, not the clock.

    PyYAML is the only parser dependency of the Python delivery adapter.
    Reject duplicates rather than accepting a different date from the Factory.
    """
    import yaml
    class UniqueLoader(yaml.SafeLoader):
        pass
    def mapping(loader, node):
        result = {}
        for k, v in node.value:
            key = loader.construct_object(k, deep=True)
            if not isinstance(key, str) or key in result:
                raise ValueError('Duplicate or invalid YAML key')
            result[key] = loader.construct_object(v, deep=True)
        return result
    UniqueLoader.add_constructor('tag:yaml.org,2002:map', mapping)
    prefix = f'projects/{book}/'
    def read(path):
        mode = git(repo, 'ls-tree', revision, '--', path).decode().split()
        if not mode or mode[0] not in ('100644', '100755') or mode[1] != 'blob':
            raise ValueError('Missing or nonregular committed YAML: ' + path)
        raw = git(repo, 'show', revision+':'+path)
        data = yaml.load(raw, Loader=UniqueLoader)
        if not isinstance(data, dict): raise ValueError('Expected YAML mapping: '+path)
        return data, digest(raw)
    manifest_path = prefix+'living-book.yml'
    manifest, manifest_sha = read(manifest_path)
    if manifest.get('schema') != 'living-book/v1' or manifest.get('book', {}).get('id') != book:
        raise ValueError('Working manifest identity mismatch: '+book)
    selection = manifest.get('projection', {}).get('selection')
    if not isinstance(selection, str) or not re.fullmatch(r'(?:[a-zA-Z0-9_-]+/)*[a-zA-Z0-9_-]+\.ya?ml', selection):
        raise ValueError('Invalid working selection path: '+book)
    selection_path = prefix+selection
    data, selection_sha = read(selection_path)
    if data.get('status') != 'working' or data.get('frozen') is not False:
        raise ValueError('Expected explicitly non-frozen working selection: '+book)
    updated = data.get('updated')
    if isinstance(updated, calendar_date): updated = updated.isoformat()
    if not isinstance(updated, str) or not re.fullmatch(r'\d{4}-\d{2}-\d{2}', updated) or calendar_date.fromisoformat(updated).isoformat() != updated:
        raise ValueError('Expected explicit selection updated date: '+book)
    return updated, {manifest_path: manifest_sha, selection_path: selection_sha}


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
    expected_date, selection_inputs = selection_identity(repo, revision, book)
    if date != expected_date: raise ValueError('Working date differs from canonical selection')
    prefix = f'projects/{book}/'
    inputs = d.get('inputs')
    if not isinstance(inputs, dict) or not inputs or prefix+'living-book.yml' not in inputs or prefix+'site/index.html' not in inputs:
        raise ValueError('Incomplete working input provenance')
    if any(inputs.get(path) != sha for path, sha in selection_inputs.items()):
        raise ValueError('Working receipt lacks canonical selection provenance')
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


def attach(repo, factory, artifact, profile_path=None):
    loader = sibling('living-book-publication-profiles')
    profiles = loader.load_profiles(profile_path) if profile_path else loader.load_profiles()
    receipt_path = artifact/'build-receipt.json'; receipt = json.loads(receipt_path.read_bytes())
    revision = receipt['corpus_revision']
    if git(repo,'rev-parse','HEAD').decode().strip()!=revision or git(factory,'rev-parse','HEAD').decode().strip()!=receipt['factory_revision']:
        raise ValueError('Working render checkout differs from build identity')
    entries = {item['book_id']:item for item in receipt['books']}
    for book,p in profiles.items():
        if not p.get('working_projection'): continue
        date,_=selection_identity(repo,revision,book); dest=artifact/book/'working'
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
    parser.add_argument('--profiles',type=Path)
    a=parser.parse_args(); attach(a.repo.resolve(strict=True),a.factory.resolve(strict=True),a.artifact.resolve(strict=True),a.profiles)
