#!/usr/bin/env python3
from __future__ import annotations

import shutil

from lib.project import ROOT


def main() -> int:
    removed = []
    for name in (".build", "release"):
        path = ROOT / name
        if path.exists():
            shutil.rmtree(path)
            removed.append(name)
    print("Removed contributor artifacts: " + (", ".join(removed) if removed else "none"))
    print("Committed site/ was preserved. Run make build to regenerate it.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
