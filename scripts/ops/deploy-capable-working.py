#!/usr/bin/env python3
"""Deploy Capable's non-frozen working edition into an immutable site release.

Source: verified origin/main Git objects, not the possibly dirty worktree.
Production execution requires the authorized host administrator; this file
does not confer privileges or modify frozen book.* artifacts.
"""
import argparse
import fcntl
import hashlib
from html.parser import HTMLParser
import importlib.util
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

DEFAULT_REPO = Path("/home/ubuntu/barons-Mariani")
DEFAULT_SITE = Path("/srv/www/capable")
ACTIVATION_KERNEL = Path("/usr/local/lib/operium/activate-living-book-release.py")
PREFIX = "previews/en-preparation/"
PREVIEW = ("capable.html", "capable.pdf", "capable.epub",
           "capable-formats.json", "manifest.json")
GUIDE_ASSETS = ("guide.html", "guide.js")
HOMEPAGE_ASSETS = ("index.html", "homepage.css", "assistants.html", "marche/index.html")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def git_blob(repo, revision, path):
    return subprocess.check_output(
        ["git", "-C", str(repo), "show", f"{revision}:{path}"],
        stderr=subprocess.DEVNULL,
    )


def validate_reader_structure(html):
    """Check the generator's stable anchors, not the author's prose."""
    opening = "source-" + digest(
        b"projects/capable/manuscript/00-ouverture.md"
    )[:12]
    required = (
        ("div", "part-livre"), ("section", opening),
        ("div", "part-magazine"), ("div", "part-cases"),
        ("div", "part-annexes"), ("details", "part-edition"),
    )
    required_ids = {anchor for _, anchor in required}

    class ReaderAnchors(HTMLParser):
        def __init__(self):
            super().__init__()
            self.found = []

        def handle_starttag(self, tag, attrs):
            for name, value in attrs:
                if name == "id" and value in required_ids:
                    self.found.append((tag, value))

    parser = ReaderAnchors()
    parser.feed(html)
    parser.close()
    if tuple(parser.found) != required:
        raise ValueError("Invalid reader structure: expected unique ordered book and editorial anchors")


def read_candidate(repo, revision):
    files = {name: git_blob(repo, revision, PREFIX + name) for name in PREVIEW}
    manifest = json.loads(files["manifest.json"])
    receipt = json.loads(files["capable-formats.json"])
    item = next(book for book in manifest["books"] if book["id"] == "capable")
    expected = item["source_sha256"]
    if receipt["source_sha256"] != expected or len(item["inputs"]) < 20:
        raise ValueError("Candidate source count/digest mismatch")
    if receipt["status"] != "en-preparation-non-gele":
        raise ValueError("Candidate is not marked working/non-frozen")
    for source in item["inputs"]:
        actual = digest(git_blob(repo, revision, source["path"]))
        if actual != source["sha256"]:
            raise ValueError(f"Stale source in preview: {source['path']}")
    html = files["capable.html"].decode("utf-8")
    if not ("Les collectivités territoriales ont droit aux adaptations" in html
            and "Pacte Républicain d&#x27;Effectivité" in html):
        raise ValueError("Article 72 candidate not found in HTML")
    validate_reader_structure(html)
    if not files["capable.pdf"].startswith(b"%PDF-"):
        raise ValueError("Invalid PDF")
    if not files["capable.epub"].startswith(b"PK"):
        raise ValueError("Invalid EPUB")
    for kind in ("pdf", "epub"):
        meta = receipt[kind]
        data = files[f"capable.{kind}"]
        if meta["sha256"] != digest(data) or meta["bytes"] != len(data):
            raise ValueError(f"Receipt mismatch: {kind}")
    site_page = git_blob(
        repo, revision, "projects/capable/site/en-preparation.html"
    ).decode("utf-8")
    if "en préparation" not in site_page and "en-preparation" not in site_page:
        raise ValueError("Unexpected canonical working page")
    case_page = git_blob(
        repo, revision, "projects/capable/site/cases.html"
    ).decode("utf-8")
    if ('https://capable.acorsica.org/cases.html' not in case_page
            or "brouillons non relus" not in case_page
            or "case-05-dematerialisation" not in case_page):
        raise ValueError("Unexpected Case du Reel index page")
    magazine_page = git_blob(
        repo, revision, "projects/capable/site/magazine.html"
    ).decode("utf-8")
    annexes_page = git_blob(
        repo, revision, "projects/capable/site/annexes.html"
    ).decode("utf-8")
    if ('https://capable.acorsica.org/magazine.html' not in magazine_page
            or "magazine/historique/2026-10-02" not in magazine_page
            or "en-preparation.html" not in magazine_page):
        raise ValueError("Magazine site page lacks canonical source recovery")
    if ('Annexes' not in annexes_page
            or 'Dossiers de recherche A1' not in annexes_page
            or 'cases.html' not in annexes_page):
        raise ValueError("Annexes source page is not current")
    guide_assets = {
        name: git_blob(repo, revision, "projects/capable/site/" + name)
        for name in GUIDE_ASSETS
    }
    if (b'id="compose-agent"' not in guide_assets["guide.html"]
            or b'data-guide-profile="capable"' not in guide_assets["guide.html"]
            or b'GUIDE_PROFILE + "-guide-opt-in"' not in guide_assets["guide.js"]
            or b'function postGuideStream' not in guide_assets["guide.js"]):
        raise ValueError("Guide assets lack scoped opt-in continuity or SSE")
    homepage_assets = {
        name: git_blob(repo, revision, "projects/capable/site/" + name)
        for name in HOMEPAGE_ASSETS
    }
    if (b'Libert' not in homepage_assets["index.html"] or
            b'href="marche/"' not in homepage_assets["index.html"] or
            b'id="prompt"' not in homepage_assets["assistants.html"] or
            b'La Marche du Soleil' not in homepage_assets["marche/index.html"]):
        raise ValueError("Homepage assets lack expected orientation paths")
    return files, item, site_page, case_page, magazine_page, annexes_page, guide_assets, homepage_assets


def localize_site_page(page):
    external = ("https://jeanhuguesrobert.github.io/"
                "barons-Mariani/previews/en-preparation/capable.html")
    raw = ("https://raw.githubusercontent.com/JeanHuguesRobert/"
           "barons-Mariani/main/previews/en-preparation/")
    if external not in page:
        raise ValueError("Canonical source page lacks the working-HTML link")
    return (page.replace(external, "candidate.html")
                .replace(raw + "capable.pdf", "candidate.pdf")
                .replace(raw + "capable.epub", "candidate.epub"))



def comparable_release_receipts(previous, requested):
    """Allow only a changed source commit for an identical immutable release."""
    normalize = lambda receipt: {
        key: value for key, value in receipt.items() if key != "revision"
    }
    return normalize(previous) == normalize(requested)

def require_legacy_base(existing):
    if (existing / "ressources").exists():
        raise ValueError("COMPOSED_OWNER_REQUIRED: legacy deploy cannot overwrite resource layer")
    receipt = existing / "candidate-deploy.json"
    if receipt.is_file() and json.loads(receipt.read_bytes()).get("schema") == "capable.canonical-working-deploy.v2":
        raise ValueError("COMPOSED_OWNER_REQUIRED: legacy deploy cannot overwrite composed release")


def perform_composed(site_root, expected_current, candidate, receipt_sha, apply, kernel):
    """Reuse the Operium activation kernel inside the existing owner entrypoint."""
    if site_root.name != "capable":
        raise ValueError("Unexpected Capable origin")
    return kernel.execute_capable_owner(site_root.parent, expected_current,
                                         candidate, receipt_sha, apply)


def installed_kernel():
    # Never import agent-writable source as root. The operator installs the
    # reviewed Operium module once into the existing owner's trusted path.
    for path in (ACTIVATION_KERNEL, *ACTIVATION_KERNEL.parents):
        st = path.lstat()
        if path.is_symlink() or st.st_uid != 0 or st.st_mode & 0o022:
            raise ValueError("Activation kernel path is not root-owned: " + str(path))
    spec = importlib.util.spec_from_file_location("living_book_activation", ACTIVATION_KERNEL)
    kernel = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(kernel)
    return kernel


def perform(repo, site_root, revision, apply):
    if not re.fullmatch(r"[0-9a-f]{40}", revision):
        raise ValueError("Revision must be an immutable 40-digit Git SHA")
    ref = subprocess.check_output(
        ["git", "-C", str(repo), "rev-parse", "origin/main"],
        text=True,
    ).strip()
    if ref != revision:
        raise ValueError("origin/main advanced; refresh and retry")
    files, item, site_page, case_page, magazine_page, annexes_page, guide_assets, homepage_assets = read_candidate(repo, revision)
    resolved = site_root.resolve()
    releases = resolved / "releases"
    current = resolved / "current"
    if not current.is_symlink() or not releases.is_dir():
        raise ValueError("Expected immutable-release layout is missing")
    existing = current.resolve(strict=True)
    if existing.parent != releases:
        raise ValueError("Current release resolves outside releases directory")
    require_legacy_base(existing)
    if not (existing / "book.html").is_file():
        raise ValueError("Current frozen/durable book is missing")
    new_page = localize_site_page(site_page)
    durable_hashes = {
        name: digest((existing / name).read_bytes())
        for name in ("book.html", "book.pdf", "book.epub")
    }
    version = digest(
        # Include every published preview blob, including the shared manifest
        # and format receipt. A change to another book may change the manifest
        # without changing Capable's reader files.
        b"".join(bytes.fromhex(digest(files[name])) for name in PREVIEW) +
        new_page.encode("utf-8") +
        case_page.encode("utf-8") + magazine_page.encode("utf-8") +
        annexes_page.encode("utf-8") +
        b"".join(guide_assets[name] for name in GUIDE_ASSETS) +
        b"".join(homepage_assets[name] for name in HOMEPAGE_ASSETS) +
        "".join(durable_hashes.values()).encode("ascii")
    )[:16]
    dest = releases / f"capable-work-{version}"
    results = {
        "schema": "capable.canonical-working-deploy.v1",
        "status": "working-non-frozen",
        "revision": revision,
        "source_sha256": item["source_sha256"],
        "input_count": len(item["inputs"]),
        "durable_book_sha256": durable_hashes,
        "release": dest.name,
        "case_page_sha256": digest(case_page.encode("utf-8")),
        "magazine_page_sha256": digest(magazine_page.encode("utf-8")),
        "annexes_page_sha256": digest(annexes_page.encode("utf-8")),
        "guide_assets_sha256": {name: digest(guide_assets[name]) for name in GUIDE_ASSETS},
        "homepage_assets_sha256": {name: digest(homepage_assets[name]) for name in HOMEPAGE_ASSETS},
        "files": {name: digest(files[name]) for name in PREVIEW},
    }
    if not apply:
        results["outcome"] = "DRY_RUN"
        return results

    # The lock is held through the copy, validation and atomic pointer swap.
    with open(resolved / ".capable-working-deploy.lock", "a+") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        # Recheck under the exact same lock as the composed owner.
        if current.resolve(strict=True) != existing:
            raise ValueError("Current changed since legacy preparation")
        require_legacy_base(existing)
        if dest.exists():
            stored = json.loads((dest / "candidate-deploy.json").read_text())
            # A later commit may change unrelated Corpus files without changing
            # a single deployed byte. The immutable release is content-addressed:
            # keep the original creation revision as provenance, rather than
            # rejecting an otherwise byte-identical deployment.
            if not comparable_release_receipts(stored, results):
                raise ValueError("Existing release differs from expected contents")
            results = dict(stored)
        else:
            staging = Path(tempfile.mkdtemp(prefix=".capable-work-", dir=releases))
            try:
                shutil.copytree(existing, staging, dirs_exist_ok=True)
                # Keep book.html/book.pdf/book.epub and dated editions exactly as served.
                for name in ("book.html", "book.pdf", "book.epub"):
                    if digest((staging / name).read_bytes()) != digest(
                        (existing / name).read_bytes()
                    ):
                        raise ValueError("Durable book changed during staging")
                (staging / "candidate.html").write_bytes(files["capable.html"])
                (staging / "candidate.pdf").write_bytes(files["capable.pdf"])
                (staging / "candidate.epub").write_bytes(files["capable.epub"])
                (staging / "candidate-manifest.json").write_bytes(files["manifest.json"])
                (staging / "candidate-formats.json").write_bytes(
                    files["capable-formats.json"]
                )
                (staging / "en-preparation.html").write_text(
                    new_page, encoding="utf-8"
                )
                (staging / "cases.html").write_text(
                    case_page, encoding="utf-8"
                )
                (staging / "magazine.html").write_text(
                    magazine_page, encoding="utf-8"
                )
                (staging / "annexes.html").write_text(
                    annexes_page, encoding="utf-8"
                )
                for name in HOMEPAGE_ASSETS:
                    destination = staging / name
                    destination.parent.mkdir(parents=True, exist_ok=True)
                    destination.write_bytes(homepage_assets[name])
                for name in GUIDE_ASSETS:
                    (staging / name).write_bytes(guide_assets[name])
                (staging / "candidate-deploy.json").write_text(
                    json.dumps(results, indent=2, ensure_ascii=False) + "\n",
                    encoding="utf-8"
                )
                os.rename(staging, dest)
            finally:
                if staging.exists():
                    shutil.rmtree(staging)
        if current.resolve() != dest:
            temp_link = resolved / f".current-work-{os.getpid()}"
            try:
                temp_link.symlink_to(Path("releases") / dest.name)
                os.replace(temp_link, current)
            finally:
                if temp_link.is_symlink():
                    temp_link.unlink()
        if current.resolve() != dest:
            raise RuntimeError("Atomic release switch verification failed")
        results["outcome"] = "DEPLOYED_VERIFIED"
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--revision")
    mode.add_argument("--composed-candidate", type=Path)
    parser.add_argument("--expected-current")
    parser.add_argument("--receipt-sha256")
    parser.add_argument("--repo", type=Path, default=DEFAULT_REPO)
    parser.add_argument("--site-root", type=Path, default=DEFAULT_SITE)
    parser.add_argument("--test-root", action="store_true",
                        help="Explicitly permit tests in a temporary site root")
    parser.add_argument("--apply", action="store_true",
                        help="Create immutable release and atomically switch current")
    args = parser.parse_args()
    if not args.test_root and args.site_root != DEFAULT_SITE:
        parser.error("Custom site root is only allowed with --test-root")
    # A trusted administrative executor must never accept test-root, a
    # caller-supplied Git repository, or an alternate production filesystem.
    if os.geteuid() == 0 and (
        args.test_root
        or args.repo != DEFAULT_REPO
        or args.site_root != DEFAULT_SITE
    ):
        parser.error("Root deployment is restricted to the canonical repo/site")
    if args.composed_candidate is not None:
        if not args.expected_current or not args.receipt_sha256:
            parser.error("Composed activation requires exact current and receipt SHA-256")
        if args.apply and os.geteuid() != 0:
            parser.error("Composed production activation requires existing root owner")
    elif args.expected_current or args.receipt_sha256:
        parser.error("Composed arguments require --composed-candidate")
    try:
        if args.composed_candidate is not None:
            result = perform_composed(args.site_root, args.expected_current,
                                      args.composed_candidate, args.receipt_sha256,
                                      args.apply, installed_kernel())
        else:
            result = perform(args.repo, args.site_root, args.revision, args.apply)
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except Exception as error:
        print(f"DEPLOY_FAILED: {error}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
