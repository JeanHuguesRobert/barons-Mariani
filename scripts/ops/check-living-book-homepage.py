#!/usr/bin/env python3
"""Dependency-free regression for optional Living Book homepage / AI route."""
from html.parser import HTMLParser
from pathlib import Path
import json
import importlib.util
import tempfile
from urllib.parse import urljoin
import subprocess
import sys
from urllib.parse import urlsplit

REPO = Path(__file__).resolve().parents[2]
SITE = REPO / "projects/capable/site"
OUTPUTS = ["index.html", "assistants.html", "marche/index.html"]
RUNTIME = {"candidate.html"}


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.hrefs = []
        self.ids = set()
        self.navigation = []
        self.in_nav = False
        self.current = []
    def handle_starttag(self, tag, attrs):
        props = dict(attrs)
        if tag == "nav": self.in_nav = True
        if "id" in props:
            self.ids.add(props["id"])
        if tag == "a" and "href" in props:
            self.hrefs.append(props["href"])
            if self.in_nav:
                self.navigation.append(props["href"])
                if props.get("aria-current") == "page":
                    self.current.append(props["href"])
    def handle_endtag(self, tag):
        if tag == "nav": self.in_nav = False


def main():
    subprocess.run([sys.executable,
                    str(REPO / "scripts/ops/render-living-book-homepage.py"),
                    str(SITE / "homepage.json"), "--check"], check=True)
    config = json.loads((SITE / "homepage.json").read_text())
    assert config["schema"] == "living-book-homepage/v2"
    assert "https://capable.acorsica.org" == config["canonical_base"]
    nav_expected = None
    for name in OUTPUTS:
        file = SITE / name
        data = file.read_text(encoding="utf-8")
        parser = Links()
        parser.feed(data)
        base = config["canonical_base"] + "/" + name
        nav = [urljoin(base,h) for h in parser.navigation]
        if nav_expected is None: nav_expected = nav
        assert nav == nav_expected, (name, nav)
        assert len(parser.current) == 1, (name, parser.current)
        assert urljoin(base, parser.current[0]).removesuffix("index.html") == base.removesuffix("index.html")
        assert "<main" in data and "</main>" in data, name
        assert '<link rel="canonical"' in data, name
        for link in parser.hrefs:
            parts = urlsplit(link)
            if parts.scheme:
                assert parts.scheme == "https", (name, link)
                continue
            path = parts.path
            if not path and parts.fragment:
                assert parts.fragment in parser.ids, (name, link)
                continue
            dest = (file.parent / path).resolve()
            assert dest.is_relative_to(SITE.resolve()), (name, link)
            if path.endswith("/"):
                dest /= "index.html"
            if dest.name in RUNTIME:
                continue
            assert dest.is_file(), (name, link)
            if parts.fragment and dest == file:
                assert parts.fragment in parser.ids, (name, link)
    for name in config["managed_navigation_pages"]:
        data=(SITE/name).read_text(encoding="utf-8")
        parser=Links(); parser.feed(data)
        base=config["canonical_base"]+"/"+name
        assert [urljoin(base,h) for h in parser.navigation]==nav_expected, name
        expected_current=[h for h in parser.navigation if urljoin(base,h)==base]
        assert parser.current==expected_current, name
    # Historic research routes remain reachable without crowding the common menu.
    cases=Links(); cases.feed((SITE/"cases.html").read_text())
    assert {"matrix.html","acteurs.html","chronologie.html","sources.html"}<=set(cases.hrefs)
    assert 'href="assistants.html"' in (SITE / "index.html").read_text()
    assert 'href="marche/"' in (SITE / "index.html").read_text()
    assert 'href="guide.html"' in (SITE / "index.html").read_text()
    assert 'href="candidate.html"' in (SITE / "index.html").read_text()
    assert 'href="en-preparation.html#pacte-20261120"' in (SITE / "index.html").read_text()
    assert 'id="pacte-20261120"' in (SITE / "en-preparation.html").read_text()
    assert "navigator.clipboard" in (SITE / "assistants.html").read_text()
    assert "role=\"status\"" in (SITE / "assistants.html").read_text()
    # Reality Case: use the actual Orta homepage's existing menu and title,
    # but do not change its independently published pages.
    spec = importlib.util.spec_from_file_location("homepage", REPO / "scripts/ops/render-living-book-homepage.py")
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    orta = REPO / "projects/orta/site"
    observed = Links(); observed.feed((orta / "index.html").read_text())
    labels = ["Accueil","Livre","Magazine","Annexes","Contribuer","Mentions"]
    assert len(observed.navigation) == len(labels)
    with tempfile.TemporaryDirectory(prefix="living-book-homepage-orta-") as td:
        root = Path(td); path=root/"homepage.json"
        cfg={"schema":"living-book-homepage/v2","name":"L'Orta","canonical_base":"https://orta.acorsica.org",
             "kicker":"LIVRE VIVANT","headline":"Sur les bords de l'Orta — de Minesteggio au Tavignanu",
             "lead":"Eau, nature, patrimoine, usages et futurs possibles.",
             "introduction":"Architecture épistémique Janus : Histoire et Prospective.",
             "navigation":[{"label":l,"href":h} for l,h in zip(labels,observed.navigation)],
             "primary_action":{"label":"Lire le Livre","href":"book.html"},
             "footer":{"links":[{"label":"Mentions","href":"mentions.html"}]}}
        path.write_text(json.dumps(cfg))
        outputs=m.render(path)
        assert {p.name for p in outputs} == {"index.html","homepage.css"}
        page=outputs[root/"index.html"]
        assert "https://orta.acorsica.org/" in page
        assert "Capable" not in page and "marche/" not in page and "assistants.html" not in page and "guide.html" not in page
        p=Links(); p.feed(page); assert p.navigation==observed.navigation
        assert p.current==["index.html"]
        # An extension is opt-in and generic, not a special book identifier.
        cfg["detail_pages"]=[{"path":"histoire/index.html","eyebrow":"HISTOIRE","title":"Archives",
                              "lead":"Sources et traces","sections":[{"title":"Sources","paragraphs":["Un document"]}],
                              "reading_links":[{"label":"Accueil","href":"index.html"}]}]
        cfg["navigation"].append({"label":"Histoire","href":"histoire/"})
        path.write_text(json.dumps(cfg))
        outputs=m.render(path); assert root/"histoire/index.html" in outputs
        sub=Links(); sub.feed(outputs[root/"histoire/index.html"])
        assert "../book.html" in sub.navigation and sub.current==["../histoire/"]
        assert m.target("https://example.org/","histoire/index.html")=="https://example.org/"
        for route in ("../book.html","javascript:alert(1)","//other.example/"):
            try: m.target(route)
            except ValueError: pass
            else: raise AssertionError("Invalid link accepted: "+route)
        cfg["detail_pages"][0]["path"]="editions/index.html"
        path.write_text(json.dumps(cfg))
        try: m.render(path)
        except ValueError: pass
        else: raise AssertionError("Historical namespace accepted as generated detail page")
    print("LIVING_BOOK_HOMEPAGE_TEST_PASS (Capable + Orta profile)")


if __name__ == "__main__":
    main()
