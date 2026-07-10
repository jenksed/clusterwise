from __future__ import annotations

import sys
import tempfile
import unittest
from html.parser import HTMLParser
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from build import build_site  # noqa: E402


class StructureParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.counts = {name: 0 for name in ("h1", "main", "header", "nav", "footer", "details")}
        self.ids = set()
        self.image_alts = []

    def handle_starttag(self, tag, attrs):
        if tag in self.counts:
            self.counts[tag] += 1
        values = dict(attrs)
        if values.get("id"):
            self.ids.add(values["id"])
        if tag == "img":
            self.image_alts.append(values.get("alt", ""))


class OutputTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory(prefix="clusterwise-output-")
        cls.site = Path(cls.temp.name) / "site"
        if build_site(cls.site):
            raise RuntimeError("test site did not build")

    @classmethod
    def tearDownClass(cls):
        cls.temp.cleanup()

    def test_every_page_has_one_h1_and_landmarks(self):
        for page in self.site.rglob("*.html"):
            with self.subTest(page=page.relative_to(self.site)):
                parser = StructureParser()
                parser.feed(page.read_text(encoding="utf-8"))
                self.assertEqual(parser.counts["h1"], 1)
                self.assertEqual(parser.counts["main"], 1)
                self.assertGreaterEqual(parser.counts["nav"], 1)
                self.assertEqual(parser.counts["footer"], 1)
                self.assertIn("main-content", parser.ids)

    def test_lesson_contains_accessible_answer_and_diagram_description(self):
        text = (self.site / "lessons/from-scheduled-to-running/index.html").read_text(encoding="utf-8")
        self.assertIn("<details><summary>Compare your prediction</summary>", text)
        self.assertIn("The API server, scheduler, and controller manager run in the control plane", text)
        self.assertIn("Read the diagram description", text)
        self.assertIn("The scheduler observes unscheduled Pods and chooses a feasible node", text)

    def test_lab_command_context_and_safety_are_visible(self):
        text = (self.site / "labs/scheduled-not-running/index.html").read_text(encoding="utf-8")
        for label in ("Machine", "User", "Directory", "Purpose", "Changes state", "Safe to rerun", "Risk:", "Recovery:", "Verification:"):
            self.assertIn(label, text)
        self.assertIn("Use only the disposable namespace", text)

    def test_no_javascript_content_baseline_keeps_answers_and_navigation(self):
        text = (self.site / "lessons/from-scheduled-to-running/index.html").read_text(encoding="utf-8")
        self.assertIn('class="no-js"', text)
        self.assertIn('id="primary-navigation"', text)
        self.assertIn("Compare your prediction", text)
        self.assertIn("operate the API server, scheduler, and controller manager", text)

    def test_reduced_motion_and_print_rules_exist(self):
        base = (self.site / "assets/css/base.css").read_text(encoding="utf-8")
        print_css = (self.site / "assets/css/print.css").read_text(encoding="utf-8")
        self.assertIn("prefers-reduced-motion: reduce", base)
        self.assertIn("details:not([open])", print_css)
        self.assertIn("break-inside: avoid", print_css)


if __name__ == "__main__":
    unittest.main()
