# Learning-pattern system

Status: accepted for implementation

Clusterwise patterns are semantic teaching structures, not runtime components or decorative cards. Authors select them because a learner needs a particular cognitive action. Repetition of the same surface without that purpose is a content defect.

## Shared rules

- Every pattern has a visible text label and useful heading.
- Native HTML carries meaning before classes do.
- Essential content is in the document. JavaScript may copy, filter, or persist an explicit choice; it never fetches the answer to make it exist.
- Color reinforces but never independently communicates pattern or state.
- Labels use words such as “Caution,” “Prediction,” or “Evidence,” not icons alone.
- Heading levels follow page structure; examples use `<h2>` only illustratively.
- On narrow screens, patterns become one column and preserve source order.
- In print, backgrounds soften, labels and borders remain, links expose useful destinations, and answers are expanded.
- Humor may lower tension; it never targets the learner or substitutes for accuracy.

## Brain Check

- **Cognitive purpose:** Retrieval and prediction before explanation create a stronger memory trace and reveal the learner's current model.
- **Appropriate use:** Before revealing responsibility, output, order, or a contrast the learner can reason about.
- **Inappropriate use:** Trivia, facts never introduced or inferable, or a disguised graded test.
- **Semantic HTML:** `<section class="pattern brain-check"><h2>…</h2><p>prompt</p><details><summary>Compare your prediction</summary>…</details></section>`.
- **Accessibility:** Native `details/summary`; the summary names what expands; the answer remains present without JavaScript.
- **Visual treatment:** Quiet blue prediction marker, large question text, generous space before the answer.
- **Print treatment:** Print the prompt and expanded answer with a “Prediction” label.
- **Example:** “After a Pod gains a `nodeName`, which component on that node notices and acts?”

## Wrong Turn

- **Cognitive purpose:** Replace a believable incomplete model by preserving its accurate part and correcting the boundary.
- **Appropriate use:** A common statement such as “the scheduler starts the Pod” that sounds reasonable and causes operational mistakes.
- **Inappropriate use:** Ridiculing beginner language, inventing an implausible error, or showing only “wrong/right.”
- **Semantic HTML:** `<aside class="pattern wrong-turn" aria-labelledby="…"><h2>Wrong Turn</h2><blockquote>claim</blockquote><dl>…</dl></aside>`.
- **Accessibility:** Terms in the definition list explicitly name “Why it sounds right,” “Accurate part,” “Correction,” and “Why it matters.”
- **Visual treatment:** Amber route marker and correction path; never red failure styling.
- **Print treatment:** Border and labels preserve the sequence without background color.
- **Example:** The scheduler selects and records placement; the kubelet and runtime perform node-local execution.

## Say It Precisely

- **Cognitive purpose:** Turn evidence into credible professional language and prevent claims from outrunning facts.
- **Appropriate use:** After the learner observes a condition, event, denial, timeout, or state transition.
- **Inappropriate use:** Vocabulary policing that adds jargon without more information.
- **Semantic HTML:** `<section class="pattern precision"><h2>…</h2><div><h3>Avoid</h3><p>…</p></div><div><h3>Prefer</h3><p>…</p></div><p class="why">…</p></section>`.
- **Accessibility:** “Avoid” and “Prefer” are text; the two versions remain sequential on small screens and in reading order.
- **Visual treatment:** Muted strike marker for vague language and green verification marker for bounded language.
- **Print treatment:** Two labeled blocks with no reliance on color.
- **Example:** Prefer “The Pod is assigned to node-1, but its container remains Waiting” over “Kubernetes did not start it.”

## Component Conversation

- **Cognitive purpose:** Make a multi-component handoff memorable while maintaining the accurate responsibility model.
- **Appropriate use:** Scheduler/API server/kubelet/runtime, resolver/authoritative server, or controller reconciliation relationships.
- **Inappropriate use:** Literal protocol claims, jokes that obscure sequence, or more speakers than the learner can track.
- **Semantic HTML:** `<figure class="pattern conversation"><figcaption>… conceptual learning device …</figcaption><ol><li><strong>Speaker:</strong> line</li></ol><p class="precise-model">…</p></figure>`.
- **Accessibility:** The dialogue is an ordered list; speaker names precede every line; a notice says it is conceptual, followed by precise prose.
- **Visual treatment:** Speech markers attached to stable component shapes from the SVG language.
- **Print treatment:** Ordered transcript and precise model remain; decorative tails may disappear.
- **Example:** Scheduler: “I selected node-1.” API server: “I recorded it.” Kubelet: “I observe work assigned here.” Runtime: “I created the requested containers.”

## Under the Hood

- **Cognitive purpose:** Connect an abstraction to the process, file, socket, request, certificate, route, or kernel behavior beneath it.
- **Appropriate use:** When a lower-level observation explains behavior or a failure boundary.
- **Inappropriate use:** Unbounded implementation detail that does not change learner reasoning.
- **Semantic HTML:** `<section class="pattern under-hood"><h2>Under the Hood</h2><div class="layers">…</div></section>` with ordinary paragraphs/lists.
- **Accessibility:** Layers use headings or an ordered list, never spatial position alone.
- **Visual treatment:** A lifted-layer edge and charcoal technical annotation surface.
- **Print treatment:** Flattened layer order with labels and no shadow.
- **Example:** A Pod assignment is persisted API state; a kubelet watch observes that state before runtime calls occur.

## Memory Hook

- **Cognitive purpose:** Provide a compact retrieval cue after the accurate model is established.
- **Appropriate use:** A short contrast, phrase, or original analogy that retrieves a known relationship.
- **Inappropriate use:** Using the analogy as proof, stretching it across edge cases, or borrowing recognizable trade dress.
- **Semantic HTML:** `<aside class="pattern memory-hook"><h2>Memory Hook</h2><p class="hook">…</p><p><strong>Precise model:</strong> …</p></aside>`.
- **Accessibility:** The hook and correction are plain text; decorative imagery has empty alt text.
- **Visual treatment:** Warm paper strip with a simple original knot marker.
- **Print treatment:** Thin border and both statements remain together.
- **Example:** “Select centrally; act locally.” Precise model: the scheduler selects a node; the node's kubelet reconciles assigned Pods through the runtime.

## Break Room

- **Cognitive purpose:** Create a safe gap between symptoms and answer so the learner practices investigation.
- **Appropriate use:** A disposable, recoverable failure with known scope and observable signals.
- **Inappropriate use:** Production systems, ambiguous deletion scope, credential exposure, cost risk without consent, or immediate solution disclosure.
- **Semantic HTML:** `<section class="pattern break-room"><h2>…</h2><p>scenario</p><aside class="warning">safety</aside><h3>Symptoms</h3><ul>…</ul><details><summary>Reset procedure</summary>…</details></section>`.
- **Accessibility:** Safety and reset are text; staged hints use meaningful summaries; no timer or forced progression.
- **Visual treatment:** Dashed failure boundary, amber setup, red only for genuine destructive scope.
- **Print treatment:** Reset expands; warning labels and failure boundary remain visible.
- **Example:** Assign a Pod to a node using an image that cannot be pulled, then distinguish successful assignment from failed startup.

## Evidence Desk

- **Cognitive purpose:** Train the distinction among proof, suggestion, unknown, and next useful check.
- **Appropriate use:** Command output, events, conditions, logs, certificates, routes, or configuration.
- **Inappropriate use:** Asking for a conclusion without enough evidence or presenting fabricated output as observed fact.
- **Semantic HTML:** `<section class="pattern evidence-desk"><h2>…</h2><pre aria-label="Evidence">…</pre><ol><li>What does this prove?</li>…</ol></section>`.
- **Accessibility:** Output has a text label and scrolls; prompts are an ordered list; annotations do not rely on highlights alone.
- **Visual treatment:** Graph-paper evidence surface and four fixed question markers: proves, suggests, does not prove, next.
- **Print treatment:** Wrap safe output, preserve whitespace where essential, and avoid splitting evidence from questions.
- **Example:** `spec.nodeName: node-1` proves recorded assignment; it does not prove image pull, container creation, or readiness.

## Incident Desk

- **Cognitive purpose:** Convert a technical investigation into a bounded update another person can act on.
- **Appropriate use:** After evidence collection, mitigation, handoff, resolution, or postmortem work.
- **Inappropriate use:** Requiring an ETA without evidence, encouraging certainty theater, or hiding impact behind component jargon.
- **Semantic HTML:** `<section class="pattern incident-desk"><h2>…</h2><dl><dt>Impact</dt>…</dl><p class="prompt">…</p></section>`.
- **Accessibility:** Template fields are definition-list pairs; any editable worksheet has labels; model language is optional guidance.
- **Visual treatment:** Calm operations-note surface with timestamp, owner, confidence, and next-update anchors.
- **Print treatment:** Worksheet leaves writing space and preserves field labels.
- **Example:** “One training workload is affected. Scheduling completed to node-1; container startup is failing. We are checking image retrieval and node runtime signals. No cluster-wide impact is confirmed.”

## Interview Loop

- **Cognitive purpose:** Practice retrieval, structure, precision, evidence, and tradeoff acknowledgment under conversational pressure.
- **Appropriate use:** Once the learner has direct experience or an inspected system to reference.
- **Inappropriate use:** Memorized model answers, gotcha trivia, or scoring personality and accent.
- **Semantic HTML:** `<section class="pattern interview-loop"><h2>…</h2><blockquote>question</blockquote><h3>Evaluate for</h3><ul>…</ul></section>`.
- **Accessibility:** No mandatory timer; evaluation criteria are visible; spoken practice always has a written alternative.
- **Visual treatment:** Loop arrow around question, evidence, reflection, and retry—not a score badge.
- **Print treatment:** Question and criteria stay together with space for notes.
- **Example:** “Walk me through what happens after a Pod is submitted and explain how you would prove where startup stopped.”

## Production Reality

- **Cognitive purpose:** Prevent a lab abstraction from being mistaken for production architecture or ownership.
- **Appropriate use:** Managed boundaries, HA, automation, cloud networking, policy, monitoring, backup, multi-tenancy, and failure domains.
- **Inappropriate use:** Dismissing the lab as unrealistic or adding a giant production detour before the concept is understood.
- **Semantic HTML:** `<aside class="pattern production-reality"><h2>…</h2><div class="comparison">…</div></aside>` using headings, lists, or a table when mappings repeat.
- **Accessibility:** Lab/production labels are explicit and source order remains meaningful.
- **Visual treatment:** A boundary line separates “In this lab” and “In production,” with shared responsibility markers.
- **Print treatment:** Single-column comparison with repeated labels.
- **Example:** A managed service may operate scheduler processes; customers still investigate workload requests, constraints, node pools, images, and readiness within their boundary.

## Prove It

- **Cognitive purpose:** Convert activity into reviewable, sanitized evidence tied to a capability.
- **Appropriate use:** After observation, recovery, communication, design, or a completed lab gate.
- **Inappropriate use:** Screenshots with no reasoning, fabricated output, secrets, proprietary material, or “proof” based on page completion.
- **Semantic HTML:** `<section class="pattern prove-it"><h2>…</h2><p>artifact</p><h3>Include</h3><ul>…</ul><h3>Redact</h3><ul>…</ul></section>`.
- **Accessibility:** Artifact requirements and redactions are text lists; downloadable templates have descriptive names.
- **Visual treatment:** Evidence receipt with capability, observation, verification, and redaction stamps.
- **Print treatment:** Becomes a checklist with square boxes and full redaction warning.
- **Example:** Preserve a Markdown note containing sanitized Pod state, a responsibility diagram, evidence limits, correction, and verification.

## Retrieval Check

- **Cognitive purpose:** Revisit earlier knowledge before restating it, strengthening long-term recall and connection.
- **Appropriate use:** A prior contrast or responsibility needed in a deeper context.
- **Inappropriate use:** New content disguised as review or exact repetition of the earlier prompt.
- **Semantic HTML:** `<section class="pattern retrieval-check"><h2>Retrieval Check</h2><p>prompt</p><details>…support…</details></section>`.
- **Accessibility:** Optional support is available without time pressure; the earlier lesson link is an ordinary link.
- **Visual treatment:** Return-arrow marker and a small “introduced earlier” reference.
- **Print treatment:** Support expands and the earlier page title/URL is printed.
- **Example:** Before investigating a waiting container, recall what `spec.nodeName` proves and what it cannot prove.

## Contrast Desk

- **Cognitive purpose:** Separate concepts learners commonly collapse by comparing the same dimensions.
- **Appropriate use:** Authentication/authorization, readiness/liveness, request/limit, selection/execution, mitigation/remediation.
- **Inappropriate use:** Concepts that are not actually confusable or tables with unrelated facts.
- **Semantic HTML:** `<section class="pattern contrast-desk"><h2>…</h2><div class="contrast-grid"><article>…</article><article>…</article></div><p class="test">…</p></section>`; use a table for three or more repeated fields.
- **Accessibility:** Left/right labels repeat in source order; no meaning depends on horizontal placement.
- **Visual treatment:** Two restrained semantic columns joined by a shared “test the distinction” prompt.
- **Print treatment:** Columns may stack; labels repeat and the test remains last.
- **Example:** Selection answers “which eligible node?” Execution answers “can this node create and maintain the containers?”

## Cluster Story

- **Cognitive purpose:** Give several concepts a plausible operational context, impact, owner, and reason to communicate.
- **Appropriate use:** A short incident or change narrative that motivates multiple steps without becoming fiction for its own sake.
- **Inappropriate use:** Decorative characters, implausible emergencies, artificial suspense, or narrative details unrelated to the learning outcome.
- **Semantic HTML:** `<article class="pattern cluster-story"><header>…scenario metadata…</header><section>…narrative…</section><aside>Known facts</aside></article>`.
- **Accessibility:** Time, impact, owner, and known facts are textual; chronology uses an ordered list when sequence matters.
- **Visual treatment:** A lightly tinted story rail with time and evidence markers, distinct from real command output.
- **Print treatment:** Chronology remains linear and no background is required.
- **Example:** A release Pod is assigned but never becomes ready; a support engineer must tell the platform team what stage completed and what remains unknown.

## Completion Gate

- **Cognitive purpose:** Define observable readiness to progress instead of equating reading with competence.
- **Appropriate use:** The end of a lesson, lab, module, or phase with an action, explanation, recovery, or artifact.
- **Inappropriate use:** “I read the page,” hidden grading, automatic scroll completion, or a requirement that exposes sensitive data.
- **Semantic HTML:** `<section class="pattern completion-gate"><h2>Completion gate</h2><p>…</p><ul>observable criteria</ul><label><input type="checkbox"> Mark locally after proving this</label></section>`.
- **Accessibility:** Checkbox is optional, labeled, keyboard usable, and never preselected; criteria exist without the control.
- **Visual treatment:** Strong finish line with verified-green used only after explicit learner action.
- **Print treatment:** Empty checkbox and criteria become a paper checklist.
- **Example:** Explain the four-component handoff, show one piece of evidence per boundary, and state one fact that each evidence item does not prove.

## Author review questions

Before accepting a pattern, the reviewer asks:

1. What learner action does this pattern cause?
2. Is this the smallest pattern that supports that action?
3. Does it reveal an answer too early?
4. Does it label evidence and invented examples honestly?
5. Does it preserve the precise model after any analogy or dialogue?
6. Is all essential content available by keyboard, without JavaScript, and in print?
7. Would removing the visual treatment leave coherent semantic HTML?

If the last answer is no, the markup is not ready for styling.
