#!/usr/bin/env python3
"""Regression recovered from issue #112: escape, source hashes and repeatability."""
import importlib.util
import json
from pathlib import Path
import tempfile

source = Path(__file__).with_name("build-living-books-news-previews.py")
spec = importlib.util.spec_from_file_location("living_books_preview", source)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
# Recover the old #112 impact resolver without duplicating the renderer.
# Exact shared dependencies and unknown paths are conservative; this is only
# an experimental plan, not evidence that omitted books may skip a build.
books = {"a": {"edition": "projects/a/edition.md", "chapters": ["research/shared.md", "projects/a/chapter.md"]},
         "b": {"edition": "projects/b/edition.md", "chapters": ["research/shared.md"]},
         "c": {"edition": "projects/c/edition.md", "chapters": ["projects/c/chapter.md"]}}
common = ["research/overview.md"]
bindings = {"b": "projects/b/projections/reader-working.yml"}
for paths, expected in [(["projects/a/chapter.md"], ["a"]),
                        (["research/shared.md"], ["a", "b"]),
                        ([bindings["b"]], ["b"]),
                        (["projects/c/projections/edition-identity.json"], ["c"]),
                        (["research/overview.md"], ["a", "b", "c"]),
                        (["scripts/ops/living-book-news-selections.json"], ["a", "b", "c"]),
                        (["scripts/unknown.py"], ["a", "b", "c"]),
                        (["projects/a/unknown.md"], ["a", "b", "c"]),
                        (["projects/a/chapter.md", "unknown"], ["a", "b", "c"]),
                        ([], ["a", "b", "c"])]:
    plan = module.plan_preview_impact(paths, books, common, bindings)
    assert plan["selected_books"] == expected and plan["authorizes_skipping"] is False, plan
# Real declarations: a chapter unique to 1755 must select precisely 1755.
actual = module.BOOKS["1755"]["chapters"][0]
plan = module.plan_preview_impact([actual], module.BOOKS, module.COMMON, {})
assert plan["selected_books"] == ["1755"], plan
print("PREVIEW_IMPACT_EXPERIMENT_PASS")

# Distinct chapter and supporting research annexes.
capable = module.BOOKS["capable"]
assert 'projects/capable/manuscript/11-nouveau-contrat-social.md' in capable["chapters"]
for path in ['projects/capable/doctrine/nouveau-contrat-social.md', 'projects/capable/annexes/2026-11-27-college-interlocuteurs-nouveau-contrat-social.md', 'projects/capable/annexes/2026-11-27-minitelia-hypotheses-et-epreuves.md']:
    assert path in capable["annexes"] and path not in capable["chapters"]
# No reader profile is required for a new ordinary book. Selection is data.
with tempfile.TemporaryDirectory(prefix="living-books-selection-test-") as td:
    path = Path(td) / "selection.json"
    import copy
    config = json.loads(module.SELECTIONS.read_text())
    extra = copy.deepcopy(config)
    extra["books"]["new-book"] = {"edition": "projects/new-book/editions/working.md",
                                   "chapters": ["projects/new-book/manuscript/intro.md"]}
    path.write_text(json.dumps(extra))
    loaded, related = module.load_selections(path)
    assert loaded["new-book"] == extra["books"]["new-book"]
    for change in (
        {"chapters": []},
        {"chapters": ["../private.md"]},
        {"chapters": ["projects/new-book/editions/working.md"]},
        {"reader_profile": "unknown"},
        {"reader_profile": "capable-reader"},
    ):
        bad = copy.deepcopy(extra)
        bad["books"]["new-book"].update(change)
        path.write_text(json.dumps(bad))
        try:
            module.load_selections(path)
        except ValueError:
            pass
        else:
            raise AssertionError("Invalid selection accepted: " + str(change))
    path.write_text('{"schema":"living-book.news-selections/v1","books":{},"books":{},"related_sources":[]}')
    try:
        module.load_selections(path)
    except ValueError:
        pass
    else:
        raise AssertionError("Duplicate JSON key accepted")
# The count must come from the selection, not the renderer's prose.
paths = (capable["chapters"] + capable["magazine"] + capable["cases"]
         + capable["annexes"])
page, _, _ = module.render_capable(paths, capable)
assert f"{len(capable['chapters'])} chapitres pour découvrir" in page
assert "Onze chapitres" not in page
assert module.source_anchor(capable["edition"]) not in page
assert "plan de composition et de navigation vérifiable" not in page
assert "Sources de cette édition" in page
# Every declared legacy reader surface derives from exactly the same selection.
site = module.ROOT / "projects/capable/site"
decl = json.loads((site / "editorial-indexes.json").read_text())
outputs = module.render_declared_reader_indexes(site, capable, page)
assert module.render_declared_reader_indexes(site, capable, page, templates=outputs) == outputs
from html.parser import HTMLParser
class IndexLinks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
    def handle_starttag(self, tag, attrs):
        if tag == "a":
            href = dict(attrs).get("href", "")
            if href.startswith("candidate.html#source-"):
                self.links.append(href)
for item in decl["indexes"]:
    paths = [p for p in capable[item["section"]] if not any(
        p.startswith(prefix) for prefix in item.get("exclude_prefixes", []))]
    expected = ["candidate.html#" + module.source_anchor(p) for p in paths]
    parser = IndexLinks(); parser.feed(outputs[item["page"]])
    assert parser.links == expected
    reduced = dict(capable, **{item["section"]:capable[item["section"]][1:]})
    changed = module.render_declared_reader_indexes(site, reduced, page, templates=outputs)
    assert expected[0] not in changed[item["page"]]
    try:
        module.render_declared_reader_indexes(site, capable, page.replace(
            "<section id='" + module.source_anchor(paths[0]) + "'", "<section id='missing'", 1))
    except ValueError as error:
        assert "target missing" in str(error)
    else:
        raise AssertionError("Missing index target accepted")
    print("CAPABLE_DECLARED_INDEX_PASS", item["page"], len(expected))
assert "magazine/historique/2026-10-02" in outputs["magazine.html"]
assert "historique-cas" in outputs["cases.html"]
assert "Dossiers de recherche A1" in outputs["annexes.html"]
# Check the actual selection and rendered body of all four books.
with tempfile.TemporaryDirectory(prefix="living-books-reader-separation-") as td:
    old_out = module.OUT
    try:
        module.OUT = Path(td)
        module.main()
        manifest = json.loads((module.OUT / "manifest.json").read_text())
        for entry in manifest["books"]:
            cfg = module.BOOKS[entry["id"]]
            expected = [p for key in ("chapters", "magazine", "cases", "annexes") for p in cfg.get(key, [])]
            assert expected
            control = entry["editorial_inputs"]
            assert len(control) == 1 and control[0]["path"] == cfg["edition"]
            assert control[0] in entry["inputs"]
            reader = (module.OUT / entry["page"]).read_text()
            if entry["id"] == "capable":
                assert reader.count("<!-- BEGIN LBF WEB EDIT -->") == 1
                assert reader.count("<!-- END LBF WEB EDIT -->") == 1
                import re
                match = re.search(r"window\.__lbfEditorialEdit\.install\((\{[^\n]*\})\);", reader)
                assert match, "Missing editorial identity"
                edit = json.loads(match.group(1))
                assert edit["book"] == "capable"
                assert edit["revision"] == entry["source_sha256"]
                assert edit["edition"] == entry["edition_identity"]["edition_id"]
                assert set(edit["sources"]) == {module.source_anchor(p) for p in expected}
                for path in expected:
                    ref = edit["sources"][module.source_anchor(path)]
                    assert ref["path"] == path and ref["sha256"] == module.digest((module.ROOT / path).read_bytes())
                fmt_spec = importlib.util.spec_from_file_location("working_formats", module.ROOT / "scripts/build-living-books-working-formats.py")
                fmt = importlib.util.module_from_spec(fmt_spec)
                fmt_spec.loader.exec_module(fmt)
                xhtml = fmt.xhtml_from_preview(reader)
                assert b"__lbfEditorialEdit" not in xhtml and b"LBF WEB EDIT" not in xhtml
            else:
                assert "LBF WEB EDIT" not in reader
            assert module.source_anchor(cfg["edition"]) not in reader
            assert "Note de composition du numéro" not in reader
            assert all(module.source_anchor(p) in reader for p in expected)
            # Real consumer selections, not just a generic synthetic fixture.
            if cfg.get("magazine"):
                fspec = importlib.util.spec_from_file_location(
                    "factory_site", module.ROOT / "scripts/ops/factory-site.py")
                factory = importlib.util.module_from_spec(fspec)
                fspec.loader.exec_module(factory)
                shared = factory.load("render-editorial-index.py")
                chosen = [p for p in cfg["magazine"] if "/magazine/historique/" not in p]
                entries = [(module.chapter_title((module.ROOT / p).read_text()),
                            "reader.html#" + shared.source_anchor(p)) for p in chosen]
                fixture = ("Intro\n  <!-- BEGIN GENERATED CURRENT MAGAZINE -->\n"
                           "  <!-- END GENERATED CURRENT MAGAZINE -->\nArchives")
                projected = shared.render_editorial_index(
                    fixture, entries, {"reader.html": reader}, index_page="magazine/index.html")
                # Exact order/count, and actual target validation by the common primitive.
                for path in chosen:
                    assert projected.count('../reader.html#' + shared.source_anchor(path)) == 1
                assert projected.count('href="../reader.html#') == len(chosen)
                assert projected.startswith("Intro") and projected.endswith("Archives")
                print("SHARED_EDITORIAL_INDEX_REAL_BOOK_PASS", entry["id"], len(chosen))
            assert [i["path"] for i in entry["inputs"] if i["path"].endswith(".md") and i not in control] == expected
    finally:
        module.OUT = old_out
with tempfile.TemporaryDirectory(prefix="living-books-recovered-test-") as temporary:
    root = Path(temporary)
    docs = root / "sample"
    docs.mkdir()
    (docs / "edition.md").write_text("# Plan de travail\n\nÉdition non gelée.\n", encoding="utf-8")
    original = "# Cas\n\n<script>alert('x')</script>\n\n[Plan](edition.md)\n"
    (docs / "chapter.md").write_text(original, encoding="utf-8")
    module.ROOT = root
    module.OUT = root / "previews"
    module.BOOKS = {"sample": {
        "edition": "sample/edition.md",
        "chapters": ["sample/chapter.md"],
    }}
    module.COMMON = []
    module.main()
    page = (module.OUT / "sample.html").read_text(encoding="utf-8")
    assert "&lt;script&gt;" in page and "<script>" not in page
    expected_anchor = module.source_anchor("sample/edition.md")
    assert expected_anchor not in page
    assert "Plan de travail" not in page
    assert "Édition non gelée." not in page
    record = json.loads((module.OUT / "manifest.json").read_text(encoding="utf-8"))
    assert record["status"] == "public-en-preparation-non-gele"
    entry=record["books"][0]
    assert entry["editorial_inputs"]==[x for x in entry["inputs"] if x["path"]=="sample/edition.md"]
    # A change in the note updates provenance, not reader content.
    (docs / "edition.md").write_text("# Nouvelle directive interne\n", encoding="utf-8")
    module.main()
    updated=json.loads((module.OUT/"manifest.json").read_text())["books"][0]
    assert updated["source_sha256"]==entry["source_sha256"]
    assert updated["editorial_inputs"]!=entry["editorial_inputs"]
    assert (module.OUT/"sample.html").read_text()==page
    record=json.loads((module.OUT/"manifest.json").read_text())
    files = ["sample.html", "manifest.json", "index.html"]
    first = {n: (module.OUT / n).read_bytes() for n in files}
    module.main()
    assert all((module.OUT / n).read_bytes() == first[n] for n in files)
    (docs / "chapter.md").write_text(original + "\nNouvel apport vérifiable.\n", encoding="utf-8")
    module.main()
    second = json.loads((module.OUT / "manifest.json").read_text(encoding="utf-8"))
    assert second["books"][0]["source_sha256"] != record["books"][0]["source_sha256"]
print("LIVING_BOOKS_PREVIEW_RECONCILIATION_PASS")
