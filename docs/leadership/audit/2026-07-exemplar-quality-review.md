# Request-path exemplar quality review

Date: 2026-07-10

Scope: `lesson-address-route-port-path`, `lab-trace-local-network-request`, and `lab-recover-missing-listener`, plus their path orientation, progress, search re-entry, and primary continuation. This score does not cover the rest of the networking-and-identity sequence.

| Category | Score | Evidence |
| --- | ---: | --- |
| Human journey coherence | 5 | The learner moves from path model to guided trace to an ambiguity-preserving failure investigation, then into DNS as the next boundary. |
| Prerequisite handling | 5 | The interface names process inspection, service evidence, and evidence boundaries; the canonical path teaches them in the prior sequence. |
| Mental-model clarity | 5 | Address, route, transport, socket, listener, HTTP, and application evidence are separated in prose, diagram, commands, and output. |
| Technical correctness | 5 | TCP refusal claims were checked against RFC 9293; loopback behavior and the exact Field Notes procedure were executed on the recorded macOS environment. |
| Concrete examples | 5 | The learner runs one real API, sees its listener owner and status JSON, stops it, observes curl error 7, and restores it. |
| Learner participation | 5 | Prediction precedes execution; the labs require observation, hypotheses, interpretation, recovery, and an update. |
| Command and output interpretation | 5 | Every command names its question, context, expected state, and boundary; representative listener and API outputs explain field meaning and variation. |
| Troubleshooting realism | 5 | The failure title and initial state do not disclose the boundary; the learner compares route, resolution, listener, client, and policy hypotheses before correction. |
| Transfer to unfamiliar cases | 4 | Retrieval asks for refusal versus timeout and a production complication. Target-learner transfer has not yet been observed. |
| Operational relevance | 5 | The same request-path and source-correction method is reused by the published Kubernetes Service sequence. |
| Naturalness of writing | 4 | The lesson has sustained explanatory prose and four behavioral callouts; learner testing may still reveal overly dense passages. |
| Visual support | 4 | The request-path diagram has meaningful alt and long description. It has not been reviewed with a screen-reader user. |
| Assessment quality | 4 | Completion requires route, listener, HTTP, refusal/recovery, and bounded communication evidence. There is no independent assessor or blind variant yet. |
| Continuity with surrounding chapters | 5 | Prior process/service evidence is named; Field Notes persists into containers and Kubernetes; DNS is the dominant next step after the failure lab. |
| Resistance to generated sameness | 4 | The chapter uses a request-path shape and stays within the callout budget. Other published chapters still retain repeated component rhythms. |
| Lab reliability | 4 | Generated-site commands, failure, recovery, and cleanup passed on macOS arm64. Linux and x86_64 remain expected but unvalidated. |
| Accessibility | 4 | Semantic landmarks, keyboard-visible controls, diagram descriptions, no-JavaScript content, reduced motion, print, and 390px layout checks pass. No assistive-technology user test has occurred. |
| Offline usefulness | 5 | All code, diagram, scripts, search data, and instructions ship locally; the release contains the Field Notes assets and no remote runtime dependency. |
| Source transparency | 5 | RFC and version boundaries render on the lesson; the exact environment and unvalidated variants are recorded. |
| Resume and re-entry experience | 5 | Search shows sequence and assumptions; pages show sequence position; home resumes the last step; the path reflects local completion; one next action dominates. |

No score is below 4, but the exemplar is not stable. It lacks target-learner testing, Linux/x86_64 lab execution, assistive-technology user review, and a blind transfer variant. Its honest lifecycle remains editorially reviewed for the lesson and lab validated for the two executed labs.
