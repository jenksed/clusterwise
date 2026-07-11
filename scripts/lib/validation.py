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

UNEXECUTED_REVIEW_MARKERS = (
    "not executed",
    "no live",
    "not run",
    "execution blocked",
    "blocked on",
    "was blocked",
)

EXTERNAL_BLOCKER_MARKERS = (
    "approval service",
    "approval-usage limit",
    "blocked on the macos authoring host because",
)

CONTROLLER_SEQUENCE_REQUIRED_STEPS = [
    "lesson-controllers-rollouts",
    "lab-observe-field-notes-reconciliation",
    "lesson-workload-health-signals",
    "lab-rollout-probe-recovery",
    "lab-controller-transfer-challenge",
    "evidence-controllers-workload-lifecycle-record",
]

SCHEDULING_SEQUENCE_REQUIRED_STEPS = [
    "lesson-scheduling-constraints",
    "lesson-requests-limits-pressure",
    "lab-scheduling-resource-pressure",
    "troubleshooting-workloads-scheduling",
    "evidence-workloads-scheduling-record",
]

SERVICE_TRAFFIC_SEQUENCE_REQUIRED_STEPS = [
    "lesson-pod-network-model",
    "lesson-services-endpointslices",
    "lab-trace-service-request",
    "lesson-kubernetes-dns-resolution",
    "lab-resolve-service-names",
    "lesson-north-south-path",
    "lesson-network-policy-boundaries",
    "lab-expose-and-restrict",
    "troubleshooting-kubernetes-networking",
    "evidence-kubernetes-networking-record",
]

ADVANCED_SEQUENCE_REQUIRED_STEPS = {
    "sequence-configuration-storage": [
        "lesson-config-delivery-boundaries",
        "lesson-persistent-data-lifecycle",
        "lab-field-notes-config-persistence",
        "troubleshooting-configuration-storage",
        "evidence-configuration-storage-record",
    ],
    "sequence-security-access": [
        "lesson-workload-identity-rbac",
        "lesson-admission-workload-security",
        "lab-field-notes-access-boundaries",
        "troubleshooting-access-denied",
        "evidence-security-access-record",
    ],
    "sequence-observability-troubleshooting": [
        "lesson-observability-evidence-model",
        "lesson-structured-incident-method",
        "lab-field-notes-observability-incident",
        "troubleshooting-integrated-evidence",
        "evidence-observability-record",
    ],
    "sequence-production-operations": [
        "lesson-controlled-production-change",
        "lesson-production-responsibility-boundaries",
        "lab-field-notes-controlled-change",
        "troubleshooting-change-recovery",
        "evidence-production-change-record",
    ],
    "sequence-integrated-proof": [
        "lesson-integrated-kubernetes-operations",
        "lab-field-notes-integrated-incident",
        "troubleshooting-integrated-incident",
        "evidence-integrated-incident-record",
    ],
}

OPERATIONS_SEQUENCE_ASSETS = [
    "lab-system/k8s/operations/base/kustomization.yaml",
    "lab-system/k8s/operations/base/operations.yaml",
    "lab-system/k8s/operations/scenarios/config-green/kustomization.yaml",
    "lab-system/k8s/operations/scenarios/dependency-outage/kustomization.yaml",
    "lab-system/k8s/operations/scenarios/release-2/kustomization.yaml",
    "lab-system/k8s/operations/scenarios/integrated-port-failure/kustomization.yaml",
]

CONTROLLER_SEQUENCE_ASSETS = [
    "lab-system/k8s/base/kustomization.yaml",
    "lab-system/k8s/base/workload.yaml",
    "lab-system/k8s/scenarios/readiness-stall/kustomization.yaml",
    "lab-system/k8s/scenarios/readiness-stall/deployment-patch.yaml",
    "lab-system/k8s/scenarios/recovered/kustomization.yaml",
    "lab-system/k8s/scenarios/recovered/deployment-patch.yaml",
    "lab-system/k8s/scenarios/transfer-a/kustomization.yaml",
    "lab-system/k8s/scenarios/transfer-a/deployment-patch.yaml",
    "lab-system/k8s/scripts/create-cluster.sh",
    "lab-system/k8s/scripts/build-load-image.sh",
    "lab-system/k8s/scripts/apply-healthy.sh",
    "lab-system/k8s/scripts/observe-reconciliation.sh",
    "lab-system/k8s/scripts/arm-readiness-stall.sh",
    "lab-system/k8s/scripts/recover-rollout.sh",
    "lab-system/k8s/scripts/arm-transfer-a.sh",
    "lab-system/k8s/scripts/verify-convergence.sh",
    "lab-system/k8s/scripts/cleanup.sh",
]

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


def _validate_learning_architecture(project: Project, result: ValidationResult) -> None:
    capabilities = project.registries["capabilities"]
    capability_ids: set[str] = set()
    for index, capability in enumerate(capabilities):
        location = f"curriculum/capabilities.json[{index}]"
        capability_id = capability.get("id")
        if not isinstance(capability_id, str) or not ID_RE.match(capability_id):
            result.error(location, f"invalid capability ID {capability_id!r}")
        if capability_id in capability_ids:
            result.error(location, f"duplicate capability ID {capability_id!r}")
        capability_ids.add(capability_id)
        for field_name in ("title", "definition", "status"):
            if _is_empty(capability.get(field_name)):
                result.error(location, f"missing capability field {field_name!r}")
        if capability.get("status") not in {"available", "planned"}:
            result.error(location, f"invalid capability status {capability.get('status')!r}")

    path = project.registries["path"]
    sequences = path.get("sequences", [])
    expected_orders = list(range(1, len(sequences) + 1))
    actual_orders = [sequence.get("order") for sequence in sequences]
    if actual_orders != expected_orders:
        result.error("curriculum/path.json", f"sequence orders must be contiguous and sorted: expected {expected_orders}, got {actual_orders}")
    seen_sequences: set[str] = set()
    seen_steps: dict[str, str] = {}
    used_capabilities: set[str] = set()
    available_sequences = 0
    for index, sequence in enumerate(sequences):
        location = f"curriculum/path.json.sequences[{index}]"
        sequence_id = sequence.get("id")
        if not isinstance(sequence_id, str) or not ID_RE.match(sequence_id):
            result.error(location, f"invalid sequence ID {sequence_id!r}")
        if sequence_id in seen_sequences:
            result.error(location, f"duplicate sequence ID {sequence_id!r}")
        seen_sequences.add(sequence_id)
        for field_name in ("title", "status", "why_now", "requires", "teaches", "applies", "proves", "unlocks", "steps"):
            if field_name not in sequence:
                result.error(location, f"missing sequence field {field_name!r}")
        status = sequence.get("status")
        if status not in {"available", "planned"}:
            result.error(location, f"invalid sequence status {status!r}")
        steps = sequence.get("steps", [])
        if status == "available":
            available_sequences += 1
            if not steps:
                result.error(location, "available sequence has no steps")
            if not sequence.get("teaches") or not sequence.get("proves"):
                result.error(location, "available sequence must teach and prove at least one capability")
        if status == "planned" and steps:
            result.error(location, "planned sequence cannot contain published steps")
        for field_name in ("requires", "teaches", "applies", "proves", "unlocks"):
            for capability_id in sequence.get(field_name, []):
                used_capabilities.add(capability_id)
                if capability_id not in capability_ids:
                    result.error(location, f"{field_name} references unknown capability {capability_id!r}")
        for step_index, step in enumerate(steps):
            step_location = f"{location}.steps[{step_index}]"
            content_id = step.get("content_id")
            if content_id not in project.documents_by_id:
                result.error(step_location, f"unknown content ID {content_id!r}")
            if content_id in seen_steps:
                result.error(step_location, f"content {content_id!r} already appears in {seen_steps[content_id]}")
            seen_steps[content_id] = sequence_id
            if step.get("mode") not in {"learn", "practice", "investigate", "integrate", "explain", "prove"}:
                result.error(step_location, f"invalid learning mode {step.get('mode')!r}")
            if not isinstance(step.get("required"), bool):
                result.error(step_location, "required must be boolean")
    if available_sequences == 0:
        result.error("curriculum/path.json", "canonical path has no available sequences")
    for content_id in path.get("optional_after_evidence", []):
        if content_id not in project.documents_by_id:
            result.error("curriculum/path.json.optional_after_evidence", f"unknown content ID {content_id!r}")
        if content_id in seen_steps:
            result.error("curriculum/path.json.optional_after_evidence", f"content {content_id!r} is both a primary step and optional")

    controller_sequence = next((item for item in sequences if item.get("id") == "sequence-controllers-workloads"), None)
    if controller_sequence is None:
        result.error("curriculum/path.json", "missing required controllers and workload lifecycle sequence")
    else:
        required_steps = [step.get("content_id") for step in controller_sequence.get("steps", []) if step.get("required")]
        if required_steps != CONTROLLER_SEQUENCE_REQUIRED_STEPS:
            result.error(
                "curriculum/path.json.sequence-controllers-workloads",
                f"required controller sequence order must be {CONTROLLER_SEQUENCE_REQUIRED_STEPS!r}; got {required_steps!r}",
            )
        evidence = project.documents_by_id.get("evidence-controllers-workload-lifecycle-record")
        if evidence is None or not any(block.get("type") == "completion_gate" for block in evidence.data.get("blocks", [])):
            result.error(
                "content/portfolio/controllers-workload-lifecycle-record.json",
                "controller sequence evidence record must end in a completion_gate",
            )
    for relative_path in CONTROLLER_SEQUENCE_ASSETS:
        if not (project.root / relative_path).is_file():
            result.error(relative_path, "required controller sequence asset is missing")
    for sequence_id, expected_steps, required_capability in (
        ("sequence-scheduling-resources", SCHEDULING_SEQUENCE_REQUIRED_STEPS, "cap-interpret-workload-health"),
        ("sequence-service-traffic", SERVICE_TRAFFIC_SEQUENCE_REQUIRED_STEPS, "cap-interpret-workload-health"),
    ):
        sequence = next((item for item in sequences if item.get("id") == sequence_id), None)
        if sequence is None:
            result.error("curriculum/path.json", f"missing required {sequence_id} sequence")
            continue
        required_steps = [step.get("content_id") for step in sequence.get("steps", []) if step.get("required")]
        if required_steps != expected_steps:
            result.error(
                f"curriculum/path.json.{sequence_id}",
                f"required sequence order must be {expected_steps!r}; got {required_steps!r}",
            )
        if required_capability not in sequence.get("requires", []):
            result.error(
                f"curriculum/path.json.{sequence_id}",
                f"must retrieve {required_capability} before asking learners to interpret readiness-dependent behavior",
            )
    for sequence_id, expected_steps in ADVANCED_SEQUENCE_REQUIRED_STEPS.items():
        sequence = next((item for item in sequences if item.get("id") == sequence_id), None)
        if sequence is None:
            result.error("curriculum/path.json", f"missing required {sequence_id} sequence")
            continue
        if sequence.get("status") != "available":
            result.error(f"curriculum/path.json.{sequence_id}", "completed required sequence must remain available")
        required_steps = [step.get("content_id") for step in sequence.get("steps", []) if step.get("required")]
        if required_steps != expected_steps:
            result.error(
                f"curriculum/path.json.{sequence_id}",
                f"required advanced sequence order must be {expected_steps!r}; got {required_steps!r}",
            )
        final = project.documents_by_id.get(expected_steps[-1])
        if final is None or not any(block.get("type") == "completion_gate" for block in final.data.get("blocks", [])):
            result.error(f"curriculum/path.json.{sequence_id}", "advanced sequence must end in an evidence completion gate")
    for relative_path in OPERATIONS_SEQUENCE_ASSETS:
        if not (project.root / relative_path).is_file():
            result.error(relative_path, "required operations sequence asset is missing")
    unused_available = sorted(capability_id for capability_id in capability_ids if capability_id not in used_capabilities and next(item for item in capabilities if item["id"] == capability_id)["status"] == "available")
    if unused_available:
        result.error("curriculum/capabilities.json", f"available capabilities are not used by the path: {', '.join(unused_available)}")

    content_ids = set(project.documents_by_id)
    audit = project.registries["audit"]
    audit_records = audit.get("records", [])
    audit_ids = [record.get("content_id") for record in audit_records]
    if set(audit_ids) != content_ids or len(audit_ids) != len(content_ids):
        missing = sorted(content_ids - set(audit_ids))
        extra = sorted(set(audit_ids) - content_ids)
        result.error("curriculum/audit.json", f"audit must cover every content document exactly once; missing={missing}, extra={extra}")
    allowed_classifications = {"Keep", "Tighten", "Expand", "Rebuild", "Split", "Merge", "Move", "Make optional", "Replace", "Remove"}
    for index, record in enumerate(audit_records):
        if record.get("classification") not in allowed_classifications:
            result.error(f"curriculum/audit.json.records[{index}]", f"invalid classification {record.get('classification')!r}")

    lifecycle = project.registries["lifecycle"]
    lifecycle_records = lifecycle.get("records", [])
    lifecycle_ids = [record.get("content_id") for record in lifecycle_records]
    if set(lifecycle_ids) != content_ids or len(lifecycle_ids) != len(content_ids):
        missing = sorted(content_ids - set(lifecycle_ids))
        extra = sorted(set(lifecycle_ids) - content_ids)
        result.error("curriculum/lifecycle.json", f"lifecycle must cover every content document exactly once; missing={missing}, extra={extra}")
    allowed_stages = set(lifecycle.get("stages", []))
    for index, record in enumerate(lifecycle_records):
        location = f"curriculum/lifecycle.json.records[{index}]"
        if record.get("stage") not in allowed_stages:
            result.error(location, f"invalid lifecycle stage {record.get('stage')!r}")
        if record.get("stage") in {"learner-tested", "stable"} and record.get("learner_tested") != "yes":
            result.error(location, "learner-tested and stable content require learner_tested='yes'")
        doc = project.documents_by_id.get(record.get("content_id"))
        if doc and doc.kind == "lab" and not tested_live_review(doc) and record.get("stage") in {"lab-validated", "editorially-reviewed", "learner-tested", "stable"}:
            result.error(location, "an unexecuted lab cannot advance beyond technically-reviewed")


def tested_live_review(doc: Any) -> bool:
    text = " ".join(doc.data.get("review", {}).get("tested_environments", [])).lower()
    return not any(marker in text for marker in UNEXECUTED_REVIEW_MARKERS)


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
    _validate_learning_architecture(project, result)
    _validate_document_shape(project, result)
    _validate_references(project, result)
    _validate_prerequisites(project, result)
    _validate_blocks(project, result)
    _validate_kth(project, result)

    explicitly_optional_labs = {
        record.get("content_id")
        for record in project.registries["audit"].get("records", [])
        if record.get("classification") == "Make optional"
    }
    for doc in project.documents:
        if doc.kind == "lab" and doc.data.get("status") in {"implemented", "validated"}:
            tested = " ".join(doc.data.get("review", {}).get("tested_environments", [])).lower()
            if (
                doc.id not in explicitly_optional_labs
                and any(marker in tested for marker in UNEXECUTED_REVIEW_MARKERS)
                and not any(marker in tested for marker in EXTERNAL_BLOCKER_MARKERS)
            ):
                result.warn(str(doc.path.relative_to(project.root)), "implemented content declares an unexecuted live-environment procedure; keep status below validated and report the limitation")
        if doc.kind == "lesson":
            block_types = [block.get("type") for block in doc.data.get("blocks", [])]
            visible_callouts = sum(block_type in {
                "brain_check", "wrong_turn", "evidence_desk", "incident_desk", "interview_loop",
                "prove_it", "completion_gate", "contrast_desk", "production_reality",
                "say_it_precisely", "component_conversation", "cluster_story", "warning",
            } for block_type in block_types)
            if visible_callouts > 4:
                result.warn(str(doc.path.relative_to(project.root)), f"lesson uses {visible_callouts} visible callouts; the component policy budget is four")
            ordinary = {"prose", "heading", "list", "command", "output", "diagram"}
            longest_run = 0
            current_run = 0
            for block_type in block_types:
                current_run = 0 if block_type in ordinary else current_run + 1
                longest_run = max(longest_run, current_run)
            if longest_run > 2:
                result.warn(str(doc.path.relative_to(project.root)), "lesson stacks three or more visible callouts without main-flow instruction between them")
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
