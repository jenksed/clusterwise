# Controllers and workload lifecycle quality review

Date: 2026-07-10

Scope: the required six-step Field Notes sequence from `lesson-controllers-rollouts` through `evidence-controllers-workload-lifecycle-record`, including reusable Kubernetes assets, canonical path behavior, generated output, and lifecycle claims.

This review scores the implementation that exists in the repository. It does not treat structural review as cluster execution, target-learner testing, stability, or browser-based accessibility testing.

| Category | Score | Evidence and limitation |
| --- | ---: | --- |
| Human journey coherence | 5 | The learner moves from ownership model to healthy baseline, controlled reconciliation, readiness interpretation, ambiguous failure, independent transfer, and a single evidence gate. |
| Prerequisite handling | 5 | The sequence explicitly requires desired/observed state, Pod lifecycle, and selector reasoning from the prior Kubernetes-object sequence. Workload-controller selection moved out of the required slice. |
| Mental-model clarity | 5 | The model traces Deployment → ReplicaSet → Pod → container process and states that request traffic does not pass through controller objects. Labels, selectors, and owner references answer different questions. |
| Technical correctness | 4 | Claims and manifests were reviewed against current official Deployment, ReplicaSet, garbage-collection, probe, EndpointSlice, Deployment API, and kubectl rollout sources. Live v1.32.2 observation remains blocked. |
| Concrete examples | 4 | Every required page uses the same non-root Field Notes API, source overlays, namespace, ownership chain, readiness path, and user request. Exact cluster output remains representative until execution. |
| Learner participation | 5 | Prediction precedes Pod deletion and failure injection; the learner chooses evidence branches, records competing causes, distinguishes containment from correction, and produces two operational updates. |
| Command and output interpretation | 4 | Commands state question, state effect, recovery, verification, and evidence boundary. The two lessons interpret representative output; cluster-specific variations still require executed revision. |
| Troubleshooting realism | 5 | The primary failure title and opening do not reveal the readiness fault. The initial report includes a running-looking candidate, incomplete rollout, and still-working old path. |
| Transfer to unfamiliar cases | 4 | A separate unavailable-image overlay changes the container-state branch and has fixed validation targets plus a maintainer-only answer. Target-learner transfer is unobserved. |
| Operational relevance | 5 | The sequence teaches generation/observedGeneration, conditions, ReplicaSet handover, Pod events, endpoint eligibility, containment, source correction, convergence, and bounded updates. |
| Naturalness of writing | 4 | Explanations lead from the previously learned process/request model and avoid definition dumps. Learner review may still find the recovery lab dense. |
| Visual support | 4 | The ownership SVG includes the container process and an explicit no-request-flow caption; the readiness diagram separates probe, Pod, endpoint, Deployment, and user-path claims. No assistive-technology user reviewed them. |
| Assessment quality | 4 | The final record requires direct evidence at seven boundaries and prohibits publication without it. There is no independent assessor or target-learner scoring sample. |
| Continuity with surrounding chapters | 5 | The slice reuses Field Notes, requires prior Pod/selector capability, and unlocks scheduling/resource work. Jobs, StatefulSet/DaemonSet, and controller-selection content are optional after evidence rather than interrupting this arc. |
| Resistance to generated sameness | 4 | The lessons stay within the four-callout budget and use an ownership model, evidence fork, source diff, transfer challenge, and proof matrix. Lab pages necessarily repeat safety context. |
| Lab reliability | 2 | Shell syntax, Kustomize rendering, source differentiation, non-root image contract, cleanup guards, and convergence checks pass automated review. The supported kind/Podman run could not proceed after environment approval access was exhausted. |
| Accessibility | 3 | Generated tests verify semantic landmarks, one H1, diagram descriptions, no-JavaScript content, reduced motion, print behavior, and dominant navigation. The in-app browser rejected local `file://` inspection, and no screen-reader or target-user test occurred. |
| Offline usefulness | 5 | Field Notes code, Dockerfile, manifests, overlays, scripts, diagrams, source metadata, and generated course pages ship locally. The application image is locally built and uses `imagePullPolicy: Never`; no remote application asset is required at runtime. |
| Source transparency | 5 | Technical claims map to current official Kubernetes source records; representative output, version assumptions, and execution blockers are explicit. |
| Resume and re-entry experience | 5 | Every required generated page shows sequence title and step position, exposes exactly one primary continuation, and keeps nearby resources subordinate. |

Total: **87/100**.

## Verdict

The curricular and implementation design reaches exemplar structure, but the sequence is not a completed executable exemplar yet because the disposable-cluster run, resulting output revision, and target-learner test are missing. The honest lifecycle is editorially reviewed for the two lessons and evidence gate, technically reviewed for all three labs, `learner_tested: no` everywhere, and no unit is stable.

## Weaknesses that remain

- No complete kind/Podman run on macOS arm64, Linux x86_64, or any second platform.
- No captured live Deployment, ReplicaSet, Pod, event, EndpointSlice, recovery, or cleanup output from this pass.
- `make test` and therefore `make release` cannot pass inside the current sandbox because its two HTTP tests cannot bind loopback; this is an environment result, not a test skip.
- No target learner attempted the evidence fork or transfer challenge.
- No screen-reader, keyboard-only user, or live responsive-browser review occurred; the in-app browser blocked local file navigation.
- The recovery lab is intentionally evidence-rich and may need splitting only if learner observation shows cognitive overload.
