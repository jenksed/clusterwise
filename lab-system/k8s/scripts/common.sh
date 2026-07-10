#!/bin/sh
set -eu

CLUSTER_NAME=${CLUSTERWISE_CLUSTER_NAME:-clusterwise-controllers}
CONTEXT=${CLUSTERWISE_CONTEXT:-kind-${CLUSTER_NAME}}
NAMESPACE=clusterwise-field-notes
SCRIPT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
K8S_DIR=$(CDPATH= cd -- "${SCRIPT_DIR}/.." && pwd)
LAB_DIR=$(CDPATH= cd -- "${K8S_DIR}/.." && pwd)

require_context() {
  current=$(kubectl config current-context)
  if [ "$current" != "$CONTEXT" ]; then
    echo "Refusing to continue: current context is '$current', expected '$CONTEXT'." >&2
    echo "Select the disposable context explicitly or set CLUSTERWISE_CONTEXT." >&2
    exit 2
  fi
}
