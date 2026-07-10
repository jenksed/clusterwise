#!/usr/bin/env python3
"""Capture a scheduled status snapshot from the recurring API."""
from __future__ import annotations

import argparse
import json
import time
import urllib.request
from pathlib import Path


def capture(url: str, output: Path) -> dict[str, object]:
    with urllib.request.urlopen(url, timeout=2.0) as response:
        status = json.load(response)
    record = {"captured_at_unix": int(time.time()), "source": url, "status": status}
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(record, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return record


def main() -> int:
    parser = argparse.ArgumentParser(description="Capture one field-notes status snapshot.")
    parser.add_argument("--url", default="http://127.0.0.1:18765/api/status")
    parser.add_argument("--output", type=Path, default=Path("/tmp/clusterwise-field-notes/snapshot.json"))
    args = parser.parse_args()
    capture(args.url, args.output)
    print(f"wrote {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
