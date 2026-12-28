#!/usr/bin/env python3
"""Reality test: prepare complete static resource releases without publication."""
import importlib.util
import json
from pathlib import Path
import subprocess
import tempfile

spec = importlib.util.spec_from_file_location("release", Path(__file__).with_name(
    "prepare-living-book-resource-release.py"))
release = importlib.util.module_from_spec(spec)
spec.loader.exec_module(release)


def must_fail(action, contains):
    try:
        action()
    except ValueError as error:
        assert contains in str(error), str(error)
    else:
        raise AssertionError("Expected failure: " + contains)


with tempfile.TemporaryDirectory(prefix="resource-release-test-") as tmp:
    root = Path(tmp)
    repo, base, build, out = [root / name for name in ("repo", "base", "build", "out")]
    for d in (repo, base, build, out):
        d.mkdir()
    git = lambda *args: subprocess.check_output(["git", "-C", str(repo), *args],
                                               stderr=subprocess.DEVNULL).decode().strip()
    git("init", "-q")
    selection = repo / "projects/test/projections/resources-working.yml"
    selection.parent.mkdir(parents=True)
    selection.write_text("resources: test\n")
    source = repo / "source.md"
    source.write_text("public source\n")
    source_site=repo/"projects/test/site"
    source_site.mkdir()
    (source_site/"index.html").write_text('<nav><a href="/">Accueil</a></nav><h1>New source home</h1>')
    (source_site/"new.html").write_text('<h1>New source page</h1>')
    (source_site/"sitemap.xml").write_text('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n<url><loc>https://test.example/</loc></url>\n<url><loc>https://test.example/new.html</loc></url>\n</urlset>\n')
    # Verify a legacy working preview can be restored without touching existing book bytes.
    preview=selection.parent
    legacy_html=b'<a href="../site/styles.css">CSS</a><a href="../site/index.html">Home</a><a href="preview.pdf">PDF</a><a href="preview.epub">EPUB</a>'
    formats={}
    for ext,data in (("html",legacy_html),("pdf",b"%PDF-unchanged"),("epub",b"epub fixture")):
        (preview/f"preview.{ext}").write_bytes(data)
        formats[ext]={"path":f"projections/preview.{ext}","sha256":release.digest(data),"size":len(data)}
    (preview/"preview.yml").write_text(json.dumps({"schema":"living-book.projection/v1","book_id":"test","status":"working","frozen":False,"formats":formats}))
    for ext, data in (("html", b"legacy wrapper"), ("pdf", b"%PDF-unchanged"), ("epub", b"epub fixture")):
        (source_site / ("book." + ext)).write_bytes(data)
    git("add", ".")
    git("-c", "user.name=Test", "-c", "user.email=test@example.invalid",
        "commit", "-qm", "Test")
    rev = git("rev-parse", "HEAD")
    git("update-ref", "refs/remotes/origin/main", rev)
    (base / "index.html").write_text('<nav><a href="/">Accueil</a></nav><h1>Test</h1>')
    (base / "sitemap.xml").write_text(
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        '<url><loc>https://test.example/</loc></url>\n</urlset>\n')
    (base / "book.pdf").write_bytes(b"%PDF-unchanged")
    (base / "manifest.json").write_bytes(b'{"shared":true}')
    site = build / "site/ressources"
    site.mkdir(parents=True)
    (site / "index.html").write_text("Index")
    (site / "a.html").write_text("A")
    receipt = {
        "schema": "living-book.resource-projection/v1", "book_id": "test",
        "input_sha256": "input", "selection_revision": rev,
        "selection_sha256": release.digest(selection.read_bytes()),
        "resources": [{"id": "a", "route": "/ressources/a.html",
                       "source": "source.md", "source_revision": rev,
                       "sha256": release.digest(source.read_bytes())}],
        "artifacts": [{"route": "/" + p, **info}
                      for p, info in release.inventory(build / "site").items()]
    }
    (build / "receipt.json").write_bytes(release.canonical(receipt))
    # Explicit public off-Git document custody: exact bytes only.
    object_root = root / "documentary-objects"
    document = b"<!doctype html><title>Document</title>"
    h = release.digest(document)
    obj = object_root / h[:2] / (h+".html")
    obj.parent.mkdir(parents=True)
    obj.write_bytes(document)
    release.DOCUMENTARY_ROOT = object_root
    cfg = {"schema": "living-book.documentary-objects/v1", "visibility": "public",
           "objects": [{"route": "/ressources/document.html", "sha256": h,
                        "size": len(document), "media_type": "text/html"}]}
    original_git_bytes, original_git = release.git_bytes, release.git
    try:
        release.git = lambda *a: b"fixture"
        release.git_bytes = lambda *a: release.canonical(cfg)
        files, meta = release.documentary_objects(repo, rev, "test", {})
        assert files == {"ressources/document.html": document}
        assert meta["files"]["ressources/document.html"]["sha256"] == h
        must_fail(lambda: release.documentary_objects(repo,rev,"test",files), "Invalid documentary object declaration")
        obj.write_bytes(b"x"*len(document))
        must_fail(lambda: release.documentary_objects(repo,rev,"test",{}), "digest mismatch")
        obj.unlink()
        must_fail(lambda: release.documentary_objects(repo,rev,"test",{}), "Missing documentary object")
        cfg["visibility"] = "private"
        must_fail(lambda: release.documentary_objects(repo,rev,"test",{}), "Invalid documentary object manifest")
    finally:
        release.git_bytes, release.git = original_git_bytes, original_git
    historical = release.inventory(repo/"projects/test")
    proof = release.legacy_site_ownership(repo,rev,"test",historical,rev)
    assert proof["file_count"] == len(historical)
    assert proof["tree_sha256"] == release.digest(release.canonical(historical))
    must_fail(lambda:release.legacy_site_ownership(repo,rev,"test",{**historical,"unexpected": {"sha256":"x","size":1}},rev),"differs from complete")
    must_fail(lambda:release.legacy_site_ownership(repo,rev,"test",historical,"bad"),"Invalid historical site revision")
    fixture=release.inventory(base)
    fixture["book.epub"]={"sha256":formats["epub"]["sha256"],"size":formats["epub"]["size"]}
    projected,inputs=release.legacy_preview_projection(repo,rev,"test",fixture)
    assert len(inputs)==4 and b'href="../book.pdf"' in projected["projections/preview.html"]
    assert b'href="../styles.css"' in projected["projections/preview.html"]
    must_fail(lambda:release.legacy_preview_projection(repo,rev,"test",{**fixture,"book.pdf":{"sha256":"wrong","size":1}}),"differs from published")
    must_fail(lambda:release.legacy_preview_projection(repo,rev,"test",{**fixture,"projections/preview.html":{"sha256":"wrong","size":1}}),"unowned legacy preview")
    # Explicit adoption: a full receipt plus exact historical unfrozen bytes,
    # never merely the presence of files called book.pdf or book.epub.
    legacy_files = {n: {"sha256": release.digest((source_site/n).read_bytes()),
                         "size": (source_site/n).stat().st_size}
                    for n in ("book.html","book.pdf","book.epub")}
    baseline = {**release.inventory(base), **legacy_files}
    tree = release.digest(release.canonical(baseline))
    prior = root/"legacy-receipt.json"
    old = {"schema":"living-book.resource-release/v1","book_id":"test",
           "canonical_host":"test.example","status":"working-non-frozen",
           "files":baseline,"tree_sha256":tree,"release":"test-resources-"+tree}
    prior.write_bytes(release.canonical(old))
    adopted = release.legacy_working_ownership(repo,rev,"test","test.example",baseline,prior,rev)
    assert adopted["previous_files"] == legacy_files
    must_fail(lambda:release.legacy_working_ownership(repo,rev,"test","test.example",baseline,None,rev),"prior receipt")
    must_fail(lambda:release.legacy_working_ownership(repo,rev,"test","test.example",baseline,prior,None),"historical working revision")
    altered = {**baseline,"book.pdf":{"sha256":"0"*64,"size":1}}
    must_fail(lambda:release.legacy_working_ownership(repo,rev,"test","test.example",altered,prior,rev),"prior receipt mismatch")
    altered_tree = release.digest(release.canonical(altered))
    prior.write_bytes(release.canonical({**old,"files":altered,"tree_sha256":altered_tree,"release":"test-resources-"+altered_tree}))
    must_fail(lambda:release.legacy_working_ownership(repo,rev,"test","test.example",altered,prior,rev),"Historical working file differs")
    prior.write_bytes(release.canonical({**old,"status":"frozen"}))
    must_fail(lambda:release.legacy_working_ownership(repo,rev,"test","test.example",baseline,prior,rev),"prior receipt mismatch")
    prior.write_bytes(release.canonical(old))
    # Verify a historically frozen preview cannot be adopted even with exact bytes.
    (preview/"preview.yml").write_text(json.dumps({"schema":"living-book.projection/v1","book_id":"test","status":"frozen","frozen":True,"formats":formats}))
    git("add", str(preview/"preview.yml"))
    git("-c","user.name=Test","-c","user.email=test@example.invalid","commit","-qm","Frozen fixture")
    frozen_rev=git("rev-parse","HEAD")
    must_fail(lambda:release.legacy_working_ownership(repo,frozen_rev,"test","test.example",baseline,prior,frozen_rev),"not explicitly unfrozen")
    git("reset","--hard",rev)
    before = release.inventory(base)
    prepare = lambda b=base, previous=None: release.prepare(
        repo, rev, "test", "test.example", b, build, out, previous)
    first = prepare()
    assert first == prepare()
    initial = release.prepare(repo, rev, "test", "test.example", base, build, out, initial=True)
    assert initial["schema"] == "living-book.initial-site-release/v1"
    assert initial["release"] == "test-site-" + first["tree_sha256"]
    assert initial["base_tree_sha256"] == release.digest(release.canonical({}))
    assert initial["bootstrap_base_tree_sha256"] == first["base_tree_sha256"]
    assert initial["files"] == first["files"]
    assert release.inventory(out / initial["release"] / "site") == initial["files"]
    assert initial == release.prepare(repo, rev, "test", "test.example", base, build, out, initial=True)
    assert release.prepare(repo, rev, "test", "test.example", out / initial["release"] / "site",
                           build, out, out / initial["release"] / "receipt.json")["outcome"] == "CURRENT_VERIFIED"
    new = out / first["release"]
    assert release.inventory(base) == before
    assert release.inventory(new / "site") == first["files"]
    assert first["files"]["book.pdf"] == before["book.pdf"]
    assert first["files"]["manifest.json"] == before["manifest.json"]
    assert (new / "site/index.html").read_text().count(release.NAV) == 1
    assert (new / "site/sitemap.xml").read_text().count("https://test.example/ressources/a.html") == 1
    assert not (new / "site/receipt.json").exists()
    must_fail(lambda: prepare(new / "site"), "previous release receipt")
    before_count = len(list(out.iterdir()))
    unchanged = prepare(new / "site", new / "receipt.json")
    assert unchanged["tree_sha256"] == first["tree_sha256"]
    assert unchanged["outcome"] == "CURRENT_VERIFIED"
    assert len(list(out.iterdir())) == before_count
    managed = ("index.html", "new.html", "sitemap.xml")
    updated = release.prepare(repo, rev, "test", "test.example", new/"site", build, out,
                              new/"receipt.json", managed_site_files=managed)
    updated_dir = out/updated["release"]
    assert updated["files"]["book.pdf"] == first["files"]["book.pdf"]
    assert updated["files"]["manifest.json"] == first["files"]["manifest.json"]
    assert (updated_dir/"site/new.html").read_bytes() == (source_site/"new.html").read_bytes()
    assert "New source home" in (updated_dir/"site/index.html").read_text()
    assert (updated_dir/"site/index.html").read_text().count(release.NAV) == 1
    assert (updated_dir/"site/sitemap.xml").read_text().count("https://test.example/ressources/a.html") == 1
    assert "https://test.example/new.html" in (updated_dir/"site/sitemap.xml").read_text()
    assert release.prepare(repo, rev, "test", "test.example", updated_dir/"site", build, out,
        updated_dir/"receipt.json", managed_site_files=managed)["outcome"] == "CURRENT_VERIFIED"
    must_fail(lambda: release.prepare(repo, rev, "test", "test.example", new/"site", build, out,
        new/"receipt.json", managed_site_files=("book.html",)), "Unsafe managed site file")
    (base / "manifest.json").write_bytes(b'{"shared":false}')
    second = prepare()
    assert second["tree_sha256"] != first["tree_sha256"]
    # Rebuild a changed resource, preserving prior owned namespace and all other bytes.
    (site / "a.html").write_text("A changed")
    receipt["artifacts"] = [{"route": "/" + p, **info}
                            for p, info in release.inventory(build / "site").items()]
    (build / "receipt.json").write_bytes(release.canonical(receipt))
    third = prepare(new / "site", new / "receipt.json")
    assert third["tree_sha256"] != first["tree_sha256"]
    assert third["files"]["book.pdf"] == first["files"]["book.pdf"]
    assert (out / third["release"] / "site/ressources/a.html").read_text() == "A changed"
    # A working site without a sitemap can be onboarded without
    # altering a frozen book or unrelated pages.
    (base / "sitemap.xml").unlink()
    (base / "index.html").write_text(
        '<link rel="canonical" href="https://test.example/">'
        '<nav><a href="/">Accueil</a></nav>')
    (base / "annexes.html").write_text(
        '<link rel="canonical" href="https://test.example/annexes.html">'
        '<a href="' + release.SOURCE_URL + 'source.md">Source</a>'
        '<a href="' + release.SOURCE_URL + 'other.md">Other</a>')
    before = release.inventory(base)
    fourth = release.prepare(repo, rev, "test", "test.example", base, build, out,
                             working_link_pages=("annexes.html",))
    fourth_dir = out / fourth["release"]
    assert release.inventory(base) == before
    assert fourth["files"]["book.pdf"] == before["book.pdf"]
    annexes = (fourth_dir / "site/annexes.html").read_text()
    assert 'href="/ressources/a.html">Source' in annexes
    assert release.SOURCE_URL + 'other.md' in annexes
    sitemap = (fourth_dir / "site/sitemap.xml").read_text()
    assert 'https://test.example/annexes.html' in sitemap
    assert 'https://test.example/ressources/a.html' in sitemap
    assert release.prepare(repo, rev, "test", "test.example",
        fourth_dir / "site", build, out, fourth_dir / "receipt.json",
        ("annexes.html",))["outcome"] == "CURRENT_VERIFIED"
    assert 'href="/ressources/new.html"' in release.project_working_links(
        annexes.encode(), {"source.md": "/ressources/new.html"},
        {"source.md": "/ressources/a.html"}).decode()
    assert release.SOURCE_URL + 'source.md' in release.project_working_links(
        annexes.encode(), {}, {"source.md": "/ressources/a.html"}).decode()
    assert 'href="/ressources/article.html"' in release.project_working_links(
        b'<a href="../magazine/article.md">Article</a>',
        {"projects/1755/magazine/article.md": "/ressources/article.html"}, {},
        "projects/1755/site/magazine.html").decode()
    # Nested entrypoint; root-relative resources remain at the served root.
    nested = root / "nested"
    (nested / "web").mkdir(parents=True)
    (nested / "data").mkdir()
    (nested / "web/index.html").write_text('<nav><a href="../data/seed.json">Data</a></nav>')
    (nested / "data/seed.json").write_text('{"seed":true}')
    nested_before = release.inventory(nested)
    n = release.prepare(repo, rev, "test", "test.example", nested, build, out,
                        home_page="web/index.html", entry_route="/web/index.html")
    nd = out / n["release"]
    assert release.inventory(nested) == nested_before
    assert n["files"]["data/seed.json"] == nested_before["data/seed.json"]
    assert release.NAV in (nd / "site/web/index.html").read_text()
    assert 'https://test.example/web/index.html' in (nd / "site/sitemap.xml").read_text()
    assert release.prepare(repo, rev, "test", "test.example", nd / "site", build,
        out, nd / "receipt.json", home_page="web/index.html",
        entry_route="/web/index.html")["outcome"] == "CURRENT_VERIFIED"
    # Existing header without nav; homepage may carry selected source links.
    header = root / "header"
    header.mkdir()
    (header / "index.html").write_text('<link rel="canonical" href="https://test.example/">'
        '<header><a href="' + release.SOURCE_URL + 'source.md">Source</a></header>')
    h = release.prepare(repo, rev, "test", "test.example", header, build, out,
                        working_link_pages=("index.html",), navigation_container="header")
    hd = out / h["release"]
    text = (hd / "site/index.html").read_text()
    assert release.NAV in text and 'href="/ressources/a.html">Source' in text
    assert release.prepare(repo, rev, "test", "test.example", hd / "site", build,
        out, hd / "receipt.json", ("index.html",),
        navigation_container="header")["outcome"] == "CURRENT_VERIFIED"
    (site / "a.html").write_text("tampered")
    must_fail(prepare, "integrity mismatch")
    (site / "a.html").write_text("A changed")
    (base / "symlink").symlink_to(source)
    must_fail(prepare, "Symlink")
    (base / "symlink").unlink()
    receipt["resources"][0]["sha256"] = "bad"
    (build / "receipt.json").write_bytes(release.canonical(receipt))
    must_fail(prepare, "Stale or uncommitted")
    # Reader-only overlay: an exact prior release with no resource namespace
    # can receive a new working reader without synthetic resources or navigation.
    reader_base = root / "reader-base"
    reader_base.mkdir()
    (reader_base / "index.html").write_text('<nav><a href="/">Accueil</a></nav>')
    (reader_base / "sitemap.xml").write_text('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n<url><loc>https://test.example/</loc></url>\n</urlset>\n')
    (reader_base / "editions").mkdir()
    (reader_base / "editions/frozen.pdf").write_bytes(b"frozen")
    reader_files = release.inventory(reader_base)
    reader_tree = release.digest(release.canonical(reader_files))
    reader_prior = root / "reader-prior.json"
    reader_prior.write_bytes(release.canonical({
        "schema": "living-book.initial-site-release/v1", "book_id": "test",
        "canonical_host": "test.example", "status": "working-non-frozen",
        "files": reader_files, "resource_files": {}, "tree_sha256": reader_tree,
        "release": "test-site-" + reader_tree}))
    updated_home = b'<nav><a href="/">Accueil actualise</a></nav>'
    inherited, old, expected, changes, routes = release.resource_overlay_plan(
        reader_base, "test", "test.example", None, {}, reader_prior,
        site_changes={"index.html": updated_home})
    assert not old and not routes and release.NAV.encode() not in changes["index.html"]
    reader_build = root / "reader-build"
    reader_build.mkdir()
    reader_stage = root / "reader-stage"
    release.copy_public_inventory(reader_base, reader_stage, inherited)
    release.apply_resource_overlay(reader_stage, reader_build, old, expected, changes)
    assert not (reader_stage / "ressources").exists()
    assert (reader_stage / "index.html").read_bytes() == updated_home
    assert (reader_stage / "editions/frozen.pdf").read_bytes() == b"frozen"
    must_fail(lambda: release.resource_overlay_plan(reader_base, "test", "test.example", None, {},
        None, site_changes={"index.html": updated_home}), "exact prior release receipt")
    must_fail(lambda: release.resource_overlay_plan(reader_base, "test", "test.example", None,
        {"ressources/fake.html": {}}, reader_prior), "cannot remove or invent resource routes")
    must_fail(lambda: release.resource_overlay_plan(new / "site", "test", "test.example", None, {},
        new / "receipt.json"), "cannot remove or invent resource routes")
    must_fail(lambda: release.prepare(repo, rev, "absent", "test.example", reader_base,
        reader_build, out, reader_prior), "requires a verified working layer")
print("LIVING_BOOK_RESOURCE_RELEASE_REALITY_TEST_PASS")
