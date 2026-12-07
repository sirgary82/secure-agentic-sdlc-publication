"""Behavioral checks for the GitHub Pages package, including release snapshots."""
from __future__ import annotations

import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

import build_atlas_site as site
from history_provenance import resolve_revision


class AtlasSiteTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="sasdlc-site-test-")
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name)
        self.repo = self.base / "repo"
        subprocess.run(["git", "clone", "--quiet", "--shared", "--no-tags", str(site.rg.ROOT), str(self.repo)], check=True)
        shutil.copytree(site.rg.ROOT / "LICENSES", self.repo / "LICENSES", dirs_exist_ok=True)
        if (site.rg.ROOT / "provenance").exists():
            shutil.copytree(site.rg.ROOT / "provenance", self.repo / "provenance", dirs_exist_ok=True)
        for name in ["LICENSE", "NOTICE"]:
            shutil.copyfile(site.rg.ROOT / name, self.repo / name)
        self.out = self.base / "public"

    def git(self, *args):
        return subprocess.check_output(["git", "-C", str(self.repo), *args], text=True).strip()

    def test_root_is_a_complete_atlas_with_source_and_relative_navigation(self):
        result = site.build_site(self.repo, self.out)
        html = (self.out / "index.html").read_text()
        self.assertIn("SASDLC Atlas", html)
        self.assertNotIn(site.rg.PLACEHOLDER, html)
        self.assertIn('href="versions/"', html)
        self.assertIn(self.git("rev-parse", "HEAD"), html)
        self.assertIn('href="https://github.com/sirgary82/secure-agentic-sdlc-publication/issues/new?template=feedback.yml"', html)
        self.assertIn('href="https://github.com/sirgary82/secure-agentic-sdlc-publication/tree/', html)
        self.assertTrue((self.out / ".nojekyll").exists())
        self.assertTrue((self.out / "licenses/Apache-2.0.txt").is_file())
        self.assertTrue((self.out / "licenses/CC-BY-4.0.txt").is_file())
        self.assertTrue((self.out / "NOTICE.txt").is_file())
        self.assertEqual(json.loads((self.out / "graph.json").read_text())["meta"]["controls"], 17)
        self.assertEqual(result["source_commit"], self.git("rev-parse", "HEAD"))

    def test_compatible_tags_are_rebuilt_with_correct_archive_links(self):
        self.git("tag", "v0.2")
        self.git("tag", "v0.2.1")
        result = site.build_site(self.repo, self.out)
        self.assertEqual({r["tag"] for r in result["versions"]}, {"v0.2", "v0.2.1"})
        archive = (self.out / "versions/v0.2/index.html").read_text()
        self.assertIn('href="../"', archive)
        self.assertIn('href="../../"', archive)
        self.assertIn("Snapshot v0.2", archive)
        self.assertIn('href="v0.2/index.html"', (self.out / "versions/index.html").read_text())

    def test_pre_atlas_tags_are_listed_as_unavailable_instead_of_failing(self):
        self.git("tag", "v0.1", resolve_revision(self.repo, "68bac1543911dcaafe782852d9f0bb1ae6857bb1"))
        result = site.build_site(self.repo, self.out)
        self.assertEqual(result["versions"], [])
        self.assertEqual(result["skipped_versions"][0]["tag"], "v0.1")
        self.assertIn("v0.1", (self.out / "versions/index.html").read_text())

    def test_nonrelease_tags_are_not_published(self):
        self.git("tag", "internal-review")
        result = site.build_site(self.repo, self.out)
        self.assertEqual(result["versions"], [])
        self.assertFalse((self.out / "versions/internal-review").exists())

    def test_unmerged_release_tag_is_not_published(self):
        tree = self.git("rev-parse", "HEAD^{tree}")
        orphan = self.git("-c", "user.name=Atlas test", "-c", "user.email=atlas@example.invalid",
                          "commit-tree", tree, "-m", "Unmerged fixture")
        self.git("tag", "v9.9", orphan)
        result = site.build_site(self.repo, self.out)
        self.assertEqual(result["versions"], [])
        self.assertIn("not an ancestor", result["skipped_versions"][0]["reason"])

    def test_nonempty_output_is_preserved_and_rejected(self):
        self.out.mkdir()
        sentinel = self.out / "keep.txt"
        sentinel.write_text("keep this")
        with self.assertRaisesRegex(ValueError, "empty"):
            site.build_site(self.repo, self.out)
        self.assertEqual(sentinel.read_text(), "keep this")


if __name__ == "__main__":
    unittest.main()
