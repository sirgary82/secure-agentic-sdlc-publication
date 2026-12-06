"""Tests for the framework map and dependency explorer renderer."""
from __future__ import annotations

import json
import shutil
import tempfile
import unittest
from pathlib import Path

import yaml

import render_graph as rg


class RenderGraphTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="sasdlc-graph-")
        self.base = Path(self.temp.name)
        self.catalog = self.base / "controls.yaml"
        self.index = self.base / "catalog-index.yaml"
        shutil.copy2(rg.DEFAULT_CATALOG, self.catalog)
        shutil.copy2(rg.DEFAULT_INDEX, self.index)

    def tearDown(self):
        self.temp.cleanup()

    def test_graph_covers_catalog_and_index(self):
        data = rg.build(self.catalog, self.index)
        index = yaml.safe_load(self.index.read_text(encoding="utf-8"))["controls"]
        self.assertEqual(len(data["controls"]), len(index))
        self.assertEqual(len(data["edges"]), sum(len(c["dependencies"]) for c in index))
        self.assertEqual({d["id"] for d in data["domains"]}, {"D1", "D2", "D4", "D5", "D6", "D7", "D8"})
        self.assertEqual(len(data["lifecycle"]), 6)
        self.assertEqual([c["level"] for c in data["capability"]], ["A0", "A1", "A2", "A3"])

    def test_joined_claim_sits_in_top_layer(self):
        data = rg.build(self.catalog, self.index)
        layer = {c["id"]: c["layer"] for c in data["controls"]}
        self.assertEqual(layer["SASDLC-ASSURE-001"], len(rg.LAYERS) - 1)
        self.assertEqual(layer["SASDLC-CONFIG-001"], 0)

    def test_profiles_and_composition_resolve(self):
        data = rg.build(self.catalog, self.index)
        self.assertEqual(len(data["profiles"]), 4)
        for profile in data["profiles"]:
            self.assertEqual(len(profile["decisions"]), len(data["controls"]))
        comp = data["composition"]
        self.assertEqual(len(comp["invariants"]), 16)
        self.assertEqual(len(comp["scenarios"]), 25)
        self.assertEqual(len(comp["boundaries"]), 12)
        self.assertTrue(all(s["controls"] for s in comp["scenarios"]))

    def test_unmapped_control_fails(self):
        catalog = yaml.safe_load(self.catalog.read_text(encoding="utf-8"))
        index = yaml.safe_load(self.index.read_text(encoding="utf-8"))
        extra = dict(catalog["controls"][0], id="SASDLC-NEW-001")
        catalog["controls"].append(extra)
        index["controls"].append(dict(index["controls"][0], id="SASDLC-NEW-001"))
        self.catalog.write_text(yaml.safe_dump(catalog, sort_keys=False, allow_unicode=True), encoding="utf-8")
        self.index.write_text(yaml.safe_dump(index, sort_keys=False, allow_unicode=True), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "CONTROL_TRAIT out of date"):
            rg.build(self.catalog, self.index)

    def test_render_injects_data(self):
        result = rg.render(self.catalog, self.index, rg.DEFAULT_TEMPLATE, self.base / "out")
        html = Path(result["explorer"]).read_text(encoding="utf-8")
        self.assertNotIn(rg.PLACEHOLDER, html)
        self.assertEqual(json.loads(Path(result["graph"]).read_text(encoding="utf-8"))["meta"]["edges"], result["edges"])


if __name__ == "__main__":
    unittest.main()
