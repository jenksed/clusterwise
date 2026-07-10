#!/bin/sh
set -eu
. "$(dirname -- "$0")/common.sh"
require_context

LOCAL_PORT=${CLUSTERWISE_LOCAL_PORT:-18765}
log_file=${TMPDIR:-/tmp}/clusterwise-field-notes-port-forward.log
kubectl port-forward -n "$NAMESPACE" service/field-notes-api "${LOCAL_PORT}:18765" >"$log_file" 2>&1 &
forward_pid=$!
trap 'kill "$forward_pid" 2>/dev/null || true; wait "$forward_pid" 2>/dev/null || true' EXIT INT TERM

attempt=0
while [ "$attempt" -lt 20 ]; do
  if curl -fsS "http://127.0.0.1:${LOCAL_PORT}/api/status"; then
    printf '\nField Notes user path returned HTTP 200 through the Service.\n'
    exit 0
  fi
  attempt=$((attempt + 1))
  sleep 1
done

echo "Field Notes user path did not become reachable; port-forward log:" >&2
sed -n '1,120p' "$log_file" >&2
exit 1
