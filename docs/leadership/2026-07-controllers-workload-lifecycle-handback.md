# Controllers and workload lifecycle handback

Date: 2026-07-10

## Summary

The canonical Phase 3 controller sequence is now a bounded six-step Field Notes journey: controller mental model, healthy workload plus controlled reconciliation, readiness and rollout interpretation, ambiguity-preserving failure recovery, an independent transfer challenge, and a dedicated proof gate.

The learner-facing method is reusable: establish impact and baseline; trace declared generation and controller ownership; choose evidence at the controller, revision, instance, eligibility, or behavior boundary; contain without confusing containment with correction; fix repository source; then verify generation, counts, conditions, ownership, EndpointSlices, and the actual Field Notes path separately.

The repository implementation is structurally complete and deterministic. It is not lab validated, learner tested, stable, or release-green in this environment because live cluster access and loopback binding were blocked.

## Baseline

- Repository root: `/Users/jenksed/Projects/clusterwise`.
- Branch: `main`, eight commits ahead of `origin/main`.
- Worktree: already dirty with the prior learning-system and request-path exemplar work; it was preserved and no history was rewritten.
- Recorded pre-pass results: `make validate` passed with 69 warnings; `make build` passed; `make test` passed 31 tests.
- Available tools: macOS 26.5.2 arm64, kubectl v1.32.2, Kustomize v5.5.0, kind v0.32.0, Podman v6.0.1, Docker CLI v28.2.2.
- Container runtime state: the existing Podman machine was started. The next escalated kind/Podman inspection was rejected because the environment account had reached its approval-usage limit, so no cluster was created or reused.

## Sequence design

1. `lesson-controllers-rollouts` — bridges process and request-path knowledge into declarations, reconciliation, owner references, replacement, revisions, and convergence.
2. `lab-observe-field-notes-reconciliation` — creates the named disposable cluster when permitted, builds/loads the local non-root image, proves healthy ownership and HTTP behavior, predicts a Pod deletion, and observes a distinct replacement UID under the same ReplicaSet.
3. `lesson-workload-health-signals` — follows readiness from kubelet probe to Pod Ready, EndpointSlice eligibility, Deployment availability, and independent user-path behavior; liveness stays subordinate.
4. `lab-rollout-probe-recovery` — begins with an incomplete release without naming the cause, requires a learner-chosen evidence branch, contains with rollback, corrects the repository readiness declaration, reapplies it, and verifies convergence.
5. `lab-controller-transfer-challenge` — changes the candidate to an unavailable local image so the learner must distinguish a waiting container from a running-but-not-ready one. The primary flow supplies targets, not the answer.
6. `evidence-controllers-workload-lifecycle-record` — gates publication on direct ownership, reconciliation, rollout, source correction, endpoint, HTTP, transfer, and cleanup evidence.

The jobs/completion lesson, StatefulSet/DaemonSet lesson, and workload-pattern lab moved to `optional_after_evidence`. `cap-choose-workload-controller` is now planned rather than falsely taught by this bounded slice. Scheduling now requires rollout investigation rather than controller-selection capability.

## Files changed

### Curriculum

- `curriculum/path.json`, `curriculum/capabilities.json`, and `curriculum/dependencies.json` define the six-step order, prerequisites, capabilities, proof, unlocks, and optional content.
- `curriculum/sources.json` adds current official ReplicaSet, garbage-collection, Deployment API, and kubectl rollout sources.
- `content/lessons/controllers-rollouts.json` and `content/lessons/workload-health-signals.json` are rebuilt around Field Notes.
- `content/modules/replicasets-deployments.json` and `content/modules/workload-health.json` map the rebuilt slice.
- `content/labs/observe-field-notes-reconciliation.json`, `content/labs/rollout-probe-recovery.json`, and `content/labs/controller-transfer-challenge.json` provide guided, failure, and transfer work.
- `content/portfolio/controllers-workload-lifecycle-record.json` is the dedicated proof gate.
- `static/svg/deployment-replicaset-revisions.svg` now includes the Field Notes container process and explicitly excludes request flow.

### Lab system

- `lab-system/k8s/base/` contains one reusable namespace, two-replica Field Notes API Deployment, dependency, Services, rolling-update bounds, probes, and local-image contract.
- `lab-system/k8s/scenarios/readiness-stall/`, `recovered/`, and `transfer-a/` contain small source overlays.
- `lab-system/k8s/scripts/` contains guarded cluster creation, image build/load, healthy apply, ownership trace, HTTP smoke, reconciliation observation, two failure arms, source recovery, convergence validation, and cleanup.
- `lab-system/README.md` and `docs/persistent-lab-system.md` document the checkpoint and honest execution boundary.

### Rendering and generated output

- No renderer source change was needed for this pass; the existing canonical-path renderer supplies sequence location and one dominant continuation.
- `site/` was regenerated deterministically, including all six routes, copied Kubernetes assets, search entries, indexes, and updated path pages.

### Tests and validation

- `scripts/lib/validation.py` enforces the exact controller-sequence order, final evidence gate, reusable asset set, and blocked-execution lifecycle boundary.
- `scripts/generate_learning_audit.py` records the rebuilt units accurately instead of classifying all Phase 3 material generically.
- `tests/test_controller_lab_assets.py` checks executable shell syntax, local Kustomize rendering, offline image policy, non-root contract, and distinct failure/recovery/transfer sources.
- `tests/test_validation.py` proves missing required steps, missing evidence gates, missing state recovery, and false lab validation fail.
- `tests/test_output.py` checks all six generated pages for sequence orientation and exactly one primary continuation.
- `tests/test_build.py` tracks the reusable base manifest path.

### Documentation

- `docs/maintainers/controller-transfer-challenge-answer.md` keeps the transfer solution outside the learner path.
- `docs/leadership/audit/2026-07-controllers-workload-lifecycle-quality-review.md` contains the 20-part score and limitations.
- This handback records implementation, validation, warning movement, and lifecycle status.

## Technical execution

### Completed in this environment

- Confirmed JSON validity for all rebuilt content and registries.
- Ran `sh -n` across all Kubernetes scripts.
- Rendered base, readiness-stall, recovered, and transfer Kustomizations with kubectl/Kustomize; each rendered 130 lines and retained `imagePullPolicy: Never`.
- Confirmed the readiness-stall source renders `/readyz-candidate`, recovered source renders `/readyz`, and transfer source renders `clusterwise/field-notes:unavailable`.
- Confirmed the Dockerfile remains `USER 10001:10001`.
- Ran focused validation, asset, and output suites: 30 tests passed.
- Ran the full suite: 38 tests passed and two local Field Notes HTTP tests failed before test logic at loopback bind with `PermissionError: [Errno 1] Operation not permitted`.

### Blocked supported path

The Podman machine started successfully. Before cluster creation/inspection could continue, the required escalated command was rejected because the environment had reached its approval-usage limit. The account response supplied a later availability time and explicitly prohibited a workaround. Consequently this pass did not create or verify the kind cluster, build/load the image through the runtime, apply the workload, capture the seeded failure, execute rollback/source recovery, validate live convergence, or run live cleanup.

No representative output was relabeled as observed. All three labs remain technically reviewed and the execution checklist remains open.

## Educational decisions

- **Kept:** the technically correct Deployment/ReplicaSet and readiness concepts, existing Field Notes application, canonical path mechanics, lifecycle model, and component budget.
- **Tightened:** source mappings, ownership versus selection, replica-field interpretation, readiness evidence boundaries, module summaries, and one-continuation behavior.
- **Rebuilt:** the two lessons, primary rollout lab, ownership diagram, and controller sequence arc.
- **Expanded:** reusable Kustomize assets, guarded scripts, convergence validator, controlled reconciliation lab, transfer overlay, negative validation, and proof record.
- **Moved:** jobs, stateful/node-scoped workloads, and broad controller selection to optional follow-on work because they interrupt the controller-recovery capability loop.
- **Not claimed:** Kubernetes execution, learner success, cross-platform reliability, stability, or production readiness.

## Validation

| Command | Result |
| --- | --- |
| `make validate` | Pass; 112 documents, 394 stable IDs, 67 warnings. |
| `make build` | Pass; deterministic site regenerated. |
| Focused validation/asset/output tests | Pass; 30/30. |
| `make test` | Environment failure; 38 pass, two loopback-bind errors. Generated check did not run after unittest failure. |
| `make release` | Environment failure; its 40-test gate reached the same two loopback-bind errors, then stopped before packaging. |
| Browser visual pass | Blocked; in-app browser security policy rejected local `file://` navigation. No alternate browser workaround attempted. |

## Warning movement

- Baseline: 69 warnings.
- Final: 67 warnings.
- Removed from the two rebuilt lessons: callout-budget and stacked-callout debt; each now stays within the four-callout limit and has commands plus interpreted output.
- Added/retained intentionally: one execution-honesty warning for each new or rebuilt Kubernetes lab, plus the existing lesson execution warnings while no live sequence evidence exists.
- Unrelated Phase 3/4 warning debt remains visible and was not suppressed.

## Lifecycle status

| Unit | Stage | Learner tested |
| --- | --- | --- |
| `lesson-controllers-rollouts` | editorially-reviewed | no |
| `lab-observe-field-notes-reconciliation` | technically-reviewed | no |
| `lesson-workload-health-signals` | editorially-reviewed | no |
| `lab-rollout-probe-recovery` | technically-reviewed | no |
| `lab-controller-transfer-challenge` | technically-reviewed | no |
| `evidence-controllers-workload-lifecycle-record` | editorially-reviewed | no |

No unit is lab validated, learner tested, stable, or maintenance-due.

## Quality review

The 20-part review scores the implementation **87/100**. Strongest areas are journey coherence, prerequisite use, controller mental model, ambiguity, operational relevance, continuity, offline usefulness, source transparency, and re-entry. Lab reliability scores 2/5 because the Kubernetes path was not executed; accessibility scores 3/5 because automated structure passed but the local browser and assistive-technology passes did not occur. Full evidence is in `docs/leadership/audit/2026-07-controllers-workload-lifecycle-quality-review.md`.

## Remaining weaknesses

- Complete macOS arm64 kind/Podman execution and revise representative output from observations.
- Repeat on Linux x86_64 before claiming portable reliability.
- Re-run `make test` and `make release` in an environment that permits local loopback binding.
- Observe a target learner completing the evidence fork and transfer challenge without instructor rescue.
- Conduct live responsive, keyboard-only, screen-reader, and diagram-description review.
- Decide from learner evidence whether the recovery lab needs a split; do not preemptively add pages.

## Recommended next sequence

Do not start another broad rebuild first. The immediate next pass should be **controller-sequence execution and learner validation**: run the existing six-step slice end to end, capture bounded output, correct any script or timing defects, rerun release, and conduct one target-learner observation.

After that gate passes, continue to **Scheduling and Resources**. Its canonical prerequisites now include controller ownership, Pod lifecycle, and rollout investigation, so it can reuse Field Notes while explaining why desired controller state meets finite placement capacity. Jobs and workload-controller selection should remain optional until their own bounded capability sequence is designed.
