# Curriculum coherence spine

`curriculum/path.json` is the executable order. This record explains why that order is safe for a learner and what each sequence must hand to the next author. Do not treat a capability name in metadata as evidence that the learner has learned it: the listed observation and transfer are the minimum proof boundary.

## The cumulative route

| Sequence | Learner enters with | New model and observable behavior | Transfer and exit | Why the next question follows |
| --- | --- | --- | --- | --- |
| 1. Learn through evidence | Curiosity, but possibly command-recognition habits | Separate prediction, observation, inference, and proof boundary in a small journal | State what one command proves and what it does not | Kubernetes gives many plausible-looking outputs; machine work needs a disciplined way to read them. |
| 2. Read a computer system | Evidence discipline | A machine has an identity, kernel, users, files, and active processes that must be located before a claim is made | Record a bounded system baseline | Kubernetes eventually runs work on machines, so the learner needs a real execution context. |
| 3. Inspect processes and services | Machine baseline | A process has an owner, parent, environment, files, ports, and lifecycle; a service supervises some of that lifecycle | Diagnose a local process or service without confusing a symptom for its owner | A listener and every Kubernetes component are processes whose behavior can be observed. |
| 4. Trace networking and identity | Process/listener evidence | A request crosses independent resolution, routing, listener, application, and trust boundaries | Localize a missing listener and explain a certificate's identity claim | Kubernetes reuses these boundaries; it does not turn a bad name or missing listener into one generic network problem. |
| 5. Explain containers from the host | Process and request-path model | A container is still a process, with a changed isolation and resource context rather than a new kind of machine | Compare a host and container process without losing the host-side evidence | Kubernetes schedules the execution unit that groups such processes. |
| 6. Read Kubernetes objects and responsibility | Container boundary and evidence discipline | API objects describe intent; scheduler binding, kubelet action, and runtime execution are different responsibilities | Fork an assigned Pod from an unassigned one and choose the responsible evidence surface | The learner can now read API state without mistaking it for the entire system. |
| 7. Reason about Pods and desired state | API responsibility and assignment | Desired state, observed state, Pod lifecycle, labels, and namespace scope form one object model | Explain a condition, selection mismatch, and scope error with object evidence | Controllers make the desired/observed loop visible over time. |
| 8. Operate controllers and workload lifecycle | Pod lifecycle, selection, and desired/observed state | Deployment to ReplicaSet to Pod ownership; readiness controls eligibility, while controller convergence and user success remain separate claims | Investigate a Field Notes rollout, correct source, and verify owner, endpoint, and request behavior | A controller's desired replicas still need a feasible node and enforceable resources. |
| 9. Investigate scheduling and resources | Controller objective, health signals, and Pod state | Filter versus score chooses a node from requests and constraints; kubelet/runtime enforcement and node pressure happen only after assignment | Explain a FailedScheduling census, then distinguish throttling, OOMKilled, and eviction | A running Pod with an address can now participate in the request path introduced on one machine. |
| 10. Trace service discovery and traffic | Request-path, Pod network, readiness, labels, and controller reasoning | Pod addressability, Service selection, EndpointSlice eligibility, DNS, edge routing, and policy are separate hops around the same Field Notes workload | Localize a failure with resolution, direct-IP, selection, and policy evidence; repair source and preserve a should-fail boundary | Configuration, data, and access decisions next change what a workload can read, persist, and request. |
| 11. Manage configuration and storage | Workload lifecycle and service path | Configuration and persistent data outlive or change independently of a Pod | Explain environment refresh, Secret exposure boundaries, PVC binding, and persistence through replacement | Identity and authorization decide which callers may read or change those objects. |
| 12. Enforce security and access | Object, traffic, configuration, and storage boundaries | An authenticated identity makes an API request; authorization, admission, runtime controls, and network policy evaluate distinct boundaries | Prove one narrow allow, preserve intended denials, and diagnose the decision stage | Evidence from all layers needs a coherent operational view. |
| 13. Observe and troubleshoot the whole system | All implemented mechanism models | Logs, events, conditions, EndpointSlices, status, and requests are witnesses with different proof limits | Build a timeline and test competing cross-layer hypotheses | Production change is safe only when its impact and rollback evidence can be observed. |
| 14. Operate production change | Observability and communication method | Baseline, risk, rollout, rollback, source repair, responsibility, and verification form one change contract | Apply, observe, verify, roll back when criteria require it, and hand off | The capstone asks for independent combination rather than another guided feature. |
| 15. Resolve and defend an integrated incident | Production-change and investigation method | A multi-layer incident is a sequence of bounded claims, not a hunt for one magic command | Localize an unfamiliar Service failure, correct source, preserve data and access boundaries, and defend the record | This is the cumulative proof of the required path. |

## Concept progression rules

- **Process → container → Pod → controller.** Never call a container or Pod an opaque mini-machine. A Pod groups processes; a controller expresses and reconciles desired Pod count through its owned objects.
- **Desired state → ownership → scheduling → readiness.** A Deployment does not place or run a Pod. The scheduler binds one; the kubelet and runtime execute it; readiness makes it eligible for ordinary Service traffic.
- **Local request → Pod network → Service → DNS → edge → policy.** Teach each hop as a distinct claim. A Service selects and publishes backends; it is not a listener process or the DNS system. A successful DNS response proves neither reachability nor application health.
- **Request → runtime enforcement → pressure.** Requests participate in scheduling fit. CPU limits can throttle; memory-limit OOM termination and node-pressure eviction require different evidence and source-level fixes.
- **Prediction → evidence → correction → verification.** Every later lab must reuse this method with less prescribed command order. Correction and verification remain distinct: a manifest change is not convergence, and convergence is not necessarily user-path success.

## Author checks before changing a canonical unit

1. Name the exact earlier capability the unit retrieves in its opening, then show it in a new condition rather than redefine it.
2. Make the learner predict an observable result before the command, diagram, or representative output reveals it.
3. State which object, process, event, condition, or request is evidence — and what it cannot prove.
4. Keep the Field Notes system when it makes the new boundary real; introduce another seed only when it teaches a distinct behavior more honestly.
5. Close with the capability the learner has gained and the causal problem that the next canonical sequence answers.

## Current honest boundary

Sequences 1–15 are published, but publication is not learner testing. The Field Notes controller, configuration/storage, access, observability, change, and capstone checkpoints form one cumulative system. Labs executed in the named Kind environment carry direct evidence; labs blocked after the approval service reached its usage limit remain technically reviewed and must not be presented as lab validated.
