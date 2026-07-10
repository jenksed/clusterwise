# Pass 1 curriculum production ledger

Status meanings:

- **Planned** — assigned but no publishable content record yet.
- **Content complete** — substantive source, learning rhythm, vocabulary, production translation, career connection, and completion gate exist.
- **Technically reviewed** — primary sources and version boundaries are recorded.
- **Lab validated** — required procedure was executed in a supported environment and recovery/cleanup evidence was recorded.
- **Published** — validation/build/link/search/generated-output gates pass and the committed site includes the item.

## Module ledger

| Stable ID | Phase | Module | Dependencies | Lesson source | Lab relationship | Evidence | Authoring | Technical review | Lab validation | Visual | Vocabulary/career | Completion gate | Known limitation |
|---|---:|---|---|---|---|---|---|---|---|---|---|---|---|
| `module-learning-clusterwise` | 0 | Learning Clusterwise | none | `content/lessons/learning-from-evidence.json` | evidence-plan design lab | learning/career plan | Content complete | Reviewed | Design walkthrough | Complete | Complete | Evidence learning loop | none |
| `module-career-orientation` | 0 | Career orientation | learning method | `content/lessons/map-career-capabilities.json` | evidence-plan design lab | learning/career plan | Content complete | Reviewed | Design walkthrough | Complete | Complete | Role-capability-evidence map | Role boundaries vary by employer |
| `module-computer-systems` | 1 | Computer systems foundations | Phase 0 | `content/lessons/processes-execution-context.json` | shared process/service lab | systems casebook | Content complete | Reviewed | Open | Complete | Complete | Process context explanation | systemd lab needs Linux VM |
| `module-linux-services` | 1 | Linux services | process context | `content/lessons/services-lifecycle-evidence.json` | transient-unit lab | systems casebook | Content complete | Reviewed | Open | Complete | Complete | Unit-to-behavior recovery | not executed on macOS host |
| `module-networking-foundations` | 1 | Networking foundations | process + service | `content/lessons/address-route-port-path.json` | guided + failure loopback labs | systems casebook | Content complete | Reviewed | Lab validated | Complete | Complete | Refusal recovery and update | remote routing/firewall not tested |
| `module-dns-service-discovery` | 1 | DNS and service discovery | request path | `content/lessons/resolution-before-reachability.json` | loopback resolution boundary | systems casebook | Content complete | Reviewed | Local boundary validated | Complete | Complete | Resolution/reachability proof | recursive/authoritative path not exercised |
| `module-tls-pki` | 1 | TLS and PKI | DNS + networking | `content/lessons/identities-trust-chains.json` | public certificate inspection | systems casebook | Content complete | Reviewed | Open | Complete | Complete | Trust map and mismatch explanation | OpenSSL/network variation unexecuted |
| `module-containers-beneath-kubernetes` | 1 | Containers beneath Kubernetes | process/service/network/trust | `content/lessons/containers-are-isolated-processes.json` | disposable runtime lab | systems casebook | Content complete | Reviewed | Open | Complete | Complete | Runtime/process boundary | Docker daemon unavailable |
| `module-first-cluster` | 2 | First cluster | systems foundations | existing scheduler lesson | existing guided + failure labs | scheduling handoff record | Published baseline | Reviewed | Open | Complete | Complete | Scheduler-to-runtime investigation | cluster lab unexecuted |
| `module-declarative-kubernetes` | 2 | Declarative Kubernetes | first cluster | `content/lessons/desired-state-reconciliation.json` | apply/observe lab | Kubernetes foundations record | Content complete | Reviewed | Open | Complete | Complete | intent/spec/status/behavior | cluster unavailable |
| `module-pods` | 2 | Pods | declarative model | `content/lessons/pods-lifecycle-boundaries.json` | apply/observe lab | Kubernetes foundations record | Content complete | Reviewed | Open | Complete | Complete | lifecycle evidence interpretation | cluster unavailable |
| `module-labels-selectors` | 2 | Labels and selectors | Pods | `content/lessons/labels-selectors-association.json` | selector/scope failure lab | Kubernetes foundations record | Content complete | Reviewed | Open | Complete | Complete | membership prediction/recovery | cluster unavailable |
| `module-namespaces-boundaries` | 2 | Namespaces and boundaries | API objects | `content/lessons/namespaces-scope-not-security.json` | selector/scope failure lab | Kubernetes foundations record | Content complete | Reviewed | Open | Complete | Complete | scope diagnosis/control design | cluster unavailable |
| `module-replicasets-deployments` | 3 | ReplicaSets and Deployments | Phase 2 | planned | planned | planned | Planned | Open | Open | Planned | Planned | Planned | — |
| `module-workload-health` | 3 | Workload health | Pods + Deployments | planned | planned | planned | Planned | Open | Open | Planned | Planned | Planned | — |
| `module-jobs-scheduled-work` | 3 | Jobs and scheduled work | Pods | planned | planned | planned | Planned | Open | Open | Planned | Planned | Planned | — |
| `module-stateful-node-scoped-workloads` | 3 | StatefulSets and DaemonSets | controllers | planned | planned | planned | Planned | Open | Open | Planned | Planned | Planned | — |
| `module-scheduling` | 3 | Scheduling | scheduler boundary + Pods | planned | planned | planned | Planned | Open | Open | Planned | Planned | Planned | — |
| `module-resource-management` | 3 | Resource management | scheduling + containers | planned | planned | planned | Planned | Open | Open | Planned | Planned | Planned | — |
| `module-pod-networking` | 4 | Pod networking | systems networking + Pods | planned | planned | planned | Planned | Open | Open | Planned | Planned | Planned | — |
| `module-services` | 4 | Services | labels + Pod networking | planned | planned | planned | Planned | Open | Open | Planned | Planned | Planned | — |
| `module-kubernetes-dns` | 4 | DNS in Kubernetes | Services + DNS | planned | planned | planned | Planned | Open | Open | Planned | Planned | Planned | — |
| `module-north-south-access` | 4 | North-south access | Services | planned | planned | planned | Planned | Open | Open | Planned | Planned | Planned | — |
| `module-network-policy` | 4 | NetworkPolicy | Pod networking + selectors | planned | planned | planned | Planned | Open | Open | Planned | Planned | Planned | — |

## Phase 0–1 artifact ledger

| Stable ID | Type | Source | Rendered route | Status | Technical/lab status | Completion gate / limitation |
|---|---|---|---|---|---|---|
| `phase-0` | phase | `content/phases/learning-career-orientation.json` | `curriculum/phases/learning-career-orientation/` | Content complete | Reviewed | learning loop + role/evidence plan |
| `phase-1` | phase | `content/phases/systems-foundations.json` | `curriculum/phases/systems-foundations/` | Content complete | Mixed | systems casebook; unexecuted labs visible |
| `lab-build-learning-evidence-plan` | design lab | `content/labs/build-learning-evidence-plan.json` | `labs/build-learning-evidence-plan/` | Published-ready | Walkthrough | reviewed private/public evidence plan |
| `lab-inspect-process-service-boundary` | guided lab | `content/labs/inspect-process-service-boundary.json` | `labs/inspect-process-service-boundary/` | Content complete | Unexecuted | needs disposable systemd VM |
| `lab-trace-local-network-request` | guided lab | `content/labs/trace-local-network-request.json` | `labs/trace-local-network-request/` | Lab validated | macOS 26.5.2 arm64 | five evidence boundaries + cleanup |
| `lab-recover-missing-listener` | failure lab | `content/labs/recover-missing-listener.json` | `labs/recover-missing-listener/` | Lab validated | refusal/recovery executed | reasoning + update + cleanup |
| `lab-inspect-tls-identity` | guided lab | `content/labs/inspect-tls-identity.json` | `labs/inspect-tls-identity/` | Content complete | Unexecuted | public cert only; tool/network variation |
| `lab-observe-container-process-boundary` | guided lab | `content/labs/observe-container-process-boundary.json` | `labs/observe-container-process-boundary/` | Content complete | Unexecuted | local runtime unavailable |
| `troubleshooting-systems-first-response` | troubleshooting | `content/troubleshooting/systems-first-response.json` | `troubleshooting/systems-first-response/` | Content complete | Reviewed | unfamiliar layered scenario |
| `interview-explain-learning-path` | interview | `content/interviews/explain-learning-path.json` | `interviews/explain-learning-path/` | Content complete | Rubric reviewed | concrete bounded learning answer |
| `interview-explain-systems-foundations` | interview | `content/interviews/explain-systems-foundations.json` | `interviews/explain-systems-foundations/` | Content complete | Rubric reviewed | three symptom variants |
| `evidence-learning-career-plan` | evidence | `content/portfolio/learning-career-plan.json` | `portfolio/learning-career-capability-plan/` | Content complete | Credibility/redaction reviewed | role-capability-evidence map |
| `evidence-systems-foundations-casebook` | evidence | `content/portfolio/systems-foundations-casebook.json` | `portfolio/systems-foundations-casebook/` | Content complete | Mixed execution | executed/unexecuted status per chapter |

Visuals completed: `learning-evidence-cycle.svg`, `career-capability-map.svg`, `process-execution-context.svg`, `service-lifecycle.svg`, `local-request-path.svg`, `dns-lookup-path.svg`, `tls-trust-chain.svg`, and `container-process-boundary.svg`. All have embedded titles/descriptions and adjacent lesson descriptions.

Vocabulary introduced/reinforced in this batch: symptom, evidence, verification, scope, process, service, daemon, port, socket, listener, reachability, resolution, route, timeout, connection refusal, certificate authority, identity, authentication, trust, runtime, and isolation. Each registry entry declares introduction and reinforcement locations; critical contrasts are tested in lessons and labs.

## Phase 2 artifact ledger

| Stable ID | Type | Status | Lab/technical status | Primary completion evidence |
|---|---|---|---|---|
| `lesson-desired-state-reconciliation` | lesson | Content complete | v1.36 docs reviewed; lab open | source/spec/status/behavior comparison |
| `lesson-pods-lifecycle-boundaries` | lesson | Content complete | v1.36 docs reviewed; lab open | phase/container/readiness/owner interpretation |
| `lesson-labels-selectors-association` | lesson | Content complete | v1.36 docs reviewed; lab open | predicted and observed selected sets |
| `lesson-namespaces-scope-not-security` | lesson | Content complete | v1.36 docs reviewed; lab open | wrong-scope diagnosis + isolation controls |
| `lab-apply-observe-pod-state` | guided lab | Content complete | Unexecuted | apply versus convergence receipt + cleanup |
| `lab-repair-selector-scope` | failure lab | Content complete | Unexecuted | scope/selector evidence + support update + cleanup |
| `troubleshooting-kubernetes-foundations` | troubleshooting | Content complete | Scenario reviewed | unfamiliar foundation failure method |
| `interview-explain-declarative-pods-scope` | interview | Content complete | Rubric reviewed | normal path + randomized failure |
| `evidence-kubernetes-foundations-record` | evidence | Content complete | Publication waits for learner execution | four-boundary record and validation matrix |

Phase 2 visuals: `reconciliation-loop.svg`, `pod-lifecycle.svg`, `labels-selectors.svg`, and `namespace-scope.svg`. Vocabulary introduced/reinforced: desired state, observed state, reconciliation, controller, Pod phase, container state, label, selector, namespace, scope, assignment, and verification.
