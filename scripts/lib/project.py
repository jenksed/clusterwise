from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]

CONTENT_KINDS = {
    "phases": "phase",
    "modules": "module",
    "lessons": "lesson",
    "labs": "lab",
    "vocabulary": "vocabulary",
    "troubleshooting": "troubleshooting",
    "hard-way": "kth",
    "interviews": "interview",
    "portfolio": "evidence",
}

ROUTE_ROOTS = {
    "phase": Path("curriculum/phases"),
    "module": Path("curriculum/modules"),
    "lesson": Path("lessons"),
    "lab": Path("labs"),
    "vocabulary": Path("vocabulary"),
    "troubleshooting": Path("troubleshooting"),
    "kth": Path("hard-way"),
    "interview": Path("interviews"),
    "evidence": Path("portfolio"),
}

REGISTRY_FILES = (
    "curriculum",
    "capabilities",
    "path",
    "audit",
    "lifecycle",
    "phases",
    "modules",
    "concepts",
    "vocabulary",
    "contrast-pairs",
    "coverage",
    "dependencies",
    "versions",
    "sources",
)


@dataclass(frozen=True)
class Document:
    path: Path
    data: dict[str, Any]

    @property
    def id(self) -> str:
        return str(self.data.get("id", ""))

    @property
    def kind(self) -> str:
        return str(self.data.get("kind", ""))

    @property
    def slug(self) -> str:
        return str(self.data.get("slug", ""))

    @property
    def title(self) -> str:
        return str(self.data.get("title", self.id))

    @property
    def route(self) -> Path:
        root = ROUTE_ROOTS.get(self.kind, Path(self.kind or "unknown"))
        return root / self.slug / "index.html"


@dataclass
class Project:
    root: Path
    registries: dict[str, Any]
    documents: list[Document]

    @property
    def documents_by_id(self) -> dict[str, Document]:
        return {doc.id: doc for doc in self.documents}

    @property
    def sources_by_id(self) -> dict[str, dict[str, Any]]:
        return {record["id"]: record for record in self.registries.get("sources", []) if isinstance(record, dict) and "id" in record}

    @property
    def phases_by_id(self) -> dict[str, dict[str, Any]]:
        return {record["id"]: record for record in self.registries.get("phases", []) if isinstance(record, dict) and "id" in record}

    @property
    def modules_by_id(self) -> dict[str, dict[str, Any]]:
        return {record["id"]: record for record in self.registries.get("modules", []) if isinstance(record, dict) and "id" in record}

    def known_ids(self) -> set[str]:
        values = set(self.documents_by_id)
        for name in ("phases", "modules", "concepts", "vocabulary", "contrast-pairs", "sources", "capabilities"):
            for record in self.registries.get(name, []):
                if isinstance(record, dict) and isinstance(record.get("id"), str):
                    values.add(record["id"])
        path = self.registries.get("path", {})
        if isinstance(path, dict):
            if isinstance(path.get("id"), str):
                values.add(path["id"])
            for sequence in path.get("sequences", []):
                if isinstance(sequence, dict) and isinstance(sequence.get("id"), str):
                    values.add(sequence["id"])
        for record in self.registries.get("coverage", {}).get("outcomes", []):
            if isinstance(record, dict) and isinstance(record.get("id"), str):
                values.add(record["id"])
        return values


def load_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def load_project(root: Path = ROOT) -> Project:
    registries: dict[str, Any] = {}
    for name in REGISTRY_FILES:
        path = root / "curriculum" / f"{name}.json"
        registries[name] = load_json(path)

    documents: list[Document] = []
    content_root = root / "content"
    for folder, expected_kind in CONTENT_KINDS.items():
        directory = content_root / folder
        if not directory.exists():
            continue
        for path in sorted(directory.glob("*.json")):
            data = load_json(path)
            if isinstance(data, dict):
                data.setdefault("_expected_kind", expected_kind)
            documents.append(Document(path=path, data=data))
    return Project(root=root, registries=registries, documents=documents)


def slugify(value: str) -> str:
    value = value.lower().strip()
    value = re.sub(r"[^a-z0-9]+", "-", value)
    return value.strip("-")


def rel_asset_prefix(route: Path) -> str:
    return "../" * len(route.parent.parts)
