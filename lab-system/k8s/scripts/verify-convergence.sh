#!/bin/sh
set -eu
. "$(dirname -- "$0")/common.sh"
require_context

deployment=field-notes-api
desired=$(kubectl get deployment "$deployment" -n "$NAMESPACE" -o jsonpath='{.spec.replicas}')
observed=$(kubectl get deployment "$deployment" -n "$NAMESPACE" -o jsonpath='{.status.observedGeneration}')
generation=$(kubectl get deployment "$deployment" -n "$NAMESPACE" -o jsonpath='{.metadata.generation}')
updated=$(kubectl get deployment "$deployment" -n "$NAMESPACE" -o jsonpath='{.status.updatedReplicas}')
ready=$(kubectl get deployment "$deployment" -n "$NAMESPACE" -o jsonpath='{.status.readyReplicas}')
available=$(kubectl get deployment "$deployment" -n "$NAMESPACE" -o jsonpath='{.status.availableReplicas}')
probe_path=$(kubectl get deployment "$deployment" -n "$NAMESPACE" -o jsonpath='{.spec.template.spec.containers[0].readinessProbe.httpGet.path}')
available_condition=$(kubectl get deployment "$deployment" -n "$NAMESPACE" -o jsonpath='{.status.conditions[?(@.type=="Available")].status}')
progress_reason=$(kubectl get deployment "$deployment" -n "$NAMESPACE" -o jsonpath='{.status.conditions[?(@.type=="Progressing")].reason}')
eligible=$(kubectl get endpointslice -n "$NAMESPACE" -l kubernetes.io/service-name=field-notes-api -o jsonpath='{range .items[*].endpoints[?(@.conditions.ready==true)]}{.targetRef.name}{"\n"}{end}' | awk 'NF {count++} END {print count+0}')

printf 'generation=%s observed=%s desired=%s updated=%s ready=%s available=%s\n' "$generation" "$observed" "$desired" "$updated" "$ready" "$available"
printf 'readiness-path=%s Available=%s Progressing.reason=%s eligible-endpoints=%s\n' "$probe_path" "$available_condition" "$progress_reason" "$eligible"

if [ "$generation" != "$observed" ] || [ "$desired" != "2" ] || [ "$updated" != "2" ] || [ "$ready" != "2" ] || [ "$available" != "2" ]; then
  echo "Controller convergence check failed." >&2
  exit 1
fi
if [ "$probe_path" != "/readyz" ] || [ "$available_condition" != "True" ] || [ "$progress_reason" != "NewReplicaSetAvailable" ] || [ "$eligible" -ne 2 ]; then
  echo "Source, condition, or endpoint eligibility check failed." >&2
  exit 1
fi

"$SCRIPT_DIR/verify-ownership.sh"
"$SCRIPT_DIR/smoke-test.sh"
echo "Convergence verified across declaration, controller status, ownership, endpoint eligibility, and the Field Notes user path."
