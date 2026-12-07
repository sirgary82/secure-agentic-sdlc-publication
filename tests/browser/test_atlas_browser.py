"""Chromium smoke tests against generated Atlas HTML (no live external data)."""
from __future__ import annotations

import importlib.util
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from threading import Thread
import unittest

from playwright.sync_api import expect, sync_playwright


ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("render_graph", ROOT / "controls/validation/render_graph.py")
renderer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(renderer)


class AtlasBrowserTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory(prefix="sasdlc-browser-")
        cls.addClassCleanup(cls.temp.cleanup)
        result = renderer.render(renderer.DEFAULT_CATALOG, renderer.DEFAULT_INDEX,
                                 renderer.DEFAULT_TEMPLATE, Path(cls.temp.name))
        cls.url = Path(result["explorer"]).as_uri()
        cls.package = Path(cls.temp.name) / "project"
        subprocess.run([sys.executable, str(ROOT / "controls/validation/build_atlas_site.py"),
                        "--out-dir", str(cls.package)], check=True, capture_output=True)
        class QuietHandler(SimpleHTTPRequestHandler):
            def log_message(self, format, *args):
                pass
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), partial(QuietHandler, directory=cls.temp.name))
        cls.server_thread = Thread(target=cls.server.serve_forever, daemon=True)
        cls.server_thread.start()
        cls.addClassCleanup(cls.server_thread.join)
        cls.addClassCleanup(cls.server.server_close)
        cls.addClassCleanup(cls.server.shutdown)
        cls.package_url = f"http://127.0.0.1:{cls.server.server_port}/project/"
        cls.playwright = sync_playwright().start()
        cls.addClassCleanup(cls.playwright.stop)
        cls.browser = cls.playwright.chromium.launch()
        cls.addClassCleanup(cls.browser.close)

    def setUp(self):
        self.context = self.browser.new_context()
        self.addCleanup(self.context.close)
        # Font availability must not determine correctness or require Internet.
        self.context.route("https://fonts.googleapis.com/**", lambda route: route.abort())
        self.context.route("https://fonts.gstatic.com/**", lambda route: route.abort())
        self.page = self.context.new_page()
        self.errors = []
        self.page.on("pageerror", lambda error: self.errors.append(str(error)))
        self.addCleanup(lambda: self.assertEqual(self.errors, []))
        self.page.goto(self.url)

    def scenarios(self):
        self.page.get_by_role("tab", name="Attack scenarios").click()

    def test_pages_package_has_attribution_and_working_relative_version_navigation(self):
        self.page.goto(self.package_url)
        expect(self.page.locator("footer")).to_contain_text("Ari Kouhia (@sirgary82)")
        self.page.get_by_role("link", name="Versions", exact=True).click()
        expect(self.page.get_by_role("heading", name="SASDLC Atlas versions")).to_be_visible()
        self.page.get_by_role("link", name="Latest Atlas", exact=True).click()
        expect(self.page.get_by_role("tab", name="Framework map")).to_be_visible()

    def test_filter_selects_a_matching_story_when_previous_selection_is_excluded(self):
        self.scenarios()
        self.page.locator('#scList [data-s="W3-X01"]').click()
        self.page.locator('#invFilter [data-i="I02"]').click()
        expect(self.page.locator('#scList [aria-pressed="true"]')).to_have_attribute("data-s", "W3-X04")
        expect(self.page.locator("#story h2")).to_have_text("Draft file becomes privileged CI command")
        self.assertEqual(self.page.evaluate("localStorage.getItem('sasdlc-sc')"), "W3-X04")

    def test_filter_keeps_matching_selection_and_all_restores_the_list(self):
        self.scenarios()
        self.page.locator('#scList [data-s="W3-X16"]').click()
        title = self.page.locator("#story h2").inner_text()
        self.page.locator('#invFilter [data-i="I02"]').click()
        expect(self.page.locator('#scList [aria-pressed="true"]')).to_have_attribute("data-s", "W3-X16")
        expect(self.page.locator("#story h2")).to_have_text(title)
        self.page.locator('#invFilter [data-i=""]').click()
        expect(self.page.locator("#scList .sc-item")).to_have_count(25)
        expect(self.page.locator("#story h2")).to_have_text(title)

    def test_empty_filter_clears_story_and_can_recover(self):
        self.scenarios()
        # Exercise the real render path when a future invariant has no scenarios.
        self.page.evaluate("sstate.inv = 'uncovered-invariant'; renderScList()")
        expect(self.page.locator("#scList .sc-item")).to_have_count(0)
        expect(self.page.locator("#story")).to_contain_text("No scenarios match this invariant.")
        self.assertIsNone(self.page.evaluate("localStorage.getItem('sasdlc-sc')"))
        self.page.locator('#invFilter [data-i=""]').click()
        expect(self.page.locator('#scList [aria-pressed="true"]')).to_have_attribute("data-s", "W3-X01")
        expect(self.page.locator("#story h2")).to_have_text("Valid identity, wrong tenant operation")

    def test_saved_scenario_and_profile_restore_after_reload(self):
        self.page.get_by_role("tab", name="Dependency explorer").click()
        self.page.locator('#presets [data-p="high-security-product-l3"]').click()
        self.scenarios()
        self.page.locator('#scList [data-s="W3-X16"]').click()
        self.page.reload()
        expect(self.page.get_by_role("tab", name="Attack scenarios")).to_have_attribute("aria-selected", "true")
        expect(self.page.locator('#scList [aria-pressed="true"]')).to_have_attribute("data-s", "W3-X16")
        self.page.get_by_role("tab", name="Dependency explorer").click()
        expect(self.page.locator("#profileCard")).to_contain_text("High-security product development")

    def test_control_scenario_link_clears_an_excluding_filter(self):
        self.scenarios()
        self.page.locator('#invFilter [data-i="I02"]').click()
        self.page.get_by_role("tab", name="Dependency explorer").click()
        self.page.locator("#graph").get_by_role("button", name=re.compile(r"^AUTH, ")).click()
        self.page.locator("#detail").get_by_role("button", name="W3-X01", exact=True).click()
        expect(self.page.get_by_role("tab", name="Attack scenarios")).to_have_attribute("aria-selected", "true")
        expect(self.page.locator('#invFilter [data-i=""]')).to_have_attribute("aria-pressed", "true")
        expect(self.page.locator('#scList [aria-pressed="true"]')).to_have_attribute("data-s", "W3-X01")
        expect(self.page.locator("#story h2")).to_have_text("Valid identity, wrong tenant operation")

    def test_control_scenario_link_keeps_an_including_filter(self):
        self.scenarios()
        self.page.locator('#invFilter [data-i="I01"]').click()
        self.page.get_by_role("tab", name="Dependency explorer").click()
        self.page.locator("#graph").get_by_role("button", name=re.compile(r"^AUTH, ")).click()
        self.page.locator("#detail").get_by_role("button", name="W3-X01", exact=True).click()
        expect(self.page.locator('#invFilter [data-i="I01"]')).to_have_attribute("aria-pressed", "true")
        expect(self.page.locator('#scList [aria-pressed="true"]')).to_have_attribute("data-s", "W3-X01")
        expect(self.page.locator("#scList .sc-item")).to_have_count(1)

    def test_custom_workflow_can_switch_back_to_a_profile(self):
        self.page.get_by_role("tab", name="Dependency explorer").click()
        self.page.get_by_role("button", name="Custom workflow", exact=True).click()
        self.page.locator('#caps [data-c="A1"]').click()
        self.page.locator("#trait-execute").check()
        self.page.locator('#presets [data-p="standard-enterprise-l1"]').click()
        expect(self.page.locator("#profileCard")).to_contain_text("Standard enterprise development")
        self.page.get_by_role("tab", name="Framework map").click()
        expect(self.page.locator("#view-map")).to_be_visible()


if __name__ == "__main__":
    unittest.main()
