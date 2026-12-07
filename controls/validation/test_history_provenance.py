"""Historical IDs resolve explicitly without retaining the original Git objects."""
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest import mock

import history_provenance as hp


class HistoryProvenanceTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="sasdlc-provenance-")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        subprocess.run(["git", "init", "-q", str(self.root)], check=True)
        self.file = self.root / "frozen.txt"
        self.file.write_text("frozen input\n")
        self.git("add", "frozen.txt")
        self.git("-c", "user.name=Ari Kouhia", "-c", "user.email=48389574+sirgary82@users.noreply.github.com",
                 "commit", "-qm", "Fixture")
        self.target = self.git("rev-parse", "HEAD")
        self.original = "a" * 40
        self.manifest = self.root / hp.MANIFEST
        self.manifest.parent.mkdir()
        self.pin = mock.patch.object(hp, "MANIFEST_SHA256", "fixture pin")
        self.pin.start()
        self.addCleanup(self.pin.stop)
        self.data = {"format": hp.FORMAT, "commit_map": {self.original: self.target},
                     "redacted_blobs": [], "preserved_files_sha256": {
                         "frozen.txt": hashlib.sha256(self.file.read_bytes()).hexdigest()},
                     "verification": {"commits": 1}}
        self.save()

    def git(self, *args):
        return subprocess.check_output(["git", "-C", str(self.root), *args], text=True).strip()

    def save(self):
        self.manifest.write_text(json.dumps(self.data))
        hp.MANIFEST_SHA256 = hashlib.sha256(self.manifest.read_bytes()).hexdigest()

    def test_full_and_unambiguous_abbreviated_ids_resolve_to_clean_history(self):
        self.assertEqual(hp.resolve_revision(self.root, self.original), self.target)
        self.assertEqual(hp.resolve_revision(self.root, self.original[:7]), self.target)
        self.assertEqual(hp.verify(self.root)["commits"], 1)

    def test_unmapped_revisions_and_original_checkouts_keep_normal_git_behavior(self):
        self.assertEqual(hp.resolve_revision(self.root, "HEAD"), "HEAD")
        self.manifest.unlink()
        self.assertEqual(hp.resolve_revision(self.root, self.original), self.original)

    def test_ambiguous_historical_prefix_is_rejected(self):
        self.data["commit_map"]["a" * 39 + "b"] = "b" * 40
        self.save()
        with self.assertRaisesRegex(ValueError, "ambiguous"):
            hp.resolve_revision(self.root, "aaaaaaa")

    def test_malformed_mapping_is_rejected_instead_of_becoming_a_git_argument(self):
        self.data["commit_map"][self.original] = "--not-a-commit"
        self.save()
        with self.assertRaisesRegex(ValueError, "commit ID"):
            hp.resolve_revision(self.root, self.original)

    def test_missing_clean_commit_fails_provenance_verification(self):
        self.data["commit_map"][self.original] = "b" * 40
        self.save()
        with self.assertRaisesRegex(ValueError, "unavailable"):
            hp.verify(self.root)

    def test_duplicate_targets_are_rejected(self):
        self.data["commit_map"]["b" * 40] = self.target
        self.save()
        with self.assertRaisesRegex(ValueError, "duplicate target"):
            hp.resolve_revision(self.root, self.original)

    def test_frozen_bytes_still_fail_when_modified(self):
        self.file.write_text("unauthorized change\n")
        with self.assertRaisesRegex(ValueError, "digest"):
            hp.verify(self.root)

    def test_substituting_another_valid_commit_cannot_change_the_correspondence(self):
        (self.root / "extra.txt").write_text("different historical context\n")
        self.git("add", "extra.txt")
        self.git("-c", "user.name=Ari Kouhia", "-c", "user.email=48389574+sirgary82@users.noreply.github.com",
                 "commit", "-qm", "Other valid commit")
        self.data["commit_map"][self.original] = self.git("rev-parse", "HEAD")
        self.manifest.write_text(json.dumps(self.data))
        with self.assertRaisesRegex(ValueError, "manifest digest"):
            hp.verify(self.root)


if __name__ == "__main__":
    unittest.main()
