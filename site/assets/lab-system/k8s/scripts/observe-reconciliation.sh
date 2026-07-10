#!/bin/sh
set -eu
. "$(dirname -- "$0")/common.sh"
require_context

before_name=$(kubectl get pod -n "$NAMESPACE" -l app=field-notes-api -o jsonpath='{.items[0].metadata.name}')
before_uid=$(kubectl get pod "$before_name" -n "$NAMESPACE" -o jsonpath='{.metadata.uid}')
owner=$(kubectl get pod "$before_name" -n "$NAMESPACE" -o jsonpath='{.metadata.ownerReferences[?(@.controller==true)].name}')

echo "Before: Pod/$before_name uid=$before_uid owner=ReplicaSet/$owner"
kubectl delete pod "$before_name" -n "$NAMESPACE" --wait=true

attempt=0
while [ "$attempt" -lt 90 ]; do
  snapshot=$(kubectl get pod -n "$NAMESPACE" -l app=field-notes-api -o jsonpath='{range .items[*]}{.metadata.uid}{" "}{.status.conditions[?(@.type=="Ready")].status}{"\n"}{end}')
  pod_count=$(printf '%s\n' "$snapshot" | awk 'NF {count++} END {print count+0}')
  ready_count=$(printf '%s\n' "$snapshot" | awk '$2 == "True" {count++} END {print count+0}')
  if [ "$pod_count" -eq 2 ] && [ "$ready_count" -eq 2 ] && ! printf '%s\n' "$snapshot" | awk '{print $1}' | grep -Fxq "$before_uid"; then
    break
  fi
  attempt=$((attempt + 1))
  sleep 1
done

if [ "$attempt" -eq 90 ]; then
  echo "Timed out waiting for two Ready Pods with replacement UIDs." >&2
  kubectl get deployment,replicaset,pod -n "$NAMESPACE" -l app=field-notes-api -o wide >&2
  exit 1
fi
echo "After replacement:"
kubectl get pod -n "$NAMESPACE" -l app=field-notes-api -o custom-columns='NAME:.metadata.name,UID:.metadata.uid,OWNER:.metadata.ownerReferences[0].name,READY:.status.conditions[?(@.type=="Ready")].status'
echo "Replacement restores desired count; it does not prove or repair the deleted Pod's application declaration."
