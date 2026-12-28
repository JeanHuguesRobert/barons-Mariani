#!/usr/bin/env python3
"""Consumer binding to the same immutable Factory pin as the resource CI.

Read only the reviewed Git blobs, never execute a dirty Factory worktree.
No fetch, installation, deployment or write into the consumer's source tree.
"""
import argparse
import importlib.util
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

ROOT=Path(__file__).resolve().parents[2]
WORKFLOW=ROOT/".github/workflows/living-books-resources.yml"
PREFIX="scripts/lib/living-book-factory/site/"
NAMES=("render-living-book-homepage.py","render-living-book-participation.py","render-campaigns.py",
       "living-book-homepage.css","render-site.py","render-editorial-index.py","editorial-edit.js")
_bundles={}

def pin():
    matches=re.findall(r"repository: JeanHuguesRobert/cogentia\s+ref: ([a-f0-9]{40})\b",WORKFLOW.read_text())
    if len(matches)!=1:
        raise ValueError("Expected one immutable Factory pin")
    return matches[0]

def checkout():
    explicit=os.environ.get("LIVING_BOOK_FACTORY_REPO")
    if explicit:
        return Path(explicit).resolve(strict=True)
    candidates=[ROOT/".factory", ROOT.parent/"cogentia"]
    logical=Path(os.environ.get("PWD",str(ROOT)))
    if logical.exists() and logical.resolve()==ROOT:
        candidates.append(logical.parent/"cogentia")
    for candidate in candidates:
        if candidate.is_dir() and (candidate/".git").exists():
            return candidate.resolve()
    raise ValueError("Factory checkout unavailable; set LIVING_BOOK_FACTORY_REPO")

def bundle(revision=None):
    repo=checkout()
    rev=revision if revision is not None else pin()
    if not re.fullmatch(r"[a-f0-9]{40}",rev):
        raise ValueError("Expected immutable Factory revision")
    key=(repo,rev)
    if key not in _bundles:
        found=subprocess.check_output(["git","-C",str(repo),"rev-parse","--verify",rev+"^{commit}"],text=True).strip()
        if found!=rev:
            raise ValueError("Factory pin differs from commit")
        staging=tempfile.TemporaryDirectory(prefix="living-book-factory-site-")
        try:
            root=Path(staging.name)
            for name in NAMES:
                raw=subprocess.check_output(["git","-C",str(repo),"show",rev+":"+PREFIX+name])
                (root/name).write_bytes(raw)
            _bundles[key]=staging
        except BaseException:
            staging.cleanup()
            raise
    return Path(_bundles[key].name)

def load(name, revision=None):
    if name not in NAMES or not name.endswith(".py"):
        raise ValueError("Unknown Factory site component")
    path=bundle(revision)/name
    spec=importlib.util.spec_from_file_location(name.removesuffix(".py"),path)
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project",nargs="?",type=Path)
    parser.add_argument("--check",action="store_true")
    parser.add_argument("--print-pin",action="store_true")
    args=parser.parse_args()
    if args.print_pin:
        print(pin())
        return
    if args.project is None:
        parser.error("Expected project directory")
    subprocess.run([sys.executable,str(bundle()/"render-site.py"),str(args.project),
                    *(["--check"] if args.check else [])],check=True)

if __name__=="__main__":
    main()
