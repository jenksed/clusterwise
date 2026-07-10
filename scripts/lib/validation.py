from __future__ import annotations

import json
import re
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Iterable

from .project import CONTENT_KINDS, Project, ROOT, load_json


ID_RE = re.compile(r"^[a-z][a-z0-9]*(?:-[a-z0-9]+)+$")
SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
PLACEHOLDER_RE = re.compile(r"\b(?:TODO|TBD|FIXME|XXX|lorem ipsum|replace me)\b", re.IGNORECASE)
FULL_SHA_RE = re.compile(r"^[0-9a-f]{40}$")

REFERENCE_FIELDS = {
    "phase_id": "phase",
    "module_id": "module",
    "module_ids": "module",
    "lesson_ids": "content",
    "lab_ids": "content",
    "prerequisite_lessons": "content",
    "concepts_introduced": "concept",
    "concepts_reinforced": "concept",
    "vocabulary_introduced": "term",
    "vocabulary_reinforced": "term",
    "contrast_pairs": "contrast",
    "external_lab_ids": "content",
    "evidence_ids": "content",
    "related_ids": "known",
    "source_ids": "source",
    "related_terms": "term",
    "contrast_terms": "term",
    "reinforcement_locations": "known",
}

BLOCK_REQUIRED = {
    "prose": ("title", "paragraphs"),
    "note": ("title", "paragraphs"),
    "under_the_hood": ("title", "paragraphs"),
    "memory_hook": ("title", "paragraphs"),
    "production_reality": ("title", "paragraphs"),
    "retrieval_check": ("title", "paragraphs"),
    "heading": ("id", "level", "text"),
    "list": ("style", "items"),
    "evidence_desk": ("title", "prompt", "items"),
    "incident_desk": ("title", "prompt", "items"),
    "interview_loop": ("title", "prompt", "items"),
    "prove_it": ("title", "prompt", "items"),
    "completion_gate": ("title", "prompt", "items"),
    "brain_check": ("title", "prompt", "answer", "reasoning"),
    "wrong_turn": ("title", "claim", "why_plausible", "accurate_part", "correction", "operational_consequence"),
    "say_it_precisely": ("title", "avoid", "prefer", "why"),
    "component_conversation": ("title", "conceptual_notice", "lines", "precise_model"),
    "contrast_desk": ("title", "left_label", "left_text", "right_label", "right_text", "test"),
    "break_room": ("title", "scenario", "safety", "symptoms", "reset"),
    "cluster_story": ("title", "scenario", "timeline", "known_facts", "learner_role"),
    "warning": ("severity", "title", "text"),
    "diagram": ("title", "src", "alt", "long_description"),
    "command": ("title", "context", "command", "explanation", "expected_state"),
    "output": ("title", "output", "interpretation", "variability_note"),
}


@dataclass
class ValidationResult:
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)

    def error(self, location: str, message: str) -> None:
        self.errors.append(f"{location}: {message}")

    def warn(self, location: str, message: str) -> None:
        self.warnings.append(f"{location}: {message}")

    @property
    def ok(self) -> bool:
        return not self.errors


def _is_empty(value: Any) -> bool:
    return value is None or value == "" or value == [] or value == {}


def _walk_strings(value: Any) -> Iterable[str]:
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for item in value.values():
            yield from _walk_strings(item)
    elif isinstance(value, list):
        for item in value:
            yield from _walk_strings(item)


def _required_fields(root: Path) -> dict[str, set[str]]:
    schema = load_json(root / "schemas" / "content.schema.json")
    result: dict[str, set[str]] = {}
    for kind in ("phase", "module", "lesson", "lab", "vocabulary", "troubleshooting", "interview", "evidence", "kth", "source"):
        definition = schema["$defs"][kind]
        result[kind] = set(definition["allOf"][1]["required"])
    return result


def _registry_maps(project: Project) -> dict[str, set[str]]:
    return {
        "phase": {r["id"] for r in project.registries["phases"]},
        "module": {r["id"] for r in project.registries["modules"]},
        "concept": {r["id"] for r in project.registries["concepts"]},
        "term": {r["id"] for r in project.registries["vocabulary"]},
        "contrast": {r["id"] for r in project.registries["contrast-pairs"]},
        "source": {r["id"] for r in project.registries["sources"]},
        "content": {doc.id for doc in project.documents},
        "known": project.known_ids(),
    }


def _validate_registry_integrity(project: Project, result: ValidationResult) -> None:
    phase_ids = set()
    phase_orders = set()
    for index, record in enumerate(project.registries["phases"]):
        location = f"curriculum/phases.json[{index}]"
        if record.get("id") in phase_ids:
            result.error(location, f"duplicate phase ID {record.get('id')!r}")
        phase_ids.add(record.get("id"))
        if record.get("order") in phase_orders:
            result.error(location, f"duplicate phase order {record.get('order')!r}")
        phase_orders.add(record.get("order"))

    module_ids = set()
    module_order_pairs = set()
    for index, record in enumerate(project.registries["modules"]):
        location = f"curriculum/modules.json[{index}]"
        module_id = record.get("id")
        if module_id in module_ids:
            result.error(location, f"duplicate module ID {module_id!r}")
        module_ids.add(module_id)
        if record.get("phase_id") not in phase_ids:
            result.error(location, f"unknown phase_id {record.get('phase_id')!r}")
        order_pair = (record.get("phase_id"), record.get("order"))
        if order_pair in module_order_pairs:
            result.error(location, f"duplicate module order {order_pair!r}")
        module_order_pairs.add(order_pair)

    for name in ("concepts", "vocabulary", "contrast-pairs", "sources"):
        seen: set[str] = set()
        for index, record in enumerate(project.registries[name]):
            location = f"curriculum/{name}.json[{index}]"
            record_id = record.get("id")
            if record_id in seen:
                result.error(location, f"duplicate stable ID {record_id!r}")
            seen.add(record_id)
            if not isinstance(record_id, str) or not ID_RE.match(record_id):
                result.error(location, f"invalid stable ID {record_id!r}")

    declared_count = project.registries["curriculum"].get("module_count")
    actual_count = len(project.registries["modules"])
    if declared_count != actual_count:
        result.error("curriculum/curriculum.json", f"module_count is {declared_count!r}; registry contains {actual_count}")


def _validate_document_shape(project: Project, result: ValidationResult) -> None:
    required_by_kind = _required_fields(project.root)
    seen_ids: dict[str, Path] = {}
    seen_routes: dict[tuple[str, str], Path] = {}
    allowed_status = {"proposed", "accepted", "drafting", "implemented", "validated"}

    for doc in project.documents:
        location = str(doc.path.relative_to(project.root))
        data = doc.data
        expected_kind = data.pop("_expected_kind", None)
        if doc.kind != expected_kind:
            result.error(location, f"kind {doc.kind!r} does not match directory kind {expected_kind!r}")
        if doc.kind not in required_by_kind:
            result.error(location, f"unsupported content kind {doc.kind!r}")
            continue
        for field_name in sorted(required_by_kind[doc.kind]):
            if field_name not in data:
                result.error(location, f"missing required field {field_name!r}")
            elif _is_empty(data[field_name]) and field_name not in {"source_ids", "prerequisite_lessons", "concepts_introduced", "concepts_reinforced", "vocabulary_introduced", "vocabulary_reinforced", "contrast_terms", "related_terms", "pronunciation", "acronym_expansion"}:
                result.error(location, f"required field {field_name!r} is empty")
        if data.get("schema_version") != 1:
            result.error(location, "schema_version must be 1")
        if not isinstance(doc.id, str) or not ID_RE.match(doc.id):
            result.error(location, f"invalid stable ID {doc.id!r}")
        if doc.id in seen_ids:
            result.error(location, f"duplicate content ID also used by {seen_ids[doc.id]}")
        seen_ids[doc.id] = doc.path
        if not SLUG_RE.match(doc.slug):
            result.error(location, f"invalid slug {doc.slug!r}")
        route_key = (doc.kind, doc.slug)
        if route_key in seen_routes:
            result.error(location, f"duplicate route also used by {seen_routes[route_key]}")
        seen_routes[route_key] = doc.path
        if data.get("status") not in allowed_status:
            result.error(location, f"invalid status {data.get('status')!r}")
        review = data.get("review", {})
        if not isinstance(review, dict):
            result.error(location, "review must be an object")
        else:
            for key in ("last_technical_review", "reviewer", "tested_environments", "kubernetes_versions"):
                if _is_empty(review.get(key)):
                    result.error(location, f"review.{key} is required")
            if isinstance(review.get("last_technical_review"), str) and not DATE_RE.match(review["last_technical_review"]):
                result.error(location, "review.last_technical_review must use YYYY-MM-DD")
        for text in _walk_strings(data):
            match = PLACEHOLDER_RE.search(text)
            if match:
                result.error(location, f"unresolved placeholder marker {match.group(0)!r}")


def _validate_references(project: Project, result: ValidationResult) -> None:
    maps = _registry_maps(project)
    for doc in project.documents:
        location = str(doc.path.relative_to(project.root))
        for field_name, target_kind in REFERENCE_FIELDS.items():
            if field_name not in doc.data:
                continue
            value = doc.data[field_name]
            values = value if isinstance(value, list) else [value]
            for ref in values:
                if ref not in maps[target_kind]:
                    result.error(location, f"{field_name} references unknown {target_kind} ID {ref!r}")

    source_ids = maps["source"]
    for index, record in enumerate(project.registries["sources"]):
        location = f"curriculum/sources.json[{index}]"
        for field_name in _required_fields(project.root)["source"]:
            if field_name not in record:
                result.error(location, f"missing source field {field_name!r}")
        for ref in record.get("source_ids", []):
            if ref not in source_ids:
                result.error(location, f"unknown source reference {ref!r}")

    known = maps["known"]
    for registry_name in ("concepts", "vocabulary"):
        for index, record in enumerate(project.registries[registry_name]):
            location = f"curriculum/{registry_name}.json[{index}]"
            first = record.get("first_introduction")
            if first and first not in known:
                result.error(location, f"first_introduction references unknown ID {first!r}")
            reinforcement = record.get("reinforcement_locations", [])
            if not reinforcement:
                result.error(location, "term/concept is introduced but never reinforced")
            for ref in reinforcement:
                if ref not in known:
                    result.error(location, f"reinforcement references unknown ID {ref!r}")

    for index, record in enumerate(project.registries["contrast-pairs"]):
        location = f"curriculum/contrast-pairs.json[{index}]"
        if not record.get("tested_in"):
            result.error(location, "contrast pair is never tested")
        for ref in record.get("tested_in", []):
            if ref not in known:
                result.error(location, f"tested_in references unknown ID {ref!r}")

    for index, outcome in enumerate(project.registries["coverage"].get("outcomes", [])):
        location = f"curriculum/coverage.json.outcomes[{index}]"
        if not outcome.get("activities"):
            result.error(location, "outcome has no activity")
        if not outcome.get("evidence"):
            result.error(location, "outcome has no evidence")
        for ref in outcome.get("activities", []) + outcome.get("evidence", []):
            if ref not in known:
                result.error(location, f"outcome references unknown ID {ref!r}")

    required_stages = set(project.registries["curriculum"].get("learning_cycle", []))
    for index, record in enumerate(project.registries["coverage"].get("concepts", [])):
        location = f"curriculum/coverage.json.concepts[{index}]"
        if record.get("concept_id") not in maps["concept"]:
            result.error(location, f"unknown concept ID {record.get('concept_id')!r}")
        stages = record.get("stages", {})
        missing = sorted(required_stages - set(stages))
        if missing:
            result.error(location, f"learning-cycle stages missing: {', '.join(missing)}")
        for stage, refs in stages.items():
            for ref in refs:
                if ref not in known:
                    result.error(location, f"stage {stage} references unknown ID {ref!r}")


def _validate_prerequisites(project: Project, result: ValidationResult) -> None:
    docs = project.documents_by_id
    graph: dict[str, list[str]] = {}
    for doc in project.documents:
        if doc.kind == "lesson":
            graph[doc.id] = list(doc.data.get("prerequisite_lessons", []))
    graph.update({key: list(value) for key, value in project.registries["dependencies"].get("lesson_prerequisites", {}).items()})
    visiting: set[str] = set()
    visited: set[str] = set()

    def visit(node: str, trail: list[str]) -> None:
        if node in visiting:
            cycle = " -> ".join(trail + [node])
            result.error("curriculum/dependencies.json", f"circular prerequisite: {cycle}")
            return
        if node in visited:
            return
        visiting.add(node)
        for dep in graph.get(node, []):
            if dep not in docs:
                result.error("curriculum/dependencies.json", f"{node!r} references missing prerequisite {dep!r}")
            else:
                visit(dep, trail + [node])
        visiting.remove(node)
        visited.add(node)

    for node in sorted(graph):
        visit(node, [])


def _validate_blocks(project: Project, result: ValidationResult) -> None:
    for doc in project.documents:
        location = str(doc.path.relative_to(project.root))
        blocks = doc.data.get("blocks", [])
        if not isinstance(blocks, list) or not blocks:
            result.error(location, "blocks must be a non-empty list")
            continue
        block_types: list[str] = []
        has_danger_warning = any(isinstance(b, dict) and b.get("type") == "warning" and b.get("severity") == "danger" for b in blocks)
        heading_ids: set[str] = set()
        for index, block in enumerate(blocks):
            block_location = f"{location}:blocks[{index}]"
            if not isinstance(block, dict):
                result.error(block_location, "block must be an object")
                continue
            block_type = block.get("type")
            block_types.append(str(block_type))
            if block_type not in BLOCK_REQUIRED:
                result.error(block_location, f"unknown semantic block type {block_type!r}")
                continue
            for field_name in BLOCK_REQUIRED[block_type]:
                if _is_empty(block.get(field_name)):
                    result.error(block_location, f"missing or empty block field {field_name!r}")
            if block_type == "heading":
                heading_id = block.get("id")
                if heading_id in heading_ids:
                    result.error(block_location, f"duplicate heading ID {heading_id!r}")
                heading_ids.add(heading_id)
            if block_type == "diagram":
                src = str(block.get("src", ""))
                if src.startswith(("http://", "https://", "//")):
                    result.error(block_location, "diagram source must be local")
                asset = project.root / "static" / src.removeprefix("assets/")
                if not asset.exists():
                    result.error(block_location, f"diagram asset does not exist: {src}")
                if len(str(block.get("alt", ""))) < 20:
                    result.error(block_location, "diagram alt text is too short to be meaningful")
                if len(block.get("long_description", [])) < 2:
                    result.error(block_location, "diagram requires a multi-part long description")
            if block_type == "command":
                context = block.get("context", {})
                for field_name in ("machine", "user", "directory", "purpose", "changes_state", "safe_to_rerun"):
                    if field_name not in context or _is_empty(context[field_name]) and field_name not in {"changes_state", "safe_to_rerun"}:
                        result.error(block_location, f"command context missing {field_name!r}")
                if context.get("changes_state"):
                    for field_name in ("risk", "recovery", "verification"):
                        if _is_empty(context.get(field_name)):
                            result.error(block_location, f"state-changing command missing context.{field_name}")
                if context.get("safe_to_rerun") is False and _is_empty(context.get("recovery")):
                    result.error(block_location, "non-rerunnable command requires recovery")
                command = str(block.get("command", ""))
                if re.search(r"\b(?:delete|drain|reset|remove|rm)\b", command) and not has_danger_warning:
                    result.error(block_location, "destructive command requires a visible danger warning in the document")
        required_patterns = set(doc.data.get("required_patterns", []))
        missing_patterns = sorted(required_patterns - set(block_types))
        if missing_patterns:
            result.error(location, f"required instructional patterns missing: {', '.join(missing_patterns)}")
        if doc.kind == "lesson" and "completion_gate" not in block_types:
            result.error(location, "lesson has no learner-facing completion gate")
        if doc.kind == "lab":
            for field_name in ("cleanup", "reset_procedure", "evidence_requirements", "completion_criteria"):
                if _is_empty(doc.data.get(field_name)):
                    result.error(location, f"lab requires non-empty {field_name}")
            if "completion_gate" not in block_types:
                result.error(location, "lab has no learner-facing completion gate")


def _validate_kth(project: Project, result: ValidationResult) -> None:
    for doc in project.documents:
        if doc.kind != "kth":
            continue
        location = str(doc.path.relative_to(project.root))
        revision = str(doc.data.get("upstream_revision", ""))
        if not FULL_SHA_RE.match(revision):
            result.error(location, "KTH upstream_revision must be a full 40-character commit SHA")
        if _is_empty(doc.data.get("attribution_boundary")):
            result.error(location, "KTH page requires an attribution boundary")
        if not DATE_RE.match(str(doc.data.get("last_compatibility_review", ""))):
            result.error(location, "KTH compatibility review must use YYYY-MM-DD")


def validate_project(project: Project) -> ValidationResult:
    result = ValidationResult()
    _validate_registry_integrity(project, result)
    _validate_document_shape(project, result)
    _validate_references(project, result)
    _validate_prerequisites(project, result)
    _validate_blocks(project, result)
    _validate_kth(project, result)

    for doc in project.documents:
        if doc.data.get("status") in {"implemented", "validated"}:
            tested = " ".join(doc.data.get("review", {}).get("tested_environments", [])).lower()
            if "not executed" in tested or "no live" in tested:
                result.warn(str(doc.path.relative_to(project.root)), "implemented content declares an unexecuted live-environment procedure; keep status below validated and report the limitation")
    return result


def format_result(result: ValidationResult) -> str:
    lines: list[str] = []
    if result.errors:
        lines.append(f"Validation failed with {len(result.errors)} error(s):")
        lines.extend(f"  ERROR {item}" for item in result.errors)
    if result.warnings:
        lines.append(f"Validation completed with {len(result.warnings)} warning(s):")
        lines.extend(f"  WARN  {item}" for item in result.warnings)
    if result.ok:
        lines.append("Validation passed.")
    return "\n".join(lines)
