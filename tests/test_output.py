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

    def test_primary_page_has_sequence_orientation_and_one_continuation(self):
        text = (self.site / "lessons/address-route-port-path/index.html").read_text(encoding="utf-8")
        self.assertIn('aria-label="Learning location"', text)
        self.assertIn("Trace networking and identity", text)
        self.assertIn("Step 1 of 9", text)
        self.assertIn("Primary continuation", text)
        self.assertIn("Next: Guided lab: trace a loopback request, layer by layer", text)
        self.assertIn("Explore nearby resources", text)

    def test_controller_sequence_pages_have_orientation_and_dominant_continuation(self):
        pages = (
            "lessons/controllers-rollouts/index.html",
            "labs/observe-field-notes-reconciliation/index.html",
            "lessons/workload-health-signals/index.html",
            "labs/rollout-probe-recovery/index.html",
            "labs/controller-transfer-challenge/index.html",
            "portfolio/controllers-workload-lifecycle-record/index.html",
        )
        for relative in pages:
            with self.subTest(page=relative):
                text = (self.site / relative).read_text(encoding="utf-8")
                self.assertIn('aria-label="Learning location"', text)
                self.assertIn("Operate controllers and workload lifecycle", text)
                self.assertEqual(text.count("Primary continuation"), 1)

    def test_path_publishes_all_fifteen_required_sequences(self):
        text = (self.site / "path/index.html").read_text(encoding="utf-8")
        self.assertIn("Sequence 1 · available", text)
        self.assertIn("Sequence 15 · available", text)
        self.assertNotIn("Sequence 15 · planned", text)

    def test_advanced_sequences_have_orientation_and_one_continuation(self):
        pages = (
            ("lessons/config-delivery-boundaries/index.html", "Manage configuration and storage"),
            ("lessons/workload-identity-rbac/index.html", "Enforce security and access"),
            ("lessons/observability-evidence-model/index.html", "Observe and troubleshoot the whole system"),
            ("lessons/controlled-production-change/index.html", "Operate production change"),
            ("lessons/integrated-kubernetes-operations/index.html", "Resolve and defend an integrated incident"),
            ("portfolio/integrated-incident-record/index.html", "Resolve and defend an integrated incident"),
        )
        for relative, sequence in pages:
            with self.subTest(page=relative):
                text = (self.site / relative).read_text(encoding="utf-8")
                self.assertIn('aria-label="Learning location"', text)
                self.assertIn(sequence, text)
                self.assertEqual(text.count("Primary continuation"), 1)

    def test_progress_script_records_resume_and_path_completion(self):
        text = (self.site / "assets/js/progress.js").read_text(encoding="utf-8")
        self.assertIn("lastVisited", text)
        self.assertIn("data-path-map-id", text)
        self.assertIn("data-resume-panel", text)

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
