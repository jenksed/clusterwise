#!/usr/bin/env python3
"""Process field-notes tasks once; later chapters run this as a worker."""
from __future__ import annotations

import argparse
import json
from pathlib import Path


def process_once(data_dir: Path) -> int:
    tasks_file = data_dir / "tasks.jsonl"
    processed_file = data_dir / "processed.jsonl"
    processed_ids = set()
    if processed_file.exists():
        processed_ids = {json.loads(line)["id"] for line in processed_file.read_text(encoding="utf-8").splitlines() if line.strip()}
    tasks = [] if not tasks_file.exists() else [json.loads(line) for line in tasks_file.read_text(encoding="utf-8").splitlines() if line.strip()]
    pending = [task for task in tasks if task["id"] not in processed_ids]
    if pending:
        data_dir.mkdir(parents=True, exist_ok=True)
        with processed_file.open("a", encoding="utf-8") as handle:
            for task in pending:
                handle.write(json.dumps({"id": task["id"], "result": task["task"].upper()}, sort_keys=True) + "\n")
    return len(pending)


def main() -> int:
    parser = argparse.ArgumentParser(description="Process pending field-notes tasks once.")
    parser.add_argument("--data-dir", type=Path, default=Path("/tmp/clusterwise-field-notes"))
    args = parser.parse_args()
    count = process_once(args.data_dir)
    print(f"processed {count} task(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
