# Curriculum architecture

This document is the maintainer contract for the learning system. `curriculum/path.json` is the machine-readable canonical path; `curriculum/capabilities.json` is the capability vocabulary; `curriculum/lifecycle.json` records honest review state. Page files deliver the curriculum but do not define its order.

## Canonical path

Clusterwise confidently recommends one 15-sequence apprenticeship:

1. Learn through evidence.
2. Read a computer system.
3. Inspect processes and services.
4. Trace networking and identity.
5. Explain containers from the host.
6. Read Kubernetes objects and responsibility.
7. Reason about Pods and desired state.
8. Operate controllers and workload lifecycle.
9. Investigate scheduling and resources.
10. Trace service discovery and traffic.
11. Manage configuration and storage.
12. Enforce security and access.
13. Observe and troubleshoot the whole system.
14. Operate production change.
15. Resolve and defend an integrated incident.

All fifteen sequences have published steps. Sequences 11–15 continue the same Field Notes system through configuration and storage, identity and access, observability and troubleshooting, controlled production change, and an integrated incident. Career mapping, interviews, portfolio work, and the Hard Way companion remain optional after the relevant capability exists; they reuse the same capability graph rather than form parallel courses.

## Sequence contract

Each sequence declares:

- `requires`: capabilities the learner must bring;
- `teaches`: the model or action made possible;
- `applies`: capabilities used in guided or independent work;
- `proves`: capabilities demonstrated through observable evidence;
- `unlocks`: capabilities made safe to study next;
- ordered steps with a learning mode and required/optional status.

An available sequence must teach and prove at least one capability and contain real pages. A planned sequence must contain no steps. A primary page may occur only once in the path. Reuse happens through changed retrieval demands, not by sending the learner through the same page twice.

## Chapter model

A chapter is a connected learning arc, not a content folder. Its pages should perform different jobs while advancing one model:

1. Encounter a behavior or question.
2. Predict an observable result.
3. Observe bounded evidence.
4. Name and explain the mechanism.
5. Apply it to the recurring Field Notes system or another justified environment.
6. Investigate a failure through competing hypotheses.
7. Correct the cause at the source.
8. Verify convergence and the reported user path separately.
9. Retrieve the model under a changed condition.
10. Preserve a bounded evidence record and continue.

Subject matter controls page shape. Networking follows a request path; reconciliation follows desired and observed state; security follows identity, authorization, denial, and audit evidence.

## Content-type responsibilities

- A phase or module overview maps territory, prior capability, sequence order, practical proof, and the next destination.
- A concept lesson builds one mental model from concrete behavior and interpretation. It is not compressed reference documentation.
- A guided lab asks a question before each command and records output shape, proof boundary, variation, and reset.
- A failure lab hides the diagnosis, requires multiple hypotheses, selects a discriminating test, corrects the source, and verifies system and user behavior.
- A troubleshooting page begins with one worked incident. A checklist may follow but may not replace the reasoning.
- A vocabulary entry is concise: plain meaning, precise meaning, example, confused term, and course re-entry.
- Interview practice retrieves an existing capability and includes a strong model, inflated answer, follow-ups, criteria, and honest boundary.
- Portfolio evidence derives from executed work and records prediction, selected evidence, interpretation, correction, verification, limitations, and redaction.
- A Hard Way companion transfers an existing model into a pinned upstream revision and remains optional.

## Orientation contract

The surrounding interface, not a wall of lesson panels, answers:

- where the learner is: sequence and step position;
- why the topic appears now: `why_now`;
- what to bring: required capabilities;
- what is being built: taught capabilities;
- what to do next: one dominant primary continuation.

Breadcrumbs use the learning path for primary pages. Search results include sequence position and assumptions. Optional pages say that they are outside the required route and link back to the path. Detailed type, effort, version, and review metadata stays collapsed unless requested.

## Progress and resume model

Progress is local and private. The browser may store the last visited primary step and its sequence position, page evidence-gate checks, the last completed step, and completed markers on the path map.

The home page exposes the last visited step when storage is available. The static fallback always links to the canonical beginning. A checkbox is a convenience, never an automated grade. The completion language must name observable proof. Future retrieval scheduling may extend the same local record, but it must work without an account or telemetry.

## Alternative routes

Future refresher, support-engineering, Hard Way, interview, and evidence-review routes select subsets of the same sequences and capability IDs. They may change optionality and starting recovery, but they may not duplicate lesson content or invent a second prerequisite graph.

## Current boundary

The unit-by-unit disposition is generated in `docs/leadership/audit/2026-07-learning-system-audit.md`; the cumulative author contract is `docs/maintainers/curriculum-coherence.md`. Published sequences remain technically and editorially reviewed content, not learner-tested content. No page is stable until supported lab execution (where applicable) and target-learner testing are recorded.
