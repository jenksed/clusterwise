# Controller transfer challenge: maintainer answer

This answer is intentionally outside the learner’s dominant path. Use it only after the learner has submitted the challenge evidence record.

## Seeded condition

`lab-system/k8s/scenarios/transfer-a/deployment-patch.yaml` changes the Field Notes Deployment template to the unavailable image reference `localhost/clusterwise/field-notes:unavailable`. With `imagePullPolicy: Never`, the kind node cannot start the candidate container. The candidate Pod should remain in a waiting state and events should report that the image is not present locally. Exact reason text can vary by runtime and Kubernetes version.

This differs from the guided readiness incident: there, the process runs but `Ready=False`; here, the process does not start. Both leave the Deployment incomplete, so the learner must use container state and events rather than anchor on Deployment counts.

## Expected reasoning

Deleting the candidate Pod is not a durable repair because its ReplicaSet recreates a Pod from the same unavailable image declaration. Editing the Pod or ReplicaSet is also non-authoritative because the Deployment owns the template lineage.

Accept rollback as explicit containment. The durable recovery must restore the valid image in repository source and apply that source. In this repository, `lab-system/k8s/scenarios/recovered` supplies the known valid local image plus the corrected readiness declaration; `recover-rollout.sh` applies it and waits for the rollout.

## Validation

Run `lab-system/k8s/scripts/verify-convergence.sh`. It must prove the current generation is observed, desired/updated/Ready/Available are all two, `/readyz` is the declared readiness path, Deployment conditions indicate availability and completed progress, two EndpointSlice targets are ready, ownership is intact, and `/api/status` succeeds through the Service. Confirm the faulty ReplicaSet is scaled to zero, then run `cleanup.sh` and verify namespace absence.

Do not accept an answer that merely deletes Pods, edits a generated child, or reports `kubectl apply` success without convergence and user-path evidence.
