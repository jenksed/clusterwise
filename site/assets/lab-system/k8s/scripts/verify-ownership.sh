#!/bin/sh
set -eu
. "$(dirname -- "$0")/common.sh"
require_context

replicaset=$(kubectl get rs -n "$NAMESPACE" -l app=field-notes-api -o jsonpath='{range .items[?(@.spec.replicas>0)]}{.metadata.name}{"\n"}{end}' | head -n 1)
pod=$(kubectl get pod -n "$NAMESPACE" -l app=field-notes-api -o jsonpath='{.items[0].metadata.name}')

if [ -z "$replicaset" ] || [ -z "$pod" ]; then
  echo "Could not find an active Field Notes ReplicaSet and Pod." >&2
  exit 1
fi

echo "Deployment -> ReplicaSet"
kubectl get rs "$replicaset" -n "$NAMESPACE" -o jsonpath='{.metadata.ownerReferences[?(@.controller==true)].kind}{"/"}{.metadata.ownerReferences[?(@.controller==true)].name}{" -> ReplicaSet/"}{.metadata.name}{"\n"}'
echo "ReplicaSet -> Pod"
kubectl get pod "$pod" -n "$NAMESPACE" -o jsonpath='{.metadata.ownerReferences[?(@.controller==true)].kind}{"/"}{.metadata.ownerReferences[?(@.controller==true)].name}{" -> Pod/"}{.metadata.name}{"\n"}'
echo "Selector and labels"
kubectl get deployment/field-notes-api -n "$NAMESPACE" -o jsonpath='selector={.spec.selector.matchLabels} template-labels={.spec.template.metadata.labels}{"\n"}'
