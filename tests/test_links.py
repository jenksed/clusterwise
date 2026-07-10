from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from build import build_site  # noqa: E402
from link_check import check_site  # noqa: E402


class LinkTests(unittest.TestCase):
    def test_built_site_has_no_broken_local_links_or_remote_assets(self):
        with tempfile.TemporaryDirectory(prefix="clusterwise-links-") as directory:
            site = Path(directory) / "site"
            self.assertEqual(build_site(site), 0)
            errors, external = check_site(site)
            self.assertEqual(errors, [])
            self.assertTrue(any("kubernetes.io" in url for url in external))

    def test_missing_file_and_fragment_are_detected(self):
        with tempfile.TemporaryDirectory(prefix="clusterwise-bad-links-") as directory:
            site = Path(directory)
            (site / "index.html").write_text('<!doctype html><html><body><a href="missing.html#nowhere">bad</a></body></html>', encoding="utf-8")
            errors, _external = check_site(site)
            self.assertTrue(any("missing local target" in error for error in errors), errors)

    def test_remote_required_asset_is_detected(self):
        with tempfile.TemporaryDirectory(prefix="clusterwise-remote-asset-") as directory:
            site = Path(directory)
            (site / "index.html").write_text('<!doctype html><html><body><img src="https://example.com/image.png" alt="remote"></body></html>', encoding="utf-8")
            errors, _external = check_site(site)
            self.assertTrue(any("remote required asset" in error for error in errors), errors)


if __name__ == "__main__":
    unittest.main()
