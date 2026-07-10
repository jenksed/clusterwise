#!/bin/sh
set -eu

CLUSTER_NAME=${CLUSTERWISE_CLUSTER_NAME:-clusterwise-controllers}
PROVIDER=${KIND_EXPERIMENTAL_PROVIDER:-podman}
NODE_IMAGE=${CLUSTERWISE_NODE_IMAGE:-kindest/node:v1.32.2}

if kind get clusters 2>/dev/null | grep -Fxq "$CLUSTER_NAME"; then
  echo "Cluster '$CLUSTER_NAME' already exists; leaving it unchanged."
  exit 0
fi

echo "Creating disposable kind cluster '$CLUSTER_NAME' with provider '$PROVIDER' and node '$NODE_IMAGE'."
KIND_EXPERIMENTAL_PROVIDER=$PROVIDER kind create cluster --name "$CLUSTER_NAME" --image "$NODE_IMAGE" --wait 120s
