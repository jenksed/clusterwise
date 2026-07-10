#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import posixpath
from pathlib import Path

from lib.project import ROOT, Document, load_project
from lib.render import KIND_LABELS, capability_titles, learning_location, searchable_text


def record_for_document(project: object, doc: Document) -> dict[str, object]:
    headings = [block.get("title") or block.get("text") for block in doc.data.get("blocks", []) if block.get("title") or block.get("text")]
    url = posixpath.relpath(doc.route.as_posix(), "search")
    terms = list(doc.data.get("vocabulary_introduced", [])) + list(doc.data.get("vocabulary_reinforced", []))
    if doc.kind == "vocabulary":
        terms.append(doc.data.get("term", doc.title))
    location = learning_location(project, doc.id)
    sequence = location[0] if location else None
    position = location[1] + 1 if location else None
    return {
        "id": doc.id,
        "title": doc.title,
        "kind": KIND_LABELS[doc.kind],
        "summary": doc.data["summary"],
        "headings": headings,
        "terms": terms,
        "url": url,
        "sequence": sequence["title"] if sequence else "Optional resource",
        "position": f"Step {position} of {len(sequence['steps'])}" if sequence else "Outside the required path",
        "assumes": capability_titles(project, sequence["requires"]) if sequence else [],
        "text": searchable_text(doc.data)[:18000],
    }


def build_index(output: Path, root: Path = ROOT) -> list[dict[str, object]]:
    project = load_project(root)
    records = [record_for_document(project, doc) for doc in sorted(project.documents, key=lambda item: (item.kind, item.title.lower()))]
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(records, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    return records


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate Clusterwise's offline search index.")
    parser.add_argument("--output", type=Path, default=ROOT / "site" / "assets" / "search" / "index.json")
    args = parser.parse_args()
    records = build_index(args.output)
    print(f"Wrote {len(records)} search records to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
