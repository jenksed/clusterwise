#!/bin/sh
set -eu
. "$(dirname -- "$0")/common.sh"
require_context

kubectl apply -k "$K8S_DIR/scenarios/readiness-stall"
echo "Candidate source applied. Investigate before opening the scenario patch."
