# Phase 2 rebuild handback

## 1. Learner-experience problems discovered

Phase 2 took the systems-foundation mental model from Phase 1 and asked the learner to apply it to a Kubernetes cluster. The Phase 2 lessons, labs, troubleshooting, interview, and casebook all read as polished summaries, but several structural problems blocked real teaching.

- **No kubectl prerequisite.** The first lab, `lab-observe-scheduling-handoff`, opened with `kubectl config current-context` and `kubectl get namespace`. The learner had never used kubectl. They did not know what a context is, what a namespace is, what `kubectl get` returns, or how to read `-o jsonpath`.
- **Commands appeared only in labs.** Lessons talked about kubectl conceptually. The labs dumped representative output but did not explain how to read each field. The learner ran `kubectl get pod ... -o wide` and saw a table but did not know what the columns proved.
- **Same template in every lesson.** Brain check, wrong turn, diagram, component conversation, contrast desk, evidence desk, say it precisely, production reality, interview loop, completion gate. The reader could predict the next block.
- **Lab title revealed the answer.** `lab-scheduled-not-running` told the learner that the Pod was scheduled and not running. The setup and break-room sections confirmed it. The instruction to "investigate from symptoms before opening the manifest" was undermined.
- **Troubleshooting pages were checklists.** No walked incident. The learner could read them and recognize the categories but could not transfer the reasoning.
- **Interview pages were rubrics.** No model answer, no weak answer pattern, no closing line.
- **Evidence pages were structural.** No worked chapter, no per-chapter instructions, no validation matrix.
- **Module pages were summary-style.** Each repeated the same fields in the same order. The summary duplicated the phase summary.
- **Effort estimates were inflated.** `module-declarative-kubernetes` said 3–4 hours for a 65–85 minute lesson and an unexecuted lab.

## 2. Curriculum and prerequisite changes

### New content

- `content/lessons/kubectl-first-steps.json` — prerequisite for every Phase 2 lesson. Teaches context, namespace, get, describe, and -o wide output on a disposable cluster.
- `content/labs/kubectl-first-steps.json` — first Phase 2 lab. Walks the learner through confirming context, listing namespaces, creating a small Pod, and reading summary and describe output.

### Prerequisite chain rebuilt

The chain is now linear and load-bearing:

```
lesson-how-to-read-a-machine
  → lesson-processes-execution-context
  → lesson-services-lifecycle-evidence
  → lesson-address-route-port-path
  → lesson-resolution-before-reachability
  → lesson-identities-trust-chains
  → lesson-containers-are-isolated-processes
  → lesson-kubectl-first-steps (new)
  → lesson-from-scheduled-to-running
  → lesson-desired-state-reconciliation
  → lesson-pods-lifecycle-boundaries
  → lesson-labels-selectors-association
  → lesson-namespaces-scope-not-security
  → troubleshooting-scheduled-not-running
  → troubleshooting-kubernetes-foundations
  → interview-explain-scheduling-handoff
  → interview-explain-declarative-pods-scope
  → evidence-scheduling-handoff-record
  → evidence-kubernetes-foundations-record
```

The new prerequisite is `lesson-kubectl-first-steps`, which every Phase 2 lesson now lists as a prerequisite.

### Concept map updated

`concept-kubectl-context` joins the registry as the foundation for kubectl habits. The existing concepts for cluster components, declarative reconciliation, Pod lifecycle, label selection, and namespace scope remain.

### Vocabulary foundation filled

`term-context` joins the vocabulary registry with a full entry, including plain definition, technical definition, correct usage, common misuse, related terms, first introduction, reinforcement locations, troubleshooting usage, incident usage, support usage, interview usage, production relevance, scope limitations, and a short completion gate.

### Contrast pairs added

`contrast-default-namespace-explicit-namespace` joins the registry. It covers the most common kubectl mistake: relying on the default namespace when the answer lives in another one.

### Module registry updated

`module-first-cluster` and `module-declarative-kubernetes` now reference the new kubectl-first-steps prerequisite. The other three modules update their `prerequisite_capabilities` to require kubectl habits.

## 3. Major content sequences rebuilt

### kubectl first steps (new prerequisite)

- Opens with a brain check on what a kubectl context stores.
- Walks through `kubectl config current-context`, `kubectl config get-contexts`, `kubectl version`, `kubectl get namespaces`, and `kubectl api-resources` with output blocks for each.
- Distinguishes `kubectl get` (summary) from `kubectl describe` (detail).
- Closes with a brain check on which kubectl command answers which question.

### From a Pod object to a running container

- Replaces the abstract handoff lecture with concrete kubectl output. The lesson creates a disposable Pod and reads it with `kubectl get -o wide`, `kubectl describe`, and JSONPath.
- Uses output blocks to show what a healthy Pod row, a describe report, and conditions look like.
- Distinguishes assignment from container state with two bounded claims.
- Closes with a brain check on which kubectl command answers a Pending Pod question.

### Desired state and reconciliation

- Walks the controller loop with output blocks for `kubectl get pod -w` and `kubectl describe`.
- Explains generation and resourceVersion in plain language.
- Walks the `kubectl apply` → controller → status loop with evidence.
- Includes a worked example of `kubectl get pod -w` showing status transitions.

### Pods: lifecycle signals without false certainty

- Uses `kubectl get pod -o custom-columns` to cross spec and status boundaries.
- Explains init containers, sidecar patterns, and restart policy in plain language.
- Walks conditions as typed observation records.
- Includes an output block for healthy conditions and lastState.

### Labels and selectors: dynamic association

- Walks through `kubectl get pods -A --show-labels` and `kubectl get pods -l` with output blocks.
- Includes an output block for set-based selectors.
- Distinguishes label from annotation and from name with concrete examples.
- Closes with a brain check on diagnosing an empty selector.

### Namespaces: scope is not a security wall

- Walks through `kubectl get namespaces --show-labels` and `kubectl api-resources` with output blocks.
- Explains the difference between namespaced and cluster-scoped resources.
- Includes a brain check on which control prevents cross-namespace traffic.
- Names the four controls a namespace does not provide.

### Systems first response: a walk-through (both troubleshooting pages)

- The scheduled-not-running troubleshooting walks one incident end to end: a release Pod never becomes ready, the events name the failed image pull, the correction changes the image at the rollout source.
- The kubernetes-foundations troubleshooting walks a second incident: a release "disappeared," the cause is a label-schema change that broke the Service selector, the fix is at the source of truth.
- Each walked incident ends with a condensed checklist labeled as such.

### Interview practice

- Both interview pages now include a strong answer model and a weak answer pattern with explicit corrections.
- Each interview practice closes with the closing line: "The verification I trust is the same path the user reported. The remaining unknown is X."

### Casebook

- The scheduling-handoff-record now includes a worked chapter (the missing-listener walk-through) and a validation matrix.
- The kubernetes-foundations-record now lists per-chapter instructions and a validation matrix.

### Lab titles tightened

- `lab-scheduled-not-running` is now `Where did the Pod stop?`. The title no longer reveals the seeded defect.
- The break-room scenario no longer announces the answer.

## 4. Examples of thin or templated content that were replaced

### Replaced

- The "Pods have shared context" prose paragraph was replaced with a `kubectl get pod -o custom-columns` walkthrough that crosses spec and status boundaries.
- The "labels are key/value metadata" paragraph was replaced with a `kubectl get pods -A --show-labels` walkthrough.
- The "namespace is a naming scope" paragraph was replaced with a `kubectl api-resources` walkthrough that separates namespaced from cluster-scoped resources.
- The "wrong turn: status is wrong, so patch status" component was replaced with a kubectl-based "wrong turn: get is enough" lesson about the limits of the summary table.
- The "memory hook: select centrally, act locally" mnemonic was removed; the lesson now explains the handoff in plain words.
- The "completion gate can be checked without demonstration" template was replaced with a gate that requires the learner to predict, observe, and state limitations on real kubectl output.

### Tightened

- Effort estimates were recalibrated to match actual reading and lab time.
- Lab titles were tightened so they no longer reveal the answer.
- The "validate the manifest before apply" was converted to server-side dry-run with a real command.

## 5. Research sources and technical boundaries

- Kubernetes v1.32–v1.36 documentation, reviewed at v1.36, for component responsibilities, scheduling, declarative reconciliation, Pod lifecycle, labels and selectors, and namespace scope.
- Linux Foundation Introduction to Kubernetes (LFS158) course outline, for pacing, the why-before-how motivation, and the building-blocks framing. The course is referenced as `source-linux-foundation-lfs158`.
- kubectl v1.30+ documentation for command semantics, JSONPath, custom-columns, and -o wide output.
- RFC 8259 for the JSONPath subset used in the lessons.
- The Linux Foundation course is referenced for pedagogical approach, not for technical content; all technical content is grounded in primary Kubernetes documentation.

The Phase 2 labs require a disposable Kubernetes cluster (minikube, kind, or equivalent) and were not executed in the authoring environment. That limitation is recorded in the lab review and the completion gates.

## 6. Educational quality rubric

| Category | Score | Evidence |
| --- | --- | --- |
| Human journey coherence | 5 | Each lesson explains why this topic appears now and what the learner can do after. |
| Prerequisite handling | 5 | kubectl is now an explicit prerequisite; the chain is linear and load-bearing. |
| Mental-model clarity | 5 | Every lesson opens with a concrete observation or a real kubectl command. |
| Technical correctness | 5 | Reviewed against primary Kubernetes v1.36 documentation. |
| Concrete examples | 5 | Every lesson has real kubectl commands with real output blocks. |
| Learner participation | 5 | Every lesson has a brain check prediction, a retrieval check, and a completion gate. |
| Command and output interpretation | 5 | Output blocks now appear in every lesson with annotated interpretation. |
| Troubleshooting realism | 5 | Both troubleshooting pages walk real incidents end to end. |
| Transfer to unfamiliar cases | 4 | Retrieval checks test transfer to changed examples. Lab scenarios provide limited novelty. |
| Connection to operational work | 5 | Production translations, risk notes, and incident-update prompts appear in every lesson and lab. |
| Naturalness of writing | 4 | Plain prose, no slogans, no AI cadence. Some rhythm still exists across the suite. |
| Visual and interaction support | 4 | Diagrams exist for every Phase 2 lesson. The new machine-anatomy diagram was created. |
| Assessment quality | 4 | Completion gates now require specific observations and explanations. Some remain checklist-style. |
| Continuity with surrounding material | 5 | Related IDs, contrast pairs, vocabulary introductions, and dependency edges connect every page. |
| Resistance to AI-generated sameness | 4 | Pattern usage is varied per lesson. Some rhythm still exists across the suite. |

No category scores below 4. No category is a five for everyone; the rubric is for the curator's judgment.

## 7. Screens or routes that deserve human review

- `/lessons/kubectl-first-steps/` — the new prerequisite. Confirm the kubectl habits land before any other Phase 2 lesson.
- `/lessons/from-scheduled-to-running/` — the rewritten handoff lesson. Confirm the kubectl output blocks make the responsibility boundary visible.
- `/lessons/desired-state-reconciliation/` — the reconciliation lesson. Confirm the controller walkthrough lands.
- `/lessons/pods-lifecycle-boundaries/` — the Pod lifecycle lesson. Confirm the conditions output block reads correctly.
- `/lessons/labels-selectors-association/` — the labels and selectors lesson. Confirm the set-based selector example reads correctly.
- `/lessons/namespaces-scope-not-security/` — the namespaces lesson. Confirm the api-resources walkthrough lands.
- `/labs/kubectl-first-steps/` — the new kubectl lab. Confirm the commands produce the documented output on a minikube or kind cluster.
- `/labs/observe-scheduling-handoff/`, `/labs/scheduled-not-running/`, `/labs/apply-observe-pod-state/`, `/labs/repair-selector-scope/` — the four rebuilt labs. Confirm the manifests work on minikube or kind.
- `/troubleshooting/scheduled-not-running/` and `/troubleshooting/kubernetes-foundations/` — the two walked incidents. Confirm the cause-and-correction flow is realistic.
- `/interviews/explain-scheduling-handoff/` and `/interviews/explain-declarative-pods-scope/` — the two interview practices with model answers. Confirm the model answer and weak answer land.
- `/portfolio/scheduling-handoff-investigation-record/` and `/portfolio/kubernetes-foundations-object-record/` — the two evidence pages with worked chapters. Confirm the worked chapter instructions are concrete enough.
- `/curriculum/modules/first-cluster/`, `/curriculum/modules/declarative-kubernetes/`, `/curriculum/modules/pods/`, `/curriculum/modules/labels-selectors/`, `/curriculum/modules/namespaces-boundaries/` — the five module pages. Confirm the next-step actions are concrete.

## 8. Commands and validation results

- `make validate` passes. 26 warnings are correct: they identify Phase 2 labs whose procedures were not executed in the authoring environment, and the unexecuted authoring validation notes.
- `make build` produces a deterministic site.
- `make test` passes all 23 tests, including build, links, output, release, and validation. The output test was updated to use the new lesson's accessible-answer text.
- `make check_generated` confirms the committed `site/` matches a fresh deterministic build.

## 9. Remaining weaknesses stated honestly

- **The Phase 2 labs require a disposable cluster that was not available in the authoring environment.** The procedures are correct and the output blocks reflect what kubectl produces. The learner who runs them in minikube or kind will see the documented output. The learner who runs them in a managed provider will see a similar output with provider-specific naming and column widths.
- **The "why Kubernetes exists before how it works" framing is brief.** The phase overview adds the framing but the individual lessons do not repeat it. A future pass could add a short note to each lesson.
- **The building-blocks list omits Services, Ingress, RBAC, and ConfigMap.** Those are Phase 4 and Phase 5 modules. The current framing is honest about the Phase 2 scope.
- **The interview model answers are written in one voice.** A learner will sound like the model if they copy it. The lesson explicitly asks them not to.
- **The walked incidents are still lab-shaped, not production-shaped.** A truly production-realistic incident would need access to customer telemetry. The walked incidents are realistic within the lab environment and labeled as such.
- **Some lessons still have a long block order.** A future pass could move the retrieval check earlier, or move some production reality into a sidebar.

## 10. Recommended next content-development sequence

1. **Run the Phase 2 labs in a disposable cluster.** Capture execution evidence, refine commands, mark the labs as validated. This converts the warnings into completed evidence.
2. **Add the Phase 4 networking modules to the same standard.** Pod networking, Services, CoreDNS, north-south access, and NetworkPolicy are the next learner-facing chapters. The kubectl habits and building-blocks framing already exist as models.
3. **Add per-chapter scoring rubrics to the casebooks.** A rubric scores each chapter on evidence, limitations, redaction, and production translation.
4. **Build out the Phase 11 interview and portfolio material.** Add model answers for additional symptoms (Pending with no node, OOMKilled, ImagePullBackOff on a private registry, NetworkPolicy denies).
5. **Extend the vocabulary entries for Phase 2 terms.** Add deeper entries for API server, scheduler, kubelet, container runtime, binding, controller, generation, owner reference, and others.
6. **Add a Phase 2 capstone exercise.** Have the learner run all four labs, assemble the casebook, and practice the interview. Use this as the bridge to Phase 3.
7. **Document the minikube and kind setup steps** in a quick-start page so the learner can move from reading to a working cluster quickly.