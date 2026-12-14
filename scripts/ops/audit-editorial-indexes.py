#!/usr/bin/env python3
"""Inventory editorial navigation surfaces across the declared publication profiles."""
import argparse
import importlib.util
import json
from pathlib import Path
import subprocess
from collections import Counter

ROOT=Path(__file__).resolve().parents[2]
spec=importlib.util.spec_from_file_location("profiles",Path(__file__).with_name("living-book-publication-profiles.py"))
profiles=importlib.util.module_from_spec(spec); spec.loader.exec_module(profiles)
SURFACES={"magazine.html","magazine/index.html","annexes.html","cases.html","manuscrit.html","book.html"}

def audit(root):
    books=profiles.load_profiles(root/"scripts/ops/living-book-publication-profiles.json")
    tracked=set(subprocess.check_output(["git","-C",str(root),"ls-files","projects/*/site/*"],text=True).splitlines())
    rows=[]
    for book,profile in books.items():
        site=root/"projects"/book/"site"
        declaration=site/"editorial-indexes.json"
        cfg=json.loads(declaration.read_text()) if declaration.is_file() else {"indexes":[]}
        declared={i["page"]:i["section"] for i in cfg["indexes"]}
        for page in sorted(SURFACES | set(declared)):
            path=site/page
            if str(path.relative_to(root)) not in tracked and page not in declared: continue
            if not path.is_file(): raise ValueError(f"Missing declared surface {book}/{page}")
            body=path.read_text()
            if page in declared: kind="declared"
            elif page=="book.html": kind="reader"
            elif "BEGIN_FEDERATED_FEED" in body: kind="federated"
            elif 'data-lbf-editorial-directory="resources" href="ressources/index.html"' in body:
                kind="directory"
            elif 'data-editorial-surface="authored-evidence"' in body:
                kind="authored"
            else: kind="review"
            rows.append({"book":book,"page":page,"kind":kind,
                         "federated_region":"BEGIN_FEDERATED_FEED" in body,
                         "section":declared.get(page),
                         "source_selection":cfg.get("source_selection","reader") if page in declared else None})
    return {"schema":"living-book.editorial-index-audit/v1","profile_count":len(books),
            "surface_count":len(rows),"counts":dict(Counter(r["kind"] for r in rows)),"surfaces":rows}

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("--repo",type=Path,default=ROOT)
    print(json.dumps(audit(p.parse_args().repo.resolve()),ensure_ascii=False,indent=2))
