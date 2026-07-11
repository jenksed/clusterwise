from __future__ import annotations

import shutil
import subprocess
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
K8S = ROOT / "lab-system" / "k8s"


class ControllerLabAssetTests(unittest.TestCase):
    def test_required_scripts_are_executable_and_parse(self):
        names = (
            "create-cluster.sh",
            "build-load-image.sh",
            "apply-healthy.sh",
            "verify-ownership.sh",
            "smoke-test.sh",
            "observe-reconciliation.sh",
            "arm-readiness-stall.sh",
            "recover-rollout.sh",
            "arm-transfer-a.sh",
            "verify-convergence.sh",
            "cleanup.sh",
        )
        for name in names:
            with self.subTest(script=name):
                path = K8S / "scripts" / name
                self.assertTrue(path.is_file())
                self.assertTrue(path.stat().st_mode & 0o111)
                completed = subprocess.run(["sh", "-n", str(path)], capture_output=True, text=True)
                self.assertEqual(completed.returncode, 0, completed.stderr)

    @unittest.skipUnless(shutil.which("kubectl"), "kubectl is required to render local kustomizations")
    def test_all_kustomizations_render_without_remote_application_assets(self):
        targets = ("base", "scenarios/readiness-stall", "scenarios/recovered", "scenarios/transfer-a")
        for target in targets:
            with self.subTest(target=target):
                completed = subprocess.run(
                    ["kubectl", "kustomize", str(K8S / target)],
                    capture_output=True,
                    text=True,
                )
                self.assertEqual(completed.returncode, 0, completed.stderr)
                self.assertIn("image: localhost/clusterwise/field-notes:", completed.stdout)
                self.assertIn("imagePullPolicy: Never", completed.stdout)
                self.assertNotIn("https://", completed.stdout)

    def test_failure_recovery_and_transfer_sources_are_distinct(self):
        base = (K8S / "base" / "workload.yaml").read_text(encoding="utf-8")
        stalled = (K8S / "scenarios" / "readiness-stall" / "deployment-patch.yaml").read_text(encoding="utf-8")
        recovered = (K8S / "scenarios" / "recovered" / "deployment-patch.yaml").read_text(encoding="utf-8")
        transfer = (K8S / "scenarios" / "transfer-a" / "deployment-patch.yaml").read_text(encoding="utf-8")
        self.assertIn("maxUnavailable: 0", base)
        self.assertIn("progressDeadlineSeconds: 20", base)
        self.assertIn("path: /readyz-candidate", stalled)
        self.assertIn("path: /readyz", recovered)
        self.assertNotIn("/readyz-candidate", recovered)
        self.assertIn("localhost/clusterwise/field-notes:unavailable", transfer)

    def test_container_and_workload_preserve_non_root_local_image_contract(self):
        dockerfile = (ROOT / "lab-system" / "Dockerfile").read_text(encoding="utf-8")
        workload = (K8S / "base" / "workload.yaml").read_text(encoding="utf-8")
        self.assertIn("USER 10001:10001", dockerfile)
        self.assertIn("image: localhost/clusterwise/field-notes:local", workload)
        self.assertIn("imagePullPolicy: Never", workload)

    def test_shared_script_paths_resolve_to_the_lab_system(self):
        common = (K8S / "scripts" / "common.sh").read_text(encoding="utf-8")
        self.assertIn('LAB_DIR=$(CDPATH= cd -- "${K8S_DIR}/.." && pwd)', common)
        self.assertNotIn('LAB_DIR=$(CDPATH= cd -- "${K8S_DIR}/../.." && pwd)', common)

    def test_podman_load_uses_an_archive_kind_can_import(self):
        loader = (K8S / "scripts" / "build-load-image.sh").read_text(encoding="utf-8")
        self.assertIn("podman", loader)
        self.assertIn("save --format docker-archive", loader)
        self.assertIn("kind load image-archive", loader)

    @unittest.skipUnless(shutil.which("kubectl"), "kubectl is required to render operations kustomizations")
    def test_operations_kustomizations_preserve_distinct_failure_sources(self):
        targets = (
            "base",
            "scenarios/config-green",
            "scenarios/dependency-outage",
            "scenarios/release-2",
            "scenarios/integrated-port-failure",
        )
        rendered = {}
        for target in targets:
            completed = subprocess.run(
                ["kubectl", "kustomize", str(K8S / "operations" / target)],
                capture_output=True,
                text=True,
            )
            self.assertEqual(completed.returncode, 0, completed.stderr)
            self.assertIn("image: localhost/clusterwise/field-notes:local", completed.stdout)
            self.assertIn("persistentVolumeClaim", completed.stdout)
            rendered[target] = completed.stdout
        self.assertIn("FIELD_NOTES_THEME: green", rendered["scenarios/config-green"])
        self.assertIn("FIELD_NOTES_DEPENDENCY_URL", rendered["scenarios/dependency-outage"])
        self.assertIn("scenario: dependency-outage", rendered["scenarios/dependency-outage"])
        self.assertIn("type: Recreate", rendered["scenarios/dependency-outage"])
        self.assertIn('FIELD_NOTES_RELEASE: "2.0"', rendered["scenarios/release-2"])
        self.assertIn("targetPort: 18799", rendered["scenarios/integrated-port-failure"])


if __name__ == "__main__":
    unittest.main()
