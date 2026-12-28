#!/usr/bin/env python3
"""Consume a verified local or remote build and prepare only changed site releases.

No root or new renderer. Explicit publication uses the existing owner broker.
The caller supplies the receipt of each already deployed resource release.
"""
import argparse
from contextlib import contextmanager
import hashlib
import os
import importlib.util
import json
from pathlib import Path
import re
import subprocess
import shutil
import stat
import tempfile
import zipfile

spec = importlib.util.spec_from_file_location("release", Path(__file__).with_name(
    "prepare-living-book-resource-release.py"))
release = importlib.util.module_from_spec(spec)
spec.loader.exec_module(release)

REPO = "JeanHuguesRobert/barons-Mariani"
WORKFLOW = ".github/workflows/living-books-resources.yml"
# Shared, declarative instance profiles; no book registry in executable code.
profiles_spec = importlib.util.spec_from_file_location("publication_profiles", Path(__file__).with_name(
    "living-book-publication-profiles.py"))
profiles_module = importlib.util.module_from_spec(profiles_spec)
profiles_spec.loader.exec_module(profiles_module)
SELF_HOSTED = False

def configure_profiles(profiles=None, *, self_hosted=False):
    """Select one committed source's operational profile set for this process."""
    global PROFILES, SITES, WORKING_LINK_PAGES, MANAGED_SITE_FILES, LAYOUTS, BOOTSTRAP, COMPOSERS, WORKING_BOOKS, SELF_HOSTED
    SELF_HOSTED = self_hosted
    PROFILES = profiles if profiles is not None else profiles_module.load_profiles()
    SITES = profiles_module.sites(PROFILES)
    WORKING_LINK_PAGES = {book: tuple(p.get("working_link_pages", ())) for book, p in PROFILES.items()}
    MANAGED_SITE_FILES = {book: tuple(p.get("managed_site_files", ())) for book, p in PROFILES.items()}
    LAYOUTS = {book: {k: p[k] for k in ("home_page", "entry_route", "navigation_container", "legacy_preview", "legacy_working_revision", "legacy_site_revision") if k in p}
               for book, p in PROFILES.items()}
    BOOTSTRAP = {book: p["bootstrap_site"] for book, p in PROFILES.items() if "bootstrap_site" in p}
    COMPOSERS = {book: p["composition_adapter"] for book, p in PROFILES.items() if "composition_adapter" in p}
    WORKING_BOOKS = {book for book, p in PROFILES.items() if p.get("working_projection")}

configure_profiles()
working_spec = importlib.util.spec_from_file_location("working_layer", Path(__file__).with_name("living-book-working-layer.py"))
working_layer = importlib.util.module_from_spec(working_spec)
working_spec.loader.exec_module(working_layer)



def composition_adapter(book):
    name = COMPOSERS.get(book)
    if name is None:
        return None
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(name + ".py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    if (getattr(module, "BOOK", None), getattr(module, "HOST", None)) != (book, SITES[book][1]):
        raise ValueError("Composition adapter identity differs from profile: " + book)
    return module


def previous_receipt(base, book, directory, adapter):
    previous = directory / base.name / "receipt.json"
    if not previous.exists() and not (base / "ressources").exists():
        return None
    if not previous.is_file() or previous.is_symlink():
        raise ValueError("Missing previous resource release receipt: " + book)
    old = json.loads(previous.read_bytes())
    # Both ordinary and composed releases must match their complete
    # inventory. The adapter owns only the release naming convention.
    expected_name = (adapter.release_name(old) if adapter is not None
                     else book + ("-site-" if old.get("schema") == "living-book.initial-site-release/v1"
                                  else "-resources-") + old["tree_sha256"])
    if (old.get("book_id") != book
            or old.get("release") != base.name
            or old.get("tree_sha256") != release.digest(release.canonical(old["files"]))
            or base.name != expected_name
            or release.inventory(base) != old["files"]):
        raise ValueError("Previous immutable release differs from receipt: " + book)
    return previous


def committed_site(repo, revision, prefix, destination):
    """Materialize only the explicitly declared committed site tree."""
    entries = release.git(repo, "ls-tree", "-r", "-z", revision, "--", prefix + "/")
    destination.mkdir()
    for entry in entries.split(b"\x00"):
        if not entry:
            continue
        metadata, name = entry.decode().split("\t", 1)
        mode, kind, _ = metadata.split(" ")
        if kind != "blob" or mode not in ("100644", "100755") or not name.startswith(prefix + "/"):
            raise ValueError("Unsupported bootstrap site entry")
        relative = name[len(prefix)+1:]
        path = Path(relative)
        if path.is_absolute() or any(part in ("", ".", "..") for part in relative.split("/")):
            raise ValueError("Unsafe bootstrap file")
        target = destination / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(release.git_bytes(repo, revision, name))
    if not (destination / "index.html").is_file():
        raise ValueError("Bootstrap site lacks committed homepage")


def pinned_factory(repo, revision):
    if SELF_HOSTED:
        return revision
    workflow = release.git_bytes(repo, revision, WORKFLOW).decode()
    pins = re.findall(r"repository: JeanHuguesRobert/cogentia\s+ref: ([a-f0-9]{40})\b", workflow)
    if len(pins) != 1:
        raise ValueError("Expected one pinned Factory revision")
    return pins[0]


def verify_run(run, repo, revision):
    """Authenticate the run's origin and require an ancestor of the composition."""
    built = run.get("head_sha")
    if (run.get("repository", {}).get("full_name") != REPO
            or run.get("head_repository", {}).get("full_name") != REPO
            or run.get("path") != WORKFLOW
            or run.get("head_branch") != "main"
            or not isinstance(built, str) or not re.fullmatch(r"[0-9a-f]{40}", built)
            or run.get("event") not in ("push", "workflow_dispatch")
            or run.get("status") != "completed"
            or run.get("conclusion") != "success"
            or not isinstance(run.get("id"), int)
            or not isinstance(run.get("run_attempt"), int)):
        raise ValueError("Expected successful canonical CI run")
    if release.git(repo, "rev-parse", "origin/main").decode().strip() != revision:
        raise ValueError("Composition revision is not current origin/main")
    if subprocess.run(["git", "-C", str(repo), "merge-base", "--is-ancestor",
                       built, revision], check=False).returncode != 0:
        raise ValueError("CI build revision is not an ancestor of composition")
    return built


SELECTION = "projections/resources-working.yml"
CI_ADAPTER = "scripts/ops/living-books-resource-ci.py"


def committed_entries(repo, revision):
    entries = {}
    for raw in release.git(repo, "ls-tree", "-r", "-z", "--full-tree", revision).split(b"\x00"):
        if not raw:
            continue
        meta, name = raw.decode().split("\t", 1)
        mode, kind, oid = meta.split(" ")
        entries[name] = (mode, kind, oid)
    return entries


def prove_equivalent_inputs(repo, built, revision, projections):
    """Conservative proof on committed Git objects, never a mutable checkout.

    The pinned renderer resolves relative links via realpath; without symlinks
    or submodules, unchanged selected paths have the same link resolution.
    Compare full manifests (stronger than comparing just title/id/language)
    and file-changing Git revisions as used by the Factory fingerprint.
    """
    if built == revision:
        return "EXACT_REVISION"
    before, after = (committed_entries(repo, ref) for ref in (built, revision))
    if any(mode not in ("100644", "100755") or kind != "blob"
           for tree in (before, after) for mode, kind, _ in tree.values()):
        raise ValueError("Cross-revision proof unavailable for non-regular Git tree entries")
    selection_paths = {f"projects/{book}/{SELECTION}" for book in projections}
    for tree in (before, after):
        actual = {name for name in tree if re.fullmatch(
            r"projects/[^/]+/projections/resources-working\.yml", name)}
        if actual != selection_paths:
            raise ValueError("Declared resource selection set changed")
    def equal(path, optional=False):
        if before.get(path) != after.get(path) or (not optional and path not in before):
            raise ValueError("Effective resource dependency changed: " + path)
    def provenance(path, expected):
        equal(path)
        for ref in (built, revision):
            actual = release.git(repo, "log", "-1", "--format=%H", ref, "--", path).decode().strip()
            if actual != expected:
                raise ValueError("Effective resource provenance changed: " + path)
    for path in (WORKFLOW, CI_ADAPTER):
        equal(path)
    for book, pr in projections.items():
        equal(f"projects/{book}/living-book.yml")
        provenance(f"projects/{book}/{SELECTION}", pr["selection_revision"])
        for src in pr["resources"]:
            provenance(src["source"], src["source_revision"])
    return "EQUIVALENT_DEPENDENCIES"


def validate_artifact_metadata(meta, run):
    name = f"living-books-resource-build-{run['id']}-{run['run_attempt']}"
    linked = meta.get("workflow_run") or {}
    if (meta.get("name") != name
            or type(meta.get("id")) is not int or meta["id"] <= 0
            or meta.get("expired") is not False
            or type(meta.get("size_in_bytes")) is not int or meta["size_in_bytes"] <= 0
            or not re.fullmatch(r"sha256:[0-9a-f]{64}", meta.get("digest") or "")
            or linked.get("id") != run["id"]
            or linked.get("head_branch") != "main"
            or linked.get("head_sha") != run["head_sha"]
            or linked.get("repository_id") != run["repository"]["id"]
            or linked.get("head_repository_id") != run["head_repository"]["id"]):
        raise ValueError("Artifact identity, provenance or digest mismatch")
    return meta


def unpack_verified_archive(archive, meta, destination):
    """Verify the actual transport bytes, then extract only regular expected paths."""
    with archive.open("rb") as f:
        actual = "sha256:" + hashlib.file_digest(f, "sha256").hexdigest()
    if actual != meta["digest"] or archive.stat().st_size != meta["size_in_bytes"]:
        raise ValueError("Transport archive digest or size mismatch")
    allowed = {f"{book}/receipt.json" for book in SITES} | {"build-receipt.json"}
    allowed |= {f"{book}/working/receipt.json" for book in WORKING_BOOKS}
    allowed |= {f"{book}/working/site/{name}" for book in WORKING_BOOKS for name in working_layer.NAMES}
    tract_allowed={f"{book}/tract/{name}" for book in SITES for name in release.tract_layer().NAMES}
    tract_legacy={f"{book}/tract/{name}" for book in SITES for name in release.tract_layer().LEGACY_NAMES}
    with zipfile.ZipFile(archive) as z:
        entries = z.infolist()
        names = set()
        for item in entries:
            name = item.filename
            valid = name in allowed or name in tract_allowed or any(re.fullmatch(
                re.escape(book) + r"/site/ressources/[a-z0-9][a-z0-9-]*\.html", name)
                for book in SITES)
            mode = stat.S_IFMT(item.external_attr >> 16)
            if (not valid or name != item.orig_filename or name in names or item.is_dir()
                    or mode not in (0, stat.S_IFREG) or item.flag_bits & 1):
                raise ValueError("Unexpected, duplicate or nonregular archive member: " + name)
            names.add(name)
        if not allowed <= names or (names & tract_allowed and (names & tract_allowed) not in (tract_allowed,tract_legacy)):
            raise ValueError("Incomplete transport archive")
        destination.mkdir()
        for item in entries:
            target = destination / item.filename
            target.parent.mkdir(parents=True, exist_ok=True)
            with z.open(item) as src, target.open("xb") as dst:
                shutil.copyfileobj(src, dst)
            if target.stat().st_size != item.file_size:
                raise ValueError("Extracted member size mismatch")
    return {"archive_sha256": actual, "archive_bytes": archive.stat().st_size,
            "member_count": len(names)}


@contextmanager
def receive_ci_artifact(run):
    """Retrieve by reference, using the existing authenticated GitHub client.

    This is a transport receipt, not a COP grant or a publication receipt.
    The caller separately checks run admission and effective dependencies.
    """
    endpoint = f"repos/{REPO}/actions/runs/{run['id']}/artifacts?per_page=100"
    rows = subprocess.check_output(["gh", "api", "--paginate", endpoint,
                                    "--jq", ".artifacts[] | @json"]).splitlines()
    name = f"living-books-resource-build-{run['id']}-{run['run_attempt']}"
    matches = [m for m in map(json.loads, rows) if m.get("name") == name]
    if len(matches) != 1:
        raise ValueError("Expected exactly one artifact for the run attempt")
    listed = validate_artifact_metadata(matches[0], run)
    ref = f"repos/{REPO}/actions/artifacts/{listed['id']}"
    meta = validate_artifact_metadata(
        json.loads(subprocess.check_output(["gh", "api", ref])), run)
    keys = ("id", "name", "digest", "size_in_bytes", "workflow_run")
    if any(listed[k] != meta[k] for k in keys):
        raise ValueError("Artifact metadata changed during retrieval")
    with tempfile.TemporaryDirectory(prefix="living-book-ci-transfer-") as tmp:
        root = Path(tmp)
        archive = root / "artifact.zip"
        with archive.open("xb") as f:
            subprocess.run(["gh", "api", ref + "/zip"], stdout=f, check=True)
        destination = root / "content"
        evidence = unpack_verified_archive(archive, meta, destination)
        yield destination, {
            "schema": "living-book.github-artifact-reception/v1",
            "provider": "github-actions",
            "artifact_ref": f"https://api.github.com/{ref}",
            "artifact_id": meta["id"], "artifact_name": name,
            "repository": REPO, "repository_id": run["repository"]["id"],
            "workflow": WORKFLOW, "workflow_id": run.get("workflow_id"),
            "run_id": run["id"], "run_attempt": run["run_attempt"],
            "build_revision": run["head_sha"], "visibility": "public",
            **evidence, "outcome": "TRANSPORT_VERIFIED", "grants_authority": False,
        }


def verify_build(repo, revision, artifact, built):
    """Common build receipt, source provenance and byte checks, independent of transport."""
    receipt = json.loads((artifact / "build-receipt.json").read_bytes())
    if (receipt.get("schema") != "living-book.resource-ci/v2"
            or receipt.get("outcome") != "BUILD_VERIFIED"
            or receipt.get("publication") != "not_attempted"
            or receipt.get("corpus_revision") != built
            or receipt.get("factory_revision") != pinned_factory(repo, built)
            or receipt.get("factory_revision") != pinned_factory(repo, revision)):
        raise ValueError("CI receipt revision or contract mismatch")
    books = receipt["books"]
    ids = [item["book_id"] for item in books]
    if len(ids) != len(set(ids)) or set(ids) != set(SITES):
        raise ValueError("Unexpected books in CI artifact")
    if {p.name for p in artifact.iterdir()} != {"build-receipt.json", *ids}:
        raise ValueError("Unexpected artifact entries")
    projections = {}
    if SELF_HOSTED and built != revision:
        raise ValueError("Self-hosted delivery requires exact source revision")
    tract_required = SELF_HOSTED or "# tract-layer-required/v1" in release.git_bytes(repo,built,WORKFLOW).decode()
    if tract_required and not all("tract_model" in item for item in books):
        raise ValueError("Missing declared tract models in CI receipt")
    for item in books:
        book = item["book_id"]
        if item["status"] not in ("BUILT_VERIFIED", "REUSED_VERIFIED"):
            raise ValueError("Unverified CI artifact")
        build = artifact / book
        resource_selected = bool(release.git(repo, "ls-tree", built, "--", f"projects/{book}/{SELECTION}"))
        expected_entries = ({"site", "receipt.json"} if resource_selected else set()) | ({"working"} if book in WORKING_BOOKS else set()) | ({"tract"} if "tract_model" in item else set())
        if build.is_symlink() or {p.name for p in build.iterdir()} != expected_entries:
            raise ValueError("Unexpected projection build entries")
        pr = None
        if resource_selected:
            pr, digest, _ = release.verify_resource_build(repo, built, book, build)
            if (digest != item["projection_receipt_sha256"]
                    or pr["input_sha256"] != item["input_sha256"]
                    or pr["artifacts"] != item["artifacts"]):
                raise ValueError("CI-to-projection receipt mismatch")
        elif book not in WORKING_BOOKS or any(k in item for k in ("projection_receipt_sha256","input_sha256","artifacts")):
            raise ValueError("Reader-only delivery requires a declared working layer without resource claims")
        if book in WORKING_BOOKS:
            wr, ws, wf = working_layer.verify(repo, built, book, SITES[book][1], working_layer.selection_identity(repo, built, book)[0], build / "working")
            if ws != item.get("working_projection_sha256") or wf != item.get("working_artifacts"):
                raise ValueError("CI-to-working receipt mismatch")
            # Recheck committed source inputs at the exact composition revision.
            working_layer.verify(repo, revision, book, SITES[book][1], working_layer.selection_identity(repo, revision, book)[0], build / "working")
            if built != revision:
                profile_path = "scripts/ops/living-book-publication-profiles.json"
                if release.git_bytes(repo, built, profile_path) != release.git_bytes(repo, revision, profile_path):
                    raise ValueError("Working publication profile changed")
                if committed_entries(repo, built).keys() != committed_entries(repo, revision).keys():
                    raise ValueError("Working link target inventory changed; require fresh CI")
        elif "working_projection_sha256" in item or "working_artifacts" in item:
            raise ValueError("Unexpected undeclared working projection")
        if "tract_model" in item:
            layer=release.tract_layer()
            if (SELF_HOSTED or "# tract-biography-required/v1" in release.git_bytes(repo,built,WORKFLOW).decode()) and {p.name for p in (build/"tract").iterdir()}!=layer.NAMES:
                raise ValueError("Missing declared biography layer")
            for rev in {built,revision}:
                layer.verify(repo,rev,book,SITES[book][1],build/"tract",item["tract_model"])
        if pr is not None:
            projections[book] = pr
    freshness = prove_equivalent_inputs(repo, built, revision, projections)
    return receipt, projections, {"build_revision": built, "composition_revision": revision,
                                 "freshness": freshness}


def verify_transfer(repo, revision, artifact, run):
    built = verify_run(run, repo, revision)
    receipt, projections, delivery = verify_build(repo, revision, artifact, built)
    return receipt, projections, {**delivery, "ci_run_id": run["id"],
                                  "ci_run_attempt": run["run_attempt"]}


def verify_local_artifact(repo, revision, artifact, expected_receipt_sha256):
    """Local custody, exact canonical source only; no fabricated provider attestation."""
    if release.git(repo, "rev-parse", "origin/main").decode().strip() != revision:
        raise ValueError("Composition revision is not current origin/main")
    if not re.fullmatch(r"[a-f0-9]{64}", expected_receipt_sha256 or ""):
        raise ValueError("Expected local build receipt SHA-256 required")
    if artifact.is_symlink() or not artifact.is_dir():
        raise ValueError("Invalid local artifact directory")
    for entry in artifact.rglob("*"):
        if entry.is_symlink() or not (entry.is_file() or entry.is_dir()):
            raise ValueError("Nonregular local artifact member")
    actual = release.digest((artifact / "build-receipt.json").read_bytes())
    if actual != expected_receipt_sha256:
        raise ValueError("Local build receipt digest mismatch")
    receipt, projections, delivery = verify_build(repo, revision, artifact, revision)
    return receipt, projections, {**delivery, "transport": {
        "provider": "local-filesystem", "receipt_sha256": actual,
        "execution_attestation": "not_inferred_from_files",
        "grants_authority": False}}


def activation_request(book, host, current, base, out, result, adapter):
    """Handoff data only; the request confers no authority to activate."""
    if result["outcome"] not in ("RELEASE_PREPARED", "BOOTSTRAP_PREPARED"):
        return None
    initial = base is None
    if initial and (adapter is not None or result.get("schema") != "living-book.initial-site-release/v1"):
        return None
    candidate = out.resolve(strict=True) / result["release"]
    raw = (candidate / "receipt.json").read_bytes()
    stored = json.loads(raw)
    if initial:
        expected = {**stored, "outcome": "BOOTSTRAP_PREPARED", "publication": "origin_not_provisioned"}
        if result != expected or current.exists() or current.is_symlink():
            raise ValueError("Initial activation handoff differs from prepared release or absent current")
    elif stored != result or current.resolve(strict=True) != base:
        raise ValueError("Activation handoff differs from prepared release or current")
    request = {"schema": "living-book.activation-request/v1",
            "status": "EXISTING_OWNER_REQUIRED" if adapter is not None else "PREPARED_NOT_AUTHORIZED",
            "deployment_owner": result.get("deployment_owner", "existing site owner"),
            "book_id": book, "origin_slug": current.parent.name, "canonical_host": host,
            "expected_current": "@absent" if initial else base.name, "candidate": str(candidate),
            "receipt_sha256": release.digest(raw), "tree_sha256": result["tree_sha256"],
            "site_owner_uid": (current.parent.parent if initial else current.parent).stat().st_uid, "grants_authority": False}
    if adapter is not None and COMPOSERS.get(book):
        request["composition_adapter"] = COMPOSERS[book]
    return request


def consume(repo, revision, artifact, out, previous_dir, run, webroot=Path("/srv/www"), selected_books=None):
    verified = verify_transfer(repo, revision, artifact, run)
    return prepare_verified(repo, revision, artifact, out, previous_dir, verified,
                            webroot=webroot, selected_books=selected_books)


def prepare_verified(repo, revision, artifact, out, previous_dir, verified,
                     webroot=Path("/srv/www"), selected_books=None):
    receipt, projections, delivery = verified
    books = receipt["books"]
    if selected_books:
        selected = set(selected_books)
        if not selected <= {item["book_id"] for item in books}:
            raise ValueError("Requested book missing from verified CI build")
        books = [item for item in books if item["book_id"] in selected]
    plans, results = [], []
    # Verify the whole transfer before assembling any candidate.
    for item in books:
        book = item["book_id"]
        build = artifact / book
        slug, host = SITES[book]
        adapter = composition_adapter(book)
        current = webroot / slug / "current"
        if not current.exists() and not current.is_symlink() and book in BOOTSTRAP:
            plans.append((book, host, current, None, build, None, adapter))
            continue
        if not current.is_symlink() or current.resolve().parent != (webroot / slug / "releases").resolve():
            raise ValueError("Unexpected current release layout")
        base = current.resolve(strict=True)
        previous = previous_receipt(base, book, previous_dir, adapter)
        plans.append((book, host, current, base, build, previous, adapter))
    for book, host, current, base, build, previous, adapter in plans:
        if base is None:
            with tempfile.TemporaryDirectory(prefix="living-book-bootstrap-") as tmp:
                staged = Path(tmp) / "site"
                committed_site(repo, revision, BOOTSTRAP[book], staged)
                r = release.prepare(repo, revision, book, host, staged, build, out,
                                    working_link_pages=WORKING_LINK_PAGES.get(book, ()),
                                    working_date=working_layer.selection_identity(repo, revision, book)[0] if book in WORKING_BOOKS else None, initial=True, **LAYOUTS.get(book, {}))
            if current.exists() or current.is_symlink():
                raise ValueError("Current appeared during bootstrap: " + book)
            r = {**r, "outcome": "BOOTSTRAP_PREPARED", "publication": "origin_not_provisioned"}
        else:
            if adapter is not None:
                r = adapter.prepare(repo, revision, base, build, out, previous)
            else:
                r = release.prepare(repo, revision, book, host, base, build, out, previous,
                                    WORKING_LINK_PAGES.get(book, ()), working_date=working_layer.selection_identity(repo, revision, book)[0] if book in WORKING_BOOKS else None, managed_site_files=MANAGED_SITE_FILES.get(book, ()), **LAYOUTS.get(book, {}))
            if current.resolve() != base:
                raise ValueError("Current changed during assembly: " + book)
        request = activation_request(book, host, current, base, out, r, adapter)
        results.append({**r, "activation_request": request} if request else r)
    results.sort(key=lambda r: r["book_id"])
    return {"schema": "living-book.resource-cd-preparation/v1",
            "corpus_revision": revision, "factory_revision": receipt["factory_revision"],
            "publication": "not_attempted", "delivery": delivery, "books": results}


PUBLICATION_INBOX = Path("/var/lib/cogentia-publication/inbox")

LOCAL_COMPUTE = Path("/var/lib/cogentia/state/living-books-compute")
LOCAL_ADAPTER = Path("/srv/cogentia/repos/operium/scripts/ops/reconcile-living-books-build.py")


def require_current_local_source(repo, revision):
    """The executable checkout and its profile/Factory bindings must be canonical."""
    implementation = Path(__file__).resolve().parents[2]
    if release.git(repo, "symbolic-ref", "--short", "HEAD").decode().strip() != "main":
        raise ValueError("Local publication requires canonical main checkout")
    if implementation != repo:
        if not SELF_HOSTED:
            raise ValueError("Unexpected publication source")
        implementation_revision = release.git(implementation, "ls-remote", "--exit-code", "origin", "refs/heads/main").decode().split()
        if len(implementation_revision) != 2 or implementation_revision[1] != "refs/heads/main" or subprocess.run(
                ["git","-C",str(implementation),"diff","--quiet",implementation_revision[0],"--","scripts",WORKFLOW],check=False).returncode:
            raise ValueError("Common publication implementation differs from main")
    # In the original pipeline the source is also the executable consumer.
    # For self-hosted delivery the common consumer was checked above; Factory
    # modules and editorial inputs are read from exact committed Git objects.
    # Never execute the mutable source scripts just because it hosts the book.
    if implementation == repo and subprocess.run(
            ["git", "-C", str(repo), "diff", "--quiet", revision, "--",
             "scripts", WORKFLOW], check=False).returncode:
        raise ValueError("Local publication implementation differs from main")
    remote = release.git(repo, "ls-remote", "--exit-code", "origin", "refs/heads/main").decode().split()
    if remote != [revision, "refs/heads/main"]:
        raise ValueError("Published main advanced; reconcile before publication")


@contextmanager
def receive_local_build(repo, revision, *, root=LOCAL_COMPUTE, adapter=LOCAL_ADAPTER):
    """Read the fixed ONA result under its existing custody lock.

    No compute admission, build, or publication authority is inferred from this read.
    An older or incomplete output is not selected as a substitute.
    """
    import fcntl
    spec = importlib.util.spec_from_file_location("local_compute", adapter)
    local = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(local)
    if not re.fullmatch(r"[a-f0-9]{40}", revision or ""):
        raise ValueError("Invalid local build revision")
    local.directory(root)
    with os.fdopen(os.open(root / "build.lock", os.O_RDONLY | os.O_NOFOLLOW), "rb") as lock:
        fcntl.flock(lock, fcntl.LOCK_SH | fcntl.LOCK_NB)
        local.directory(root / "builds")
        result = root / "builds" / revision
        r = local.verified_result(result, revision, pinned_factory(repo, revision))
        if not r:
            raise ValueError("Current local build not verified; reconcile compute first")
        artifact = result / "artifact"
        verified = verify_local_artifact(repo, revision, artifact, r["receipt_sha256"])
        yield artifact, verified


def publication_destination(args, parser):
    if args.publish:
        if not args.book:parser.error("--publish requires an explicit --book")
        if args.out is None:args.out=PUBLICATION_INBOX
        if args.out.resolve()!=PUBLICATION_INBOX:parser.error("--publish requires the dedicated publication inbox")
    elif args.out is None:parser.error("--out required for preparation without publication")


def complete_publication(result, args):
    if args.publish:
        result["publication_attempts"] = publish_prepared(result,args.out)
        result["publication"] = "attempted"
    print(json.dumps(result, ensure_ascii=False, indent=2))
    if args.publish and not all(x["ok"] for x in result["publication_attempts"]):
        raise SystemExit(1)


def publish_prepared(result, out, *, run=subprocess.run):
    """Submit exact prepared ordinary releases to the existing owner broker."""
    if out.resolve(strict=True) != PUBLICATION_INBOX:
        raise ValueError("Publication requires the dedicated owner-enrolled inbox")
    client = Path("/srv/cogentia/repos/operium/scripts/ops/publish-living-book-client.py")
    outcomes = []
    for item in result["books"]:
        if item["outcome"] == "CURRENT_VERIFIED":
            outcomes.append({"book_id":item["book_id"],"status":"CURRENT_VERIFIED","ok":True})
            continue
        request = item.get("activation_request", {})
        admitted=(request.get("status")=="PREPARED_NOT_AUTHORIZED" or
                  (request.get("status")=="EXISTING_OWNER_REQUIRED"
                   and item["book_id"] in COMPOSERS
                   and request.get("composition_adapter")==COMPOSERS[item["book_id"]]))
        if (not admitted or
                request.get("expected_current") in (None,"@absent") or
                request.get("candidate") != str(out/item["release"])):
            outcomes.append({"book_id":item["book_id"],"status":"OWNER_ROUTE_NOT_SUPPORTED","ok":False})
            continue
        args = ["/usr/bin/python3","-B",str(client),"--book",item["book_id"],
                "--release",item["release"],"--expected-current",request["expected_current"],
                "--receipt-sha256",request["receipt_sha256"]]
        try:
            completed = run(args,capture_output=True,text=True,timeout=155)
            lines = completed.stdout.splitlines()
            response = json.loads(lines[0]) if lines else {}
            ok = completed.returncode == 0 and response.get("ok") is True
            outcomes.append({"book_id":item["book_id"],"ok":ok,"broker":response,
                             "staging_cleaned":"STAGING_CLEANED" in lines})
        except (OSError,ValueError,subprocess.SubprocessError):
            outcomes.append({"book_id":item["book_id"],"ok":False,"status":"PUBLICATION_OUTCOME_UNKNOWN"})
    return outcomes


def latest_successful_run(repo,revision):
    """Discover the latest ancestor CI, waiting only for an already active run.
    The existing verifier still proves exact or equivalent inputs."""
    rows=json.loads(subprocess.check_output(
        ["gh","run","list","-R",REPO,"--workflow",Path(WORKFLOW).name,
         "--branch","main","--limit","10","--json","databaseId,headSha,status,conclusion"]))
    for row in rows:
        head=row.get("headSha")
        if (type(row.get("databaseId")) is not int or not isinstance(head,str)
                or not re.fullmatch(r"[a-f0-9]{40}",head)):
            raise ValueError("Invalid canonical CI listing")
        if subprocess.run(["git","-C",str(repo),"merge-base","--is-ancestor",head,revision],
                          stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL).returncode:
            continue
        if row.get("status")!="completed":
            import sys
            subprocess.run(["gh","run","watch",str(row["databaseId"]),"-R",REPO,
                            "--exit-status","--interval","5"],check=True,timeout=120,stdout=sys.stderr)
        elif row.get("conclusion")!="success":
            raise ValueError("Latest applicable canonical resource CI failed")
        return row["databaseId"]
    raise ValueError("No applicable canonical resource CI run")


def configure_source(repo, revision, profile_path):
    if profile_path is None:
        return
    if not re.fullmatch(r"projects/[a-z0-9-]+/deploy/publication-profiles\.json", profile_path):
        raise ValueError("Invalid source publication profile locator")
    factory = Path(os.environ.get("LIVING_BOOK_FACTORY_REPO", "/srv/cogentia/repos/cogentia")).resolve()
    if repo.resolve() != factory:
        raise ValueError("Explicit local profile currently requires self-hosted Factory source")
    with tempfile.TemporaryDirectory(prefix="lbf-source-profile-") as td:
        path = Path(td)/"profiles.json"
        path.write_bytes(release.git_bytes(repo, revision, profile_path))
        configure_profiles(profiles_module.load_profiles(path), self_hosted=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, required=True)
    source=parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--run", type=int)
    source.add_argument("--latest-successful",action="store_true",help="Discover a successful canonical CI run and verify its current dependencies")
    source.add_argument("--latest-local", action="store_true",
                        help="Consume the exact current verified ONA build")
    source.add_argument("--local-artifact", type=Path,
                        help="Prepare from an exact-revision locally held verified build")
    parser.add_argument("--local-receipt-sha256",
                        help="Expected SHA-256 of local build-receipt.json")
    parser.add_argument("--out", type=Path)
    parser.add_argument("--publish", action="store_true", help="Submit selected existing working publications to their enrolled owner route")
    parser.add_argument("--previous-receipts", type=Path,
                        default=Path("/var/lib/cogentia/state/living-book-resource-receipts"),
                        help="Durable live-verification receipt store (override for tests or other origins); do not retain temporary release trees as a receipt store")
    parser.add_argument("--profiles", help="Committed self-hosted publication profile path")
    parser.add_argument("--book", action="append",
                        help="Prepare selected books after verifying the complete CI artifact")
    args = parser.parse_args()
    source_repo = args.repo.resolve(strict=True)
    source_revision = release.git(source_repo, "rev-parse", "origin/main").decode().strip()
    if args.profiles and not (args.latest_local or args.local_artifact):
        parser.error("Explicit profiles require local delivery")
    configure_source(source_repo, source_revision, args.profiles)
    if args.book and not set(args.book) <= SITES.keys():
        parser.error("Unknown book in selected source profile")
    if args.local_artifact is not None:
        if args.publish:parser.error("Local artifact preparation does not authorize publication")
        if not args.local_receipt_sha256:parser.error("--local-receipt-sha256 required")
        if args.out is None:parser.error("--out required for local preparation")
        repo = args.repo.resolve(strict=True)
        revision = release.git(repo, "rev-parse", "origin/main").decode().strip()
        artifact = args.local_artifact.absolute()
        verified = verify_local_artifact(repo, revision, artifact, args.local_receipt_sha256)
        result = prepare_verified(repo, revision, artifact, args.out,
                                  args.previous_receipts.resolve(strict=True), verified,
                                  selected_books=args.book)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return
    if args.local_receipt_sha256:parser.error("Local receipt requires --local-artifact")
    publication_destination(args, parser)
    repo = args.repo.resolve(strict=True)
    revision = release.git(repo, "rev-parse", "origin/main").decode().strip()
    if args.latest_local:
        require_current_local_source(repo, revision)
        with receive_local_build(repo, revision, root=LOCAL_COMPUTE / repo.name if SELF_HOSTED else LOCAL_COMPUTE) as (artifact, verified):
            result = prepare_verified(repo, revision, artifact, args.out,
                                      args.previous_receipts.resolve(strict=True), verified,
                                      selected_books=args.book)
        if args.publish:
            require_current_local_source(repo, revision)
        complete_publication(result, args)
        return
    if args.latest_successful:args.run=latest_successful_run(repo,revision)
    run = json.loads(subprocess.check_output(
        ["gh", "api", f"repos/{REPO}/actions/runs/{args.run}"]))
    verify_run(run, repo, revision)
    if run["id"] != args.run:
        raise ValueError("Unexpected run ID")
    with receive_ci_artifact(run) as (artifact, transport):
        result = consume(repo, revision, artifact, args.out,
                         args.previous_receipts.resolve(strict=True), run, selected_books=args.book)
        result["delivery"]["transport"] = transport
    result["ci_run_id"] = args.run
    result["ci_run_attempt"] = run["run_attempt"]
    complete_publication(result, args)


if __name__ == "__main__":
    main()
