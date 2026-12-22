#!/usr/bin/env python3
"""Build and validate public, unfrozen preview projections; no Git mutation."""
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[2]
PREFIX = "previews/en-preparation/"
SITE = "projects/capable/site/"


def digest(path):
    if path.is_symlink() or not path.is_file():
        raise ValueError("Nonregular output: " + str(path))
    data = path.read_bytes()
    if not data:
        raise ValueError("Empty output: " + str(path))
    return {"sha256": hashlib.sha256(data).hexdigest(), "bytes": len(data)}


def git(*args):
    return subprocess.check_output(["git", "-C", str(ROOT), *args])


def output_paths():
    manifest = json.loads((ROOT / PREFIX / "manifest.json").read_text())
    if manifest.get("status") != "public-en-preparation-non-gele":
        raise ValueError("Expected public working preview")
    pages = []
    for item in manifest["books"]:
        if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", item["id"]) or item["page"] != item["id"] + ".html":
            raise ValueError("Invalid preview page")
        pages.append(PREFIX + item["page"])
    if not {"capable", "1755", "rise-and-fall", "suicide-corse"} <= {x["id"] for x in manifest["books"]}:
        raise ValueError("Missing established working preview")
    indexes = json.loads((ROOT / SITE / "editorial-indexes.json").read_text())["indexes"]
    for entry in indexes:
        if not re.fullmatch(r"(?:[A-Za-z0-9_-]+/)*[A-Za-z0-9_-]+[.]html", entry["page"]):
            raise ValueError("Invalid index path")
        pages.append(SITE + entry["page"])
    return sorted(set(pages + [PREFIX + p for p in ("index.html", "manifest.json",
                            "capable.pdf", "capable.epub", "capable-formats.json")]))


def verify_outputs():
    paths = output_paths()
    files = {path: digest(ROOT / path) for path in paths}
    manifest = json.loads((ROOT / PREFIX / "manifest.json").read_text())
    for item in [*manifest["books"], {"inputs": manifest["related_sources"]}]:
        for source in item["inputs"]:
            p = ROOT / source["path"]
            if not p.resolve().is_relative_to(ROOT) or digest(p)["sha256"] != source["sha256"]:
                raise ValueError("Preview input digest mismatch: " + source["path"])
    formats = json.loads((ROOT / PREFIX / "capable-formats.json").read_text())
    capable = next(item for item in manifest["books"] if item["id"] == "capable")
    if (formats.get("status") != "en-preparation-non-gele"
            or formats.get("source_sha256") != capable["source_sha256"]
            or formats.get("html_sha256") != files[PREFIX + "capable.html"]["sha256"]):
        raise ValueError("Working format provenance mismatch")
    for kind in ("pdf", "epub"):
        name = "capable." + kind
        if formats[kind] != {"path": name, **files[PREFIX + name]}:
            raise ValueError("Working format digest mismatch: " + kind)
    with ZipFile(ROOT / PREFIX / "capable.epub") as z:
        if z.testzip() is not None:
            raise ValueError("Invalid EPUB")
    if not (ROOT / PREFIX / "capable.pdf").read_bytes().startswith(b"%PDF-"):
        raise ValueError("Invalid PDF")
    changed = {p.decode() for p in git("diff", "--name-only", "-z", "HEAD").split(b"\0") if p}
    if not changed <= set(paths):
        raise ValueError("Build changed non-projection paths")
    return files, sorted(changed)


def main():
    revision = git("rev-parse", "HEAD").decode().strip()
    for name in ("build-living-books-news-previews.py", "build-living-books-working-formats.py",
                 "test-living-books-preview-reconciliation.py"):
        subprocess.run([sys.executable, "-B", str(ROOT / "scripts" / name)],
                       cwd=ROOT, stdout=sys.stderr, check=True)
    files, changed = verify_outputs()
    if git("rev-parse", "HEAD").decode().strip() != revision:
        raise ValueError("Source revision changed")
    print(json.dumps({"schema": "living-books.preview-build/v1", "outcome": "BUILD_VERIFIED",
                      "source_revision": revision, "files": files, "changed": changed,
                      "publication": "not_attempted"}, sort_keys=True))


if __name__ == "__main__":
    main()
