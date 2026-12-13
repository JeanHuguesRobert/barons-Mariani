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
    assert ("href=\"#" + expected_anchor + "\"") in page
    record = json.loads((module.OUT / "manifest.json").read_text(encoding="utf-8"))
    assert record["status"] == "public-en-preparation-non-gele"
    files = ["sample.html", "manifest.json", "index.html"]
    first = {n: (module.OUT / n).read_bytes() for n in files}
    module.main()
    assert all((module.OUT / n).read_bytes() == first[n] for n in files)
    (docs / "chapter.md").write_text(original + "\nNouvel apport vérifiable.\n", encoding="utf-8")
    module.main()
    second = json.loads((module.OUT / "manifest.json").read_text(encoding="utf-8"))
    assert second["books"][0]["source_sha256"] != record["books"][0]["source_sha256"]
print("LIVING_BOOKS_PREVIEW_RECONCILIATION_PASS")
