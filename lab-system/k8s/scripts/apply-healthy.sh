#!/bin/sh
set -eu
. "$(dirname -- "$0")/common.sh"
require_context

kubectl apply -k "$K8S_DIR/base"
kubectl rollout status deployment/field-notes-api -n "$NAMESPACE" --timeout=90s
kubectl wait --for=condition=Ready pod -l app=field-notes-api -n "$NAMESPACE" --timeout=90s
