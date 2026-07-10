#!/usr/bin/env python3
"""Small recurring HTTP API used throughout the Clusterwise apprenticeship."""
from __future__ import annotations

import argparse
import json
import os
import socket
import time
import urllib.error
import urllib.request
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any


def dependency_evidence(url: str | None) -> dict[str, Any]:
    if not url:
        return {"configured": False, "reachable": None, "status": None}
    try:
        with urllib.request.urlopen(url, timeout=1.0) as response:
            return {"configured": True, "reachable": True, "status": response.status}
    except (urllib.error.URLError, TimeoutError) as exc:
        return {"configured": True, "reachable": False, "status": None, "error": type(exc).__name__}


def line_count(path: Path) -> int:
    if not path.exists():
        return 0
    with path.open(encoding="utf-8") as handle:
        return sum(1 for _line in handle)


def create_server(host: str, port: int, data_dir: Path, dependency_url: str | None = None) -> ThreadingHTTPServer:
    data_dir.mkdir(parents=True, exist_ok=True)
    tasks_file = data_dir / "tasks.jsonl"

    class Handler(BaseHTTPRequestHandler):
        server_version = "ClusterwiseFieldNotes/1.0"

        def send_json(self, status: HTTPStatus, payload: dict[str, Any]) -> None:
            body = json.dumps(payload, sort_keys=True).encode("utf-8") + b"\n"
            self.send_response(status)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self) -> None:  # noqa: N802 - BaseHTTPRequestHandler API
            if self.path == "/healthz":
                self.send_json(HTTPStatus.OK, {"status": "alive", "boundary": "process and HTTP handler only"})
                return
            if self.path == "/readyz":
                dependency = dependency_evidence(dependency_url)
                ready = not dependency["configured"] or dependency["reachable"]
                self.send_json(
                    HTTPStatus.OK if ready else HTTPStatus.SERVICE_UNAVAILABLE,
                    {"status": "ready" if ready else "not-ready", "dependency": dependency, "boundary": "configured dependency check"},
                )
                return
            if self.path == "/api/status":
                dependency = dependency_evidence(dependency_url)
                self.send_json(
                    HTTPStatus.OK,
                    {
                        "service": "field-notes-api",
                        "version": "1.0",
                        "hostname": socket.gethostname(),
                        "pid": os.getpid(),
                        "task_count": line_count(tasks_file),
                        "environment": os.getenv("FIELD_NOTES_ENV", "default"),
                        "theme": os.getenv("FIELD_NOTES_THEME", "blue"),
                        "release": os.getenv("FIELD_NOTES_RELEASE", "1.0"),
                        "credential_present": bool(os.getenv("FIELD_NOTES_API_TOKEN")),
                        "dependency": dependency,
                        "observed_at_unix": int(time.time()),
                    },
                )
                return
            if self.path == "/":
                self.send_json(
                    HTTPStatus.OK,
                    {"service": "field-notes-api", "links": ["/healthz", "/readyz", "/api/status", "/api/tasks"]},
                )
                return
            self.send_json(HTTPStatus.NOT_FOUND, {"error": "not found", "path": self.path})

        def do_POST(self) -> None:  # noqa: N802 - BaseHTTPRequestHandler API
            if self.path != "/api/tasks":
                self.send_json(HTTPStatus.NOT_FOUND, {"error": "not found", "path": self.path})
                return
            try:
                length = int(self.headers.get("Content-Length", "0"))
                if length < 2 or length > 4096:
                    raise ValueError("body must contain 2 to 4096 bytes")
                payload = json.loads(self.rfile.read(length))
                task = str(payload["task"]).strip()
                if not task or len(task) > 240:
                    raise ValueError("task must contain 1 to 240 characters")
            except (ValueError, KeyError, json.JSONDecodeError) as exc:
                self.send_json(HTTPStatus.BAD_REQUEST, {"error": str(exc)})
                return
            record = {"id": f"task-{time.time_ns()}", "task": task, "created_at_unix": int(time.time())}
            with tasks_file.open("a", encoding="utf-8") as handle:
                handle.write(json.dumps(record, sort_keys=True) + "\n")
            self.send_json(HTTPStatus.CREATED, record)

        def log_message(self, format_string: str, *args: Any) -> None:
            print(f"field-notes-api {self.address_string()} {format_string % args}", flush=True)

    return ThreadingHTTPServer((host, port), Handler)


def main() -> int:
    parser = argparse.ArgumentParser(description="Run the Clusterwise field-notes API.")
    parser.add_argument("--host", default=os.getenv("FIELD_NOTES_HOST", "127.0.0.1"))
    parser.add_argument("--port", type=int, default=int(os.getenv("FIELD_NOTES_PORT", "18765")))
    parser.add_argument("--data-dir", type=Path, default=Path(os.getenv("FIELD_NOTES_DATA", "/tmp/clusterwise-field-notes")))
    parser.add_argument("--dependency-url", default=os.getenv("FIELD_NOTES_DEPENDENCY_URL") or None)
    args = parser.parse_args()
    server = create_server(args.host, args.port, args.data_dir, args.dependency_url)
    host, port = server.server_address
    print(f"field-notes-api listening on http://{host}:{port} data={args.data_dir}", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
