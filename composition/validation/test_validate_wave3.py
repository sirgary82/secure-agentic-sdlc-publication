"""Negative structural checks use temporary copies, never the canonical catalog."""
from __future__ import annotations

import json
import shutil
import tempfile
import unittest
from pathlib import Path

import yaml

import validate_wave3 as v

ROOT = v.ROOT


class Wave3ValidatorTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="wave3-validator-")
        self.root = Path(self.temp.name)
        self._copy_fixture()

    def tearDown(self):
        self.temp.cleanup()

    def _copy_fixture(self):
        # Copy all freeze-pinned files needed by snapshot and graph checks.
        freeze = yaml.safe_load((ROOT / "controls/catalog-freeze.yaml").read_text())
        needed = set(freeze["files"]) | {
            "FRAMEWORK.md",
            "controls/catalog-freeze.yaml", "research/notes/wave3/INPUT-MANIFEST.json",
            "controls/controls.yaml", "controls/catalog-index.yaml", "controls/control-schema.yaml",
            "controls/CONTROL-DEPENDENCY-GRAPH.md", "composition/control-graph.yaml",
            "composition/invariants.yaml", "composition/attack-scenarios.yaml",
            "profiles/profile-index.yaml", *v.PROFILE_FILES,
        }
        for rel in needed:
            src = ROOT / rel
            dst = self.root / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src, dst)
        # This copied fixture has no .git directory; freeze file and record hashes still verify.
        (self.root / "research/notes/wave3/INPUT-MANIFEST.json").write_text(json.dumps({
            "source_commit": v.APPROVED_SOURCE_COMMIT, "files": []
        }))

    def _read_yaml(self, rel):
        return yaml.safe_load((self.root / rel).read_text())

    def _write_yaml(self, rel, value):
        (self.root / rel).write_text(yaml.safe_dump(value, sort_keys=False))

    def test_duplicate_yaml_keys_are_rejected(self):
        path = self.root / "duplicate.yaml"
        path.write_text("controls: []\ncontrols: []\n")
        with self.assertRaisesRegex(ValueError, "duplicate YAML key"):
            v.load_yaml(path)

    def test_null_flow_map_keys_are_rejected(self):
        path = self.root / "null-key.yaml"
        path.write_text("scenario: {transition: run, ~: null}\n")
        with self.assertRaisesRegex(ValueError, "null YAML mapping key"):
            v.load_yaml(path)

    def test_json_schema_is_parsed_as_draft_2020_12(self):
        schema = v.load_yaml(self.root / "controls/control-schema.yaml")
        v.Draft202012Validator.check_schema(schema)
        self.assertEqual(schema["$schema"], "https://json-schema.org/draft/2020-12/schema")

    def test_graph_detects_tampered_copied_join(self):
        graph = self._read_yaml("composition/control-graph.yaml")
        graph["conditional_control_joins"][0]["when"] = "tampered fixture only"
        self._write_yaml("composition/control-graph.yaml", graph)
        controls = self._read_yaml("controls/controls.yaml")["controls"]
        index = self._read_yaml("controls/catalog-index.yaml")["controls"]
        errors = v._check_graph(self.root, controls, index)
        self.assertTrue(any("conditional joins" in item for item in errors), errors)

    def test_unknown_scenario_control_is_rejected_in_copy(self):
        scenario_data = self._read_yaml("composition/attack-scenarios.yaml")
        scenario_data["scenarios"][0]["satisfied_controls"][0]["id"] = "SASDLC-UNKNOWN-001"
        self._write_yaml("composition/attack-scenarios.yaml", scenario_data)
        controls = self._read_yaml("controls/controls.yaml")["controls"]
        control_ids = {c["id"] for c in controls}
        predicate_owner, evidence_owner = v._id_maps(controls)
        errors, _, _ = v._check_scenarios(self.root, control_ids, predicate_owner, evidence_owner)
        self.assertTrue(any("unknown satisfied control" in item for item in errors), errors)

    def test_invariant_must_reference_existing_owner_controls(self):
        data = self._read_yaml("composition/invariants.yaml")
        data["invariants"][0]["predicate_refs"] = ["UNKNOWN-P1"]
        self._write_yaml("composition/invariants.yaml", data)
        controls = self._read_yaml("controls/controls.yaml")["controls"]
        errors = v._check_invariants(self.root, controls)
        self.assertTrue(any("unknown predicate reference" in item for item in errors), errors)

    def test_freeze_hash_detects_tampered_copied_control(self):
        catalog = self._read_yaml("controls/controls.yaml")
        catalog["controls"][0]["title"] = "tampered fixture only"
        self._write_yaml("controls/controls.yaml", catalog)
        errors, _ = v._check_freeze(self.root, check_git=False)
        self.assertTrue(any("frozen control record hash mismatch" in item for item in errors), errors)

    def test_freeze_manifest_cannot_self_authorize_tampered_copy(self):
        freeze = self._read_yaml("controls/catalog-freeze.yaml")
        freeze["approved_source_commit"] = "attacker-controlled"
        self._write_yaml("controls/catalog-freeze.yaml", freeze)
        errors, _ = v._check_freeze(self.root, check_git=False)
        self.assertTrue(any("exact Phase 0 snapshot" in item for item in errors), errors)

    def test_framework_phase0_text_cannot_be_self_authorized(self):
        path = self.root / "FRAMEWORK.md"
        path.write_text(path.read_text() + "\nTampered copy.\n")
        errors, _ = v._check_freeze(self.root, check_git=False)
        self.assertTrue(any("FRAMEWORK.md differs from exact Phase 0 frozen snapshot" in item for item in errors), errors)

    def test_scenario_evidence_must_be_explicitly_joined_to_predicate(self):
        controls = self._read_yaml("controls/controls.yaml")["controls"]
        scenarios = self._read_yaml("composition/attack-scenarios.yaml")
        requirement = scenarios["scenarios"][0]["requirements"][0]
        owner = next(c for c in controls if c["id"] == next(
            p["control_id"] for p in self._read_yaml("composition/control-graph.yaml")["predicates"]
            if p["id"] == requirement["predicate"]))
        predicate = next(p for p in owner["property"]["predicates"] if p["id"] == requirement["predicate"])
        unrelated = next(e["id"] for e in owner["evidence"] if e["id"] not in predicate["evidence_refs"])
        requirement["evidence"] = unrelated
        self._write_yaml("composition/attack-scenarios.yaml", scenarios)
        control_ids = {c["id"] for c in controls}
        predicate_owner, evidence_owner = v._id_maps(controls)
        errors, _, _ = v._check_scenarios(self.root, control_ids, predicate_owner, evidence_owner)
        self.assertTrue(any("not an explicit evidence_ref" in item for item in errors), errors)

    def test_null_scenario_flow_fields_are_rejected(self):
        scenarios = self._read_yaml("composition/attack-scenarios.yaml")
        scenarios["scenarios"][0]["attack_path"][0]["transition"] = None
        self._write_yaml("composition/attack-scenarios.yaml", scenarios)
        controls = self._read_yaml("controls/controls.yaml")["controls"]
        control_ids = {c["id"] for c in controls}
        predicate_owner, evidence_owner = v._id_maps(controls)
        errors, _, _ = v._check_scenarios(self.root, control_ids, predicate_owner, evidence_owner)
        self.assertTrue(any("attack_path entry" in item and "nonempty transition" in item for item in errors), errors)

    def test_profile_na_requires_reason(self):
        path = self.root / "profiles/example.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("SASDLC-AUTH-001 — N/A\n")
        issues, _ = v._find_profile_issues(self.root, v.EXPECTED_CONTROLS)
        self.assertTrue(any("N/A applicability has no clear rationale" in item for item in issues), issues)
        path.write_text("SASDLC-AUTH-001 — N/A because the workflow has no external operations.\n")
        issues, _ = v._find_profile_issues(self.root, v.EXPECTED_CONTROLS)
        self.assertFalse(issues, issues)

    def test_profile_index_rejects_missing_control_decision(self):
        data = self._read_yaml("profiles/profile-index.yaml")
        data["profiles"][0]["controls"].pop()
        self._write_yaml("profiles/profile-index.yaml", data)
        index = self._read_yaml("controls/catalog-index.yaml")["controls"]
        errors = v._check_profile_index(self.root, v.EXPECTED_CONTROLS, index)
        self.assertTrue(any("each of the 17 control IDs" in item for item in errors), errors)


if __name__ == "__main__":
    unittest.main()
