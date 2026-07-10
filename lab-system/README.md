# Field Notes recurring lab system

Field Notes is the deliberately small system that accumulates meaning across Clusterwise. It is not a production application. It is a stable object of investigation: one HTTP API, a task file, a one-shot worker, a snapshot job, and an optional unreliable dependency.

Run the first checkpoint from the repository root:

```bash
python3 lab-system/app.py --host 127.0.0.1 --port 18765 --data-dir /tmp/clusterwise-field-notes
```

In another terminal:

```bash
curl -sS http://127.0.0.1:18765/api/status
```

The course later runs the same code as a container and as Kubernetes workloads. The local image name in `k8s/base/workload.yaml` is intentional: build it yourself and load it into a disposable local cluster. The manifest uses `imagePullPolicy: Never` so it cannot silently pull an unrelated registry image.

The generated site carries the complete guarded controller lab under `assets/lab-system/k8s/`. From the generated `site/` directory, the normal setup is:

```bash
assets/lab-system/k8s/scripts/create-cluster.sh
assets/lab-system/k8s/scripts/build-load-image.sh
assets/lab-system/k8s/scripts/apply-healthy.sh
assets/lab-system/k8s/scripts/verify-convergence.sh
```

The scripts default to the disposable `kind-clusterwise-controllers` context. Failure, source recovery, transfer, evidence validation, and cleanup are separate scripts so each state transition is inspectable and safely rerunnable where appropriate.

Safety boundaries:

- The default API binds to loopback and writes only under `/tmp/clusterwise-field-notes`.
- The Kubernetes manifest is scoped to the `clusterwise-field-notes` namespace.
- The dependency fails only when its named fail file exists.
- No component needs credentials, internet access, elevated privileges, or workplace data.

See [the persistent system specification](../docs/persistent-lab-system.md) for checkpoints, failure injections, resets, and evidence outputs.
