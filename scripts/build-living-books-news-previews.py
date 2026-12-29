#!/usr/bin/env python3
"""Public, unfrozen and traceable living-book working editions.

Generated pages are public projections. Never edit frozen editions.
"""
from pathlib import Path
from html import escape
import hashlib
import json
import re
import uuid
import base64

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "previews" / "en-preparation"
SELECTIONS = ROOT / "scripts/ops/living-book-news-selections.json"


def load_selections(path=SELECTIONS):
    """Explicit, ordered editorial selections for the legacy preview adapter."""
    def unique(items):
        result = {}
        for key, value in items:
            if key in result:
                raise ValueError("Duplicate editorial selection key: " + key)
            result[key] = value
        return result

    data = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)
    if not isinstance(data, dict) or set(data) != {"schema", "books", "related_sources"} or data["schema"] != "living-book.news-selections/v1":
        raise ValueError("Unexpected editorial selection schema")
    books = data["books"]
    if not isinstance(books, dict) or not books:
        raise ValueError("No books selected")
    sections = ("chapters", "magazine", "cases", "annexes")

    def source(value):
        if not isinstance(value, str) or not re.fullmatch(r"(?:[a-zA-Z0-9_-]+/)+[a-zA-Z0-9_.-]+\.md", value):
            raise ValueError("Invalid selected source path: " + str(value))
        if not value.startswith(("projects/", "research/")):
            raise ValueError("Source outside public editorial trees: " + value)
        return value

    def sources(value):
        if not isinstance(value, list):
            raise ValueError("Expected ordered source list")
        return [source(item) for item in value]

    for book, cfg in books.items():
        if "selection" in cfg:
            if set(cfg) != {"selection", "reader_profile"} or cfg["selection"] != f"projects/{book}/projections/reader-working.yml":
                raise ValueError("Invalid canonical reader selection binding")
            # JSON is a strict subset of YAML: both renderers read the same
            # canonical declaration without adding a legacy parser dependency.
            selected = json.loads((ROOT / cfg["selection"]).read_text(encoding="utf-8"), object_pairs_hook=unique)
            if selected.get("schema") != "living-book.selection/v0" or selected.get("status") != "working" or selected.get("frozen") is not False or selected.get("source_scope") != "corpus-public":
                raise ValueError("Expected public non-frozen canonical selection")
            notes = selected.get("editorial_notes")
            if not isinstance(notes, list) or len(notes) != 1:
                raise ValueError("Legacy adapter requires one editorial note")
            cfg = {"edition": notes[0], **{k: selected[k] for k in sections}, "reader_profile": cfg["reader_profile"]}
            books[book] = cfg
        if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", book) or not isinstance(cfg, dict) or not {"edition", "chapters"} <= cfg.keys() or set(cfg) - {"edition", "reader_profile", *sections}:
            raise ValueError("Invalid book selection: " + book)
        chosen = [source(cfg["edition"])]
        for section in sections:
            chosen += sources(cfg.get(section, []))
        if len(chosen) == 1:
            raise ValueError("No reader content selected: " + book)
        if len(chosen) != len(set(chosen)):
            raise ValueError("Duplicate source in book selection: " + book)
        profile = cfg.get("reader_profile", "default")
        if profile not in ("default", "capable-reader"):
            raise ValueError("Unsupported reader profile: " + str(profile))
        if profile == "capable-reader" and (book != "capable" or not all(cfg.get(k) for k in sections)):
            raise ValueError("Invalid Capable reader profile")
    related = sources(data["related_sources"])
    if len(related) != len(set(related)):
        raise ValueError("Duplicate related source")
    return books, related


BOOKS, COMMON = load_selections()


# Experimental impact observation, owned by Barons-Mariani #112.
# This is a candidate plan, not a proof of complete input closure or authority
# to skip a build. Unknown/shared changes deliberately select all books.
def plan_preview_impact(changed, books, common, bindings):
    dependencies = {}
    for name, cfg in books.items():
        paths = {cfg["edition"]}
        for section in ("chapters", "magazine", "cases", "annexes"):
            paths.update(cfg.get(section, []))
        if bindings.get(name):
            paths.add(bindings[name])
        # Include optional inputs even when absent, so additions are visible.
        paths.update(f"projects/{name}/projections/{file}" for file in
                     ("edition-identity.json", "back-cover.json", "back-cover-qr.svg"))
        if cfg.get("reader_profile") == "capable-reader":
            paths.add("projects/capable/site/editorial-indexes.json")
        for path in paths:
            dependencies.setdefault(path, set()).add(name)
    selected, reasons = set(), []
    all_books = set(books)
    paths = sorted(set(changed))
    if not paths:
        reasons.append({"path": None, "reason": "empty_change_set", "books": sorted(all_books)})
        selected.update(all_books)
    for path in paths:
        if path in common or path == "scripts/ops/living-book-news-selections.json":
            affected, reason = all_books, "shared_input"
        elif path in dependencies:
            affected, reason = dependencies[path], "declared_input"
        else:
            affected, reason = all_books, "unqualified_input"
        selected.update(affected)
        reasons.append({"path": path, "reason": reason, "books": sorted(affected)})
    return {"schema": "living-books.preview-impact/v1", "mode": "experimental_observation",
            "owner_packet": "https://github.com/JeanHuguesRobert/barons-Mariani/issues/112",
            "selected_books": sorted(selected), "other_books": sorted(all_books - selected),
            "reasons": reasons, "authorizes_skipping": False}


def observe_preview_impact(base):
    import subprocess
    def git(*args):
        return subprocess.check_output(["git", "-C", str(ROOT), *args])
    if not re.fullmatch(r"[0-9a-f]{40}", base):
        raise ValueError("Expected immutable base commit SHA")
    head = git("rev-parse", "HEAD").decode().strip()
    if git("status", "--porcelain", "--untracked-files=all"):
        raise ValueError("Impact observation requires a clean source checkout")
    subprocess.run(["git", "-C", str(ROOT), "merge-base", "--is-ancestor", base, head], check=True)
    changed = [p.decode("utf-8") for p in git("diff", "--no-renames", "--name-only", "-z", base, head).split(b"\0") if p]
    declarations = json.loads(SELECTIONS.read_text(encoding="utf-8"))["books"]
    result = plan_preview_impact(changed, BOOKS, COMMON,
                                 {name: cfg.get("selection") for name, cfg in declarations.items()})
    if git("rev-parse", "HEAD").decode().strip() != head or git("status", "--porcelain", "--untracked-files=all"):
        raise ValueError("Source checkout changed during impact observation")
    return {**result, "base_revision": base, "source_revision": head}

def md_body(raw):
    if raw.startswith("---\n"):
        _, sep, tail = raw.partition("\n---\n")
        if sep:
            return tail.lstrip()
    return raw

def to_html(md, source_path="", included=(), *, reader_chapter=False):
    """Safe minimal Markdown renderer: headings, links, emphasis and lists."""
    import posixpath
    def inline(value):
        parts = re.split(r'(\[[^\]\n]+\]\([^)]+\)|\*\*[^*\n]+\*\*)', value)
        rendered = []
        for part in parts:
            m = re.fullmatch(r'\[([^\]\n]+)\]\(([^)]+)\)', part)
            if m:
                label, url = m.groups()
                if not url.startswith(("https://", "http://", "#")):
                    target = posixpath.normpath(posixpath.join(posixpath.dirname(source_path), url))
                    url = ("#" + source_anchor(target) if target in included else
                           "https://github.com/JeanHuguesRobert/barons-Mariani/blob/main/" + target)
                rendered.append('<a href="' + escape(url, quote=True) + '">' + escape(label) + '</a>')
            elif part.startswith("**") and part.endswith("**"):
                rendered.append("<strong>" + escape(part[2:-2]) + "</strong>")
            else:
                rendered.append(escape(part))
        return "".join(rendered)
    lines, items, kind = [], [], None
    def flush():
        nonlocal kind
        if items:
            lines.append("<" + kind + ">" + "".join(items) + "</" + kind + ">")
            items.clear()
            kind = None
    code_lines = []
    table_rows = []
    in_code = False
    skipped_first_heading = False
    def flush_table():
        if not table_rows:
            return
        rows = [r.strip().strip("|").split("|") for r in table_rows]
        if len(rows) > 1 and all(re.fullmatch(r"[-: ]+", c.strip()) for c in rows[1]):
            rows.pop(1)
        html_rows = []
        for n, cells in enumerate(rows):
            tag = "th" if n == 0 else "td"
            html_rows.append("<tr>" + "".join("<" + tag + ">" + inline(c.strip()) + "</" + tag + ">" for c in cells) + "</tr>")
        lines.append("<div class='table-scroll'><table>" + "".join(html_rows) + "</table></div>")
        table_rows.clear()
    for line in md_body(md).splitlines():
        if line.lstrip().startswith("```"):
            flush()
            flush_table()
            if in_code:
                lines.append("<pre><code>" + escape("\n".join(code_lines)) + "</code></pre>")
                code_lines.clear()
            in_code = not in_code
            continue
        if in_code:
            code_lines.append(line)
            continue
        if line.strip().startswith("|") and line.strip().endswith("|"):
            flush()
            table_rows.append(line)
            continue
        flush_table()
        if line.startswith("> "):
            flush()
            lines.append("<blockquote>" + inline(line[2:]) + "</blockquote>")
            continue
        heading = re.match(r"^(#{1,6})\s+(.+)$", line)
        bullet = re.match(r"^\s*[-*]\s+(.+)$", line)
        numbered = re.match(r"^\s*\d+\.\s+(.+)$", line)
        if heading:
            flush()
            n = len(heading.group(1))
            if reader_chapter and n == 1 and not skipped_first_heading:
                skipped_first_heading = True
                continue
            level = min(6, n + 2) if reader_chapter else n
            lines.append(f"<h{level}>" + inline(heading.group(2)) + f"</h{level}>")
        elif bullet or numbered:
            next_kind = "ul" if bullet else "ol"
            if kind != next_kind:
                flush()
                kind = next_kind
            items.append("<li>" + inline((bullet or numbered).group(1)) + "</li>")
        elif not line.strip():
            flush()
        else:
            flush()
            lines.append("<p>" + inline(line) + "</p>")
    flush()
    flush_table()
    if in_code:
        lines.append("<pre><code>" + escape("\n".join(code_lines)) + "</code></pre>")
    return "\n".join(lines)

def source_anchor(path):
    return "source-" + hashlib.sha256(path.encode("utf-8")).hexdigest()[:12]

def digest(b):
    return hashlib.sha256(b).hexdigest()

def chapter_title(source):
    """Use the author's visible title, not a file stem or a technical label."""
    text = md_body(source)
    match = re.search(r"^# ([^\n]+)", text, flags=re.MULTILINE)
    return match.group(1).strip() if match else "Document de travail"


def render_capable(paths, cfg):
    """Accessible reading path; fabrication notes remain in the detached manifest."""
    chapter_set = set(cfg["chapters"])
    magazine_set = set(cfg["magazine"])
    case_set = set(cfg["cases"])
    annexes_set = set(cfg["annexes"])
    included = set(paths)
    inputs = []
    content = {}
    for path in paths:
        data = (ROOT / path).read_bytes()
        inputs.append({"path": path, "sha256": digest(data)})
        content[path] = data.decode("utf-8")
    book_digest = digest(json.dumps(inputs, sort_keys=True).encode("utf-8"))

    def source_link(path):
        return ("https://github.com/JeanHuguesRobert/barons-Mariani/"
                "blob/main/" + path)

    def section(path):
        source = content[path]
        title = chapter_title(source)
        link = escape(source_link(path), quote=True)
        flag = ("<p class='source-status'>Archive d'octobre 2026 : texte de travail, "
                "pas un numéro publié.</p>" if "/magazine/historique/" in path else
                "<p class='source-status'>Dossier de travail : faits et qualifications "
                "encore à vérifier.</p>" if path in case_set else "")
        # Source identification also lets the installed canonical deployer
        # verify ordering without displaying a filename to the visitor.
        source_label = "Livre — 00-ouverture" if path == chapters[0] else ""
        source_attribute = (f" data-source='{escape(source_label, quote=True)}'"
                            if source_label else "")
        return (f"<section id='{source_anchor(path)}' class='chapter'{source_attribute}>"
                f"<h3>{escape(title)}</h3>{flag}"
                f"<p class='source-link'><a href='{link}'>Consulter le texte et ses sources sur GitHub</a></p>"
                + to_html(source, path, included, reader_chapter=True)
                + "</section>")

    def toc(paths):
        return "<ol class='toc'>" + "".join(
            f"<li><a href='#{source_anchor(path)}'>{escape(chapter_title(content[path]))}</a></li>"
            for path in paths
        ) + "</ol>"

    archive_magazine = [p for p in cfg["magazine"] if "/magazine/historique/" in p]
    current_magazine = [p for p in cfg["magazine"] if p not in archive_magazine]
    chapters = cfg["chapters"]
    part_nav = (
        "<nav aria-label='Parties du Livre Vivant'>"
        "<a href='#part-livre'>Le Livre</a>"
        "<a href='#part-magazine'>Le Magazine</a>"
        "<a href='#part-cases'>Cas du Réel</a>"
        "<a href='#part-annexes'>Annexes</a>"
        "<a href='#part-edition'>Sources de cette édition</a>"
        "</nav>"
    )
    parts = [
        "<header><p><a href='https://capable.acorsica.org/'>Accueil du Livre Vivant</a> · <a href='https://corpus.fractavolta.com/livres-vivants/capable/index'>Index analytique</a> · <a href='https://corpus.fractavolta.com/livres-vivants/capable'>Corpus situé</a></p><h1>Capable — Le Livre Vivant</h1>"
        "<p class='lead'>Liberté, Égalité, Fraternité. Pour de vrai.</p>"
        "<p>Comment rendre les droits et les libertés réellement accessibles ? "
        "Ce Livre examine ce que les personnes et les territoires peuvent faire, "
        "ce qui les en empêche et comment vérifier les effets des décisions.</p>"
        "<p class='meta'>Premier numéro en préparation.</p>"
        "</header>",
        "<div class='reading-guide'><p><strong>Comment lire ?</strong> "
        "Le <em>Livre</em> explique les idées qui doivent durer ; le <em>Magazine</em> "
        "raconte et analyse des événements datés ; les <em>Cas du Réel</em> "
        "examinent des situations concrètes ; les <em>Annexes</em> permettent "
        "de consulter les propositions, les sources et les éléments à vérifier. "
        "Vous pouvez commencer par le Livre sans connaître le projet.</p></div>",
        part_nav,
        "<div class='part-intro' id='part-livre'><h2>Le Livre — comprendre Capable</h2>"
        f"<p>{len(chapters)} chapitres pour découvrir les idées, leurs usages et leurs limites.</p>"
        + toc(chapters) + "</div>",
        "".join(section(path) for path in chapters),
        "<div class='part-intro' id='part-magazine'><h2>Le Magazine — faits et débats datés</h2>"
        "<p>Des chroniques sur la Corse, la démocratie, les outils numériques, "
        "les territoires et les engagements du mouvement. "
        "Les faits vérifiés y sont distingués des opinions et des projets.</p>"
        + toc(current_magazine) + "</div>",
        "".join(section(path) for path in current_magazine),
        "<details class='archive'><summary>Archives de lancement d'octobre 2026 "
        f"({len(archive_magazine)} textes de travail, aucun numéro publié)</summary>"
        "<p>Ces documents conservent les formulations de départ, même quand elles "
        "ne correspondent plus exactement au projet actuel.</p>"
        + "".join(section(path) for path in archive_magazine) + "</details>",
        f"<div class='part-intro' id='part-cases'><h2>Cas du Réel — {sum(Path(path).name != 'README.md' for path in cfg['cases'])} dossiers concrets</h2>"
        "<p>Ces recherches portent notamment sur l'accès aux documents médicaux, "
        "le logement, les démarches administratives et les présentations "
        "des candidats à la présidentielle. Elles restent ouvertes à la vérification.</p></div>",
        "".join(section(path) for path in cfg["cases"]),
        "<div class='part-intro' id='part-annexes'><h2>Annexes — textes et preuves</h2>"
        "<p>Pour aller plus loin : dossiers de recherche, projet de révision "
        "constitutionnelle, méthode et état de l'étude historique de la devise.</p>"
        + toc(cfg["annexes"]) + "</div>",
        "".join(section(path) for path in cfg["annexes"]),
        "<details id='part-edition' class='editorial'>"
        "<summary>Sources de cette édition</summary>"
        "<p><a href='https://github.com/JeanHuguesRobert/barons-Mariani/blob/main/"
        "previews/en-preparation/manifest.json'>Consulter la liste des textes et leurs références</a>.</p></details>",
        "<footer class='edition-footer'><p><a href='#part-livre'>Revenir au début du Livre</a></p></footer>"
    ]
    css = """<style>
*{box-sizing:border-box}body{font:17px/1.7 Georgia,serif;max-width:880px;margin:2rem auto;padding:0 1.5rem;color:#26313c;background:#fff}
h1,h2,h3,h4,h5,h6,nav,summary,.meta,.source-link,.source-status{font-family:system-ui,sans-serif}
h1{font-size:2.1rem;line-height:1.2}h2{font-size:1.65rem}h3{font-size:1.35rem}h4{font-size:1.12rem}
p,li{overflow-wrap:anywhere}a{color:#185b8c;text-underline-offset:.12em}
nav{display:flex;flex-wrap:wrap;gap:.8rem;padding:1rem 0;border-block:1px solid #ccd1d5}
nav a{white-space:nowrap}.lead{font-size:1.25rem;font-weight:bold}.meta,.source-link,.source-status{font-size:.85rem;color:#48515b}
.part-intro{border-top:3px solid #303d4c;margin-top:3rem;padding-top:.7rem;scroll-margin-top:1rem}
.chapter{border-top:1px solid #d8dee3;margin-top:2rem;padding-top:.7rem;scroll-margin-top:1rem}
.chapter h3{margin-bottom:.25rem}.source-link{margin-top:0}
.reading-guide{border-left:3px solid #556b7d;padding:.2rem 1.1rem;margin:2rem 0;background:#f7f9fa}
.toc{columns:2;column-gap:2rem;padding-left:1.3rem;font-family:system-ui,sans-serif;font-size:.95rem}
.toc li{break-inside:avoid;margin:.35rem 0}
details{margin:2rem 0;padding:1rem 1.15rem;border:1px solid #c9d0d6;border-radius:.4rem}
summary{cursor:pointer;font-weight:600}
.archive,.editorial{background:#fafbfc}
blockquote{border-left:3px solid #89939d;margin:1rem 0;padding:.2rem 1rem;background:#fafafa}
pre{white-space:pre-wrap;overflow-wrap:anywhere;background:#f2f4f5;padding:1rem}
.table-scroll{overflow-x:auto}table{border-collapse:collapse;width:100%}td,th{padding:.45rem;border:1px solid #c5ccd3;text-align:left}
.edition-footer{margin:3rem 0;border-top:1px solid #cdd4da;padding-top:1rem;font-size:.85rem;color:#4c5560}
code{overflow-wrap:anywhere}@media(max-width:600px){body{font-size:16px;margin:0 auto;padding:0 1rem}.toc{columns:1}h1{font-size:1.7rem}h2{font-size:1.4rem}}
</style>"""
    result = ("<!doctype html><html lang='fr'><meta charset='utf-8'>"
              "<meta name='viewport' content='width=device-width'>"
              "<title>Capable — Le Livre Vivant en préparation</title>"
              + css + "<body>" + "\n".join(parts) + "</body></html>")
    return result, inputs, book_digest


def edition_identity(name):
    path = ROOT / "projects" / name / "projections" / "edition-identity.json"
    if not path.exists():
        return None
    data = json.loads(path.read_text(encoding="utf-8"))
    fields = ("schema", "book_id", "edition", "edition_id", "code", "state", "registry_revision", "canonical_url")
    if set(data) != set(fields) or data["schema"] != "living-book.edition-identity/v1" or data["book_id"] != name or data["state"] != "preparing":
        raise ValueError(f"{name}: invalid working edition identity")
    if not re.fullmatch(r"3[0-9A-HJKMNP-TV-Z]{2}-[0-9A-HJKMNP-TV-Z]{3}-[0-9A-HJKMNP-TV-Z]{3}", data["code"]):
        raise ValueError(f"{name}: invalid 3Code")
    if str(uuid.UUID(data["edition_id"])) != data["edition_id"]:
        raise ValueError(f"{name}: invalid edition UUID")
    return data


def back_cover(name, identity):
    path = ROOT / "projects" / name / "projections" / "back-cover.json"
    if not path.exists():
        return None
    if not identity:
        raise ValueError(f"{name}: back cover requires a registered edition identity")
    cfg = json.loads(path.read_text(encoding="utf-8"))
    if cfg.get("schema") != "living-book.back-cover/v1" or cfg.get("book_id") != name:
        raise ValueError(f"{name}: invalid back cover profile")
    # Generic QR is a model/contribution link, never a singular copy claim.
    url = escape(cfg["contribution_url"], quote=True)
    if not cfg["contribution_url"].startswith(identity["canonical_url"].rstrip("/") + "/"):
        raise ValueError(f"{name}: contribution URL must use the canonical host")
    qr_path = path.with_name("back-cover-qr.svg")
    qr = base64.b64encode(qr_path.read_bytes()).decode("ascii")
    cartouche = (
        "<div class='tract-cartouche' style='box-sizing:border-box;width:100mm;max-width:100%;height:45mm;border:1px dashed #555;padding:2mm;display:flex;align-items:center;gap:3mm;background:white;color:black'>"
        "<div style='width:32mm;text-align:center'><img alt='QR générique du modèle' style='width:30mm;height:30mm' src='data:image/svg+xml;base64," + qr + "' /><div style='font-size:8pt'>QR du modèle</div></div>"
        "<div style='flex:1;font-family:monospace;font-size:12pt'><div>3Code d’origine</div>"
        "<div style='border:1px solid #444;height:9mm;background:white'>___-___-___</div>"
        "<div>3Code manuscrit</div><div style='border:1px solid #444;height:9mm;background:white'>___-___-___</div></div></div>")
    html = ("<section class='living-back-cover' id='living-back-cover' style='break-before:page;border-top:2px solid #333;padding:2rem 0'>"
            "<h2>" + escape(cfg["title"]) + "</h2><p>" + escape(cfg["description"]) + "</p>"
            "<p>Faites vivre ce livre : découvrez son contenu, proposez une correction ou contribuez à la suite.</p>"
            "<p><a href='" + url + "'>Contributions et corrections</a></p><p>" + url + "</p>"
            + cartouche + "<p>Modèle non singularisé. Les deux champs sont vierges ; le code manuscrit prévaut lorsqu’il est renseigné. Le QR générique mène à la page de contribution, pas à un exemplaire enregistré.</p>"
            "<p class='meta'>3Code de l’édition (distinct du cartouche) : " + escape(identity["code"]) + "</p></section>")
    return html, path, qr_path


def add_editorial_edit(page, book, identity, revision, reader_inputs):
    """Opt-in Web-only surface, using the same immutable Factory pin."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("factory_site", ROOT / "scripts/ops/factory-site.py")
    factory = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(factory)
    source = (factory.bundle() / "editorial-edit.js").read_text(encoding="utf-8")
    if "</script" in source.lower():
        raise ValueError("Unexpected inline script boundary")
    config = {
        "book": book,
        "edition": identity["edition_id"] if identity else "working",
        "revision": revision,
        "sources": {source_anchor(item["path"]): {
            "url": "https://github.com/JeanHuguesRobert/barons-Mariani/blob/main/" + item["path"],
            "path": item["path"], "sha256": item["sha256"]
        } for item in reader_inputs}
    }
    encoded = json.dumps(config, ensure_ascii=True).replace("<", "\\u003c")
    block = ("<!-- BEGIN LBF WEB EDIT -->" + "<script>" + source +
             "\nif(new URLSearchParams(location.search).get('edit')==='1')"
             "window.__lbfEditorialEdit.install(" + encoded + ");"
             "</script><!-- END LBF WEB EDIT -->")
    assert page.count("</body></html>") == 1
    return page.replace("</body></html>", block + "</body></html>", 1)


def render_declared_reader_indexes(site, cfg, reader, *, templates=None):
    """Project all declared surfaces of an integrated legacy reader."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("factory_site", ROOT / "scripts/ops/factory-site.py")
    factory = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(factory)
    index = factory.load("render-editorial-index.py")
    declaration = json.loads((site / "editorial-indexes.json").read_text())
    pages = {}
    for item in declaration["indexes"]:
        if item["target"] != "reader":
            raise ValueError("Legacy reader requires reader targets")
        name = index.page_path(item["page"])
        pages[name] = (templates or {}).get(name, (site / name).read_text(encoding="utf-8"))
        pages[index.page_path(item["reader"])] = reader
    return index.project_declared_indexes(
        declaration, cfg, lambda path: chapter_title((ROOT / path).read_text(encoding="utf-8")), pages)


def sync_capable_editorial_indexes():
    site = ROOT / "projects/capable/site"
    reader = (OUT / "capable.html").read_text(encoding="utf-8")
    outputs = render_declared_reader_indexes(site, BOOKS["capable"], reader)
    for name, result in outputs.items():
        page = site / name
        if result != page.read_text(encoding="utf-8"):
            page.write_text(result, encoding="utf-8")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    manifest = {"schema": "living-books.public-working/v1",
                "status": "public-en-preparation-non-gele",
                "books": []}
    index = ["<h1>Livres Vivants — versions publiques en préparation</h1>",
             "<p>Versions évolutives de travail. Aucun gel éditorial n’est déduit de la mise en ligne.</p>"]
    for name, cfg in BOOKS.items():
        editorial_inputs = [{"path":cfg["edition"],"sha256":digest((ROOT/cfg["edition"]).read_bytes())}]
        if cfg.get("reader_profile") == "capable-reader":
            paths = (cfg["chapters"] + cfg.get("magazine", []) +
                     cfg.get("cases", []) + cfg.get("annexes", []))
            out, inputs, book_digest = render_capable(paths, cfg)
        else:
            paths = (cfg["chapters"] + cfg.get("magazine", []) +
                     cfg.get("cases", []) + cfg.get("annexes", []))
            sections, inputs = [], []
            included = set(paths)
            for path in paths:
                data = (ROOT / path).read_bytes()
                inputs.append({"path": path, "sha256": digest(data)})
                title = (("Livre — " if path in cfg["chapters"] else
                         "Magazine — " if path in cfg.get("magazine", []) else
                         "Cas du Réel — " if path in cfg.get("cases", []) else "Annexes — ")
                         + chapter_title(data.decode("utf-8")))
                sections.append(f"<section id='{source_anchor(path)}'><h2>{escape(title)}</h2>"
                    f"<small><a href='https://github.com/JeanHuguesRobert/barons-Mariani/blob/main/{escape(path)}'>Source versionnée</a></small>"
                    + to_html(data.decode("utf-8"), path, included, reader_chapter=True) + "</section>")
            css = "<style>body{font:17px/1.65 Georgia,serif;max-width:820px;margin:35px auto;padding:0 20px;color:#202733}*{box-sizing:border-box}nav{display:flex;gap:.8rem;flex-wrap:wrap;padding:.75rem 0}a{overflow-wrap:anywhere}section{scroll-margin-top:1rem}@media(max-width:600px){body{font-size:16px;margin:14px auto;padding:0 14px}h1{font-size:1.65em}h2{font-size:1.28em}pre{font-size:.85em}}h1,h2,h3{font-family:system-ui}h2{margin-top:2em}section{border-top:1px solid #ddd}blockquote{border-left:3px solid #888;padding-left:1em;color:#454545}pre{white-space:pre-wrap;overflow-wrap:anywhere;background:#f4f4f4;padding:1em}.table-scroll{overflow-x:auto}table{border-collapse:collapse;width:100%}td,th{padding:.4em;border:1px solid #ccc;text-align:left}small,.meta{color:#555}.space{height:.4em}p{overflow-wrap:anywhere}</style>"
            book_digest = digest(json.dumps(inputs, sort_keys=True).encode("utf-8"))
            display_name = {"1755":"1755", "suicide-corse":"Suicide Corse — Magazine n°4", "rise-and-fall":"Rise &amp; Fall — Révolutions lumineuses"}.get(name, escape(name))
            body = f"<h1>{display_name}</h1><p class='meta'>En préparation</p>"
            body += "\n".join(sections)
            body += "<footer><p><a href='https://github.com/JeanHuguesRobert/barons-Mariani/blob/main/previews/en-preparation/manifest.json'>Sources de cette édition</a></p></footer>"
            out = "<!doctype html><html lang='fr'><meta charset='utf-8'><meta name='viewport' content='width=device-width'><title>"+escape(name)+" — en préparation</title>"+css+"<body>"+body+"</body></html>"
        reader_inputs = list(inputs)
        inputs.extend(editorial_inputs)
        identity = edition_identity(name)
        if name == "capable":
            out = add_editorial_edit(out, name, identity, book_digest, reader_inputs)
        if identity:
            identity_path = f"projects/{name}/projections/edition-identity.json"
            inputs.append({"path": identity_path, "sha256": digest((ROOT / identity_path).read_bytes())})
            # Keep source content digest separate from the registry projection.
            label = "<p class='meta'>3Code de cette édition : <strong>" + escape(identity["code"]) + "</strong></p>"
            out = out.replace("<body>", "<body>" + label, 1)
        cover = back_cover(name, identity)
        if cover:
            cover_html, cover_path, qr_path = cover
            inputs.append({"path": cover_path.relative_to(ROOT).as_posix(), "sha256": digest(cover_path.read_bytes())})
            inputs.append({"path": qr_path.relative_to(ROOT).as_posix(), "sha256": digest(qr_path.read_bytes())})
            out = out.replace("</body></html>", cover_html + "</body></html>", 1)
        # Fail the build if a generated local anchor is absent or duplicated.
        ids = re.findall(r"""\bid=['"]([^'"]+)['"]""", out)
        anchors = re.findall(r"""href=['"]#([^'"]+)['"]""", out)
        if len(ids) != len(set(ids)):
            raise ValueError(f"{name}: duplicate section IDs")
        missing = sorted(set(anchors) - set(ids))
        if missing:
            raise ValueError(f"{name}: unresolved local anchors: {missing}")
        (OUT / (name + ".html")).write_text(out, encoding="utf-8")
        manifest["books"].append({"id": name, "page": name + ".html", "source_sha256": book_digest, "inputs": inputs, **({"editorial_inputs":editorial_inputs} if editorial_inputs else {}), **({"edition_identity": identity} if identity else {})})
        index.append(f"<p><a href='{escape(name)}.html'>{escape(name)} — en préparation</a></p>")
    manifest["related_sources"] = [{"path": p, "sha256": digest((ROOT / p).read_bytes())} for p in COMMON]
    (OUT / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (OUT / "index.html").write_text("<!doctype html><html lang='fr'><meta charset='utf-8'><title>Livres Vivants en préparation</title><body>"+"\n".join(index)+"</body></html>", encoding="utf-8")
    print("Built", len(BOOKS), "public working edition pages in", OUT)

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plan-changed-from", metavar="SHA", help="Experimental read-only impact observation (#112); never skips production builds")
    args = parser.parse_args()
    if args.plan_changed_from:
        print(json.dumps(observe_preview_impact(args.plan_changed_from), ensure_ascii=False, sort_keys=True))
    else:
        main()
        sync_capable_editorial_indexes()
