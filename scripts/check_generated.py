#!/usr/bin/env python3
from __future__ import annotations

import filecmp
import tempfile
from pathlib import Path

from build import build_site
from lib.project import ROOT


def compare_trees(expected: Path, actual: Path) -> list[str]:
    expected_files = {path.relative_to(expected) for path in expected.rglob("*") if path.is_file()}
    actual_files = {path.relative_to(actual) for path in actual.rglob("*") if path.is_file()}
    differences = [f"missing committed file: {path}" for path in sorted(expected_files - actual_files)]
    differences.extend(f"unexpected committed file: {path}" for path in sorted(actual_files - expected_files))
    for relative in sorted(expected_files & actual_files):
        if (expected / relative).read_bytes() != (actual / relative).read_bytes():
            differences.append(f"content differs: {relative}")
    return differences


def main() -> int:
    with tempfile.TemporaryDirectory(prefix="clusterwise-generated-") as directory:
        fresh = Path(directory) / "site"
        if build_site(fresh):
            return 1
        differences = compare_trees(fresh, ROOT / "site")
    if differences:
        print("Committed site/ does not match a fresh build:")
        for item in differences:
            print(f"  ERROR {item}")
        return 1
    print("Committed site/ matches a fresh deterministic build.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
