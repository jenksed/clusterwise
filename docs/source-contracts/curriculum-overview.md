Curriculum

Clusterwise Curriculum Plan
The curriculum should be reviewable at three levels:
1. Curriculum phase: the broad learning journey.
2. Module: a coherent capability area.
3. Lesson or lab: the individual unit learners complete.
For the first planning pass, this table stays at the module level. That makes it detailed enough to evaluate scope without burying us in hundreds of lessons too early.
Curriculum-wide learning loop
Every major concept should move through the same progression:
Stage	Learner activity
Encounter	See the concept in a visual, story, or practical situation
Understand	Build a plain-language mental model
Observe	Inspect it in a real system
Apply	Use or configure it
Break	Encounter a realistic failure
Investigate	Gather evidence and test hypotheses
Communicate	Explain the finding professionally
Prove	Save an artifact demonstrating the capability
Revisit	Encounter the concept later in a deeper context
Master curriculum table
Phase	Module	Core concepts	Primary labs	Professional language	Portfolio evidence	Completion gate
0	Learning Clusterwise	Active recall, prediction, evidence, lab journals, safe experimentation	Set up lab notebook; evaluate an AI-generated command; identify unsafe advice	Assumption, evidence, confidence, verification, constraint	Learning journal and evidence policy	Learner can explain how they will verify commands and protect credentials
0	Career orientation	Kubernetes roles, support, platform, cloud, SRE, application operations	Compare three Kubernetes job descriptions; map responsibilities to skills	Ownership, responsibility, escalation path, shared responsibility	Initial role target and skill-gap map	Learner selects a primary and secondary career path
1	Computer systems foundations	Processes, memory, files, users, permissions, environment variables	Inspect processes; trace a parent-child relationship; diagnose a permission failure	Process, daemon, privilege, ownership, execution context	Linux inspection notes	Learner can identify who runs a process and what resources it uses
1	Linux services	systemd, units, service lifecycle, logs, signals	Create a service; break it; inspect systemctl and journalctl; recover it	Service, unit, dependency, exit code, restart policy, degraded state	Failed-service incident report	Learner diagnoses a failed service without being given the correction
1	Networking foundations	IP, subnet, CIDR, ports, sockets, routes, gateways, NAT	Identify listening processes; test reachability; add a route; diagnose a blocked port	Reachability, bind address, listening socket, timeout, refusal, route	Annotated network map	Learner distinguishes DNS, routing, firewall, and application failures
1	DNS and service discovery	Name resolution, records, resolvers, search domains, caching	Trace a DNS lookup; create a bad record; compare name and IP connectivity	Resolution, authoritative server, resolver, record, cache	DNS troubleshooting worksheet	Learner explains why “the network is down” is insufficient
1	TLS and PKI	Keys, certificates, CAs, SANs, trust chains, client identity, mTLS	Inspect certificates; create a local CA; issue a certificate; trigger a SAN failure	Identity, trust, certificate chain, authentication, rotation, expiration	PKI diagram and certificate investigation	Learner can explain what a certificate proves and what it does not
1	Containers beneath Kubernetes	Images, layers, registries, OCI, runtimes, namespaces, cgroups	Build an image; inspect layers; limit resources; compare host and container processes	Runtime, isolation, image, artifact, registry, resource boundary	Container internals report	Learner can explain why a container is still a process
2	First cluster	Cluster, control plane, nodes, kubectl, API resources	Create a local cluster; inspect system components; query the API	Cluster, control plane, worker, API object, resource	First-cluster architecture diagram	Learner identifies where major components run
2	Declarative Kubernetes	YAML, manifests, desired state, reconciliation, controllers	Create resources imperatively and declaratively; modify desired state; observe reconciliation	Declarative, imperative, desired state, observed state, reconciliation	Before-and-after state record	Learner explains reconciliation without saying Kubernetes “just restarts things”
2	Pods	Pod lifecycle, phases, containers, init containers, restart behavior	Create Pods; inspect status; run multiple containers; break startup	Pod, phase, condition, lifecycle, initialization, termination	Pod lifecycle diagram	Learner explains why Kubernetes schedules Pods, not standalone containers
2	Labels and selectors	Metadata, labels, selectors, annotations	Label resources; query selections; intentionally create selector mismatches	Metadata, selector, association, discovery, scope	Selector investigation	Learner diagnoses why two resources do not associate
2	Namespaces and boundaries	Namespaces, naming, scoping, organization, isolation limits	Separate environments; test namespaced and cluster-scoped resources	Scope, boundary, tenancy, organizational isolation	Namespace design note	Learner explains why a namespace is not a complete security boundary
3	ReplicaSets and Deployments	Replicas, controllers, rollouts, revisions, update strategies	Scale a workload; perform a rollout; create a bad release; roll back	Replica, rollout, rollback, revision, availability, regression	Deployment failure case study	Learner restores a failed rollout and verifies recovery
3	Workload health	Readiness, liveness, startup probes, graceful termination	Break each probe; create slow startup; observe endpoint removal	Ready, healthy, available, degraded, false positive	Probe comparison report	Learner distinguishes readiness from liveness precisely
3	Jobs and scheduled work	Jobs, CronJobs, completion, retries, backoff, idempotency	Run batch work; force failure; inspect retries; prevent duplicate side effects	Idempotency, retry, backoff, completion, schedule, concurrency	Failed-job investigation	Learner explains when retrying is unsafe
3	Stateful and node-scoped workloads	StatefulSets, DaemonSets, identity, ordering, node-local agents	Run a stateful workload; deploy a DaemonSet; compare behavior with Deployments	Stable identity, ordering, stateful, stateless, node-local	Workload selection guide	Learner chooses an appropriate workload controller and defends the decision
3	Scheduling	Scheduler, requests, constraints, affinity, anti-affinity, taints, tolerations	Force a Pending Pod; constrain placement; tolerate a taint	Placement, eligibility, constraint, capacity, contention, failure domain	Scheduling decision record	Learner determines why a Pod was not scheduled
3	Resource management	CPU, memory, requests, limits, QoS, throttling, OOM, eviction	Trigger CPU throttling; cause an OOM kill; observe eviction behavior	Saturation, throttling, contention, limit, request, eviction	Resource incident report	Learner distinguishes an application crash from an OOM termination
4	Pod networking	Network namespaces, veth, Pod IPs, CNI, cross-node routing	Trace Pod-to-Pod traffic; inspect interfaces; break CNI configuration	East-west traffic, overlay, underlay, route, network namespace	Pod traffic diagram	Learner traces traffic across nodes at a conceptual level
4	Services	ClusterIP, selectors, EndpointSlices, kube-proxy	Create services; inspect endpoints; break selectors; trace a request	Service discovery, virtual IP, endpoint, backend, proxy	Service-without-endpoints case study	Learner diagnoses a Service that has no usable backends
4	DNS in Kubernetes	CoreDNS, service names, namespaces, search paths	Resolve services; break DNS; distinguish DNS from Service failure	Cluster DNS, search domain, resolution path, dependency	DNS incident communication	Learner scopes whether failure is DNS, Service, or application related
4	North-south access	NodePort, LoadBalancer, Ingress, Gateway API	Expose an application through multiple methods; diagnose routing errors	North-south traffic, ingress, gateway, listener, route, termination	External traffic comparison	Learner explains the difference between Service and ingress routing
4	Network policy	Ingress and egress rules, default deny, policy selection	Apply default deny; selectively permit traffic; diagnose blocked connections	Allowlist, deny, enforcement, segmentation, least privilege	Network policy design	Learner identifies source, destination, direction, and policy scope
5	Application configuration	ConfigMaps, environment variables, mounted files, configuration changes	Inject configuration; update it; observe restart and refresh behavior	Configuration, runtime configuration, drift, reload, restart	Configuration strategy note	Learner explains how configuration reaches a workload
5	Secrets	Secret objects, exposure risks, mounting, rotation, external management	Use Secrets safely; rotate one; inspect accidental exposure paths	Secret, credential, sensitive data, rotation, exposure, redaction	Sanitized secret-handling checklist	Learner demonstrates that Base64 is not encryption
5	Identity and service accounts	Service accounts, tokens, workload identity	Inspect workload credentials; use a dedicated service account	Principal, identity, credential, token, workload identity	Identity-flow diagram	Learner identifies which identity makes an API request
5	RBAC	Roles, ClusterRoles, bindings, verbs, resources, least privilege	Create a denial; inspect permissions; grant minimal access	Authentication, authorization, permission, scope, least privilege	RBAC troubleshooting case	Learner distinguishes unauthenticated from unauthorized
5	Admission and workload security	Admission, policy, security contexts, Pod Security, non-root execution	Reject unsafe workloads; reduce privileges; inspect security context	Admission, policy, privilege escalation, enforcement, exception	Security review	Learner explains where admission occurs in an API request
5	Supply-chain fundamentals	Image provenance, tags, digests, scanning, signing concepts	Compare mutable tags and digests; inspect image metadata	Provenance, integrity, artifact, vulnerability, immutable reference	Image-risk assessment	Learner explains why latest is operationally weak
6	Storage fundamentals	Volumes, persistence, lifecycle, node-local versus network storage	Mount ephemeral volumes; observe lifecycle differences	Ephemeral, persistent, durability, attachment, mount	Storage lifecycle diagram	Learner predicts what data survives Pod recreation
6	Persistent volumes	PVs, PVCs, StorageClasses, provisioning, binding	Provision storage; diagnose Pending PVC; inspect binding	Provisioning, claim, capacity, access mode, binding	PVC incident report	Learner diagnoses why a claim has not bound
6	Stateful operations	Stateful applications, identity, backups, recovery, consistency	Run a database; restart it; back up and restore data	Recovery, restore, consistency, data loss, recovery point	Backup and restore evidence	Learner restores data and verifies application-level correctness
6	CSI and production storage	CSI roles, snapshots, expansion, topology	Inspect a CSI-based setup; expand storage; discuss topology constraints	Driver, attachment, topology, snapshot, expansion	Storage production translation	Learner explains what Kubernetes delegates to CSI
7	Hard Way readiness	Machine inventory, SSH, networking, architecture, prerequisites	Build readiness checker; verify four-machine environment	Inventory, prerequisite, dependency, compatibility, architecture	Readiness report	All machines pass connectivity and dependency checks
7	UTM and Debian lab environment	Apple Silicon, ARM64, UTM, Debian, VM networking	Create jumpbox, server, node-0, node-1; clone and configure VMs	Host, guest, hypervisor, architecture, interface, address allocation	Four-machine lab diagram	Learner can reach every machine and explain the topology
7	Jumpbox	Tool acquisition, architecture-specific binaries, checksums	Configure jumpbox; validate downloads and architecture	Artifact, checksum, architecture, integrity, toolchain	Jumpbox verification receipt	Learner proves binaries match architecture and expected integrity
7	Compute provisioning	Hostnames, addresses, SSH, machine configuration	Provision hosts according to KTH requirements	Provisioning, bootstrap, inventory, dependency	Machine inventory	Learner explains each machine’s responsibility
7	Certificate authority	Kubernetes PKI identities and trust	Generate CA and component certificates; inspect subjects and SANs	Client identity, server identity, trust, mTLS, rotation	Kubernetes trust map	Learner maps each certificate to its consumer
7	Kubeconfigs	Clusters, users, contexts, credentials, endpoints	Generate and inspect kubeconfig files; introduce wrong endpoints	Context, credential, endpoint, configuration, identity	Kubeconfig relationship diagram	Learner determines which identity and server a kubeconfig uses
7	Data encryption	Encryption at rest, providers, key material	Configure encryption; verify stored Secret representation	Encryption at rest, key material, provider, plaintext, ciphertext	Encryption verification	Learner distinguishes API transport encryption from etcd encryption
7	etcd	Cluster state, consensus, quorum, snapshots	Bootstrap etcd; inspect health; break configuration; create snapshot	Consensus, quorum, member, leader, state store, snapshot	etcd operations note	Learner explains why one-member etcd is educational but not resilient
7	Control plane	API server, controller manager, scheduler, services	Bootstrap components; inspect logs, ports, certificates, health	Control loop, reconciliation, admission, availability, dependency	Control-plane architecture SVG	Learner traces a manifest from request to stored desired state
7	Workers	kubelet, runtime, CNI, kube-proxy, node registration	Bootstrap workers; diagnose registration and runtime failures	Node agent, runtime, registration, condition, capacity	Worker bootstrap report	Learner explains the boundary between scheduler, kubelet, and runtime
7	Cluster networking	Pod CIDRs, routes, node-to-node connectivity	Configure routes; verify cross-node Pod connectivity	CIDR, route propagation, reachability, cross-node traffic	Cluster route map	Learner traces a packet between Pods on different nodes
7	Smoke testing	Workloads, logs, execution, services, encryption verification	Complete upstream tests plus companion verification	Validation, acceptance criteria, baseline, healthy state	KTH completion report	Learner verifies the cluster using evidence rather than page completion
8	Events and first-response inspection	Events, status, conditions, descriptions, logs	Investigate common failures with native tools	Signal, event, condition, symptom, evidence	First-response runbook	Learner chooses useful first commands based on the symptom
8	Metrics	Resource metrics, time series, saturation, dashboards	Collect cluster and workload metrics; trigger resource pressure	Metric, dimension, cardinality, utilization, saturation	Operational dashboard	Learner identifies what a metric does and does not prove
8	Logging	Application, node, system, and control-plane logs	Correlate logs across components; identify missing context	Log level, timestamp, correlation, source, structured log	Multi-source investigation	Learner builds a timeline from multiple log sources
8	Tracing and request flow	Distributed tracing, spans, context propagation	Trace a request through a small multi-service application	Trace, span, propagation, latency, dependency	Request-flow diagram	Learner distinguishes logs, metrics, and traces
8	Alerting and SLO foundations	Alerts, SLIs, SLOs, error budgets, noise	Create an alert; tune a noisy condition; draft an SLO	Indicator, objective, threshold, error budget, alert fatigue	SLO and alert review	Learner explains why every error should not page someone
9	Troubleshooting method	Observation, scope, impact, hypotheses, safe tests, verification	Complete structured unknown-failure exercises	Symptom, scope, impact, hypothesis, mitigation, remediation	Investigation worksheet	Learner follows the process without jumping directly to changes
9	Workload failures	Pending, CrashLoopBackOff, ImagePullBackOff, probe failures	Diagnose a rotating set of workload incidents	Failure mode, restart, backoff, dependency, regression	Workload incident bundle	Learner resolves failures and explains why the correction worked
9	Node failures	NotReady, pressure, kubelet, runtime, filesystem issues	Diagnose unhealthy nodes and isolate impact	Node condition, capacity, pressure, cordon, drain, isolation	Node incident report	Learner restores or safely removes a failed node
9	Networking failures	DNS, CNI, policy, routing, selectors, ports	Investigate unknown connectivity failures	Timeout, refusal, resolution, reachability, packet loss, policy	Network incident bundle	Learner narrows the failing layer before modifying configuration
9	Security and access failures	Authentication, RBAC, certificates, expired tokens	Diagnose denials and trust failures	Unauthorized, forbidden, principal, permission, expiration	Access failure case study	Learner precisely distinguishes identity and permission problems
9	Storage failures	Mount errors, Pending PVCs, capacity, topology	Diagnose unavailable or misconfigured storage	Attachment, mount, binding, capacity, topology	Storage incident bundle	Learner protects data while investigating
9	Incident communication	Initial updates, escalation, handoff, resolution, postmortem	Write updates during timed scenarios	Severity, impact, scope, mitigation, ETA confidence, owner	Full incident communication packet	Another person can continue the investigation using the handoff
10	Managed Kubernetes	EKS, GKE, AKS concepts, shared responsibility	Compare KTH components to managed offerings	Managed service, abstraction, responsibility, provider boundary	Managed versus self-managed matrix	Learner identifies what the provider manages and what the customer still owns
10	High availability	Replication, failure domains, etcd quorum, load balancing	Redesign the KTH cluster for HA; simulate component loss conceptually	Redundancy, resilience, fault tolerance, failover, quorum	HA architecture proposal	Learner explains how the design removes single points of failure
10	Cluster lifecycle	Upgrades, version skew, draining, replacement, rollback	Upgrade a lab cluster; replace a node	Lifecycle, compatibility, version skew, maintenance window	Upgrade plan and receipts	Learner completes an upgrade with rollback criteria
10	Backup and disaster recovery	etcd backup, state recovery, RPO, RTO	Restore cluster state in a controlled lab	Recovery point, recovery time, disaster recovery, validation	Recovery exercise report	Learner restores service and verifies state consistency
10	Infrastructure as code	Repeatability, provisioning, configuration, drift	Represent lab infrastructure as code; compare against manual setup	Idempotency, drift, declarative infrastructure, state	IaC repository section	Learner explains what automation preserves and what it hides
10	GitOps and delivery	Desired state repositories, reconciliation, promotion, rollback	Deploy through GitOps; introduce and revert a bad change	Promotion, reconciliation, source of truth, drift, rollback	GitOps workflow proof	Learner traces a Git change to cluster state
10	Multi-tenancy	Namespaces, quotas, RBAC, policy, noisy neighbors	Design tenant boundaries and test resource controls	Tenant, isolation, quota, boundary, blast radius	Multi-tenant cluster proposal	Learner identifies where namespace-based isolation is insufficient
10	Capacity and cost	Requests, utilization, scaling, scheduling efficiency	Analyze an intentionally wasteful cluster	Capacity, headroom, utilization, efficiency, rightsizing	Capacity review	Learner proposes improvements without sacrificing reliability
11	Support engineering communication	Ticket intake, reproduction, evidence, escalation	Work simulated customer tickets	Reproduction, environment, known issue, workaround, escalation	Support ticket portfolio	Learner writes a technically useful escalation
11	Platform engineering communication	Design reviews, risks, tradeoffs, operational readiness	Review a proposed cluster change	Tradeoff, constraint, dependency, risk, reversibility	Design review memo	Learner communicates disagreement with evidence
11	Customer-facing communication	Impact, expectations, clarity, uncertainty	Translate technical findings into customer updates	Customer impact, confidence, next action, expectation	Customer communication examples	Learner is clear without overclaiming
11	Technical interviewing	Concept questions, troubleshooting prompts, experience stories	Explain systems aloud; complete mock troubleshooting interviews	Precision, tradeoff, assumption, verification, outcome	Interview answer bank	Learner answers from direct experience rather than memorized definitions
11	Vocabulary mastery	Contrast pairs, contextual usage, spaced repetition	Correct imprecise statements; use terms during incidents	All curriculum vocabulary	Personal terminology map	Learner uses critical terms correctly in unfamiliar scenarios
12	Capstone application	Multi-service app, API, worker, database, cache, ingress, storage	Deploy and establish a healthy baseline	Architecture, dependency, workload, data flow, operational readiness	Architecture package	Learner presents the system and identifies critical dependencies
12	Capstone operations	Monitoring, alerts, runbooks, backup, access controls	Add production-minded operational capabilities	Baseline, SLI, alert, runbook, recovery, least privilege	Operations package	System meets defined readiness criteria
12	Capstone incidents	Unknown seeded failures across Kubernetes layers	Investigate several unannounced incidents	Scope, impact, hypothesis, mitigation, remediation, prevention	Incident portfolio	Learner resolves incidents without solution walkthroughs
12	Capstone presentation	Architecture defense, incident walkthrough, tradeoffs	Simulated technical interview and project presentation	Decision, tradeoff, evidence, limitation, next improvement	Recorded or written presentation	Learner defends decisions and acknowledges limitations accurately
12	Career portfolio	GitHub case study, résumé bullets, STAR stories, skill evidence	Sanitize artifacts; publish final case study	Outcome, contribution, capability, verification	Public portfolio package	Portfolio proves work without exposing credentials or fabricated claims
The language curriculum
Professional vocabulary should run alongside the technical curriculum instead of living in a glossary.
Vocabulary families
Family	Examples	Where reinforced
System structure	Component, dependency, boundary, interface, control plane, data plane	Architecture diagrams and component explanations
State and behavior	Desired state, observed state, reconciliation, lifecycle, condition	Workload and controller labs
Troubleshooting	Symptom, signal, scope, evidence, hypothesis, correlation	Every failure lab
Incident response	Impact, severity, mitigation, remediation, escalation, handoff	Incident simulations
Reliability	Availability, reliability, resilience, redundancy, fault tolerance	Production and HA modules
Security	Identity, authentication, authorization, admission, least privilege	PKI, RBAC, and security labs
Networking	Reachability, resolution, route, endpoint, ingress, egress	Networking labs
Change management	Rollout, rollback, regression, compatibility, drift, reversibility	Deployment and lifecycle labs
Observability	Metric, log, trace, event, telemetry, cardinality, saturation	Observability modules
Professional reasoning	Assumption, constraint, tradeoff, risk, confidence, unknown	Design reviews and interviews
Critical contrast pairs
Clusterwise should repeatedly test distinctions that working professionals are expected to understand:
Pair	Distinction
Authentication / authorization	Who is making the request / what they may do
Readiness / liveness	Whether traffic should be sent / whether the container should be restarted
Availability / reliability	Whether service is accessible / whether it behaves dependably over time
Redundancy / resilience	Duplicate capacity / ability to tolerate and recover from failure
Symptom / root cause	Observed behavior / underlying reason
Mitigation / remediation	Reduce immediate impact / correct the underlying issue
Metric / log / trace	Measurement / event record / request path
Request / limit	Scheduling guarantee / enforced ceiling
Rollout / rollback	Introduce a change / return to an earlier state
Node / host / instance	Kubernetes worker identity / operating system machine / provisioned compute resource
Service / application	Kubernetes network abstraction / software providing behavior
Backup / high availability	Restore after loss / continue through failure
Idempotency / retry	Repetition safety / repeated attempt
Declarative / imperative	State what should exist / issue a direct action
Incident / problem	Active disruption / underlying recurring condition
Lab classification
Not every lab should be the same type.
Lab type	Purpose	Example
Guided build	Introduce a new capability safely	Create a Deployment
Prediction lab	Force the learner to reason before running commands	Predict what deleting a managed Pod will do
Inspection lab	Develop evidence-gathering habits	Trace a Service to its EndpointSlices
Contrast lab	Separate commonly confused concepts	Readiness versus liveness
Failure lab	Diagnose a known class of problem	Broken Service selector
Blind incident	Diagnose an unknown seeded issue	Application unavailable from outside cluster
Communication lab	Convert findings into professional language	Write an escalation
Design lab	Evaluate tradeoffs without one perfect answer	Redesign the KTH control plane for HA
Recovery lab	Restore state or service safely	Restore etcd from a snapshot
Portfolio lab	Produce reusable proof of skill	Publish a sanitized incident case study
Review fields for every module
When we break the curriculum into individual work packets, each module should carry the same review metadata:
Field	Review question
Outcome	What can the learner do afterward?
Prerequisites	What must already be understood?
Concepts introduced	What is genuinely new?
Concepts reinforced	What deliberately returns?
Vocabulary introduced	What professional language is added?
Common misconception	What wrong mental model are we correcting?
Visual requirement	What SVG, animation, or diagram is required?
Guided exercise	What does the learner build?
Failure exercise	What breaks?
Communication exercise	What must the learner explain or write?
Interview connection	What hiring question does this prepare them for?
Production translation	How does this appear in a real environment?
Evidence artifact	What proves the work occurred?
Completion gate	What observable result permits progression?
Safety notes	What credentials, destructive commands, or risks need warnings?
Estimated effort	How large is the module?
Status	Proposed, accepted, drafting, implemented, validated
Suggested release slices
Building the entire table at once would create a huge curriculum with no validated learning experience. Clusterwise should grow through coherent releases.
Release	Scope	Purpose
v0.1	Learning model, Linux essentials, networking, PKI, UTM setup, KTH jumpbox	Prove the visual teaching and lab framework
v0.2	Complete KTH companion	Deliver the original core promise
v0.3	Kubernetes foundations and workloads	Make the project useful before KTH
v0.4	Networking, configuration, security, storage	Cover daily Kubernetes fundamentals
v0.5	Observability and structured troubleshooting	Shift from cluster user to operator
v0.6	Production Kubernetes and managed services	Translate lab knowledge into workplace knowledge
v0.7	Communication, interviews, and portfolio generation	Complete the job-readiness layer
v0.8	Full capstone and blind incident system	Produce defensible evidence of capability
v1.0	Validated curriculum, contributor system, accessibility, multiple environments	Stable open-source apprenticeship experience
Recommended first review boundary
The best place to begin detailed planning is not the entire curriculum. It is this vertical slice:
1. How Clusterwise teaches
2. Linux services and evidence collection
3. Networking fundamentals
4. TLS and PKI
5. UTM and Debian environment setup
6. KTH jumpbox
7. First blind failure
8. Professional communication exercise
9. Portfolio artifact
That slice tests nearly every important product promise:
* Visual teaching
* Technical preparation
* Hands-on construction
* KTH integration
* Vocabulary reinforcement
* Troubleshooting
* Communication
* Evidence
* Career value
Once that experience feels right, the rest of the curriculum can reuse the same instructional machinery rather than inventing a different format for every topic.
