#!/usr/bin/env python3
from __future__ import annotations

import sys

from lib.project import ROOT, load_project
from lib.validation import format_result, validate_project


def main() -> int:
    try:
        project = load_project(ROOT)
    except (OSError, ValueError) as exc:
        print(f"Unable to load Clusterwise source: {exc}", file=sys.stderr)
        return 2
    result = validate_project(project)
    print(format_result(result))
    print(f"Checked {len(project.documents)} content documents and {len(project.known_ids())} stable IDs.")
    return 0 if result.ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
