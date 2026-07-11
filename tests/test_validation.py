from __future__ import annotations

import copy
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from lib.project import Document, load_project  # noqa: E402
from lib.validation import validate_project  # noqa: E402


class ValidationTests(unittest.TestCase):
    def project(self):
        return load_project(ROOT)

    def assert_error_contains(self, project, text: str) -> None:
        result = validate_project(project)
        self.assertFalse(result.ok)
        self.assertTrue(any(text in error for error in result.errors), result.errors)

    def test_complete_curriculum_passes_without_structural_warnings(self):
        result = validate_project(self.project())
        self.assertTrue(result.ok, result.errors)
        self.assertEqual(result.warnings, [])

    def test_duplicate_content_id_fails(self):
        project = self.project()
        original = project.documents[0]
        duplicate = Document(path=ROOT / "content" / "duplicate.json", data=copy.deepcopy(original.data))
        duplicate.data["_expected_kind"] = duplicate.kind
        project.documents.append(duplicate)
        self.assert_error_contains(project, "duplicate content ID")

    def test_broken_reference_fails(self):
        project = self.project()
        lesson = next(doc for doc in project.documents if doc.kind == "lesson")
        lesson.data["related_ids"].append("lesson-does-not-exist")
        self.assert_error_contains(project, "references unknown")

    def test_prerequisite_cycle_fails(self):
        project = self.project()
        project.registries["dependencies"]["lesson_prerequisites"]["lesson-from-scheduled-to-running"] = ["lesson-from-scheduled-to-running"]
        self.assert_error_contains(project, "circular prerequisite")

    def test_term_without_reinforcement_fails(self):
        project = self.project()
        project.registries["vocabulary"][0]["reinforcement_locations"] = []
        self.assert_error_contains(project, "never reinforced")

    def test_state_change_without_recovery_fails(self):
        project = self.project()
        lab = next(doc for doc in project.documents if doc.id == "lab-observe-scheduling-handoff")
        command = next(block for block in lab.data["blocks"] if block.get("type") == "command" and block.get("context", {}).get("changes_state"))
        del command["context"]["recovery"]
        self.assert_error_contains(project, "state-changing command missing context.recovery")

    def test_lab_without_cleanup_fails(self):
        project = self.project()
        lab = next(doc for doc in project.documents if doc.kind == "lab")
        lab.data["cleanup"] = []
        self.assert_error_contains(project, "required field 'cleanup' is empty")

    def test_missing_diagram_description_fails(self):
        project = self.project()
        lesson = next(doc for doc in project.documents if doc.kind == "lesson")
        diagram = next(block for block in lesson.data["blocks"] if block.get("type") == "diagram")
        diagram["long_description"] = ["Too little."]
        self.assert_error_contains(project, "multi-part long description")

    def test_placeholder_marker_fails(self):
        project = self.project()
        lesson = next(doc for doc in project.documents if doc.kind == "lesson")
        lesson.data["summary"] = "TODO replace this summary"
        self.assert_error_contains(project, "unresolved placeholder")

    def test_kth_requires_immutable_revision(self):
        project = self.project()
        kth = next(doc for doc in project.documents if doc.kind == "kth")
        kth.data["upstream_revision"] = "master"
        self.assert_error_contains(project, "full 40-character commit SHA")

    def test_primary_content_cannot_appear_twice(self):
        project = self.project()
        duplicate = copy.deepcopy(project.registries["path"]["sequences"][0]["steps"][0])
        project.registries["path"]["sequences"][1]["steps"].append(duplicate)
        self.assert_error_contains(project, "already appears")

    def test_audit_must_cover_every_document(self):
        project = self.project()
        project.registries["audit"]["records"].pop()
        self.assert_error_contains(project, "audit must cover every content document exactly once")

    def test_unexecuted_lab_cannot_be_lab_validated(self):
        project = self.project()
        lab = next(doc for doc in project.documents if doc.id == "lab-observe-workload-patterns")
        lab.data["review"]["tested_environments"] = ["not executed"]
        record = next(item for item in project.registries["lifecycle"]["records"] if item["content_id"] == lab.id)
        record["stage"] = "lab-validated"
        self.assert_error_contains(project, "unexecuted lab cannot advance")

    def test_controller_sequence_required_step_cannot_disappear(self):
        project = self.project()
        sequence = next(item for item in project.registries["path"]["sequences"] if item["id"] == "sequence-controllers-workloads")
        sequence["steps"] = [step for step in sequence["steps"] if step["content_id"] != "lab-controller-transfer-challenge"]
        self.assert_error_contains(project, "required controller sequence order")

    def test_controller_evidence_gate_is_required(self):
        project = self.project()
        evidence = next(doc for doc in project.documents if doc.id == "evidence-controllers-workload-lifecycle-record")
        evidence.data["blocks"] = [block for block in evidence.data["blocks"] if block.get("type") != "completion_gate"]
        self.assert_error_contains(project, "must end in a completion_gate")

    def test_controller_failure_lab_requires_recovery_for_state_change(self):
        project = self.project()
        lab = next(doc for doc in project.documents if doc.id == "lab-rollout-probe-recovery")
        recovery = next(block for block in lab.data["blocks"] if block.get("title") == "Correct repository source and reapply it")
        del recovery["context"]["recovery"]
        self.assert_error_contains(project, "state-changing command missing context.recovery")

    def test_platform_blocked_lab_cannot_claim_lab_validation(self):
        project = self.project()
        record = next(item for item in project.registries["lifecycle"]["records"] if item["content_id"] == "lab-inspect-process-service-boundary")
        record["stage"] = "lab-validated"
        self.assert_error_contains(project, "unexecuted lab cannot advance")

    def test_scheduling_sequence_retrieves_workload_health_before_resource_reasoning(self):
        project = self.project()
        sequence = next(item for item in project.registries["path"]["sequences"] if item["id"] == "sequence-scheduling-resources")
        sequence["requires"].remove("cap-interpret-workload-health")
        self.assert_error_contains(project, "must retrieve cap-interpret-workload-health")

    def test_service_traffic_preserves_observation_before_dns_edge_and_policy(self):
        project = self.project()
        sequence = next(item for item in project.registries["path"]["sequences"] if item["id"] == "sequence-service-traffic")
        sequence["steps"][2], sequence["steps"][3] = sequence["steps"][3], sequence["steps"][2]
        self.assert_error_contains(project, "required sequence order")

    def test_all_fifteen_sequences_remain_available(self):
        project = self.project()
        sequence = next(item for item in project.registries["path"]["sequences"] if item["id"] == "sequence-configuration-storage")
        sequence["status"] = "planned"
        sequence["steps"] = []
        self.assert_error_contains(project, "completed required sequence must remain available")

    def test_integrated_capstone_cannot_lose_its_evidence_gate(self):
        project = self.project()
        evidence = next(doc for doc in project.documents if doc.id == "evidence-integrated-incident-record")
        evidence.data["blocks"] = [block for block in evidence.data["blocks"] if block.get("type") != "completion_gate"]
        self.assert_error_contains(project, "advanced sequence must end in an evidence completion gate")


if __name__ == "__main__":
    unittest.main()
