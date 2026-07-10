#!/bin/sh
set -eu
. "$(dirname -- "$0")/common.sh"
require_context

kubectl apply -k "$K8S_DIR/scenarios/transfer-a"
echo "Transfer candidate applied. Work from observed evidence; do not open the overlay until you have a bounded hypothesis."
