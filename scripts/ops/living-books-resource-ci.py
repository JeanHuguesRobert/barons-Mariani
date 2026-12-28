#!/usr/bin/env python3
"""Provider-neutral resource build and verified artifact assembly."""
import argparse
import hashlib
import importlib.util
import os
import json
from pathlib import Path
import re
import shutil
import sys
import subprocess
import tempfile

BOOK = re.compile(r"[a-z0-9][a-z0-9-]*\Z")
SHA = re.compile(r"[a-f0-9]{64}\Z")
REV = re.compile(r"[a-f0-9]{40}\Z")


def batch(path):
    data = json.loads(Path(path).read_bytes())
    if data["schema"] != "living-book.resource-batch/v1":
        raise ValueError("Invalid Factory batch schema")
    entries = {}
    for item in data["books"]:
        book, digest = item["book_id"], item["input_sha256"]
        if not BOOK.fullmatch(book) or not SHA.fullmatch(digest) or book in entries:
            raise ValueError("Invalid or duplicate book fingerprint")
        entries[book] = item
    return entries


def fingerprints(entries):
    return {book: item["input_sha256"] for book, item in sorted(entries.items())}


def canonical(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode()


def plan(path):
    return hashlib.sha256(canonical(fingerprints(batch(path)))).hexdigest()


def finish(plan_path, result_path, cache, output, corpus_revision, factory_revision):
    planned, actual = batch(plan_path), batch(result_path)
    if fingerprints(planned) != fingerprints(actual):
        raise ValueError("Inputs changed between plan and build")
    if not REV.fullmatch(corpus_revision) or not REV.fullmatch(factory_revision):
        raise ValueError("Invalid immutable revision")
    cache = Path(cache).resolve(strict=True)
    output = Path(output)
    if output.exists():
        raise ValueError("CI artifact directory must be new")
    keep, summary, sites = set(), [], []
    for book, item in sorted(actual.items()):
        if item["status"] not in ("BUILT_VERIFIED", "REUSED_VERIFIED"):
            raise ValueError("Factory did not verify build")
        directory = cache / (book + "-" + item["input_sha256"])
        if directory.is_symlink() or Path(item["directory"]).resolve() != directory:
            raise ValueError("Unexpected cache directory")
        keep.add(directory.name)
        receipt = json.loads((directory / "receipt.json").read_bytes())
        if receipt["book_id"] != book or receipt["input_sha256"] != item["input_sha256"]:
            raise ValueError("Unexpected Factory receipt")
        if not receipt.get("selection_revision") or any(
                not source.get("source_revision") for source in receipt["resources"]):
            raise ValueError("CI projections require committed source provenance")
        # Transport only the provenance required by the existing release
        # assembler. Editorial dispositions and unresolved links stay local.
        projected = {key: receipt[key] for key in (
            "schema", "book_id", "input_sha256", "implementation_sha256",
            "selection_sha256", "selection_revision", "resources", "artifacts")}
        raw = canonical(projected) + b"\n"
        summary.append({"book_id": book, "input_sha256": item["input_sha256"],
                        "status": item["status"], "artifacts": receipt["artifacts"],
                        "projection_receipt_sha256": hashlib.sha256(raw).hexdigest()})
        sites.append((book, directory / "site", raw))
    output.mkdir()
    for book, site, raw in sites:
        shutil.copytree(site, output / book / "site")
        (output / book / "receipt.json").write_bytes(raw)
    result = {"schema": "living-book.resource-ci/v2", "outcome": "BUILD_VERIFIED",
              "corpus_revision": corpus_revision, "factory_revision": factory_revision,
              "books": summary, "publication": "not_attempted"}
    (output / "build-receipt.json").write_bytes(canonical(result) + b"\n")
    # Only current selected fingerprints remain in the runner cache.
    # Older remote caches expire under the platform policy.
    for item in cache.iterdir():
        if item.name not in keep:
            if item.is_symlink() or not item.is_dir():
                raise ValueError("Unexpected entry in dedicated resource cache")
            shutil.rmtree(item)
    return result


def git_revision(root):
    return subprocess.check_output(["git", "-C", str(root), "rev-parse", "HEAD"], text=True).strip()


def require_clean_inputs(root):
    if subprocess.check_output(["git", "-C", str(root), "status", "--porcelain",
                                "--untracked-files=normal"], text=True).strip():
        raise ValueError("Build requires committed input trees: " + str(root))


def build(repo, factory, cache, artifact, tracts, planned=None, profiles=None):
    """Run the same build locally or remotely; never publish or select a provider."""
    repo, factory = (Path(p).resolve(strict=True) for p in (repo, factory))
    cache, artifact, tracts = (Path(p).absolute() for p in (cache, artifact, tracts))
    for root in (repo, factory):
        require_clean_inputs(root)
    revision, factory_revision = git_revision(repo), git_revision(factory)
    spec = importlib.util.spec_from_file_location("build_verifier",
        Path(__file__).with_name("prepare-living-book-ci-releases.py"))
    verifier = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(verifier)
    if profiles is not None:
        if repo != factory:
            raise ValueError("Explicit profile build requires self-hosted source")
        if not re.fullmatch(r"projects/[a-z0-9-]+/deploy/publication-profiles\.json",profiles):
            raise ValueError("Invalid source publication profile locator")
        verifier.configure_profiles(verifier.profiles_module.load_profiles(repo/profiles), self_hosted=True)
    if verifier.pinned_factory(repo, revision) != factory_revision:
        raise ValueError("Factory checkout differs from committed pin")
    paths = [p.resolve() for p in (cache, artifact, tracts)]
    for i, p in enumerate(paths):
        if any(p == q or p.is_relative_to(q) or q.is_relative_to(p)
               for q in [repo, factory, *paths[:i]]):
            raise ValueError("Build paths must be separate, outside the input trees")
    if artifact.exists() or artifact.is_symlink() or tracts.exists() or tracts.is_symlink():
        raise ValueError("Build outputs must be new")
    cache.mkdir(parents=True, exist_ok=True)
    if cache.is_symlink() or any(p.is_symlink() or not p.is_dir() or
        not re.fullmatch(r"[a-z0-9][a-z0-9-]*-[a-f0-9]{64}", p.name) for p in cache.iterdir()):
        raise ValueError("Expected a dedicated resource cache")
    env = {**os.environ, "LIVING_BOOK_FACTORY_REPO": str(factory)}
    node = ["node", str(factory / "scripts/living-book.js"), "build-resources", str(repo),
            "--out", str(cache)]
    def run(args, output=None):
        subprocess.run(args, cwd=repo, env=env, check=True,
                       stdout=output if output is not None else sys.stderr)
    # A failed run cannot expose a final build receipt at the requested destination.
    with tempfile.TemporaryDirectory(prefix=".resource-build-", dir=artifact.parent) as tmp, \
         tempfile.TemporaryDirectory(prefix=".tract-build-", dir=tracts.parent) as tt:
        root = Path(tmp)
        stage, tract_stage = root / "artifact", Path(tt) / "tracts"
        if planned is None:
            planned = root / "plan.json"
            with planned.open("xb") as f:
                run([*node, "--plan"], f)
        else:
            planned = Path(planned).resolve(strict=True)
        result = root / "result.json"
        with result.open("xb") as f:
            run(node, f)
        summary = finish(planned, result, cache, stage, revision, factory_revision)
        selected = {i["book_id"] for i in summary["books"]}
        for book in sorted(set(verifier.SITES)-selected):
            if book not in verifier.WORKING_BOOKS:
                raise ValueError("Missing selected resource or working reader: "+book)
            (stage/book).mkdir()
            summary["books"].append({"book_id":book,"status":"BUILT_VERIFIED"})
        (stage/"build-receipt.json").write_bytes(canonical(summary)+b"\n")
        ops = Path(__file__).resolve().parent
        profile_args = ["--profiles",str(repo/profiles)] if profiles is not None else []
        run([sys.executable, "-B", str(ops / "living-book-working-layer.py"),
             "--repo", str(repo), "--factory", str(factory), "--artifact", str(stage), *profile_args])
        run([sys.executable, "-B", str(ops / "check-editorial-indexes.py"),
             "--repo", str(repo), "--artifact", str(stage)])
        run([sys.executable, "-B", str(ops / "build-living-book-tract-models.py"),
             "--repo", str(repo), "--factory", str(factory), "--out", str(tract_stage),
             "--artifact", str(stage)])
        for source in (repo, factory):
            require_clean_inputs(source)
        if git_revision(repo) != revision or git_revision(factory) != factory_revision:
            raise ValueError("Build input revision changed")
        receipt, _, _ = verifier.verify_build(repo, revision, stage, revision)
        digest = hashlib.sha256((stage / "build-receipt.json").read_bytes()).hexdigest()
        # The artifact is the completion marker, published last. A retry uses
        # new destinations if interrupted between the two directory renames.
        tract_stage.rename(tracts)
        stage.rename(artifact)
        return {"outcome": receipt["outcome"], "corpus_revision": revision,
                "factory_revision": factory_revision, "receipt_sha256": digest,
                "books": len(receipt["books"]), "publication": "not_attempted"}


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "build":
        parser = argparse.ArgumentParser(description=build.__doc__)
        for arg in ("repo", "factory", "cache", "artifact", "tracts"):
            parser.add_argument("--" + arg, required=True, type=Path)
        parser.add_argument("--planned", type=Path)
        parser.add_argument("--profiles")
        args = parser.parse_args(sys.argv[2:])
        print(json.dumps(build(**vars(args)), sort_keys=True))
    elif len(sys.argv) == 3 and sys.argv[1] == "plan":
        print("fingerprint=" + plan(sys.argv[2]))
    elif len(sys.argv) == 8 and sys.argv[1] == "finish":
        result = finish(*sys.argv[2:])
        print("## Resource projection build — no publication\n")
        for item in result["books"]:
            print(f"- {item['book_id']}: {item['status']} ({len(item['artifacts'])} files)")
    else:
        raise SystemExit("usage: plan PLAN | finish PLAN RESULT CACHE OUTPUT CORPUS_SHA FACTORY_SHA")
