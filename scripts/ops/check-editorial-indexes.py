"""Exercise the actual common release inputs, without publication."""
import argparse
import importlib.util
import json
from pathlib import Path
import subprocess
spec=importlib.util.spec_from_file_location("indexes",Path(__file__).with_name("editorial-indexes.py"))
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
p=argparse.ArgumentParser()
p.add_argument("--repo",type=Path,required=True)
p.add_argument("--artifact",type=Path,required=True)
a=p.parse_args()
rev=subprocess.check_output(["git","-C",str(a.repo),"rev-parse","HEAD"],text=True).strip()
for config in sorted(a.repo.glob("projects/*/site/editorial-indexes.json")):
    book=config.parent.parent.name
    cfg=json.loads(config.read_text())
    if any(i.get("reader")=="candidate.html" for i in cfg["indexes"]): continue # legacy reader tested separately
    build=a.artifact/book
    receipt=json.loads((build/"receipt.json").read_text()) if (build/"receipt.json").is_file() else {"resources":[]}
    routes={r["source"]:r["route"].lstrip("/") for r in receipt["resources"]}
    pages={i["page"]:(config.parent/i["page"]).read_text() for i in cfg["indexes"]}
    for route in routes.values():
        pages[route]=(build/"site"/route).read_text()
    for i in cfg["indexes"]:
        if i["target"]=="reader":
            pages[i["reader"]]=(build/"working/site"/i["reader"]).read_text()
    out=m.project(a.repo,rev,book,pages,routes)
    assert out and all('id="'+i["list_id"]+'"' in out[i["page"]] for i in cfg["indexes"])
    assert m.project(a.repo,rev,book,{**pages,**out},routes)==out
    # Exercise the exact assembly hook with the rendered resource artifact.
    expected={name:{} for name in pages}
    changes={name:body.encode() for name,body in pages.items() if not name.startswith("ressources/")}
    assembled=m.release_indexes(a.repo,rev,book,config.parent,build,expected,changes,receipt)
    assert assembled=={name:body.encode() for name,body in out.items()}
    from html.parser import HTMLParser
    class Links(HTMLParser):
        def __init__(self, list_id):
            super().__init__(); self.list_id=list_id; self.active=False; self.hrefs=[]
        def handle_starttag(self, tag, attrs):
            a=dict(attrs)
            if tag=="ul" and a.get("id")==self.list_id: self.active=True
            if tag=="a" and self.active: self.hrefs.append(a["href"])
        def handle_endtag(self, tag):
            if tag=="ul" and self.active: self.active=False
    from urllib.parse import urljoin
    counts={}
    for i in cfg["indexes"]:
        links=Links(i["list_id"]); links.feed(out[i["page"]])
        assert len(links.hrefs)==len(set(links.hrefs))
        if cfg.get("source_selection")=="resources":
            directory={"chapters":"manuscript","magazine":"magazine","cases":"cases","annexes":"annexes"}[i["section"]]
            expected_routes=[route for source,route in routes.items() if source.startswith(f"projects/{book}/{directory}/") and not any(source.startswith(p) for p in i.get("exclude_prefixes",[]))]
            assert [urljoin("/"+i["page"],href).lstrip("/") for href in links.hrefs]==expected_routes
        counts[i["page"]]=len(links.hrefs)
    print("DECLARED_RESOURCE_INDEX_PASS",book,counts)
