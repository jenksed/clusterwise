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

    def test_valid_foundation_passes_with_honest_warnings(self):
        result = validate_project(self.project())
        self.assertTrue(result.ok, result.errors)
        self.assertTrue(any("unexecuted live-environment" in warning for warning in result.warnings))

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


if __name__ == "__main__":
    unittest.main()
