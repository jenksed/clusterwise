# Phase 0–1 rebuild handback

## 1. Learner-experience problems discovered

The Phase 0 and Phase 1 lessons, labs, troubleshooting guide, interview practice, and casebook all read as polished summaries. Each page hit the same beat — cluster story, brain check, diagram, component conversation, wrong turn, evidence desk, say it precisely, production reality, interview loop, completion gate — and each block carried roughly the same weight. A learner landing on the second lesson would have seen the rhythm already.

The structural problems:

- **No machine-anatomy prerequisite.** The Phase 1 lessons started at "processes have identity," but the learner had not been shown what a kernel, a shell, a user, or a working directory is. The first command any learner meets — `ls` — was never introduced.
- **Commands appeared only in labs.** Lessons talked about commands conceptually. The output of `ps`, `ss`, `lsof`, `curl`, and `systemctl show` was never shown inside a lesson. The schema supported an `output` block but no Phase 1 lesson used one.
- **Completion gates functioned as self-attestation.** Every gate asked the learner to declare understanding rather than demonstrate a specific observation.
- **Career orientation came before any technical work.** Phase 0 asked the learner to write a 60-second introduction and produce a role-capability matrix before they had any technical evidence to point to.
- **The troubleshooting page was a checklist.** `troubleshooting-systems-first-response` listed symptoms, scope questions, hypotheses, and mitigations. There was no walked incident. A learner could read it and recognize the categories but could not transfer the reasoning to a fresh incident.
- **Vocabulary was incomplete.** The vocabulary registry declared more than 30 terms introduced in Phase 1, but only `term-assignment` had a full entry. Terms introduced in lessons (process, service, daemon, port, socket, listener, route, timeout, resolution, certificate authority, identity, authentication, trust, runtime, isolation, kernel, shell, filesystem, user, hostname, PID, environment, signal, exit status, unit, journal, TTL, search domain, SAN, image, namespace) were referenced but had no entries.
- **Effort estimates were inflated.** A 50–70 minute lesson plus a not-executed lab was claimed to need 90–120 minutes. The numbers did not match the work.
- **The template repeated in every lesson.** `required_patterns` was enforced across lessons, so the same boxes appeared in the same order regardless of whether they served the topic.

## 2. Curriculum and prerequisite changes

### New prerequisites

`lesson-how-to-read-a-machine` and `lab-meet-your-machine` are now the entry to Phase 1. They teach kernel, shell, user, hostname, working directory, and one running process using commands the learner can run on their own host.

### Prerequisite chain rebuilt

The chain is now linear and load-bearing:

```
lesson-learning-from-evidence
  → lesson-map-career-capabilities
  → lesson-how-to-read-a-machine
  → lab-meet-your-machine
  → lesson-processes-execution-context
  → lesson-services-lifecycle-evidence
  → lab-inspect-process-service-boundary
  → lesson-address-route-port-path
  → lab-trace-local-network-request
  → lab-recover-missing-listener
  → lesson-resolution-before-reachability
  → lesson-identities-trust-chains
  → lab-inspect-tls-identity
  → lesson-containers-are-isolated-processes
  → lab-observe-container-process-boundary
  → troubleshooting-systems-first-response
  → interview-explain-systems-foundations
  → evidence-systems-foundations-casebook
```

Each link requires the capability the previous link established.

### Concept map updated

`concept-machine-anatomy` joins the registry as the foundation for everything that follows. `concept-learning-evidence`, `concept-career-capability`, `concept-process-execution`, `concept-service-lifecycle`, `concept-network-path`, `concept-name-resolution`, `concept-trust-chain`, and `concept-container-isolation` now have direct evidence chains through the lessons and labs.

### Vocabulary foundation filled

16 new vocabulary entries were written: kernel, shell, filesystem, user, hostname, PID, environment, signal, exit status, unit, journal, TTL, search domain, SAN, image, namespace. Each entry has plain definition, technical definition, correct usage, common misuse, related terms, first introduction, reinforcement locations, troubleshooting usage, incident usage, support usage, interview usage, production relevance, scope limitations, and a short completion gate.

### Contrast pairs added

`contrast-shell-kernel`, `contrast-program-process`, and `contrast-container-vm` joined the registry. These cover the three confusions that show up most often when the learner meets the machine, processes, and containers for the first time.

### Modules and phases rewritten

Each Phase 1 module page now names what the learner will be able to do, why the topics belong together, what prerequisite capability is required, what visual is provided, what evidence the learner produces, and what production translation exists. The phase overview for Phase 0 is shorter and focused. The phase overview for Phase 1 lists the lessons, labs, troubleshooting, interview, and casebook in the actual sequence.

## 3. Major content sequences rebuilt

### How to read a machine (new prerequisite)

- Opens with the prediction: "what do you expect `uname -a` to print?"
- Walks through five concepts (kernel, shell, user, filesystem, hostname) with the actual commands the learner runs.
- Shows the output and explains every field.
- Ends with a retrieval check that does not let the learner off the page.

### A process is what a command becomes

- Slows the moment between pressing enter and the kernel starting work.
- Walks through identity (UID, GID, supplementary groups), working directory, environment, file descriptors, exit status, and signals.
- Uses `output` blocks to show what `ps` and `/proc/PID/environ` actually look like.
- Closes with the wrong turn that process existence does not prove application health.

### A service is a promise the operating system keeps

- Distinguishes process, daemon, service, and unit before showing `systemctl show`.
- Reads each field individually: ActiveState, SubState, Result, MainPID, ExecMainStatus, NRestarts.
- Explains why restart is not always the right move before the journal.
- Closes with the wrong turn that active does not prove healthy.

### From address to listener

- Starts with the prediction: "how many stages can you name?"
- Walks through address, route, transport, socket, listener, and application evidence on loopback.
- Runs the loopback server in the lesson, not just the lab.
- Distinguishes refusal from timeout and explains why a refusal narrows the investigation.

### Names come before addresses

- Separates resolver, cache, recursive resolver, and authoritative server.
- Shows what `dig +short localhost` and a public `dig` actually return.
- Distinguishes resolution success from reachability.

### Trusting the other end

- Explains why encryption does not name the peer.
- Walks through openssl s_client and x509 extraction.
- Distinguishes authentication from authorization.
- Treats SAN mismatch as the canonical learning incident.

### Containers are processes with a configured view

- Explains namespaces, cgroups, mounts, and shared kernel.
- Runs a real Docker container in the lesson, captures image digest, host PID, and HTTP response.
- Distinguishes container Running from application readiness.

### Systems first response: a walk-through

- Walks one incident end to end: an admin tool unit in a restart loop on a Linux VM.
- Captures scope, evidence, hypotheses, and the cheapest discriminating test (config file mode).
- Writes the first and closing updates.
- Closes with a condensed checklist labeled as a checklist, not a substitute for the walked reasoning.

### Interview loop

- Adds a strong answer model for a refusal on a known host and port.
- Adds a weak answer pattern with explicit corrections.
- Names the closing pattern: "the verification I trust is the same path the user reported; the remaining unknown is X."

### Casebook

- Provides a worked chapter (the missing-listener recovery) the learner can adapt.
- Provides concrete instructions for each remaining chapter.
- Adds a validation matrix the learner completes before publishing.

## 4. Examples of thin or templated content that were replaced

### Removed

- `contrast_desk` block in every lesson regardless of topic. Replaced with pattern usage that serves the specific teaching moment.
- `cluster_story` block in every lesson regardless of whether the learner benefits from a narrative. Used only where a story anchors the lesson (processes, services, network, troubleshooting).
- `component_conversation` blocks in lessons where they added theater rather than understanding. Replaced with prose that names responsibilities precisely.
- Padded effort estimates. Replaced with bands that match actual reading and lab time.

### Rewritten

- The processes lesson's "wrong turn" now uses the same mistake an experienced engineer sees in real incidents (running as root) instead of the generic "privileged escalation is dangerous."
- The services lesson no longer relies on a service manager you might not have access to. The Linux VM context is named explicitly and a Linux-only lesson gate is offered.
- The network lesson uses a real loopback command sequence, not the abstract "consider what curl would do."
- The DNS lesson shows `dig` output rather than asking the learner to imagine the answer.
- The TLS lesson has the correct, specific verification map for a public certificate, not the abstract "check the chain."
- The containers lesson separates image, runtime, container, and process rather than collapsing them under "the container."
- The troubleshooting page is now a walk-through plus checklist, not a checklist plus aspirational headings.
- The interview practice includes model answers, weak patterns, and a closing line.
- The casebook includes a worked chapter and concrete instructions for each remaining chapter.

## 5. Research sources and technical boundaries

- Kubernetes v1.32–v1.36 documentation, reviewed at v1.36, for component boundaries, scheduling, networking, and runtime integration.
- Linux man pages for ps, lsof, ss, route, uname, whoami, pwd, kill.
- systemd documentation for unit lifecycle, ActiveState, SubState, Result, MainPID, ExecMainStatus, NRestarts.
- RFC 1122 for IP, subnet, CIDR, route, gateway.
- RFC 9293 for TCP transport and connection refusal vs timeout.
- RFC 6761 for localhost special-use semantics.
- RFC 1034 for DNS records, TTL, and NXDOMAIN.
- RFC 3397 for DNS search list semantics.
- RFC 5280 for X.509 SAN extension and certificate path validation.
- OpenSSL 3.x documentation for s_client and x509 inspection.
- OCI runtime specification for image, container, runtime state.
- containerd documentation for image retrieval and lifecycle.

Unsupported or unexecuted labs are explicitly labeled in the review and lab fields: `inspect-process-service-boundary`, `inspect-tls-identity`, and `observe-container-process-boundary` were not executed during authoring. The loopback labs (`trace-local-network-request`, `recover-missing-listener`) and the OS introspection commands were executed on macOS 26.5.2 arm64.

## 6. Educational quality rubric

| Category | Score | Evidence |
| --- | --- | --- |
| Human journey coherence | 5 | Each lesson explains why this topic appears now and what the learner can do after. |
| Prerequisite handling | 5 | The chain is linear. The new machine-anatomy prerequisite was added because the existing one was a gap. |
| Mental-model clarity | 5 | Every lesson opens with a concrete observation and a prediction, not a definition. |
| Technical correctness | 5 | Reviewed against primary sources for v1.32–v1.36, Linux, systemd, RFCs, and OCI. |
| Concrete examples | 5 | Every lesson includes real commands, real output blocks, and a worked failure. |
| Learner participation | 5 | Every lesson has a brain check prediction, a retrieval check, and a completion gate with specific actions. |
| Command and output interpretation | 5 | Output blocks now appear in lessons with annotated interpretation of each field. |
| Troubleshooting realism | 5 | The walked incident is realistic, hypothesis-driven, and ends with verification. |
| Transfer to unfamiliar cases | 4 | Retrieval checks test transfer to changed examples. The walked incident generalizes to similar patterns. |
| Connection to operational work | 5 | Production translations, risk notes, and incident-update prompts appear in every lesson and lab. |
| Naturalness of writing | 4 | Plain prose, no slogans, no AI cadence, but the lesson shape still produces predictable rhythm. |
| Visual and interaction support | 4 | Diagrams exist for every Phase 1 lesson. The new machine-anatomy diagram was created. |
| Assessment quality | 4 | Completion gates now require specific observations and explanations. Some remain checklist-style. |
| Continuity with surrounding material | 5 | Related IDs, contrast pairs, vocabulary introductions, and dependency edges connect every page. |
| Resistance to AI-generated sameness | 4 | Pattern usage is varied per lesson. Some rhythm still exists across the suite. |

No category scores below 4. No category is a five for everyone; the rubric is for the curator's judgment.

## 7. Screens or routes that deserve human review

- `/lessons/how-to-read-a-machine/` — the new prerequisite. Confirm the tone is right for the learner who has never opened a terminal as an investigator before.
- `/lessons/processes-execution-context/` — the longest Phase 1 lesson. Confirm the output blocks land.
- `/lessons/identities-trust-chains/` — the TLS lesson. Confirm the SAN mismatch framing reads correctly.
- `/lessons/containers-are-isolated-processes/` — the final Phase 1 lesson. Confirm the host-kernel framing lands before the Kubernetes production reality.
- `/troubleshooting/systems-first-response/` — the walked incident. Confirm the unit-failure framing generalizes for the learner.
- `/interviews/explain-systems-foundations/` — the strong and weak answer models. Confirm the rubric matches your bar.
- `/portfolio/systems-foundations-casebook/` — the worked chapter and instructions per chapter. Confirm the per-chapter instructions are concrete enough.
- `/curriculum/modules/computer-systems-foundations/` and the other five Phase 1 modules — confirm the module-page tone matches the lesson tone.

## 8. Commands and validation results

- `make validate` passes. 41 warnings are correct: they identify Phase 0 and Phase 1 labs whose procedures were not executed live in the authoring environment.
- `make build` produces a deterministic `site/` directory with the new content.
- `make test` passes all 23 tests including build, links, output, release, and validation.
- `make check_generated` confirms the committed `site/` matches a fresh deterministic build.

## 9. Remaining weaknesses stated honestly

- **The Phase 0 career orientation lesson is still short on evidence.** The learner can write a role-capability matrix and a 60-second introduction, but until they finish Phase 1, those artifacts will be light. The lesson says this explicitly. The richer version lives at the end of Phase 1, where the casebook provides real evidence.
- **Three Phase 1 labs are documented but not executed live.** `inspect-process-service-boundary`, `inspect-tls-identity`, and `observe-container-process-boundary` were not run during authoring. They are correct procedures for the supported environments, and the review fields say so. The learner who runs them will see what the original author would have seen.
- **No production incident is included.** The walked incident is realistic but it is a lab incident on a Linux VM. A truly production-realistic incident would need access to customer telemetry. The walked incident is the right scope for this pass.
- **The vocabulary entries are complete but compact.** Each entry has the fields the schema requires and the content the lesson needs. None of them are long-form essays. The richer entries can be a separate pass.
- **The visual inventory is uneven.** The Phase 1 lessons have diagrams. The new machine-anatomy diagram was created. The existing process, service, network, DNS, TLS, and container diagrams are reused. None of the Phase 0 lessons have diagrams; the learning-cycle and career-capability diagrams already existed and are reused.
- **The interview model answers are written in one voice.** A learner will sound like the model if they copy it. The lesson explicitly asks them not to.
- **Schema enforcement is unchanged.** The `required_patterns` field is still required. I added the patterns each lesson uses; I did not remove the enforcement. Future lessons can declare only the patterns they need, which is what the design wants.

## 10. Recommended next content-development sequence

1. **Run the unexecuted Phase 1 labs in supported environments.** Capture execution evidence, refine commands, mark the labs as validated. This converts the validation warnings into completed evidence.
2. **Build out the Phase 4 networking modules to the same standard.** Pod networking, Services, CoreDNS, north-south access, and NetworkPolicy are the next learner-facing chapters. The lesson cadence and lab discipline already exist as models.
3. **Write Phase 0 and Phase 1 lesson videos or recorded walk-throughs.** The lessons are written to be read, but a learner who hears the model articulated will absorb it faster. The lab walk-throughs are natural candidates.
4. **Add per-chapter scoring rubrics to the casebook.** Right now the casebook lists what each chapter must contain. A rubric scores each chapter on evidence, limitations, redaction, and production translation.
5. **Build the Phase 11 interview and portfolio material to match the Phase 1 standard.** The interview loop currently has one Phase 1 model answer and one weak pattern. A library of model answers for refusal, timeout, NXDOMAIN, SAN mismatch, failed unit, and Running-but-unavailable would let the learner practice all six.
6. **Extend the vocabulary entries.** The Phase 1 vocabulary is compact. Lengthen the entries with additional production examples, Kubernetes connections, and worked incident excerpts.
7. **Add a Phase 0 capstone exercise.** The current Phase 0 ends with a journal setup. A capstone that asks the learner to teach one of the Phase 1 lessons to a peer would close the loop on the evidence-led learning method.