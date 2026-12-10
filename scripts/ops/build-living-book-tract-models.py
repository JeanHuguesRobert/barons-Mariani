#!/usr/bin/env python3
"""Archive generic contribution models from the one pinned Factory. No publication."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import shutil

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def git(repo,*args):
    return subprocess.check_output(['git','-C',str(repo),*args],text=True).strip()

def attach_models(out, artifact, receipt):
    br = artifact/'build-receipt.json'
    data = json.loads(br.read_text())
    if any(data[k] != receipt[k] for k in ('corpus_revision', 'factory_revision')):
        raise ValueError('Tract build identity differs from resource build')
    by_book = {m['book_id']: m for m in receipt['models']}
    ids = [m['book_id'] for m in data['books']]
    if len(by_book) != len(receipt['models']) or len(set(ids)) != len(ids):
        raise ValueError('Duplicate tract or resource book identity')
    # Editorial onboarding precedes publication selection. Every resource book
    # must have a tract, but a manifest-only book has no resource transport yet.
    if not set(ids) <= by_book.keys():
        raise ValueError('Resource book missing its tract model')
    for book in ids:
        if not (out/book).is_dir() or not (artifact/book).is_dir() or (artifact/book/'tract').exists():
            raise ValueError('Missing source or occupied tract destination: '+book)
    for item in data['books']:
        book = item['book_id']
        shutil.copytree(out/book, artifact/book/'tract')
        item['tract_model'] = by_book[book]
    br.write_text(json.dumps(data,sort_keys=True,ensure_ascii=False,separators=(',',':'))+'\n')
    return sorted(by_book.keys()-set(ids))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo',required=True,type=Path)
    parser.add_argument('--factory',required=True,type=Path)
    parser.add_argument('--out',required=True,type=Path)
    parser.add_argument('--artifact',type=Path)
    args=parser.parse_args()
    repo=args.repo.resolve();factory=args.factory.resolve();out=args.out.resolve()
    out.mkdir()
    projects=sorted({Path(p).parent for p in git(repo,'ls-files','projects/*/living-book.yml','projects/*/manifest.yml').splitlines()
                     if len(Path(p).parts)==3})
    if not projects:raise ValueError('No declared Living Books')
    models=[]
    for rel in projects:
        project=repo/rel
        dest=out/project.name
        subprocess.run(['node',str(factory/'scripts/living-book.js'),'render-tract',str(project),'--out',str(dest)],check=True,stdout=subprocess.DEVNULL)
        model=json.loads((dest/'tract.json').read_text())
        assert model['book_id']==project.name
        assert model['mission']['kind']=='contribute-to-living-book'
        assert model['state']=='model-not-singularized'
        assert model['cartouche']['original_code'] is None and model['cartouche']['handwritten_code'] is None
        assert model['files'].keys()=={'tract.html','tract.pdf','tract-qr.svg','index.html','biographie.html','biographie.json'}
        for name,meta in model['files'].items():
            f=dest/name
            assert meta=={'sha256':sha(f),'size':f.stat().st_size}
        inputs={}
        for name in ('living-book.yml','manifest.yml','projections/back-cover.json','projections/edition-identity.json','projections/biography-references.json','projections/contributive-bindings.json','projections/contributive-observation.json'):
            f=project/name
            if f.is_file():inputs[f.relative_to(repo).as_posix()]=sha(f)
        models.append({'book_id':project.name,'model_sha256':model['model_sha256'],'receipt_sha256':sha(dest/'tract.json'),
                       'contribution_url':model['contribution_url'],'inputs':inputs})
    receipt={'schema':'living-book.tract-build/v1','corpus_revision':git(repo,'rev-parse','HEAD'),
             'factory_revision':git(factory,'rev-parse','HEAD'),'publication':'not_attempted',
             'models':models}
    (out/'tract-build-receipt.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
    if args.artifact:
        model_only = attach_models(out, args.artifact.resolve(strict=True), receipt)
        print('LIVING_BOOK_TRACT_MODEL_ONLY', json.dumps(model_only))
    print('LIVING_BOOK_TRACT_MODELS_PREPARED',len(models))

if __name__=='__main__':main()
