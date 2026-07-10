# Phase 0–1 audit and rebuild plan

Status: private working audit. Captures problems found in the first two chapters before any content was rewritten. Findings drove every change in this pass.

## What Phase 0–1 is supposed to do

Phase 0 should leave the learner with a working way to study any technical system: a prediction habit, an evidence habit, a retrieval habit, and a private journal they actually use. It is not a career-planning seminar and it is not a Kubernetes preview.

Phase 1 should leave the learner with the operating-system mental model that every later Kubernetes behavior depends on: a command becomes a process, a long-running process becomes a service, two services talk through addresses and listeners, names are looked up separately, identity is verified separately, and a container is still a process with a configured view. The learner should be able to inspect each boundary and explain what one observation does and does not prove.

## Problems found

### 1. The same template repeats in every lesson

Every Phase 1 lesson has nearly the same block order: cluster story, brain check, diagram, component conversation, wrong turn, evidence desk, say it precisely, production reality, interview loop, completion gate. The reader can predict what shape comes next.

The schema's `required_patterns` field forces this. The cluster_story + brain_check + diagram + component_conversation + wrong_turn + evidence_desk + say_it_precisely + production_reality + interview_loop + completion_gate list is copy-pasted across lessons. The lesson itself becomes a vehicle for the patterns, not a vehicle for the mental model.

Fix: drop `required_patterns` for these lessons. Use only the patterns that serve the teaching at that exact point. Vary the rhythm per lesson. Move some teaching back into prose where prose explains better than a box.

### 2. The content is technically precise but pedagogically flat

A learner can read a paragraph and understand it once, but the lessons do not give the learner anything to do in that paragraph. There is no prediction before the model. There is no observation that the learner can verify. There is no interpretation step.

The lessons are also compressed. A paragraph that covers four ideas ("active does not mean healthy, identity does not mean authorization, name does not mean reachability, container does not mean VM") reads as four claims in a row with no example to anchor any of them.

Fix: shorter sentences, slower buildup, real commands with real output that the learner can predict and inspect, deliberate retrieval checks, more worked examples.

### 3. The lessons assume the learner already knows how a Linux machine works

The processes-execution-context lesson assumes the learner can already think in terms of "process, parent, user, environment, file descriptors." But the lesson never says what the kernel is, what the shell is, what a file descriptor is, or how to find them. The first command a beginner types — `ls` — is never introduced as a process. The notion that `ls` and `bash` are both processes competing for the same kernel never appears.

The schema requires `common_misconception`, `prerequisite_capabilities`, and `required_patterns`. The lessons declare prerequisites that are stronger than the actual content teaches.

Fix: insert a prerequisite lesson that explains the anatomy of a Linux machine in concrete terms, with real commands and real output, before the processes lesson. The processes lesson can then build on this rather than assume it.

### 4. Commands appear only in labs

The lessons talk about commands conceptually. The labs run the commands. The learner never sees the output of `ps`, `ss`, `lsof`, `curl`, `dig`, or `systemctl status` while reading the lesson. Output blocks exist in the schema (`type: "output"`) but are unused.

Fix: put representative output blocks inside lessons. Use them to anchor explanations. Show the learner what the observation actually looks like.

### 5. The labs are inconsistently executed

`lab-trace-local-network-request` and `lab-recover-missing-listener` were executed on macOS. The other three labs (inspect-process-service-boundary, inspect-tls-identity, observe-container-process-boundary) were not. They describe a procedure that may not run on the learner's host.

The labs do not teach by themselves. They require the learner to have already absorbed the lesson. When the lesson itself is flat, the lab becomes a procedure without context.

Fix: write labs that the learner can run, with output they can interpret. Where a lab cannot be executed on the authoring host, the lesson must teach enough that the lab is a confirmation step, not a discovery step.

### 6. Career orientation appears before any technical capability

The Phase 0 career-orientation lesson asks the learner to map role responsibilities to capabilities and produce a 60-second introduction. But the learner has no technical capability to map yet. The evidence they would point to is the design-lab plan, not real work.

Fix: tighten Phase 0 to the evidence-led learning method. Move the role/responsibility exercise into a short workshop at the end of Phase 1, after the learner has a working mental model and the start of a casebook.

### 7. Vocabulary is incomplete

The vocabulary registry declares more than 30 terms for the systems foundations layer, but only `term-assignment` (which is in Phase 2) has a full vocabulary entry. Terms introduced in Phase 1 (process, service, daemon, port, socket, listener, route, timeout, resolution, certificate authority, identity, authentication, trust, runtime, isolation) are referenced from lessons but never given vocabulary entries.

Fix: write vocabulary entries for each foundational term. Place them where the learner encounters the term.

### 8. The troubleshooting page is a checklist, not an incident

`troubleshooting-systems-first-response` lists symptoms, scope questions, hypotheses, mitigations, and remediation. There is no walk-through. The learner can read it and recognize the categories but cannot transfer the reasoning to a fresh incident.

Fix: rewrite the troubleshooting guide around one worked incident. Add the checklist afterward, with a label that it is a checklist and not a substitute for the worked reasoning.

### 9. The interview practice is a rubric, not practice

`interview-explain-systems-foundations` provides evaluation criteria and warning signs but no worked example answers. The learner has no model of what a "strong" answer sounds like.

Fix: add model answers tied to specific evidence, weak answer patterns, and a practice rhythm that builds from the casebook.

### 10. The casebook is structural but not instructive

`evidence-systems-foundations-casebook` lists what the casebook must contain and what must be redacted. It does not show the learner how to write a single chapter of it. The "evidence table" is described abstractly.

Fix: produce a worked example chapter that the learner can adapt, plus clear instructions for each of the remaining chapters.

### 11. Effort estimates do not match the work

`module-career-orientation` claims 90–120 minutes for a single 50–70 minute lesson plus the design lab. `module-linux-services` claims 3–4 hours for a 65–85 minute lesson and a lab that was not executed. The numbers are inflated to make the curriculum look weighty.

Fix: recalibrate effort estimates to actual reading, lab, and writing time. Use rough bands rather than padded figures.

### 12. The overviews orient but do not orient well

The phase overviews say "build the model" but do not list the actual sequence of lessons and labs in human terms. The module summaries repeat the phase summary. A learner landing on a phase page does not get a clear picture of what order to read in or what comes next.

Fix: rewrite overviews as actual orientation. State the practical territory, the sequence, the boundary between modules, and the next thing the learner will be able to do.

## Curriculum sequence after this pass

### Phase 0 — Learning practice

1. Read `lesson-learning-from-evidence`.
2. Read the shortened career-orientation as a worksheet, not a lecture. Move the role/responsibility map into Phase 1's final workshop.
3. Run `lab-build-learning-evidence-plan` to set up the journal.

### Phase 1 — Systems foundations

1. Read `lesson-how-to-read-a-machine` (new). This is the prerequisite for everything else in Phase 1. It teaches the kernel/shell/filesystem/users mental model with real commands and real output.
2. Run `lab-meet-your-machine` (new). A guided first walk on the learner's actual host.
3. Read `lesson-processes-execution-context`. Build on the prerequisite.
4. Read `lesson-services-lifecycle-evidence` and run `lab-inspect-process-service-boundary`.
5. Read `lesson-address-route-port-path` and run `lab-trace-local-network-request`, then `lab-recover-missing-listener`.
6. Read `lesson-resolution-before-reachability`.
7. Read `lesson-identities-trust-chains` and run `lab-inspect-tls-identity`.
8. Read `lesson-containers-are-isolated-processes` and run `lab-observe-container-process-boundary`.
9. Read `troubleshooting-systems-first-response` for the walked incident.
10. Run `interview-explain-systems-foundations` and produce `evidence-systems-foundations-casebook`.
11. Run the career-orientation worksheet at the end of Phase 1, once the learner has real evidence to point to.

### Why this order

A Linux machine's anatomy belongs before processes because a process is a kernel concept. A process belongs before services because a service is a managed process. A service belongs before networking because the network request path assumes there is a process listening. Networking belongs before DNS because DNS is one stage of the request path, not a parallel topic. TLS belongs after DNS because TLS identity verification is a check applied during the request path. Containers belong last because a container is a process with a configured view, and the learner needs the process model first.

## Changes planned

### New content

- `content/lessons/how-to-read-a-machine.json` — prerequisite for `lesson-processes-execution-context`.
- `content/labs/meet-your-machine.json` — first lab in Phase 1.
- `content/vocabulary/*.json` — entries for foundational terms (process, service, daemon, port, socket, listener, route, timeout, resolution, certificate authority, identity, authentication, trust, runtime, isolation).

### Rewritten content

- All six existing Phase 1 lessons.
- All five existing Phase 1 labs.
- `troubleshooting-systems-first-response` — walked incident plus condensed checklist.
- `interview-explain-systems-foundations` — model answers, weak patterns, practice rhythm.
- `evidence-systems-foundations-casebook` — worked chapter and concrete instructions for each chapter.
- Phase 1 phase overview and all six module pages.

### Tightened content

- Both Phase 0 lessons. Phase 0 becomes the evidence-led learning method plus a journal setup.
- Phase 0 phase overview and both module pages.

### Removed

- The career-orientation lesson stops claiming to teach the learner about Kubernetes roles. It becomes a worksheet at the end of Phase 1.
- Schema `required_patterns` enforcement removed from these lessons; patterns are now chosen where they teach.

## Quality rubric targets

Every rebuilt sequence will score 4 or 5 on:

1. Human journey coherence
2. Prerequisite handling
3. Mental-model clarity
4. Technical correctness
5. Concrete examples
6. Learner participation
7. Command and output interpretation
8. Troubleshooting realism
9. Transfer to unfamiliar cases
10. Connection to operational work
11. Naturalness of writing
12. Visual and interaction support
13. Assessment quality
14. Continuity with surrounding material
15. Resistance to AI-generated sameness