from __future__ import annotations

import sys
import tempfile
import unittest
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from release import FIXED_TIME, write_reproducible_zip  # noqa: E402


class ReleaseTests(unittest.TestCase):
    def test_zip_order_and_timestamps_are_reproducible(self):
        with tempfile.TemporaryDirectory(prefix="clusterwise-release-test-") as directory:
            root = Path(directory)
            source = root / "source"
            source.mkdir()
            (source / "b.txt").write_text("b\n", encoding="utf-8")
            (source / "a.txt").write_text("a\n", encoding="utf-8")
            first = root / "first.zip"
            second = root / "second.zip"
            write_reproducible_zip(source, first)
            write_reproducible_zip(source, second)
            self.assertEqual(first.read_bytes(), second.read_bytes())
            with zipfile.ZipFile(first) as archive:
                self.assertEqual(archive.namelist(), ["a.txt", "b.txt"])
                self.assertTrue(all(info.date_time == FIXED_TIME for info in archive.infolist()))


if __name__ == "__main__":
    unittest.main()
