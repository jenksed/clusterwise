#!/bin/sh
set -eu
. "$(dirname -- "$0")/common.sh"

RUNTIME=${CLUSTERWISE_CONTAINER_RUNTIME:-podman}
PROVIDER=${KIND_EXPERIMENTAL_PROVIDER:-podman}
IMAGE=localhost/clusterwise/field-notes:local

"$RUNTIME" build --tag "$IMAGE" "$LAB_DIR"
if [ "$RUNTIME" = "podman" ]; then
  archive=$(mktemp "${TMPDIR:-/tmp}/clusterwise-field-notes.XXXXXX.tar")
  trap 'rm -f "$archive"' EXIT HUP INT TERM
  "$RUNTIME" save --format docker-archive --output "$archive" "$IMAGE"
  KIND_EXPERIMENTAL_PROVIDER=$PROVIDER kind load image-archive --name "$CLUSTER_NAME" "$archive"
else
  KIND_EXPERIMENTAL_PROVIDER=$PROVIDER kind load docker-image --name "$CLUSTER_NAME" "$IMAGE"
fi
echo "Built and loaded $IMAGE into $CLUSTER_NAME."
