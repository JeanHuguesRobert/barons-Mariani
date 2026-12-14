"""Compose declared editorial indexes from committed sources and verified rendered pages."""
import importlib.util
import json
from pathlib import Path
import re
import subprocess


def sibling(name):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(name + ".py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def project(repo, revision, book, pages, resources):
    """Return only generated navigation surfaces; never mutate source or release.

    Caller supplies actual final target bytes from the verified release inputs.
    """
    prefix = f"projects/{book}/"
    def exists(path):
        return bool(subprocess.check_output(["git","-C",str(repo),"ls-tree",revision,"--",path]))
    def read(path):
        return subprocess.check_output(["git","-C",str(repo),"show",revision+":"+path]).decode("utf-8")
    config_path = prefix+"site/editorial-indexes.json"
    if not exists(config_path):
        return {}
    import yaml
    cfg = json.loads(read(config_path))
    manifest_path = prefix+"living-book.yml"
    if not exists(manifest_path):
        manifest_path = prefix+"manifest.yml"
    manifest = yaml.safe_load(read(manifest_path))
    declared = manifest["projection"]["selection"]
    if not re.fullmatch(r"(?:[A-Za-z0-9_-]+/)*[A-Za-z0-9_-]+\.ya?ml", declared):
        raise ValueError("Invalid editorial selection path")
    data = yaml.safe_load(read(prefix+declared))
    if data.get("schema")!="living-book.selection/v0" or data.get("status")!="working" or data.get("frozen") is not False:
        raise ValueError("Expected explicitly working editorial selection")
    factory = sibling("factory-site")
    workflow = read(".github/workflows/living-books-resources.yml")
    pins = re.findall(r"repository: JeanHuguesRobert/cogentia\s+ref: ([a-f0-9]{40})\b", workflow)
    if pins != [factory.pin()]:
        raise ValueError("Editorial Factory differs from composition pin")
    index = factory.load("render-editorial-index.py")
    def normalize(path):
        if not isinstance(path,str):
            raise ValueError("Expected editorial source path")
        result = path if path.startswith(("projects/","research/")) else prefix+path
        index.source_anchor(result)
        if not result.startswith((prefix,"research/")):
            raise ValueError("Source outside admitted editorial scope")
        return result
    selection = {}
    for key in ("chapters","magazine","cases","annexes"):
        values=data.get(key,[])
        if isinstance(values,str): values=[values]
        if not isinstance(values,list): raise ValueError("Expected ordered editorial selection")
        selection[key]=[normalize(p) for p in values]
    def title(path):
        raw=read(path)
        if raw.startswith("---\n"):
            _,sep,body=raw.partition("\n---\n")
            if sep: raw=body
        heading=re.search(r"^# ([^\n]+)",raw,re.M)
        if not heading: raise ValueError("Selected source has no visible title: "+path)
        return heading.group(1).strip()
    return index.project_declared_indexes(cfg,selection,title,pages,resources=resources)


def release_indexes(repo, revision, book, base, build, expected, changes, receipt):
    prefix=f"projects/{book}/site/editorial-indexes.json"
    if not subprocess.check_output(["git","-C",str(repo),"ls-tree",revision,"--",prefix]):
        return {}
    pages={}
    for name in expected:
        if not name.endswith(".html"): continue
        if name in changes: raw=changes[name]
        elif name.startswith("ressources/"): raw=(build/"site"/name).read_bytes()
        else: raw=(base/name).read_bytes()
        pages[name]=raw.decode("utf-8")
    routes={item["source"]:item["route"].lstrip("/") for item in receipt["resources"]}
    return {name:body.encode("utf-8") for name,body in project(repo,revision,book,pages,routes).items()}
