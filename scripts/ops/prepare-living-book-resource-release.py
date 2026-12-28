#!/usr/bin/env python3
"""Compose a non-public, content-addressed Living Book resource release.

Preserves the existing site, including durable editions. The output consists
of a site tree and a separate receipt. It neither installs nor activates it.
"""
import argparse
import hashlib
import importlib.util
from html import escape
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
from xml.etree import ElementTree as ET

ROUTE = re.compile(r"/ressources/[a-z0-9][a-z0-9-]*\.html\Z")
BOOK = re.compile(r"[a-z0-9][a-z0-9-]*\Z")
HOST = re.compile(r"[a-z0-9][a-z0-9.-]*\.[a-z]{2,}\Z")
INDEX = "/ressources/index.html"
NAV = '<a data-lbf-resources="true" href="/ressources/index.html">Ressources documentaires</a>'
SITEMAP_NS = "{http://www.sitemaps.org/schemas/sitemap/0.9}"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def canonical(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
            + "\n").encode()


def inventory(root):
    """Every public regular file, including inherited assets and manifests."""
    result = {}
    for file in sorted(root.rglob("*")):
        if file.is_symlink():
            raise ValueError(f"Symlink in public tree: {file}")
        if file.is_dir():
            continue
        if not file.is_file():
            raise ValueError(f"Not a regular file: {file}")
        data = file.read_bytes()
        result[file.relative_to(root).as_posix()] = {
            "sha256": digest(data), "size": len(data)}
    return result


def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args],
                                   stderr=subprocess.DEVNULL)


def git_bytes(repo, revision, source):
    if not isinstance(source, str) or any(part in ("", ".", "..")
            for part in source.split("/")) or "\\" in source or ":" in source:
        raise ValueError("Unsafe Corpus path")
    return git(repo, "show", f"{revision}:{source}")


def verify_resource_build(repo, revision, book, build):
    receipt_file = build / "receipt.json"
    site = build / "site"
    if receipt_file.is_symlink() or site.is_symlink():
        raise ValueError("Symlink in resource build")
    raw = receipt_file.read_bytes()
    receipt = json.loads(raw)
    if receipt["schema"] != "living-book.resource-projection/v1" or receipt["book_id"] != book:
        raise ValueError("Resource receipt belongs to another book")
    if not receipt.get("input_sha256") or not receipt.get("selection_revision"):
        raise ValueError("Resource build must be committed and attributable")
    selection = f"projects/{book}/projections/resources-working.yml"
    if digest(git_bytes(repo, revision, selection)) != receipt["selection_sha256"]:
        raise ValueError("Resource selection is stale")
    for source in receipt["resources"]:
        if not source.get("source_revision") or digest(
                git_bytes(repo, revision, source["source"])) != source["sha256"]:
            raise ValueError(f"Stale or uncommitted selected source: {source['id']}")
    routes = [item["route"] for item in receipt["resources"]] + [INDEX]
    if len(routes) != len(set(routes)) or any(not ROUTE.fullmatch(route) for route in routes):
        raise ValueError("Invalid resource route map")
    expected = {}
    for item in receipt["artifacts"]:
        route = item["route"]
        if route not in routes or route[1:] in expected:
            raise ValueError("Invalid resource artifact route")
        expected[route[1:]] = {"sha256": item["sha256"], "size": item["size"]}
    if set(expected) != {route[1:] for route in routes} or inventory(site) != expected:
        raise ValueError("Resource artifact integrity mismatch")
    return receipt, digest(raw), expected


def add_navigation(data, container="nav"):
    if container not in ("nav", "header"):
        raise ValueError("Unsupported navigation container")
    text = data.decode("utf-8")
    if NAV in text:
        if text.count(NAV) != 1:
            raise ValueError("Duplicate resource navigation")
        return data
    if 'data-lbf-resources=' in text or '/ressources/index.html' in text:
        raise ValueError("Unrecognized existing resource navigation")
    match = re.search(r"<" + container + r"\b[^>]*>[\s\S]*?</" + container + r"\s*>", text, re.I)
    if not match:
        raise ValueError("Homepage lacks configured navigation container")
    end = text.lower().rfind("</" + container, match.start(), match.end())
    return (text[:end] + "  " + NAV + "\n" + text[end:]).encode()


def add_sitemap(data, host, routes, previous_routes=()):
    text = data.decode("utf-8")
    for route in previous_routes:
        entry = f"  <url><loc>https://{host}{route}</loc></url>\n"
        if text.count(entry) != 1:
            raise ValueError("Previous generated sitemap entry missing or duplicated")
        text = text.replace(entry, "", 1)
    before = ET.fromstring(text)
    if before.tag != SITEMAP_NS + "urlset":
        raise ValueError("Unexpected sitemap format")
    locations = [node.text for node in before.findall(".//" + SITEMAP_NS + "loc")]
    if len(locations) != len(set(locations)) or not any(
            url and url.startswith(f"https://{host}/") for url in locations):
        raise ValueError("Unexpected or duplicate sitemap URLs")
    generated = [f"https://{host}{route}" for route in sorted(routes)]
    if set(locations).intersection(generated):
        raise ValueError("Resource URL already present without ownership receipt")
    closing = text.rfind("</urlset>")
    if closing < 0:
        raise ValueError("Missing sitemap closing element")
    entries = "".join(f"  <url><loc>{escape(url)}</loc></url>\n" for url in generated)
    result = (text[:closing] + entries + text[closing:]).encode()
    actual = [node.text for node in ET.fromstring(result).findall(".//" + SITEMAP_NS + "loc")]
    if sorted(actual) != sorted(locations + generated):
        raise ValueError("Sitemap validation failed")
    return result


def tract_layer():
    spec = importlib.util.spec_from_file_location("tract_layer", Path(__file__).with_name("living-book-tract-layer.py"))
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    return module


def add_tract_layer(repo,revision,book,host,base,build,inherited,expected,changes,previous,home_page="index.html",navigation_container="nav",source_sitemap=False):
    old=json.loads(previous.read_bytes()) if previous else {}
    result=tract_layer().plan(repo,revision,book,host,base,build,inherited,expected,changes,old,home_page,navigation_container)
    if result.get("tract_files"):
        # Keep the new public page discoverable without duplicate ownership.
        data=changes["sitemap.xml"]
        route=tract_layer().ROUTE
        prior=[route] if old.get("tract_files") and not source_sitemap else []
        data=add_sitemap(data,host,[route],prior)
        changes["sitemap.xml"]=data
        expected["sitemap.xml"]={"sha256":digest(data),"size":len(data)}
    return result


SOURCE_URL = "https://github.com/JeanHuguesRobert/barons-Mariani/blob/main/"


def initial_sitemap(base, host, home_page="index.html", entry_route="/"):
    """Only canonical root-level pages actually present, not guessed URLs."""
    locations = []
    if entry_route != "/":
        # An explicitly observed redirect destination is the canonical entry
        # for this layout, even if the legacy page lacks a canonical tag.
        if entry_route != "/" + home_page:
            raise ValueError("Entry route does not identify configured homepage")
        locations.append(f"https://{host}{entry_route}")
    for file in sorted(base.glob("*.html")):
        text = file.read_text()
        matches = re.findall(r'<link\s+rel="canonical"\s+href="([^"]+)"', text)
        url = f"https://{host}/" + ("" if file.name == "index.html" else file.name)
        if matches == [url]:
            locations.append(url)
    if f"https://{host}{entry_route}" not in locations:
        raise ValueError("Homepage canonical URL required for initial sitemap")
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            + "".join(f"  <url><loc>{escape(url)}</loc></url>\n" for url in locations)
            + "</urlset>\n").encode()


def project_working_links(data, route_map, previous_map, source_page=None):
    """Rewrite exact anchor hrefs only; preserve all unrelated bytes.

    Restore the canonical source link if an earlier managed route is removed.
    """
    reverse = {route: SOURCE_URL + source for source, route in previous_map.items()}
    def replace(match):
        href = match[2]
        original = reverse.get(href, href)
        if original.startswith(SOURCE_URL):
            original = route_map.get(original[len(SOURCE_URL):], original)
        elif source_page and original.startswith(("../", "./")):
            import posixpath
            source = posixpath.normpath(posixpath.join(posixpath.dirname(source_page), original))
            original = route_map.get(source, original)
        return match[1] + original + '"'
    return re.sub(r'(<a\b[^>]*?\bhref=")([^"]*)"', replace, data.decode(), flags=re.I).encode()


def committed_site_changes(repo, revision, book, names):
    """Read only explicitly managed, regular committed public site files."""
    changes = {}
    for name in names:
        if (not isinstance(name, str) or not (name == "guide.js" or re.fullmatch(r"(?:[a-z0-9-]+/)*[a-z0-9-]+\.(?:html|css|json|xml|txt|svg)", name))
                or name.split('/')[0] in ('editions', 'ressources', 'tract')
                or name in ('book.html', 'book.pdf', 'book.epub', 'receipt.json')
                or name in changes):
            raise ValueError("Unsafe managed site file")
        source = (f"projects/{book}/{name}" if name.startswith(("web/", "data/")) else f"projects/{book}/site/{name}")
        entry = git(repo, "ls-tree", revision, "--", source).decode().split()
        if len(entry) != 4 or entry[0] not in ('100644', '100755') or entry[1] != 'blob' or entry[3] != source:
            raise ValueError("Missing or nonregular managed site file: " + source)
        changes[name] = git_bytes(repo, revision, source)
    return changes


def legacy_preview_projection(repo, revision, book, inherited, previous=None):
    """Restore a legacy working preview URL, preserving the served book formats."""
    import yaml
    prefix=f"projects/{book}/projections/"
    raw=git_bytes(repo,revision,prefix+"preview.yml")
    manifest=yaml.safe_load(raw)
    if (manifest.get("schema"),manifest.get("book_id"),manifest.get("status"),manifest.get("frozen")) != ("living-book.projection/v1",book,"working",False):
        raise ValueError("Expected unfrozen legacy preview manifest")
    inputs={prefix+"preview.yml":{"sha256":digest(raw),"size":len(raw)}}
    for ext in ("html","pdf","epub"):
        meta=manifest["formats"][ext]
        name=f"preview.{ext}"
        if meta["path"]!="projections/"+name:
            raise ValueError("Unexpected legacy preview source")
        data=git_bytes(repo,revision,prefix+name)
        actual={"sha256":digest(data),"size":len(data)}
        if actual!={"sha256":meta["sha256"],"size":meta["size"]}:
            raise ValueError("Legacy preview differs from manifest")
        inputs[prefix+name]=actual
        if ext=="html": html=data
        elif inherited.get("book."+ext)!=actual:
            raise ValueError("Legacy preview differs from published book formats")
    for old,new in ((b'../site/styles.css',b'../styles.css'),(b'../site/index.html',b'../index.html'),
                    (b'preview.pdf',b'../book.pdf'),(b'preview.epub',b'../book.epub')):
        marker=b'href="'+old+b'"'
        if html.count(marker)!=1:
            raise ValueError("Unexpected legacy preview navigation")
        html=html.replace(marker,b'href="'+new+b'"')
    path="projections/preview.html"
    meta={"sha256":digest(html),"size":len(html)}
    if path in inherited and inherited[path]!=meta:
        prior=json.loads(previous.read_bytes()) if previous else {}
        if prior.get("legacy_preview_files",{}).get(path)!=inherited[path]:
            raise ValueError("Refusing to overwrite an unowned legacy preview")
    return {path:html},inputs


DOCUMENTARY_ROOT = Path("/srv/cogentia/artifacts/public")


def documentary_objects(repo, revision, book, resource_files):
    """Resolve explicitly public, immutable off-Git HTML by exact byte identity."""
    source = f"projects/{book}/projections/documentary-objects.json"
    if not git(repo, "ls-tree", revision, "--", source):
        return {}, None
    raw = git_bytes(repo, revision, source)
    cfg = json.loads(raw)
    if (cfg.get("schema"), cfg.get("visibility")) != ("living-book.documentary-objects/v1", "public"):
        raise ValueError("Invalid documentary object manifest")
    items = cfg.get("objects")
    if not isinstance(items, list) or not 1 <= len(items) <= 64:
        raise ValueError("Invalid documentary object selection")
    changes, records = {}, {}
    for item in items:
        route, h, size = item.get("route"), item.get("sha256"), item.get("size")
        if (not isinstance(route, str) or not ROUTE.fullmatch(route)
                or route[1:] in resource_files or route[1:] in changes
                or item.get("media_type") != "text/html"
                or not isinstance(h, str) or not re.fullmatch(r"[a-f0-9]{64}", h)
                or type(size) is not int or not 0 < size <= 32*1024*1024):
            raise ValueError("Invalid documentary object declaration")
        root = DOCUMENTARY_ROOT.resolve(strict=True)
        path = root / h[:2] / (h + ".html")
        if path.is_symlink() or path.parent.is_symlink() or not path.is_file():
            raise ValueError("Missing documentary object: " + h)
        if path.stat().st_size != size:
            raise ValueError("Documentary object size mismatch")
        data = path.read_bytes()
        if len(data) != size or digest(data) != h:
            raise ValueError("Documentary object digest mismatch")
        data.decode("utf-8")
        changes[route[1:]] = data
        records[route[1:]] = {"sha256": h, "size": size}
    return changes, {"source": source, "source_sha256": digest(raw), "files": records}


def legacy_site_ownership(repo, revision, book, inherited, legacy_revision):
    """Adopt a historical static project tree only on complete Git byte identity."""
    if not re.fullmatch(r"[a-f0-9]{40}", legacy_revision or "") or subprocess.run(
            ["git", "-C", str(repo), "merge-base", "--is-ancestor", legacy_revision, revision],
            check=False).returncode:
        raise ValueError("Invalid historical site revision")
    prefix = f"projects/{book}/"
    expected = {}
    for entry in git(repo, "ls-tree", "-r", "-z", legacy_revision, "--", prefix).split(b"\x00"):
        if not entry:
            continue
        metadata, name = entry.decode().split("\t", 1)
        mode, kind, oid = metadata.split()
        if mode not in ("100644", "100755") or kind != "blob" or not name.startswith(prefix):
            raise ValueError("Nonregular historical site source")
        data = git(repo, "cat-file", "blob", oid)
        expected[name[len(prefix):]] = {"sha256": digest(data), "size": len(data)}
    if not expected or any(n.startswith(("ressources/", "tract/")) for n in expected) or expected != inherited:
        raise ValueError("Historical site differs from complete committed project tree")
    return {"source_revision": legacy_revision, "tree_sha256": digest(canonical(expected)),
            "file_count": len(expected)}


def resource_overlay_plan(base, book, host, receipt, resource_files, previous=None,
                          working_link_pages=(), *, home_page="index.html",
                          entry_route="/", navigation_container="nav", site_changes=None, legacy_site_proof=None):
    """Plan a resource layer over an already selected working site, without writes."""
    inherited = inventory(base)
    if home_page not in inherited:
        raise ValueError("Existing site lacks homepage")
    old = {}
    old_resources = {k: v for k, v in inherited.items() if k.startswith("ressources/")}
    if (base / "ressources").exists() and not old_resources:
        raise ValueError("Unowned empty resource namespace")
    if previous is not None:
        old = json.loads(previous.read_bytes())
        if (old.get("schema") not in ("living-book.resource-release/v1", "living-book.initial-site-release/v1")
                or old.get("book_id") != book or old.get("canonical_host") != host
                or old.get("resource_files") != old_resources):
            raise ValueError("Existing resource namespace differs from prior receipt")
    elif old_resources:
        raise ValueError("Existing resource namespace requires its previous release receipt")
    if receipt is None and (old_resources or resource_files or working_link_pages):
        raise ValueError("Reader-only delivery cannot remove or invent resource routes")
    changes = dict(site_changes or {})
    if changes and (previous is None or old.get("files") != inherited) and not (
            previous is None and legacy_site_proof is not None and
            legacy_site_proof.get("tree_sha256") == digest(canonical(inherited))):
        raise ValueError("Managed site overlay requires exact prior release receipt")
    homepage = changes.get(home_page, (base / home_page).read_bytes())
    if receipt is not None:
        homepage = add_navigation(homepage, navigation_container)
    sitemap_base = ((base / "sitemap.xml").read_bytes() if "sitemap.xml" in inherited
                    else initial_sitemap(base, host, home_page, entry_route))
    previous_routes = ["/" + name for name in old_resources]
    if "sitemap.xml" in changes:
        def locations(data):
            return {n.text for n in ET.fromstring(data).findall(".//" + SITEMAP_NS + "loc")}
        generated = {f"https://{host}{route}" for route in previous_routes}
        if old.get("tract_files"):
            generated.add(f"https://{host}" + tract_layer().ROUTE)
        # Resolve the literal bootstrap placeholder before comparing actual public URLs.
        existing = {url.replace("https://${canonical_host}/", f"https://{host}/", 1)
                    if url.startswith("https://${canonical_host}/") else url for url in locations(sitemap_base)}
        if not (existing - generated) <= locations(changes["sitemap.xml"]):
            raise ValueError("Managed sitemap would remove existing public URLs")
        sitemap_base = changes["sitemap.xml"]
        previous_routes = []
    sitemap = add_sitemap(sitemap_base, host,
                          ["/" + name for name in resource_files], previous_routes)
    expected = {name: info for name, info in inherited.items() if name not in old_resources}
    expected.update(resource_files)
    changes.update({home_page: homepage, "sitemap.xml": sitemap})
    route_map = {item["source"]: item["route"] for item in receipt["resources"]} if receipt is not None else {}
    previous_map = old.get("working_link_routes", {})
    for name in working_link_pages:
        if not re.fullmatch(r"(?:[a-z0-9-]+/)*[a-z0-9-]+\.html", name) or name not in inherited:
            raise ValueError("Invalid explicitly managed working link page")
        changes[name] = project_working_links(changes.get(name, (base / name).read_bytes()), route_map, previous_map, f"projects/{book}/site/{name}")
    if book == "1755":
        changes[home_page] = changes[home_page].replace(
            b'href="../../commons/README.md"', b'href="https://commons.acorsica.org/"')
    for name, content in changes.items():
        expected[name] = {"sha256": digest(content), "size": len(content)}
    return inherited, old_resources, expected, changes, route_map


def copy_public_inventory(source,destination,files):
    """Copy verified regular files while retaining the destination group."""
    destination.mkdir()
    for name in files:
        target=destination/name
        target.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(source/name,target,follow_symlinks=False)


def apply_resource_overlay(site, build, old_resources, expected, changes):
    """Apply a verified plan only to a caller-owned staging tree."""
    if old_resources:
        shutil.rmtree(site / "ressources")
    source=build/"site"/"ressources"
    if source.is_dir():
        copy_public_inventory(source,site/"ressources",inventory(source))
    for name, content in changes.items():
        (site / name).parent.mkdir(parents=True, exist_ok=True)
        (site / name).write_bytes(content)
    if inventory(site) != expected:
        raise ValueError("Assembled release differs from complete byte manifest")


def legacy_working_ownership(repo, revision, book, host, inherited, previous, legacy_revision):
    """Adopt only the exact root reader trio from a historical unfrozen projection."""
    import yaml
    names = {"book.html", "book.pdf", "book.epub"}
    if not legacy_revision or not re.fullmatch(r"[0-9a-f]{40}", legacy_revision):
        raise ValueError("Unowned book formats require declared historical working revision")
    if previous is None or previous.is_symlink():
        raise ValueError("Working migration requires exact prior receipt")
    raw = previous.read_bytes()
    old = json.loads(raw)
    tree = digest(canonical(inherited))
    if (old.get("schema") not in ("living-book.resource-release/v1", "living-book.initial-site-release/v1")
            or old.get("book_id") != book or old.get("canonical_host") != host
            or old.get("status") != "working-non-frozen" or old.get("files") != inherited
            or old.get("tree_sha256") != tree
            or old.get("release") != book + ("-site-" if old["schema"] == "living-book.initial-site-release/v1" else "-resources-") + tree
            or old.get("working_files")):
        raise ValueError("Working migration prior receipt mismatch")
    if subprocess.run(["git", "-C", str(repo), "merge-base", "--is-ancestor", legacy_revision, revision],
                      stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode:
        raise ValueError("Historical working revision is not published ancestry")
    prefix = f"projects/{book}/"
    manifest = yaml.safe_load(git_bytes(repo, legacy_revision, prefix + "projections/preview.yml"))
    if (manifest.get("schema"), manifest.get("book_id"), manifest.get("status"), manifest.get("frozen")) != (
            "living-book.projection/v1", book, "working", False):
        raise ValueError("Historical projection is not explicitly unfrozen")
    proven = {}
    for name in sorted(names):
        source = prefix + "site/" + name
        entry = git(repo, "ls-tree", legacy_revision, "--", source).decode().split()
        if len(entry) != 4 or entry[0] not in ("100644", "100755") or entry[1] != "blob" or entry[3] != source:
            raise ValueError("Missing historical regular reader file")
        data = git_bytes(repo, legacy_revision, source)
        meta = {"sha256": digest(data), "size": len(data)}
        if inherited.get(name) != meta:
            raise ValueError("Historical working file differs from live receipt: " + name)
        ext = name.rsplit(".", 1)[1]
        # The HTML site wrapper is distinct from the integral preview.
        if ext != "html":
            fmt = manifest["formats"][ext]
            if fmt.get("path") != "projections/preview." + ext or {"sha256": fmt.get("sha256"), "size": fmt.get("size")} != meta:
                raise ValueError("Historical reader differs from unfrozen preview")
        proven[name] = meta
    return {"source_revision": legacy_revision, "previous_receipt_sha256": digest(raw),
            "previous_files": proven}


def prepare(repo, revision, book, host, base, build, out, previous=None,
            working_link_pages=(), *, home_page="index.html",
            entry_route="/", navigation_container="nav", working_date=None, initial=False, managed_site_files=(), legacy_preview=False, legacy_working_revision=None, legacy_site_revision=None):
    if not re.fullmatch(r"(?:[a-z0-9-]+/)*[a-z0-9-]+\.html", home_page):
        raise ValueError("Invalid homepage path")
    if entry_route not in ("/", "/" + home_page):
        raise ValueError("Invalid public entry route")
    if not BOOK.fullmatch(book) or not HOST.fullmatch(host):
        raise ValueError("Invalid book or canonical host")
    if not re.fullmatch(r"[0-9a-f]{40}", revision) or git(
            repo, "rev-parse", "origin/main").decode().strip() != revision:
        raise ValueError("Expected current immutable origin/main revision")
    base = base.resolve(strict=True)
    build = build.resolve(strict=True)
    out = out.resolve(strict=True)
    # Output is a local build directory, not a deployment destination.
    if any(out == p or p in out.parents for p in (base, build, repo.resolve(), Path("/srv/www"))):
        raise ValueError("Release output must be outside source/build/public trees")
    if initial and previous is not None:
        raise ValueError("Initial release must not have a prior receipt")
    site_changes = committed_site_changes(repo, revision, book, managed_site_files)
    selection = f"projects/{book}/projections/resources-working.yml"
    if git(repo, "ls-tree", revision, "--", selection):
        receipt, receipt_sha, resource_files = verify_resource_build(repo, revision, book, build)
    else:
        # A reader need not publish separately addressable resources. Never
        # fabricate an empty resource receipt or silently drop a declared layer.
        if working_date is None or (build / "receipt.json").exists() or (build / "site").exists():
            raise ValueError("Reader-only release requires a verified working layer and no resource artifact")
        receipt, receipt_sha, resource_files = None, None, {}
        if not initial:
            prior = json.loads(previous.read_bytes()) if previous else {}
            if (prior.get("status") != "working-non-frozen" or
                    prior.get("files") != inventory(base) or
                    prior.get("tree_sha256") != digest(canonical(prior["files"]))):
                raise ValueError("Reader-only release requires exact prior working release receipt")
    external, documentary_meta = documentary_objects(repo, revision, book, resource_files)
    if receipt is None and documentary_meta is not None:
        raise ValueError("Documentary resources require a declared resource layer")
    if documentary_meta:
        resource_files.update(documentary_meta["files"])
    legacy_site_proof = None
    if legacy_site_revision is not None and previous is None and not initial:
        legacy_site_proof = legacy_site_ownership(repo, revision, book, inventory(base), legacy_site_revision)
    inherited, old_resources, expected, changes, route_map = resource_overlay_plan(
        base, book, host, receipt, resource_files, previous, working_link_pages,
        home_page=home_page, entry_route=entry_route,
        navigation_container=navigation_container, site_changes=site_changes, legacy_site_proof=legacy_site_proof)
    changes.update(external)
    preview_inputs, preview_meta = {}, {}
    if legacy_preview:
        if working_date is not None:
            raise ValueError("Legacy preview conflicts with common working projection")
        extra,preview_inputs=legacy_preview_projection(repo,revision,book,inherited,previous)
        for name,data in extra.items():
            if name in changes:
                raise ValueError("Legacy preview conflicts with managed surface")
            changes[name]=data
            expected[name]=preview_meta[name]={"sha256":digest(data),"size":len(data)}
    working_meta, migration = {}, None
    if working_date is not None:
        spec = importlib.util.spec_from_file_location("working_layer", Path(__file__).with_name("living-book-working-layer.py"))
        layer = importlib.util.module_from_spec(spec); spec.loader.exec_module(layer)
        wr, wr_sha, working_meta = layer.verify(repo, revision, book, host, working_date, build / "working")
        old = json.loads(previous.read_bytes()) if previous else {}
        prior_working = old.get("working_files", {})
        if prior_working and any(inherited.get(n) != m for n,m in prior_working.items()):
            raise ValueError("Existing working projection differs from previous receipt")
        if not prior_working and any(n in inherited for n in ("book.pdf", "book.epub")):
            if not legacy_working_revision:
                raise ValueError("Refusing to overwrite unowned book formats")
            migration = legacy_working_ownership(repo, revision, book, host, inherited, previous, legacy_working_revision)
        if "book.html" in inherited and not prior_working and migration is None:
            committed = git_bytes(repo, revision, f"projects/{book}/site/book.html")
            if digest(committed) != inherited["book.html"]["sha256"]:
                raise ValueError("Refusing to replace noncanonical existing book HTML")
        for name, meta in working_meta.items():
            if name in changes: raise ValueError("Working layer conflicts with managed resource page")
            changes[name] = (build / "working/site" / name).read_bytes()
            expected[name] = meta
    index_spec = importlib.util.spec_from_file_location("editorial_indexes", Path(__file__).with_name("editorial-indexes.py"))
    indexes = importlib.util.module_from_spec(index_spec); index_spec.loader.exec_module(indexes)
    for name, content in indexes.release_indexes(repo,revision,book,base,build,expected,changes,receipt or {"resources": []}).items():
        if name not in expected or name in working_meta or name.startswith(("ressources/","editions/","tract/")):
            raise ValueError("Editorial index would overwrite an unowned surface")
        changes[name]=content
        expected[name]={"sha256":digest(content),"size":len(content)}
    tract_meta=add_tract_layer(repo,revision,book,host,base,build,inherited,expected,changes,previous,home_page,navigation_container,source_sitemap="sitemap.xml" in site_changes)
    # Explicitly selected, committed public atlas data; compose before navigation.
    atlas_meta = None
    atlas_cfg = f"projects/{book}/projections/atlas-working.json"
    if git(repo,"ls-tree",revision,"--",atlas_cfg):
        cfg_raw=git_bytes(repo,revision,atlas_cfg); cfg=json.loads(cfg_raw)
        if set(cfg)-{"basemap"}!={"schema","visibility","atlas_page","chronology_page","places","chronology"}:
            raise ValueError("Invalid atlas projection declaration")
        selected={x["source"]:x["route"] for x in (receipt or {}).get("resources",[])}
        if not working_meta or any(cfg[k] not in selected for k in ("atlas_page","chronology_page")):
            raise ValueError("Atlas requires selected public pages and verified working reader")
        inputs={atlas_cfg:digest(cfg_raw)}
        vals=[]
        for k in ("places","chronology"):
            path=cfg[k]
            if not isinstance(path,str) or not path.startswith(f"projects/{book}/") or not path.endswith(".json"):
                raise ValueError("Atlas input must be local committed JSON")
            b=git_bytes(repo,revision,path);inputs[path]=digest(b);vals.append(json.loads(b))
        name=selected[cfg["atlas_page"]][1:]
        raw=(build/"site"/name).read_bytes()
        atlas_spec=importlib.util.spec_from_file_location("atlas_layer",Path(__file__).with_name("living-book-atlas-layer.py"))
        atlas=importlib.util.module_from_spec(atlas_spec);atlas_spec.loader.exec_module(atlas)
        data,stats=atlas.render(raw,cfg,*vals,changes["book.html"].decode(),wr,book,selected)
        info={"sha256":digest(data),"size":len(data)}
        expected[name]=resource_files[name]=info;changes[name]=data
        atlas_meta={"inputs":inputs,"route":"/"+name,"input_sha256":digest(raw),"projected":info,**stats,"implementation_sha256":digest(Path(atlas_spec.origin).read_bytes())}
    # Project shared navigation only over freshly verified working HTML.
    # Record both source artifact identity and served presentation identity.
    shell_meta = None
    shell_source=f"projects/{book}/site/homepage.json"
    if git(repo,"ls-tree",revision,"--",shell_source):
        shell_raw=git_bytes(repo,revision,shell_source)
        shell_config=json.loads(shell_raw)
        if shell_config.get("site_shell") is not None:
            if not initial and home_page not in site_changes:
                raise ValueError("Site shell requires a freshly managed homepage")
            shell_spec=importlib.util.spec_from_file_location("site_shell",Path(__file__).with_name("living-book-site-shell.py"))
            shell=importlib.util.module_from_spec(shell_spec);shell_spec.loader.exec_module(shell)
            m=shell.model(shell_config,expected,host)
            projected={}
            for name in sorted(set(resource_files)|set(working_meta)|set(site_changes)|{home_page}):
                if name in external or not name.endswith(".html") or name in m["exclude"] or name.startswith(("editions/","tract/")):
                    continue
                # Only working reader, resource or explicitly managed source
                # pages; never sweep over inherited arbitrary HTML.
                raw=changes.get(name)
                if raw is None and name in resource_files:raw=(build/"site"/name).read_bytes()
                if raw is None:raise ValueError("Missing fresh shell input: "+name)
                data=shell.render(raw,name,m)
                info={"sha256":digest(data),"size":len(data)}
                projected[name]={"input_sha256":digest(raw),**info}
                expected[name]=info;changes[name]=data
                if name in resource_files:resource_files[name]=info
                if name in working_meta:working_meta[name]=info
            shell_meta={"source":shell_source,"source_sha256":digest(shell_raw),"pages":projected,
                        "implementation_sha256":digest(Path(shell_spec.origin).read_bytes())}
    tree_sha = digest(canonical(expected))
    dest = out / f"{book}-{'site' if initial else 'resources'}-{tree_sha}"
    result = {
        "schema": "living-book.initial-site-release/v1" if initial else "living-book.resource-release/v1",
        "book_id": book, "canonical_host": host,
        "status": "working-non-frozen", "outcome": "RELEASE_PREPARED",
        "corpus_revision": revision,
        "base_tree_sha256": digest(canonical({} if initial else inherited)),
        "tree_sha256": tree_sha, "release": dest.name,
        "resource_files": resource_files, "files": expected,
        "working_link_routes": route_map if working_link_pages else {},
    }
    if receipt is not None:
        result.update(resource_input_sha256=receipt["input_sha256"], resource_receipt_sha256=receipt_sha)
    if initial:
        result["bootstrap_base_tree_sha256"] = digest(canonical(inherited))
    if legacy_site_proof is not None:
        result["legacy_site_migration"] = legacy_site_proof
    if site_changes:
        result["managed_site_inputs"] = {name: {"sha256": digest(data), "size": len(data)} for name,data in site_changes.items()}
    result.update(tract_meta)
    if documentary_meta is not None: result["documentary_objects"] = documentary_meta
    if atlas_meta is not None:
        atlas_meta["served"]=resource_files[atlas_meta["route"][1:]]
        result["atlas_projection"]=atlas_meta
    if shell_meta is not None: result["site_shell"]=shell_meta
    if preview_inputs:
        result.update(legacy_preview_inputs=preview_inputs,legacy_preview_files=preview_meta)
    if working_date is not None:
        result.update(working_files=working_meta, working_receipt_sha256=wr_sha)
    if migration is not None:
        result["legacy_working_migration"] = migration
        if expected == inherited:
            raise ValueError("Ownership migration requires a distinct verified working projection")
    # Do not create a duplicate release when the current site already serves
    # exactly the requested bytes. Verify ownership and all inputs above first.
    if not initial and expected == inherited:
        result["outcome"] = "CURRENT_VERIFIED"
        return result
    # Keep provenance and operational metadata outside the public document root.
    # Identical deployed bytes have identical identity, independent of unrelated commits.
    if dest.exists():
        if dest.is_symlink() or (dest / "site").is_symlink() or inventory(dest / "site") != expected:
            raise ValueError("Existing release integrity mismatch")
        if (dest / "receipt.json").is_symlink():
            raise ValueError("Symlink in existing release receipt")
        stored = json.loads((dest / "receipt.json").read_bytes())
        if (stored.get("tree_sha256") != tree_sha or stored.get("files") != expected
                or stored.get("book_id") != book or stored.get("canonical_host") != host):
            raise ValueError("Existing release receipt mismatch")
        # The release is immutable; preserve its original creation receipt.
        # A subsequent build with unchanged served bytes is a reuse, not a
        # replacement of that historical receipt.
        return stored
    staging = Path(tempfile.mkdtemp(prefix=".resource-release-", dir=out))
    try:
        site = staging / "site"
        # copytree restores source directory modes and can clear the setgid
        # inherited from the inbox before the overlay creates new files.
        copy_public_inventory(base,site,inherited)
        if inventory(site) != inherited or inventory(base) != inherited:
            raise ValueError("Base changed during release assembly")
        apply_resource_overlay(site, build, old_resources, expected, changes)
        (staging / "receipt.json").write_bytes(canonical(result))
        staging.rename(dest)
    finally:
        if staging.exists():
            shutil.rmtree(staging)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, required=True)
    parser.add_argument("--revision", required=True)
    parser.add_argument("--book", required=True)
    parser.add_argument("--host", required=True)
    parser.add_argument("--base", type=Path, required=True)
    parser.add_argument("--build", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--previous-receipt", type=Path)
    parser.add_argument("--working-link-page", action="append", default=[])
    parser.add_argument("--home-page", default="index.html")
    parser.add_argument("--entry-route", default="/")
    parser.add_argument("--navigation-container", choices=("nav", "header"), default="nav")
    args = parser.parse_args()
    result = prepare(args.repo, args.revision, args.book, args.host, args.base,
                     args.build, args.out, args.previous_receipt, args.working_link_page,
                     home_page=args.home_page, entry_route=args.entry_route,
                     navigation_container=args.navigation_container)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
