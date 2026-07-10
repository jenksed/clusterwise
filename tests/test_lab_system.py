from __future__ import annotations

import importlib.util
import json
import tempfile
import threading
import unittest
import urllib.error
import urllib.request
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def load_module(name: str, relative: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / relative)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class LabSystemTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="clusterwise-field-notes-")
        self.data = Path(self.temp.name)
        self.app = load_module("field_notes_app", "lab-system/app.py")
        self.worker = load_module("field_notes_worker", "lab-system/worker.py")
        self.server = self.app.create_server("127.0.0.1", 0, self.data)
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()
        self.base = f"http://127.0.0.1:{self.server.server_address[1]}"

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()
        self.thread.join(timeout=2)
        self.temp.cleanup()

    def get_json(self, path: str):
        with urllib.request.urlopen(self.base + path, timeout=2) as response:
            return response.status, json.load(response)

    def test_health_readiness_status_and_task_worker(self):
        status, health = self.get_json("/healthz")
        self.assertEqual(status, 200)
        self.assertEqual(health["boundary"], "process and HTTP handler only")
        status, readiness = self.get_json("/readyz")
        self.assertEqual(status, 200)
        self.assertFalse(readiness["dependency"]["configured"])

        request = urllib.request.Request(
            self.base + "/api/tasks",
            data=json.dumps({"task": "trace the listener"}).encode(),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(request, timeout=2) as response:
            created = json.load(response)
        self.assertEqual(response.status, 201)
        self.assertTrue(created["id"].startswith("task-"))
        self.assertEqual(self.worker.process_once(self.data), 1)
        self.assertEqual(self.worker.process_once(self.data), 0)
        status, snapshot = self.get_json("/api/status")
        self.assertEqual(status, 200)
        self.assertEqual(snapshot["task_count"], 1)
        self.assertEqual(snapshot["environment"], "default")
        self.assertEqual(snapshot["theme"], "blue")
        self.assertEqual(snapshot["release"], "1.0")
        self.assertFalse(snapshot["credential_present"])

    def test_readiness_fails_when_dependency_is_unreachable(self):
        server = self.app.create_server("127.0.0.1", 0, self.data, "http://127.0.0.1:1/healthz")
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            url = f"http://127.0.0.1:{server.server_address[1]}/readyz"
            with self.assertRaises(urllib.error.HTTPError) as raised:
                urllib.request.urlopen(url, timeout=2)
            self.assertEqual(raised.exception.code, 503)
            raised.exception.close()
        finally:
            server.shutdown()
            server.server_close()
            thread.join(timeout=2)


if __name__ == "__main__":
    unittest.main()
