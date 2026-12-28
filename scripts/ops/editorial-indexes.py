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
    mode = cfg.pop("source_selection", "reader")
    if mode == "reader":
        manifest_path = prefix+"living-book.yml"
        manifest = yaml.safe_load(read(manifest_path))
        declared = manifest["projection"]["selection"]
        if not re.fullmatch(r"(?:[A-Za-z0-9_-]+/)*[A-Za-z0-9_-]+\.ya?ml", declared):
            raise ValueError("Invalid editorial selection path")
        data = yaml.safe_load(read(prefix+declared))
        if data.get("schema")!="living-book.selection/v0" or data.get("status")!="working" or data.get("frozen") is not False:
            raise ValueError("Expected explicitly working editorial selection")
    elif mode == "resources":
        # Legacy books already have an explicit, verified working resource selection.
        # Derive local editorial sections by their canonical directory, never by
        # enumerating the filesystem or duplicating the list of admitted sources.
        admitted = yaml.safe_load(read(prefix+"projections/resources-working.yml"))
        if admitted.get("schema")!="living-book.selection/v0" or admitted.get("status")!="working" or admitted.get("frozen",False) is not False:
            raise ValueError("Expected working resource selection")
        declared_routes = {item["source"]:item["route"].lstrip("/") for item in admitted["resources"]}
        if len(declared_routes)!=len(admitted["resources"]) or declared_routes!=resources:
            raise ValueError("Resource selection differs from verified routes")
        data = {key:[source for source in declared_routes if source.startswith(prefix+directory+"/")]
                for key,directory in (("chapters","manuscript"),("magazine","magazine"),
                                      ("cases","cases"),("annexes","annexes"))}
        if any(item.get("target")!="resource" for item in cfg["indexes"]):
            raise ValueError("Resource-selected indexes require resource targets")
    else:
        raise ValueError("Unknown editorial source selection")
    factory = sibling("factory-site")
    if Path(repo).resolve() == factory.checkout():
        # Self-hosted book: its immutable source revision is also the Factory.
        factory_revision = revision
    else:
        workflow = read(".github/workflows/living-books-resources.yml")
        pins = re.findall(r"repository: JeanHuguesRobert/cogentia\s+ref: ([a-f0-9]{40})\b", workflow)
        if pins != [factory.pin()]:
            raise ValueError("Editorial Factory differs from composition pin")
        factory_revision = pins[0]
    index = factory.load("render-editorial-index.py", factory_revision)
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
    config=json.loads(subprocess.check_output(["git","-C",str(repo),"show",revision+":"+prefix]))
    routes={item["source"]:item["route"].lstrip("/") for item in receipt["resources"]}
    needed={item["page"] for item in config["indexes"]}
    needed.update(item["reader"] for item in config["indexes"] if item.get("target")=="reader")
    if any(item.get("target")=="resource" for item in config["indexes"]):
        needed.update(routes.values())
    pages={}
    for name in sorted(needed):
        if name not in expected or not name.endswith(".html"):
            raise ValueError("Declared editorial page missing from composed release: "+name)
        if name in changes: raw=changes[name]
        elif name.startswith("ressources/"): raw=(build/"site"/name).read_bytes()
        else: raw=(base/name).read_bytes()
        pages[name]=raw.decode("utf-8")
    return {name:body.encode("utf-8") for name,body in project(repo,revision,book,pages,routes).items()}
