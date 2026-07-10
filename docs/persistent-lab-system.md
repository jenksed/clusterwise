# Persistent lab-system specification

Field Notes is the recurring practical system for Clusterwise. It stays small enough to understand in full while accumulating capabilities across chapters.

## Components

- `app.py`: an HTTP API with `/healthz`, `/readyz`, `/api/status`, and `/api/tasks`.
- `worker.py`: a one-shot worker that processes pending task records idempotently.
- `job.py`: a scheduled-style job that captures an API status snapshot.
- `dependency.py`: a dependency whose availability is controlled by one fail file.
- `Dockerfile`: a non-root local image for all components.
- `k8s/base/`: reusable API and dependency Deployments and Services in one disposable namespace.
- `k8s/scenarios/`: small Kustomize overlays for readiness-stall, corrected-source, and independent-transfer states.
- `k8s/scripts/`: guarded cluster setup, image load, apply, ownership, reconciliation, failure, recovery, convergence, smoke, and cleanup actions.

The application uses only the Python standard library. Local operation needs Python 3.11+. Container work needs an approved local runtime. Kubernetes work needs a disposable local cluster capable of loading `localhost/clusterwise/field-notes:local`; the explicit local-registry prefix matches Podman name normalization and the manifest never pulls that name from a registry.

## Capability checkpoints

| Sequence | System form | Evidence produced | Failure or changed condition |
| --- | --- | --- | --- |
| Processes and services | API as a foreground process | PID, user, files, exit, listener | Stop the process |
| Networking and identity | Loopback API | route, listener owner, TCP, HTTP status, `/api/status` | Missing listener; later dependency refusal |
| Containers | API in a local non-root container | image ID, container state, host process, published listener | Running process with failed readiness |
| Kubernetes objects and Pods | One API Pod | manifest, assignment, conditions, container state | Scheduled but not ready |
| Controllers | Two API replicas plus one surge candidate | ownerReferences, revisions, conditions, readiness, EndpointSlices, and `/api/status` | Incorrect readiness declaration; unavailable image transfer |
| Scheduling and resources | Requests and limits | placement, QoS, throttling/OOM evidence | Unschedulable request or memory limit |
| Service traffic | API and dependency Services | DNS, ClusterIP, EndpointSlice, target port, HTTP response | Selector, target-port, DNS, or policy defect |
| Configuration and storage | Config plus task data | env/file delivery and persisted records | stale configuration or lost mount |
| Security and access | Service account and policy | identity, allow/deny, audit boundary | denied request or exposed secret path |
| Observability | API, worker, job, dependency | correlated logs, status, metrics/trace additions | latency or partial dependency failure |
| Integrated incident | all components | bounded incident and recovery record | unknown multi-boundary seed |

Only checkpoints with published course steps are learner-ready. Later rows are design commitments, not completion claims.

## Local setup and reset

From the repository root:

```bash
python3 lab-system/app.py --host 127.0.0.1 --port 18765 --data-dir /tmp/clusterwise-field-notes
```

The default bind is loopback. Data is confined to `/tmp/clusterwise-field-notes`. Reset by stopping only the processes you started, confirming ports 18765 and 18766 have no listener, and removing that directory. If either port is already in use, choose another high port and change every command and evidence label consistently; do not stop an unknown process.

## Failure injection

- Missing listener: stop the API process.
- Dependency unavailable: run `dependency.py`, point the API at its health URL, and create the named fail file.
- Readiness failure: leave `/healthz` healthy while the dependency makes `/readyz` return 503.
- Backlog: create tasks without running the worker.
- Stale job evidence: stop scheduling `job.py` and compare snapshot time to current time.

The controller sequence uses repository source rather than lesson-embedded manifests:

- `k8s/scenarios/readiness-stall` changes the Field Notes readiness path and leaves liveness healthy.
- `k8s/scenarios/recovered` is the authoritative corrected declaration.
- `k8s/scenarios/transfer-a` changes a different template detail and is not solved in the learner path.

Run the Kubernetes flow from the generated `site/` directory so learner commands and copied assets are identical:

```bash
assets/lab-system/k8s/scripts/create-cluster.sh
assets/lab-system/k8s/scripts/build-load-image.sh
assets/lab-system/k8s/scripts/apply-healthy.sh
assets/lab-system/k8s/scripts/verify-convergence.sh
```

The scripts default to `kind-clusterwise-controllers` and refuse a different current context. The repository records no completed disposable-cluster execution for this pass because the authoring environment approval limit blocked runtime access after the Podman machine started; the related labs remain technically reviewed, not lab validated.

Every injection must include a healthy baseline, timestamped initial symptom, more than one hypothesis, a safe discriminating test, source correction, recovery verification, cleanup, and a bounded update.

## Evidence boundaries

- `/healthz` proves the process can serve that handler; it does not prove dependency readiness or user behavior.
- `/readyz` proves the configured dependency check at one moment; it does not prove all requests or replicas work.
- `/api/status` proves one responding process reported its local state; it does not prove every replica or persisted record is healthy.
- A Service response proves one request reached one backend; it does not prove every EndpointSlice endpoint is healthy.
- A converged Deployment proves controller intent and observed counts align; it does not close an incident without user-path verification.

## Offline and safety contract

All source, images, manifests, and course instructions ship in the repository and generated site assets. No component uses credentials, cloud services, remote images by default, or privileged execution. Examples use synthetic notes only. The learner must not put workplace, customer, token, kubeconfig, endpoint, or credential data into the system or evidence record.
