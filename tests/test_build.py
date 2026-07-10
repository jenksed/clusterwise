from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from build import INDEX_ROUTES, build_site  # noqa: E402
from lib.project import load_project  # noqa: E402


class BuildTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="clusterwise-test-build-")
        self.site = Path(self.temp.name) / "site"
        self.assertEqual(build_site(self.site), 0)

    def tearDown(self):
        self.temp.cleanup()

    def test_required_routes_exist(self):
        for name, route in INDEX_ROUTES.items():
            with self.subTest(name=name):
                self.assertTrue((self.site / route).is_file(), route)
        self.assertTrue((self.site / "lessons/from-scheduled-to-running/index.html").is_file())
        self.assertTrue((self.site / "labs/scheduled-not-running/index.html").is_file())

    def test_assets_are_local_and_present(self):
        required = [
            "assets/css/tokens.css",
            "assets/css/print.css",
            "assets/js/search.js",
            "assets/search/index.json",
            "assets/svg/scheduler-kubelet-runtime-flow.svg",
            "assets/svg/local-request-path.svg",
            "assets/downloads/scheduled-not-running.yaml",
            "assets/lab-system/app.py",
            "assets/lab-system/k8s/base/workload.yaml",
        ]
        for relative in required:
            with self.subTest(relative=relative):
                self.assertTrue((self.site / relative).is_file())

    def test_search_index_contains_every_content_document(self):
        records = json.loads((self.site / "assets/search/index.json").read_text(encoding="utf-8"))
        self.assertEqual(len(records), len(load_project(ROOT).documents))
        ids = {record["id"] for record in records}
        self.assertIn("lesson-from-scheduled-to-running", ids)
        self.assertIn("lesson-address-route-port-path", ids)
        self.assertIn("term-assignment", ids)
        self.assertTrue(all(not str(record["url"]).startswith("/") for record in records))
        self.assertTrue(all(record["sequence"] and record["position"] for record in records))
        self.assertTrue(all("assumes" in record for record in records))

    def test_two_builds_are_byte_identical(self):
        second = Path(self.temp.name) / "second"
        self.assertEqual(build_site(second), 0)
        first_files = {path.relative_to(self.site): path.read_bytes() for path in self.site.rglob("*") if path.is_file()}
        second_files = {path.relative_to(second): path.read_bytes() for path in second.rglob("*") if path.is_file()}
        self.assertEqual(first_files, second_files)


if __name__ == "__main__":
    unittest.main()
