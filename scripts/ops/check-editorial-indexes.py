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
    receipt=json.loads((build/"receipt.json").read_text())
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
    print("DECLARED_RESOURCE_INDEX_PASS",book,list(out))
