#!/usr/bin/env python3
"""Resolve exact source images and optionally render a disposable cover preview."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import urllib.request

ROOT = Path(__file__).resolve().parent


def verify(data, item):
    if len(data) != item["bytes"] or hashlib.sha256(data).hexdigest() != item["sha256"]:
        raise ValueError(f"Content identity mismatch: {item['id']}")


def materialize(output):
    manifest = json.loads((ROOT / "iconography.json").read_text())
    output.mkdir(parents=True, exist_ok=True)
    results = []
    # Resolve all dependencies before replacing any output file.
    for item in manifest["assets"]:
        name = item["file"]
        if Path(name).name != name or not name.endswith(".jpg"):
            raise ValueError("Invalid asset filename")
        dest = output / name
        if dest.exists():
            verify(dest.read_bytes(), item)
            results.append((item, None))
            continue
        request = urllib.request.Request(item["resolution"]["url"], headers={"User-Agent": "CortiDocumentaryResearch/1.0 (https://corti.acorsica.org/)"})
        with urllib.request.urlopen(request, timeout=30) as response:
            data = response.read(item["bytes"] + 1)
        verify(data, item)
        results.append((item, data))
    for item, data in results:
        if data is not None:
            with tempfile.NamedTemporaryFile(dir=output, delete=False) as handle:
                handle.write(data)
                name = handle.name
            os.replace(name, output / item["file"])
        print(f"VERIFIED {item['id']} {item['bytes']} bytes {item['sha256']}")
    shutil.copyfile(ROOT / "cover.html", output / "cover.html")


def preview(output, factory):
    with tempfile.TemporaryDirectory(prefix="corti-cover-") as temp:
        temp = Path(temp)
        png = temp / "cover.png"
        subprocess.run(["chromium", "--headless", "--disable-gpu", "--no-first-run", "--disable-background-networking", f"--user-data-dir={temp / 'profile'}", "--window-size=660,850", f"--screenshot={png}", (output / "cover.html").as_uri()], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, timeout=60)
        code = """const sharp=require('sharp');(async()=>{const im=sharp(process.argv[1]);const m=await im.metadata();if(m.width!==660||m.height!==850)throw Error('Unexpected viewport');await im.extract({left:50,top:12,width:560,height:794}).jpeg({quality:90}).toFile(process.argv[2]);})().catch(e=>{console.error(e);process.exit(1)});"""
        subprocess.run(["node", "-e", code, str(png), str(temp / "preview.jpg")], cwd=factory, check=True, timeout=30)
        shutil.copyfile(temp / "preview.jpg", output / "preview.jpg")
    print("RENDERED preview.jpg (visual equivalence; no promise of identical bytes)")


def print_image(output, factory):
    """High-definition materialization of the same A5 HTML/CSS cover."""
    with tempfile.TemporaryDirectory(prefix="corti-cover-print-") as temp:
        temp = Path(temp)
        png = temp / "cover.png"
        subprocess.run(["chromium", "--headless", "--disable-gpu", "--no-first-run",
                        "--disable-background-networking", "--force-device-scale-factor=4",
                        f"--user-data-dir={temp / 'profile'}", "--window-size=660,850",
                        f"--screenshot={png}", (output / "cover.html").as_uri()],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, timeout=60)
        code = """const sharp=require('sharp');(async()=>{const im=sharp(process.argv[1]);const m=await im.metadata();if(m.width!==2640||m.height!==3400)throw Error('Unexpected print viewport');await im.extract({left:200,top:48,width:2240,height:3176}).removeAlpha().jpeg({quality:92,chromaSubsampling:'4:4:4'}).toFile(process.argv[2]);})().catch(e=>{console.error(e);process.exit(1)});"""
        subprocess.run(["node", "-e", code, str(png), str(temp / "cover-print.jpg")],
                       cwd=factory, check=True, timeout=30)
        shutil.copyfile(temp / "cover-print.jpg", output / "cover-print.jpg")
    manifest = json.loads((ROOT / "iconography.json").read_text())
    digest = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
    receipt = {
        "schema": "living-book.cover-materialization/v1",
        "book_id": manifest["book_id"], "format": "A5", "state": "working-proof",
        "inputs": {name: digest(ROOT / name) for name in ("iconography.json", "cover.html", "materialize.py")},
        "assets": {item["id"]: digest(output / item["file"]) for item in manifest["assets"]},
        "output": {"file": "cover-print.jpg", "sha256": digest(output / "cover-print.jpg"),
                   "bytes": (output / "cover-print.jpg").stat().st_size, "pixels": [2240, 3176]},
        "environment": {"chromium": subprocess.check_output(["chromium", "--version"], text=True).strip(),
                        "sharp": subprocess.check_output(["node", "-p", "require('sharp').versions.sharp"], cwd=factory, text=True).strip()},
        "equivalence": "visual; observed output digest, no guarantee of future byte identity"
    }
    (output / "cover-render.json").write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n")
    print("RENDERED cover-print.jpg, 2240 x 3176, verified source receipt cover-render.json")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--preview", action="store_true")
    parser.add_argument("--print-image", action="store_true")
    parser.add_argument("--factory", type=Path, default=Path("/srv/cogentia/repos/cogentia"))
    args = parser.parse_args()
    output = args.output.resolve()
    # Materialized bytes must not enter this Git checkout.
    repo = ROOT.parents[3]
    if output == repo or repo in output.parents:
        parser.error("--output must be outside the Git checkout")
    materialize(output)
    if args.preview:
        preview(output, args.factory.resolve())
    if args.print_image:
        print_image(output, args.factory.resolve())


if __name__ == "__main__":
    main()
