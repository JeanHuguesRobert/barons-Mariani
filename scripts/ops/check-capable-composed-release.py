#!/usr/bin/env python3
"""Nonprivileged composition regression test, using an actual verified build."""
import argparse
from html.parser import HTMLParser
import importlib.util
import json
from pathlib import Path
import shutil
import tempfile

spec = importlib.util.spec_from_file_location(
    "composition", Path(__file__).with_name("prepare-capable-composed-release.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


def check(repo, revision, build, base):
    original = m.resource.inventory(base)
    with tempfile.TemporaryDirectory(prefix="capable-composition-test-") as td:
        root = Path(td)
        # Test against a copy; never alter production or the downloaded artifact.
        fixture = root / "base"
        shutil.copytree(base, fixture)
        copied = root / "build"
        shutil.copytree(build, copied)
        out = root / "out"
        out.mkdir()
        r = m.prepare(repo, revision, fixture, copied, out)
        assert r["outcome"] == "RELEASE_PREPARED", r
        candidate = out / r["release"]
        site = candidate / "site"
        actual = m.resource.inventory(site)
        assert actual == r["files"]
        assert m.resource.digest(m.resource.canonical(actual)) == r["tree_sha256"]
        public = json.loads((site / m.PUBLIC_RECEIPT).read_bytes())
        payload = {k: v for k, v in actual.items() if k != m.PUBLIC_RECEIPT}
        assert public["payload_tree_sha256"] == m.resource.digest(m.resource.canonical(payload))
        assert public["release"] == candidate.name
        assert public["resource_files"] == r["resource_files"]
        assert public["homepage_assets_sha256"]["index.html"] == actual["index.html"]["sha256"]
        assert public["annexes_page_sha256"] == actual["annexes.html"]["sha256"]
        config=json.loads(m.owner.git_blob(repo,revision,"projects/capable/site/homepage.json"))
        for name in config.get("managed_navigation_pages",[]):
            assert name in actual
            if name in ("contribuer.html","mentions.html","matrix.html","acteurs.html","chronologie.html","sources.html"):
                assert (site/name).read_bytes()==m.owner.git_blob(repo,revision,"projects/capable/site/"+name), name
        assert "/ressources/index.html" in (site / "index.html").read_text()
        # Current editorial navigation points to the integrated reader,
        # rather than requiring the same passage to have a separate page.
        class Links(HTMLParser):
            def __init__(self):
                super().__init__();self.ids=set();self.hrefs=[]
            def handle_starttag(self,tag,attrs):
                a=dict(attrs)
                if a.get('id'):self.ids.add(a['id'])
                if tag=='a' and a.get('href'):self.hrefs.append(a['href'])
        reader=Links();reader.feed((site/'candidate.html').read_text())
        pact='source-'+m.resource.digest(b'projects/capable/doctrine/pacte-republicain-effectivite.md')[:12]
        assert pact in reader.ids
        annexes=Links();annexes.feed((site/'annexes.html').read_text())
        assert 'candidate.html#'+pact in annexes.hrefs
        assert all(h.split('#',1)[1] in reader.ids for h in annexes.hrefs if h.startswith('candidate.html#'))
        for name in ("index.html", "en-preparation.html"):
            page = (site / name).read_text()
            assert 'href="pacte.html"' not in page, name
        assert (site/'ressources/pacte-republicain-effectivite.html').is_file()
        for name in ("book.html", "book.pdf", "book.epub"):
            assert actual[name] == actual[name.replace("book.", "candidate.")] == r["working_files"][name]
        assert all(original[n] == actual[n] for n in original if n.startswith("editions/"))
        again = m.prepare(repo, revision, site, copied, out, candidate / "receipt.json")
        assert again["outcome"] == "CURRENT_VERIFIED" and again["release"] == r["release"]
        # A corrupted transport must fail before preparing a release.
        bad = copied / "site/ressources/index.html"
        raw = bad.read_bytes()
        bad.write_bytes(raw + b"tamper")
        try:
            m.prepare(repo, revision, fixture, copied, out)
        except ValueError as error:
            assert "integrity mismatch" in str(error)
        else:
            raise AssertionError("Corrupted artifact accepted")
        bad.write_bytes(raw)
        # An inherited file changes the identity even if all generated files are identical.
        inherited = fixture / "robots.txt"
        inherited.write_bytes(inherited.read_bytes() + b"\n# inherited byte regression\n")
        changed = m.prepare(repo, revision, fixture, copied, out)
        assert changed["release"] != r["release"] and changed["tree_sha256"] != r["tree_sha256"]
        assert m.resource.inventory(base) == original
        print("CAPABLE_COMPOSED_REALITY_TEST_PASS", r["release"], r["tree_sha256"])


def check_common_consumer(repo, revision, artifact, run, base):
    """Use the same verified CI entry point as every other Living Book."""
    transfer = m.sibling("prepare-living-book-ci-releases")
    original = m.resource.inventory(base)
    with tempfile.TemporaryDirectory(prefix="capable-common-consumer-") as td:
        root = Path(td)
        webroot, out, receipts = root / "www", root / "out", root / "receipts"
        releases = webroot / "capable" / "releases"
        releases.mkdir(parents=True)
        out.mkdir()
        receipts.mkdir()
        fixture = releases / "legacy"
        shutil.copytree(base, fixture)
        current = releases.parent / "current"
        current.symlink_to(fixture)
        def consume():
            return transfer.consume(repo, revision, artifact, out, receipts, run,
                                    webroot=webroot, selected_books=["capable"])
        first = consume()
        assert len(first["books"]) == 1
        result = first["books"][0]
        assert result["outcome"] == "RELEASE_PREPARED", result
        assert result["publication"] == "not_attempted"
        assert result["deployment_owner"] == "capable canonical working deployer"
        assert current.resolve() == fixture
        assert m.resource.inventory(fixture) == original
        # Simulate the already verified active release in the fixture only.
        prepared = out / result["release"]
        installed = releases / result["release"]
        shutil.copytree(prepared / "site", installed)
        receipt_dir = receipts / result["release"]
        receipt_dir.mkdir()
        shutil.copyfile(prepared / "receipt.json", receipt_dir / "receipt.json")
        current.unlink()
        current.symlink_to(installed)
        second = consume()["books"][0]
        assert second["outcome"] == "CURRENT_VERIFIED", second
        assert second["release"] == result["release"]
        assert m.resource.inventory(base) == original
        # The common consumer must refuse drift in a previously verified tree.
        (installed / "robots.txt").write_bytes(b"fixture drift")
        try:
            consume()
        except ValueError as error:
            assert "Previous immutable release differs" in str(error), error
        else:
            raise AssertionError("Common consumer accepted an altered active release")
        print("CAPABLE_COMMON_CONSUMER_TEST_PASS", result["release"])


def check_owner_activation(repo, revision, build, base, kernel_path):
    """Exercise the actual shared activation kernel through the Capable owner."""
    spec = importlib.util.spec_from_file_location("operium_activation", kernel_path)
    kernel = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(kernel)
    with tempfile.TemporaryDirectory(prefix="capable-owner-activation-") as td:
        root = Path(td)
        site_root = root / "www/capable"
        releases = site_root / "releases"
        releases.mkdir(parents=True)
        old = releases / "legacy"
        shutil.copytree(base, old)
        current = site_root / "current"
        current.symlink_to(old)
        out = root / "out"
        out.mkdir()
        r = m.prepare(repo, revision, old, build, out)
        candidate = out / r["release"]
        raw = (candidate / "receipt.json").read_bytes()
        sha = m.resource.digest(raw)
        def activate(apply):
            return m.owner.perform_composed(site_root, old.name, candidate, sha, apply, kernel)
        assert activate(False)["status"] == "PRECHECK_PASS"
        assert activate(True)["status"] == "ACTIVATED_VERIFIED"
        assert activate(True)["status"] == "CURRENT_VERIFIED"
        assert current.resolve() == releases / r["release"]
        assert kernel.inventory(current.resolve()) == r["files"]
        assert (site_root / ".capable-working-deploy.lock").is_file()
        assert not (site_root / ".living-book-deploy.lock").exists()
        try:
            m.owner.perform(repo, site_root, revision, True)
        except ValueError as error:
            assert "COMPOSED_OWNER_REQUIRED" in str(error), error
        else:
            raise AssertionError("Legacy deploy overwrote composed release")
        print("CAPABLE_EXISTING_OWNER_ACTIVATION_TEST_PASS", r["release"])


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--repo", type=Path, required=True)
    source = p.add_mutually_exclusive_group(required=True)
    source.add_argument("--build", type=Path)
    source.add_argument("--run", type=int, help="Test the complete canonical CI transfer and common consumer")
    p.add_argument("--base", type=Path, required=True,
                   help="Uncomposed working site fixture (read only)")
    p.add_argument("--activation-kernel", type=Path, help="Test the Operium owner adapter on an isolated origin")
    a = p.parse_args()
    revision = m.resource.git(a.repo, "rev-parse", "origin/main").decode().strip()
    if a.run is not None:
        import subprocess
        transfer = m.sibling("prepare-living-book-ci-releases")
        run = json.loads(subprocess.check_output(
            ["gh", "api", f"repos/{transfer.REPO}/actions/runs/{a.run}"]))
        transfer.verify_run(run, a.repo, revision)
        if run["id"] != a.run:
            raise ValueError("Unexpected run ID")
        with transfer.receive_ci_artifact(run) as (artifact, _):
            transfer.verify_transfer(a.repo, revision, artifact, run)
            check(a.repo, revision, artifact / "capable", a.base)
            check_common_consumer(a.repo, revision, artifact, run, a.base)
            if a.activation_kernel:
                check_owner_activation(a.repo, revision, artifact / "capable", a.base, a.activation_kernel)
    else:
        check(a.repo, revision, a.build, a.base)
        if a.activation_kernel:
            check_owner_activation(a.repo, revision, a.build, a.base, a.activation_kernel)
