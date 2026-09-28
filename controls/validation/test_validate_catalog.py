"""Negative tests for validator failures that can hide in valid YAML shapes."""
from __future__ import annotations

import json
import shutil
import tempfile
import unittest
from unittest import mock
from pathlib import Path
from types import SimpleNamespace

import yaml

import validate_catalog as vc

ROOT = vc.ROOT


class CatalogValidatorNegativeTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="wave2-validator-")
        self.base = Path(self.temp.name)
        self.catalog = self.base / "controls.yaml"
        self.index = self.base / "catalog-index.yaml"
        self.golden = self.base / "golden"
        self.golden.mkdir()
        shutil.copy2(ROOT / "controls/controls.yaml", self.catalog)
        shutil.copy2(ROOT / "controls/catalog-index.yaml", self.index)
        for path in (ROOT / "controls/golden").glob("*.yaml"):
            shutil.copy2(path, self.golden / path.name)

    def tearDown(self):
        self.temp.cleanup()

    def run_validation(self, *, partial=True, complete=False):
        args = SimpleNamespace(
            catalog=self.catalog,
            index=self.index,
            golden_dir=self.golden,
            allow_partial=partial,
            require_complete=complete,
            skip_baseline=True,
        )
        return vc.validate(args)

    def read_yaml(self, path):
        return yaml.safe_load(path.read_text(encoding="utf-8"))

    def write_yaml(self, path, value):
        path.write_text(yaml.safe_dump(value, sort_keys=False, allow_unicode=True), encoding="utf-8")

    def test_duplicate_yaml_keys_rejected(self):
        path = self.base / "duplicate.yaml"
        path.write_text("a: 1\na: 2\n", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "duplicate YAML key"):
            vc.load_yaml(path)

    def test_catalog_root_must_match_frozen_schema_wrapper(self):
        doc = self.read_yaml(self.catalog)
        doc["unexpected"] = True
        self.write_yaml(self.catalog, doc)
        codes = {x["code"] for x in self.run_validation()["issues"]}
        self.assertIn("catalog_schema", codes)

    def test_mutated_golden_bytes_are_detected_by_record_equality(self):
        path = self.golden / "authorization.yaml"
        doc = self.read_yaml(path)
        doc["controls"][0]["statement"] += " Tampered in the fixture."
        self.write_yaml(path, doc)
        codes = {x["code"] for x in self.run_validation()["issues"]}
        self.assertIn("golden_mismatch", codes)

    def test_dangling_predicate_evidence_reference_is_rejected(self):
        doc = self.read_yaml(self.catalog)
        record = next(x for x in doc["controls"] if x["id"] == "SASDLC-AUTH-001")
        record["property"]["predicates"][0]["evidence_refs"] = ["AUTH-E-NOT-FOUND"]
        self.write_yaml(self.catalog, doc)
        codes = {x["code"] for x in self.run_validation()["issues"]}
        self.assertIn("predicate_evidence_ref", codes)

    def test_empty_parsed_predicate_and_evidence_links_rejected(self):
        for raw in (' ', ',', ' , ', ', ,'):
            with self.subTest(raw=raw):
                doc = self.read_yaml(ROOT / 'controls/controls.yaml')
                record = next(c for c in doc['controls'] if c['id'] == 'SASDLC-CONFIG-001')
                for pred in record['property']['predicates']:
                    pred['evidence_refs'] = [raw]
                for evidence in record['evidence']:
                    evidence['supports'] = raw
                self.write_yaml(self.catalog, doc)
                codes = {i['code'] for i in self.run_validation()['issues']}
                self.assertIn('empty_predicate_evidence_refs', codes)
                self.assertIn('empty_evidence_predicate_refs', codes)

    def test_multiple_blank_reference_entries_cannot_hide_empty_join(self):
        doc = self.read_yaml(self.catalog)
        record = next(c for c in doc['controls'] if c['id'] == 'SASDLC-CONFIG-001')
        for pred in record['property']['predicates']:
            pred['evidence_refs'] = [' ', ',', ' , ']
        for evidence in record['evidence']:
            evidence['supports'] = ' , '
        self.write_yaml(self.catalog, doc)
        codes = {i['code'] for i in self.run_validation()['issues']}
        self.assertIn('empty_predicate_evidence_refs', codes)
        self.assertIn('empty_evidence_predicate_refs', codes)

    def test_empty_links_identified_in_each_direction(self):
        for direction, expected in (('predicate', 'empty_predicate_evidence_refs'),
                                    ('evidence', 'empty_evidence_predicate_refs')):
            with self.subTest(direction=direction):
                doc = self.read_yaml(ROOT / 'controls/controls.yaml')
                record = next(c for c in doc['controls'] if c['id'] == 'SASDLC-CONFIG-001')
                if direction == 'predicate':
                    record['property']['predicates'][0]['evidence_refs'] = [' , ']
                else:
                    record['evidence'][0]['supports'] = ' , '
                self.write_yaml(self.catalog, doc)
                codes = {i['code'] for i in self.run_validation()['issues']}
                self.assertIn(expected, codes)

    def test_valid_padded_comma_separated_links_remain_accepted(self):
        doc = self.read_yaml(self.catalog)
        record = next(c for c in doc['controls'] if c['id'] == 'SASDLC-CONFIG-001')
        for pred in record['property']['predicates']:
            pred['evidence_refs'] = ['  ' + ' , '.join(pred['evidence_refs']) + '  ']
        for evidence in record['evidence']:
            evidence['supports'] = '  ' + evidence['supports'] + '  '
        self.write_yaml(self.catalog, doc)
        self.assertEqual(self.run_validation()['issues'], [])

    def test_nonempty_links_still_require_reciprocity(self):
        doc = self.read_yaml(self.catalog)
        record = next(c for c in doc['controls'] if c['id'] == 'SASDLC-CONFIG-001')
        record['property']['predicates'][0]['evidence_refs'] = ['CONFIG-E1']
        self.write_yaml(self.catalog, doc)
        codes = {i['code'] for i in self.run_validation()['issues']}
        self.assertIn('nonreciprocal_reference', codes)
        self.assertNotIn('empty_predicate_evidence_refs', codes)
        self.assertNotIn('empty_evidence_predicate_refs', codes)

    def test_malformed_reference_shapes_are_rejected(self):
        for value in (None, 17, [], [None]):
            with self.subTest(value=value):
                doc = self.read_yaml(ROOT / 'controls/controls.yaml')
                record = next(c for c in doc['controls'] if c['id'] == 'SASDLC-CONFIG-001')
                record['property']['predicates'][0]['evidence_refs'] = value
                record['evidence'][0]['supports'] = value
                self.write_yaml(self.catalog, doc)
                codes = {i['code'] for i in self.run_validation()['issues']}
                self.assertIn('schema', codes)
        doc = self.read_yaml(ROOT / 'controls/controls.yaml')
        record = next(c for c in doc['controls'] if c['id'] == 'SASDLC-CONFIG-001')
        del record['property']['predicates'][0]['evidence_refs']
        del record['evidence'][0]['supports']
        self.write_yaml(self.catalog, doc)
        codes = {i['code'] for i in self.run_validation()['issues']}
        self.assertIn('schema', codes)

    def test_unregistered_source_id_is_rejected(self):
        doc = self.read_yaml(self.catalog)
        doc["controls"][0]["references"][0]["source_id"] = "Z-S99"
        self.write_yaml(self.catalog, doc)
        codes = {x["code"] for x in self.run_validation()["issues"]}
        self.assertIn("source_id", codes)

    def test_unregistered_source_url_is_rejected(self):
        doc = self.read_yaml(self.catalog)
        doc["controls"][0]["references"][0]["url"] = "https://example.invalid/not-the-registered-source"
        self.write_yaml(self.catalog, doc)
        codes = {x["code"] for x in self.run_validation()["issues"]}
        self.assertIn("source_url_mismatch", codes)

    def test_dependency_requires_a_condition_and_known_target(self):
        doc = self.read_yaml(self.index)
        dep = doc["controls"][0]["dependencies"][0]
        dep.pop("when", None)
        dep["control"] = "SASDLC-MISSING-001"
        self.write_yaml(self.index, doc)
        codes = {x["code"] for x in self.run_validation()["issues"]}
        self.assertIn("dependency_shape", codes)

    def test_unknown_dependency_target_is_rejected(self):
        doc = self.read_yaml(self.index)
        dep = doc["controls"][0]["dependencies"][0]
        dep["control"] = "SASDLC-MISSING-001"
        self.write_yaml(self.index, doc)
        codes = {x["code"] for x in self.run_validation(partial=False)["issues"]}
        self.assertIn("dependency_target", codes)

    def test_complete_run_rejects_pending_outputs(self):
        with mock.patch.object(vc, "ROOT", self.base), mock.patch.object(
            vc, "REQUIRED_OUTPUTS", [self.base / "intentionally-absent.md"]
        ):
            result = self.run_validation(partial=False, complete=True)
        codes = {x["code"] for x in result["issues"]}
        self.assertIn("required_output", codes)

    def test_complete_run_rejects_unknown_dependency_target(self):
        doc = self.read_yaml(self.index)
        dep = doc["controls"][0]["dependencies"][0]
        dep["control"] = "SASDLC-MISSING-001"
        self.write_yaml(self.index, doc)
        codes = {x["code"] for x in self.run_validation(partial=False, complete=True)["issues"]}
        self.assertIn("dependency_target", codes)

    def test_missing_baseline_file_fails_preservation(self):
        with mock.patch.object(vc, "ROOT", self.base), mock.patch.object(
            vc, "tree_blobs", return_value={"lost.md": b"baseline"}
        ):
            result = vc.preservation_check()
        self.assertEqual(result["status"], "fail")
        self.assertTrue(any("lost.md is missing" in msg for msg in result["errors"]))

    def test_local_fragment_links_are_checked(self):
        source = self.base / "source.md"
        target = self.base / "target.md"
        source.write_text("[bad](target.md#missing)\n", encoding="utf-8")
        target.write_text("# Existing\n", encoding="utf-8")
        issues = vc.check_local_markdown_links([source])
        self.assertEqual(len(issues), 1)
        self.assertEqual(issues[0]["problem"], "missing local fragment")


if __name__ == "__main__":
    unittest.main()
