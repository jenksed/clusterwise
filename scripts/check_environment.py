#!/usr/bin/env python3
from __future__ import annotations

import sys


def main() -> int:
    required = (3, 11)
    if sys.version_info < required:
        print(f"Clusterwise contributors need Python {required[0]}.{required[1]} or newer; found {sys.version.split()[0]}.")
        return 1
    print(f"Python {sys.version.split()[0]} is ready. Clusterwise installs no packages.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
