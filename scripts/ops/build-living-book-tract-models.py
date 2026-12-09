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
        assert model['files'].keys()=={'tract.html','tract.pdf','tract-qr.svg','index.html'}
        for name,meta in model['files'].items():
            f=dest/name
            assert meta=={'sha256':sha(f),'size':f.stat().st_size}
        inputs={}
        for name in ('living-book.yml','manifest.yml','projections/back-cover.json','projections/edition-identity.json'):
            f=project/name
            if f.is_file():inputs[f.relative_to(repo).as_posix()]=sha(f)
        models.append({'book_id':project.name,'model_sha256':model['model_sha256'],'receipt_sha256':sha(dest/'tract.json'),
                       'contribution_url':model['contribution_url'],'inputs':inputs})
    receipt={'schema':'living-book.tract-build/v1','corpus_revision':git(repo,'rev-parse','HEAD'),
             'factory_revision':git(factory,'rev-parse','HEAD'),'publication':'not_attempted',
             'models':models}
    (out/'tract-build-receipt.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
    if args.artifact:
        artifact=args.artifact.resolve(strict=True)
        br=artifact/'build-receipt.json'
        data=json.loads(br.read_text())
        if data['corpus_revision']!=receipt['corpus_revision'] or data['factory_revision']!=receipt['factory_revision']:
            raise ValueError('Tract build identity differs from resource build')
        by_book={m['book_id']:m for m in models}
        if set(by_book)!={m['book_id'] for m in data['books']}:
            raise ValueError('Tract and resource book sets differ')
        for item in data['books']:
            book=item['book_id']
            shutil.copytree(out/book,artifact/book/'tract')
            item['tract_model']=by_book[book]
        br.write_text(json.dumps(data,sort_keys=True,ensure_ascii=False,separators=(',',':'))+'\n')
    print('LIVING_BOOK_TRACT_MODELS_PREPARED',len(models))

if __name__=='__main__':main()
