# Phase 2 audit and rebuild plan

Status: private working audit. Findings drove every change in this pass.

## What Phase 2 is supposed to do

Phase 2 takes the operating-system mental model from Phase 1 and applies it to a Kubernetes cluster. The learner should be able to look at kubectl output and read it as a responsibility map: the API server records intent, the scheduler picks a node, the kubelet on that node reconciles the Pod, the container runtime creates the containers. Declarative intent, observed state, controller reconciliation, Pod lifecycle, label selection, and namespace scope are the foundations for every later Kubernetes lesson.

The learner finishes a lesson knowing the controller responsible for what they are looking at, the evidence that proves which stage completed, and the next safe observation to take.

## Problems found

### 1. No kubectl prerequisite

The first lab, `lab-observe-scheduling-handoff`, opens with `kubectl config current-context` and `kubectl get namespace clusterwise-handoff`. The learner has never used kubectl. They do not know what a context is, what a namespace is, what `kubectl get` returns, or how to read `-o jsonpath`. The Phase 1 systems-foundation lessons walked through `uname`, `ps`, `lsof`, `ss`, and `curl` with output blocks. The Phase 2 lessons walk through `kubectl` without that scaffolding.

### 2. Compressed prose, thin boxes

Each Phase 2 lesson averages 11 blocks, with the same rhythm: brain_check, wrong_turn, diagram, component_conversation, contrast_desk, evidence_desk, say_it_precisely, production_reality, interview_loop, completion_gate. The reader can predict what comes next. Some lessons are 24 lines in the source file; that is not enough room to teach a mechanism the learner has not seen.

### 3. Commands without output

Output blocks are mostly absent from lessons. The labs dump representative output but do not explain how to read each field. The learner runs `kubectl get pod ... -o wide` and sees a table but does not know what the columns prove.

### 4. Labs assume kubectl fluency

All four Phase 2 labs assume the learner can use kubectl context, namespace, -o jsonpath, -o custom-columns, kubectl describe, kubectl wait, and kubectl apply with manifests they have not yet read. The `repair-selector-scope` lab uses a deliberately broken `kubectl get pods -n clusterwise-team-a -n clusterwise-team-b` syntax to teach a kubectl quirk, but the lesson never explains -n or how the quirk actually behaves. The learner cannot predict.

### 5. Troubleshooting is a checklist

`troubleshooting-scheduled-not-running` and `troubleshooting-kubernetes-foundations` list symptoms, scope questions, hypotheses, mitigations, and remediations. They do not walk through an incident. There is no model investigation. A learner can read them and recognize the categories but cannot transfer the reasoning to a fresh incident.

### 6. Interview pages are rubrics

`interview-explain-scheduling-handoff` and `interview-explain-declarative-pods-scope` provide evaluation criteria and warning signs but no model answer. The learner has no example of what a strong answer sounds like and no example of what a weak answer sounds like and how to correct it.

### 7. Evidence pages are structural

`evidence-scheduling-handoff-record` and `evidence-kubernetes-foundations-record` describe what each artifact must contain and how it must be redacted. They do not show the learner a worked chapter or provide concrete per-chapter instructions.

### 8. Module pages are summary-style

Each module page repeats the same fields in the same order. The summary duplicates the phase summary. A learner landing on the pods module page does not know what concrete next step they should take.

### 9. Effort estimates are partially inflated

`module-declarative-kubernetes` says 3–4 hours; the lesson is 65–85 minutes and the lab is 40–60 minutes, neither of which was executed. `module-pods` says 4–5 hours for a 75–95 minute lesson and one unexecuted lab.

### 10. The "scheduled but not running" lab reveals the answer in the title

The lab's title tells the learner that the Pod is scheduled and not running. The scenario statement confirms it. The instruction to "investigate from symptoms before opening the manifest" is undermined by the manifest path. A learner who follows the lab properly still gets the answer delivered in the section headings.

### 11. Misplaced references to Phase 1 vocabulary

Phase 2 lessons reference `term-evidence`, `term-verification`, `term-evidence-boundary` from Phase 1, but the lessons assume the Phase 1 vocabulary is still fresh. A learner who took a break between Phase 1 and Phase 2 has to re-anchor those terms.

## Curriculum sequence after this pass

### Phase 2 — Kubernetes foundations

1. Read `lesson-kubectl-first-steps` (new prerequisite). Learn context, namespace, kubectl get, kubectl describe, kubectl logs, and output formatting on the learner's own host or a disposable cluster.
2. Read `lesson-from-scheduled-to-running` and run `lab-observe-scheduling-handoff`. Trace a real Pod from creation through assignment and node-local startup.
3. Read `lesson-desired-state-reconciliation` and run `lab-apply-observe-pod-state`. Apply a reviewed manifest and observe the API state, status, conditions, events, and cleanup.
4. Read `lesson-pods-lifecycle-boundaries`. Read lifecycle fields on a fresh Pod, including a controller-owned Pod if available.
5. Read `lesson-labels-selectors-association` and run `lab-repair-selector-scope`. Diagnose an empty selector across namespace and label dimensions.
6. Read `lesson-namespaces-scope-not-security`. Diagnose wrong-scope NotFound and design the controls a namespace does and does not provide.
7. Read `troubleshooting-scheduled-not-running` and `troubleshooting-kubernetes-foundations` for the walked incidents.
8. Run `interview-explain-scheduling-handoff` and `interview-explain-declarative-pods-scope`. Produce `evidence-scheduling-handoff-record` and `evidence-kubernetes-foundations-record`.

### Why this order

kubectl must come before any cluster lesson because every later command depends on it. The scheduling handoff must come before declarative Kubernetes because the learner needs to see the responsibility boundary the controller crosses. Declarative reconciliation must come before Pods because the learner needs to know spec/status before they can interpret a Pod. Pods come before labels/selectors because labels are attached to Pods. Labels/selectors come before namespaces because the empty-selector lesson uses two namespaces. Troubleshooting and interview come last because they require the learner to have something to reason about.

## Changes planned

### New content

- `content/lessons/kubectl-first-steps.json` — prerequisite for all Phase 2 lessons.
- `content/labs/kubectl-first-steps.json` — first Phase 2 lab.

### Rewritten content

- All five existing Phase 2 lessons.
- All four existing Phase 2 labs.
- Both Phase 2 troubleshooting pages.
- Both Phase 2 interview pages.
- Both Phase 2 evidence pages.
- The phase overview and all five module pages.

### Removed

- The `required_patterns` mandate that forces every lesson to use the same set of boxes. Lessons now declare only the patterns they use.
- The "wrong turn" and "component_conversation" patterns where they were decorative rather than teaching.

### Tightened

- Effort estimates.
- Lab titles that revealed the seeded answer.

## Quality rubric targets

Every rebuilt sequence will score 4 or 5 on the rubric from the Phase 1 handback.