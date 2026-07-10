#!/bin/sh
set -eu
. "$(dirname -- "$0")/common.sh"
require_context

kubectl delete namespace "$NAMESPACE" --ignore-not-found --wait=true
if kubectl get namespace "$NAMESPACE" >/dev/null 2>&1; then
  echo "Cleanup failed: namespace still exists." >&2
  exit 1
fi
echo "Cleanup verified: namespace '$NAMESPACE' is absent."
