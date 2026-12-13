#!/usr/bin/env python3
"""Nonprivileged integration smoke test for atomic Capable deployment."""
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

REPO = Path(__file__).resolve().parents[2]
DEPLOY = REPO / "scripts/ops/deploy-capable-working.py"


def run(revision, root, apply):
    command = [
        sys.executable, str(DEPLOY), "--revision", revision,
        "--repo", str(REPO), "--site-root", str(root), "--test-root",
    ]
    if apply:
        command += ["--apply"]
    r = subprocess.run(command, capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(r.stderr[-1500:])
    return json.loads(r.stdout)


def check_reader_structure(module, revision, reader):
    """Exercise the actual candidate admission path with edited HTML."""
    from unittest.mock import patch

    opening = "source-" + hashlib.sha256(
        b"projects/capable/manuscript/00-ouverture.md"
    ).hexdigest()[:12]
    chapter = rf"(<section\b[^>]*\bid=['\"]{opening}['\"][^>]*>\s*<h3>).*?(</h3>)"
    notes = r"(<details\b[^>]*\bid=['\"]part-edition['\"][^>]*>\s*<summary>).*?(</summary>)"
    renamed, count = re.subn(chapter, r"\g<1>Un nouveau titre libre\g<2>", reader, count=1)
    assert count == 1
    renamed_notes, count = re.subn(notes, r"\g<1>Journal de fabrication\g<2>", reader, count=1)
    assert count == 1
    missing, count = re.subn(rf"\bid=['\"]{opening}['\"]", "id='absent'", reader, count=1)
    assert count == 1
    duplicate = reader.replace("</body>", f'<section id="{opening}"></section></body>', 1)
    swapped = reader.replace("id='part-livre'", "id='temporary'", 1).replace(
        "id='part-edition'", "id='part-livre'", 1
    ).replace("id='temporary'", "id='part-edition'", 1)
    original_blob = module.git_blob
    for label, html, accepted in (
        ("original", reader, True),
        ("renamed opening", renamed, True),
        ("renamed notes", renamed_notes, True),
        ("missing opening", missing, False),
        ("duplicate opening", duplicate, False),
        ("swapped parts", swapped, False),
    ):
        def blob(repo, rev, path):
            if path == module.PREFIX + "capable.html":
                return html.encode("utf-8")
            return original_blob(repo, rev, path)

        with patch.object(module, "git_blob", side_effect=blob):
            try:
                module.read_candidate(REPO, revision)
            except ValueError as error:
                assert not accepted and "Invalid reader structure" in str(error), (label, error)
            else:
                assert accepted, label
    print("READER_STRUCTURE_FBF_PASS (6 cases)")


def main():
    revision = subprocess.check_output(
        ["git", "-C", str(REPO), "rev-parse", "origin/main"], text=True,
    ).strip()
    # For CI, origin/main is the newest bot-published working source.
    # For local tests the caller should git fetch the remote first.
    with tempfile.TemporaryDirectory(prefix="capable-working-releases-") as td:
        root = Path(td)
        releases = root / "releases"
        releases.mkdir()
        prior = releases / "durable"
        prior.mkdir()
        (prior / "index.html").write_text(
            '<a href="en-preparation.html">le numéro en préparation</a>',
            encoding="utf-8",
        )
        original = b"FROZEN-AND-DURABLE-BOOK"
        for name in ("html", "pdf", "epub"):
            (prior / f"book.{name}").write_bytes(original + name.encode())
        (root / "current").symlink_to(Path("releases") / prior.name)
        dry = run(revision, root, False)
        assert dry["outcome"] == "DRY_RUN"
        new = run(revision, root, True)
        assert new["outcome"] == "DEPLOYED_VERIFIED"
        active = (root / "current").resolve()
        assert active.name == new["release"]
        assert active != prior
        for name in ("html", "pdf", "epub"):
            assert (prior / f"book.{name}").read_bytes() == original + name.encode()
            assert (active / f"book.{name}").read_bytes() == original + name.encode()
            assert (active / f"candidate.{name}").is_file()
        assert 'href="en-preparation.html"' in (
            active / "index.html"
        ).read_text(encoding="utf-8")
        assert "candidate.html" in (
            active / "en-preparation.html"
        ).read_text(encoding="utf-8")
        cases = (active / "cases.html").read_text(encoding="utf-8")
        assert "Les Cas du Réel" in cases
        assert "brouillons non relus" in cases
        assert 'href="cases.html"' in (
            active / "en-preparation.html"
        ).read_text(encoding="utf-8")
        receipt = json.loads((active / "candidate-deploy.json").read_text())
        for name in ("index.html", "homepage.css", "assistants.html", "marche/index.html"):
            payload = (active / name).read_bytes()
            assert receipt["homepage_assets_sha256"][name] == hashlib.sha256(payload).hexdigest()
        assert b'en-preparation.html#pacte-20261120' in (active / "index.html").read_bytes()
        assert b'href="marche/"' in (active / "index.html").read_bytes()
        assert b'Votre IA' in (active / "assistants.html").read_bytes()
        marche_page = (active / "marche/index.html").read_text(encoding="utf-8")
        assert "La Marche du Soleil est ouverte" in marche_page
        assert 'href="https://services.acorsica.org/3code/marche-du-soleil"' in marche_page
        assert 'href="https://services.acorsica.org/3code/marche-du-soleil/mode-emploi"' in marche_page
        assert "Le parcours participatif est en construction" not in marche_page
        assert receipt["case_page_sha256"] == hashlib.sha256(cases.encode("utf-8")).hexdigest()
        magazine = (active / "magazine.html").read_text(encoding="utf-8")
        annexes = (active / "annexes.html").read_text(encoding="utf-8")
        assert "magazine/historique/2026-10-02" in magazine
        assert "Dossiers de recherche A1" in annexes
        for page, content in (("magazine", magazine), ("annexes", annexes)):
            assert receipt[page + "_page_sha256"] == hashlib.sha256(
                content.encode("utf-8")
            ).hexdigest()
        assert "magazine.html" in (active / "en-preparation.html").read_text()
        assert "annexes.html" in (active / "en-preparation.html").read_text()

        for name in ("guide.html", "guide.js"):
            content = (active / name).read_bytes()
            assert receipt["guide_assets_sha256"][name] == hashlib.sha256(content).hexdigest()
        assert b'id="compose-agent"' in (active / "guide.html").read_bytes()
        reader = (active / "candidate.html").read_text(encoding="utf-8")
        assert reader.count("<h1>") == 1, "Only one main heading for the reader"
        assert "Le Livre — comprendre Capable" in reader
        manifest = json.loads((active / "candidate-manifest.json").read_text())
        item = next(b for b in manifest["books"] if b["id"] == "capable")
        assert item["edition_identity"]["state"] == "preparing"
        assert item["editorial_inputs"]
        for note in item["editorial_inputs"]:
            assert note in item["inputs"]
            anchor = "source-" + hashlib.sha256(note["path"].encode()).hexdigest()[:12]
            assert anchor not in reader, "Fabrication notes must not enter the reader body"
        assert "Archives de lancement d'octobre" in reader
        assert "<h3>Livre — 00-ouverture</h3>" not in reader
        assert "Les éditions gelées restent distinctes" not in reader
        assert receipt["source_sha256"] == new["source_sha256"]
        assert len(list(releases.iterdir())) == 2
        again = run(revision, root, True)
        assert again["release"] == new["release"]
        assert len(list(releases.iterdir())) == 2
        assert (root / "current").resolve() == active

        # FBF regression: an unrelated commit advances origin/main while the
        # working edition's immutable content stays byte-for-byte identical.
        # This must reuse the release instead of failing on its older revision.
        from importlib.util import module_from_spec, spec_from_file_location
        spec = spec_from_file_location("capable_deployer", DEPLOY)
        module = module_from_spec(spec)
        spec.loader.exec_module(module)
        check_reader_structure(module, revision, reader)
        expected = dict(receipt)
        expected["revision"] = "a" * 40
        assert module.comparable_release_receipts(receipt, expected)
        expected["input_count"] += 1
        assert not module.comparable_release_receipts(receipt, expected)
        # A sibling Living Book changes the shared manifest only. The new
        # manifest must produce a distinct immutable release, not a collision.
        from unittest.mock import patch
        candidate = module.read_candidate(REPO, revision)
        changed_files = dict(candidate[0])
        manifest = json.loads(changed_files["manifest.json"])
        manifest["books"].append({"id": "test-sibling", "source_sha256": "b" * 64})
        changed_files["manifest.json"] = json.dumps(manifest).encode()
        with patch.object(module, "read_candidate", return_value=(changed_files, *candidate[1:])):
            sibling = module.perform(REPO, root, revision, True)
            assert sibling["release"] != new["release"]
            assert (active / "candidate-manifest.json").read_bytes() == candidate[0]["manifest.json"]
            assert (root / "current" / "candidate-manifest.json").read_bytes() == changed_files["manifest.json"]
            assert module.perform(REPO, root, revision, True)["release"] == sibling["release"]
        assert len(list(releases.iterdir())) == 3
        # Once the existing owner switches to a composed release, the old
        # forced command must never replace it with a legacy projection.
        active = (root / "current").resolve()
        (active / "ressources").mkdir()
        (active / "ressources" / "index.html").write_bytes(b"resource layer")
        for apply in (False, True):
            try:
                module.perform(REPO, root, revision, apply)
            except ValueError as error:
                assert "COMPOSED_OWNER_REQUIRED" in str(error), error
            else:
                raise AssertionError("Legacy deploy accepted a composed base")
        assert (root / "current").resolve() == active
        assert (active / "ressources" / "index.html").read_bytes() == b"resource layer"
        print("CANONICAL_DEPLOY_TEST_PASS", new["release"],
              "source_count", new["input_count"], "idempotent", True)


if __name__ == "__main__":
    main()
