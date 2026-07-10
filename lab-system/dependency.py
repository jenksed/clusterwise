#!/usr/bin/env python3
"""Deliberately unreliable dependency for readiness and incident exercises."""
from __future__ import annotations

import argparse
import json
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


def create_server(host: str, port: int, fail_file: Path) -> ThreadingHTTPServer:
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self) -> None:  # noqa: N802
            failed = fail_file.exists()
            status = HTTPStatus.SERVICE_UNAVAILABLE if failed else HTTPStatus.OK
            body = json.dumps({"status": "failed" if failed else "available", "fail_file": str(fail_file)}, sort_keys=True).encode() + b"\n"
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, format_string: str, *args: object) -> None:
            print(f"field-notes-dependency {format_string % args}", flush=True)

    return ThreadingHTTPServer((host, port), Handler)


def main() -> int:
    parser = argparse.ArgumentParser(description="Run the Clusterwise unreliable dependency.")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=18766)
    parser.add_argument("--fail-file", type=Path, default=Path("/tmp/clusterwise-field-notes/dependency-failed"))
    args = parser.parse_args()
    server = create_server(args.host, args.port, args.fail_file)
    print(f"field-notes-dependency listening on http://{args.host}:{server.server_address[1]} fail_file={args.fail_file}", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
