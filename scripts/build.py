#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import os
import shutil
import sys
import tempfile
from pathlib import Path

from lib.project import ROOT, Document, Project, load_project
from lib.render import KIND_INDEX_ROUTES, KIND_LABELS, e, href, load_template, render_breadcrumbs, render_document, render_page, render_resource_cards
from lib.validation import format_result, validate_project
from search_index import build_index


INDEX_ROUTES = {
    "home": Path("index.html"),
    "start-here": Path("start-here/index.html"),
    "path": Path("path/index.html"),
    "curriculum": Path("curriculum/index.html"),
    "phases": Path("curriculum/phases/index.html"),
    "modules": Path("curriculum/modules/index.html"),
    "prerequisites": Path("curriculum/prerequisites/index.html"),
    "concepts": Path("curriculum/concepts/index.html"),
    "lessons": Path("lessons/index.html"),
    "labs": Path("labs/index.html"),
    "vocabulary": Path("vocabulary/index.html"),
    "troubleshooting": Path("troubleshooting/index.html"),
    "hard-way": Path("hard-way/index.html"),
    "interviews": Path("interviews/index.html"),
    "portfolio": Path("portfolio/index.html"),
    "search": Path("search/index.html"),
}


def write_page(output: Path, route: Path, content: str) -> None:
    destination = output / route
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(content, encoding="utf-8")


def simple_crumbs(route: Path, title: str, parent: tuple[str, Path] | None = None) -> str:
    crumbs: list[tuple[str, Path | None]] = [("Home", Path("index.html"))]
    if parent:
        crumbs.append(parent)
    crumbs.append((title, None))
    return render_breadcrumbs(route, crumbs)


def home_main(project: Project, route: Path) -> str:
    lesson = project.documents_by_id["lesson-learning-from-evidence"]
    published_count = sum(1 for sequence in project.registries["path"]["sequences"] if sequence["status"] == "available")
    return f'''
<section class="hero">
  <div class="hero__content">
    <p class="eyebrow">Open-source Kubernetes apprenticeship</p>
    <h1>Build from the machine upward.</h1>
    <p class="hero__lede">Learn to observe Kubernetes, investigate failures from evidence, explain findings precisely, and preserve credible proof of what you can do.</p>
    <div class="hero__actions">
      <a class="button" href="{e(href(route, INDEX_ROUTES['start-here']))}">Start here</a>
      <a class="text-link" href="{e(href(route, INDEX_ROUTES['path']))}">See the full learning path</a>
    </div>
    <p class="hero__scope">New here? <a href="{e(href(route, INDEX_ROUTES['start-here']))}">Start here</a> explains who this is for, what you need, and the exact order to follow.</p>
  </div>
  <aside class="hero__note" aria-label="Current release scope">
    <img class="hero__otto" src="{e(href(route, Path('assets/brand/otto-primary.svg')))}" alt="" width="132" height="115">
    <p class="pattern__label">Foundation release · v0.1</p>
    <h2>Foundations before orchestration</h2>
    <p>{published_count} of 15 capability sequences are available today, from evidence and machine foundations through Kubernetes traffic. Every unexecuted lab remains below lab-validated, and no page is labeled learner-tested or stable.</p>
    <a href="{e(href(route, INDEX_ROUTES['curriculum']))}">See what is published and what is planned</a>
  </aside>
</section>
<section class="home-section resume-panel" data-resume-panel hidden aria-labelledby="resume-heading">
  <p class="eyebrow">Continue where you stopped</p>
  <h2 id="resume-heading" data-resume-title>Your last learning step</h2>
  <p data-resume-context></p>
  <a class="button" data-resume-link href="{e(href(route, lesson.route))}">Continue</a>
</section>
<section class="home-section">
  <p class="eyebrow">The learning cycle</p>
  <h2>Understanding becomes observable work.</h2>
  <ol class="learning-cycle">
    {''.join(f'<li><span>{index + 1}</span>{e(stage)}</li>' for index, stage in enumerate(project.registries['curriculum']['learning_cycle']))}
  </ol>
</section>
<section class="home-section split-section">
  <div>
    <p class="eyebrow">Labs happen in your environment</p>
    <h2>No embedded terminal. No credentials handed over.</h2>
    <p>Clusterwise supplies context, commands, safety, expected state, investigation guidance, cleanup, communication practice, and evidence prompts. You decide when and where to run them.</p>
  </div>
  <div class="serve-note">
    <p class="pattern__label">Read offline</p>
    <pre><code>python3 -m http.server -d site 8080</code></pre>
    <p>Then open http://localhost:8080. Learners do not build the site or install project dependencies.</p>
  </div>
</section>
<section class="home-section">
  <p class="eyebrow">Proof, not page views</p>
  <h2>A completion gate asks what you can demonstrate.</h2>
  <div class="principle-grid">
    <article><h3>Observe</h3><p>Read state, conditions, events, logs, routes, certificates, and processes.</p></article>
    <article><h3>Investigate</h3><p>Separate facts, suggestions, hypotheses, safe tests, and remaining unknowns.</p></article>
    <article><h3>Communicate</h3><p>Write useful tickets, handoffs, incident updates, and interview explanations.</p></article>
    <article><h3>Prove</h3><p>Preserve sanitized diagrams, evidence tables, recovery receipts, and case records.</p></article>
  </div>
</section>
'''


def canonical_start_here_main(project: Project, route: Path) -> str:
    first_sequence = project.registries["path"]["sequences"][0]
    first_doc = project.documents_by_id[first_sequence["steps"][0]["content_id"]]
    return f'''<div class="index-shell start-here">
  <header class="index-intro index-intro--otto">
    <img class="intro-otto" src="{e(href(route, Path('assets/brand/otto-primary.svg')))}" alt="Otto, the Clusterwise octopus learning companion, holding a terminal, a magnifying glass, and a YAML file" width="184" height="160">
    <div><p class="eyebrow">Start here</p><h1>One route. Evidence at every boundary.</h1>
    <p class="lede">Clusterwise begins with the machine beneath Kubernetes, then reuses the same evidence discipline across objects, controllers, scheduling, and traffic.</p>
    <div class="index-actions"><a class="button" href="{e(href(route, first_doc.route))}">Begin the first sequence</a><a class="text-link" href="{e(href(route, INDEX_ROUTES['path']))}">Open the 15-sequence map</a></div></div>
  </header>
  <section class="start-block"><h2>What you need</h2><p>You should be comfortable typing commands in a terminal and willing to inspect their output. Kubernetes knowledge is not required. Later labs name their own disposable Linux, container, or cluster environment; Clusterwise never needs your credentials.</p></section>
  <section class="start-block"><h2>How to work</h2><div class="contrast-grid"><article><h3>Learn before changing state</h3><p>Lessons and worked incidents build the model. Commands answer explicit questions and show what their output proves and does not prove.</p></article><article><h3>Run only bounded labs</h3><p>Labs name the machine, user, state change, safety boundary, expected evidence, reset, and cleanup. An unexecuted lab is labeled honestly.</p></article></div></section>
  <section class="start-block"><h2>Keep one private evidence journal</h2><p>For each meaningful step, record the question, prediction, selected evidence, interpretation, remaining unknown, correction, verification, and any redaction. Page completion is a convenience; capability proof is the goal.</p></section>
  <section class="start-block"><h2>Career material waits for evidence</h2><p>Role mapping, interview practice, and portfolio work remain available, but the required path does not ask you to manufacture professional claims before you have technical work to discuss.</p></section>
  <section class="start-block"><h2>Begin with the learning method</h2><p>{e(first_sequence['why_now'])}</p><p><a class="button" href="{e(href(route, first_doc.route))}">Start: {e(first_doc.title)}</a></p></section>
</div>'''


def path_main(project: Project, route: Path) -> str:
    docs = project.documents_by_id
    capability_map = {record["id"]: record["title"] for record in project.registries["capabilities"]}
    sections = []
    for sequence in project.registries["path"]["sequences"]:
        capability_summary = "".join(
            f'<div><dt>{label}</dt><dd>{e("; ".join(capability_map[item] for item in sequence[field])) if sequence[field] else "None yet"}</dd></div>'
            for label, field in (("Requires", "requires"), ("Builds", "teaches"), ("Proves", "proves"), ("Unlocks", "unlocks"))
        )
        if sequence["steps"]:
            steps = []
            for index, step in enumerate(sequence["steps"], 1):
                doc = docs[step["content_id"]]
                requirement = "Required" if step["required"] else "Optional retrieval"
                steps.append(
                    f'<li data-path-map-id="{e(doc.id)}"><span class="path-step__index">{index}</span><div><p class="path-step__kind">{e(step["mode"].title())} · {requirement}</p>'
                    f'<h3><a href="{e(href(route, doc.route))}">{e(doc.title)}</a></h3><p>{e(doc.data["summary"])}</p></div></li>'
                )
            step_html = '<ol class="path-steps path-steps--sequence">' + "".join(steps) + '</ol>'
        else:
            step_html = '<p class="planned-sequence">This sequence is designed but has no published teaching pages. Planned material is not counted as learner-ready.</p>'
        sections.append(
            f'<section id="{e(sequence["id"])}" class="sequence-map sequence-map--{e(sequence["status"])}"><header><p class="phase-number">Sequence {sequence["order"]} · {e(sequence["status"])}</p>'
            f'<h2>{e(sequence["title"])}</h2><p>{e(sequence["why_now"])}</p></header><dl class="sequence-capabilities">{capability_summary}</dl>{step_html}</section>'
        )
    return f'''<div class="index-shell path-map"><header class="index-intro"><p class="eyebrow">Canonical apprenticeship</p><h1>{e(project.registries['path']['title'])}</h1><p class="lede">{e(project.registries['path']['summary'])}</p><p>Follow required steps in order. Optional retrieval can wait. Planned sequences show the intended destination without pretending unfinished content is available.</p></header>{''.join(sections)}</div>'''


def start_here_main(project: Project, route: Path) -> str:
    docs = project.documents_by_id

    def link(doc_id: str) -> str:
        return e(href(route, docs[doc_id].route))

    def render_steps(steps: list[tuple[str, str, str, str, str]]) -> str:
        items = []
        for number, kind_label, mode, doc_id, description in steps:
            doc = docs[doc_id]
            items.append(
                f'<li class="path-step path-step--{mode}"><div class="path-step__index" aria-hidden="true">{e(number)}</div>'
                f'<div class="path-step__body"><p class="path-step__kind">{e(kind_label)}</p>'
                f'<h3><a href="{link(doc_id)}">{e(doc.title)}</a></h3><p>{e(description)}</p></div></li>'
            )
        return '<ol class="path-steps">' + "".join(items) + "</ol>"

    orientation_steps = render_steps([
        ("1", "Lesson · read", "read", "lesson-learning-from-evidence", "Learn the prediction, observation, interpretation, retrieval, and proof cycle."),
        ("2", "Lesson · read", "read", "lesson-map-career-capabilities", "Turn role descriptions into responsibility, capability, dependency, and evidence targets."),
        ("3", "Design lab · prove", "prove", "lab-build-learning-evidence-plan", "Create the private journal, retrieval prompts, redaction rules, and career-evidence ledger you will use throughout the course."),
        ("4", "Interview + evidence · prove", "prove", "evidence-learning-career-plan", "Publish only a reviewed, bounded plan and practice explaining how you learn."),
    ])
    systems_steps = render_steps([
        ("5", "Lesson · read", "read", "lesson-processes-execution-context", "See every command and container as a process with identity, permissions, files, resources, and lifecycle."),
        ("6", "Lesson + Linux lab", "run", "lesson-services-lifecycle-evidence", "Separate process, service, daemon, manager state, logs, listener, and application behavior."),
        ("7", "Lesson · read", "read", "lesson-address-route-port-path", "Trace address, route, TCP port/socket/listener, refusal, timeout, and HTTP boundaries."),
        ("8", "Lesson · read", "read", "lesson-resolution-before-reachability", "Place DNS/local resolution before the separate reachability and application path."),
        ("9", "Guided lab · run", "run", "lab-trace-local-network-request", "Collect route, listener, TCP, localhost, and HTTP evidence on a loopback-only endpoint."),
        ("10", "Failure lab · run", "run", "lab-recover-missing-listener", "Investigate and recover a validated refusal without changing shared networking."),
        ("11", "Lesson + lab", "run", "lesson-identities-trust-chains", "Map requested identity, SANs, issuer chain, trust anchor, validity, and authentication boundaries."),
        ("12", "Lesson + lab", "run", "lesson-containers-are-isolated-processes", "Connect images and runtimes to host-kernel processes, namespaces, cgroups, listeners, and application health."),
        ("13", "Troubleshooting · read", "read", "troubleshooting-systems-first-response", "Use one layered first-response method across process, service, DNS, network, TLS, and runtime failures."),
        ("14", "Interview + evidence · prove", "prove", "evidence-systems-foundations-casebook", "Assemble only executed evidence, mark unexecuted labs, and practice the full systems explanation."),
    ])
    cluster_steps = render_steps([
        ("15", "Lesson · read", "read", "lesson-from-scheduled-to-running", "Trace scheduler selection, API assignment, kubelet observation, and runtime action."),
        ("16", "Guided lab · run", "run", "lab-observe-scheduling-handoff", "Collect assignment, container-state, and event evidence in a disposable cluster."),
        ("17", "Failure lab · run", "run", "lab-scheduled-not-running", "Investigate a startup failure after assignment succeeds, then recover it."),
        ("18", "Troubleshooting · read", "read", "troubleshooting-scheduled-not-running", "Rehearse the first-response method for the same component boundary."),
        ("19", "Interview practice", "read", "interview-explain-scheduling-handoff", "Explain the boundary using evidence rather than memorized component definitions."),
        ("20", "Portfolio evidence", "prove", "evidence-scheduling-handoff-record", "Build a sanitized investigation record with verification and production limitations."),
        ("21", "Optional depth", "read", "kth-worker-responsibility-boundary", "Connect the model to a pinned Kubernetes the Hard Way worker procedure."),
    ])
    workload_steps = render_steps([
        ("22", "Lesson · read", "read", "lesson-controllers-rollouts", "Trace Deployment, ReplicaSet revisions, rolling updates, conditions, and controlled rollback."),
        ("23", "Lesson · read", "read", "lesson-workload-health-signals", "Assign startup, readiness, liveness, and external verification to their consumers and actions."),
        ("24", "Recovery lab · run", "run", "lab-rollout-probe-recovery", "Reproduce a readiness-stalled rollout, investigate it from evidence, and recover through the controller."),
        ("25", "Lesson · read", "read", "lesson-jobs-completion-semantics", "Reason about Job completion, retries, CronJob schedules, concurrency, and rerun safety."),
        ("26", "Lesson · read", "read", "lesson-stateful-daemon-workloads", "Choose between stable ordinal identity and eligible-node coverage, and read each controller's evidence."),
        ("27", "Guided lab · run", "run", "lab-observe-workload-patterns", "Observe Job, CronJob, StatefulSet, and DaemonSet objectives side by side in one disposable namespace."),
        ("28", "Lesson · read", "read", "lesson-scheduling-constraints", "Follow filtering and scoring, read FailedScheduling censuses, and investigate Pending safely."),
        ("29", "Lesson · read", "read", "lesson-requests-limits-pressure", "Connect requests to placement and QoS, limits to throttling and OOM, and pressure to eviction."),
        ("30", "Investigation lab · run", "run", "lab-scheduling-resource-pressure", "Diagnose and correct two seeded unschedulable Pods without touching any node."),
        ("31", "Troubleshooting · read", "read", "troubleshooting-workloads-scheduling", "Apply one first-response method across rollout, probe, batch, pattern, scheduling, and resource failures."),
        ("32", "Interview + evidence · prove", "prove", "evidence-workloads-scheduling-record", "Assemble the workload operations record and practice the full workloads interview loop."),
    ])
    networking_steps = render_steps([
        ("33", "Lesson · read", "read", "lesson-pod-network-model", "Build the per-Pod IP model: namespaces, veth, CNI responsibility, and the reachability fork."),
        ("34", "Lesson · read", "read", "lesson-services-endpointslices", "Trace name, ClusterIP, dataplane, EndpointSlices, and readiness gating as one path."),
        ("35", "Guided lab · run", "run", "lab-trace-service-request", "Capture the healthy hop-by-hop trail, then diagnose a seeded selector defect from evidence."),
        ("36", "Lesson · read", "read", "lesson-kubernetes-dns-resolution", "Learn record forms, resolv.conf search expansion, and the control-name discipline."),
        ("37", "Guided lab · run", "run", "lab-resolve-service-names", "Predict four lookups on paper, watch one fail by design, and explain it from the search list."),
        ("38", "Lesson · read", "read", "lesson-north-south-path", "Follow external traffic through NodePort, LoadBalancer, and ingress/gateway layers with owners per hop."),
        ("39", "Lesson · read", "read", "lesson-network-policy-boundaries", "Reason about isolation, additive allow-lists, DNS egress, and the CNI enforcement dependency."),
        ("40", "Guided lab · run", "run", "lab-expose-and-restrict", "Expose a workload through a NodePort, draw a policy boundary, and verify it with should-fail traffic."),
        ("41", "Troubleshooting · read", "read", "troubleshooting-kubernetes-networking", "Use the two-test fork and hop walking to localize any connectivity failure to its layer."),
        ("42", "Interview + evidence · prove", "prove", "evidence-kubernetes-networking-record", "Assemble the networking trace record and practice the end-to-end interview narrative."),
    ])

    careers = [
        ("Kubernetes &amp; cloud support", "Triage, evidence collection, safe mitigation, customer communication, and escalation."),
        ("Technical &amp; product support", "Application-versus-platform boundaries, API behavior, auth, configuration, and workload failures."),
        ("Platform &amp; junior DevOps", "Cluster lifecycle, reliability, deployment, observability, and recovery reasoning."),
        ("Customer-facing technical roles", "Scoping impact, communicating uncertainty, and writing useful handoffs without overstating findings."),
    ]
    career_cards = "".join(f'<article><h3>{title}</h3><p>{text}</p></article>' for title, text in careers)

    return f'''<div class="index-shell start-here">
  <header class="index-intro index-intro--otto">
    <img class="intro-otto" src="{e(href(route, Path('assets/brand/otto-primary.svg')))}" alt="Otto, the Clusterwise octopus learning companion, holding a terminal, a magnifying glass, and a YAML file" width="184" height="160">
    <div>
    <p class="eyebrow">Start here</p>
    <h1>Your first path through Clusterwise</h1>
    <p class="lede">Clusterwise teaches you to observe Kubernetes, investigate failures from evidence, explain them precisely, and preserve proof of what you can do &mdash; building from the machine upward, not from memorized commands.</p>
    <div class="index-actions"><a class="button" href="{link('lesson-learning-from-evidence')}">Begin step 1</a><a class="text-link" href="{e(href(route, INDEX_ROUTES['curriculum']))}">See the full 13-phase plan</a></div>
    </div>
  </header>

  <section class="start-block" aria-labelledby="who-heading">
    <h2 id="who-heading">Who this is for</h2>
    <p>Motivated learners building toward roles that involve Kubernetes: support, cloud support, technical and product support, platform and infrastructure support, junior platform engineering, and DevOps-adjacent operations. You are assumed to be intelligent and willing to work, but not to already think like a Kubernetes engineer.</p>
    <div class="principle-grid start-careers">{career_cards}</div>
  </section>

  <section class="start-block" aria-labelledby="need-heading">
    <h2 id="need-heading">What you need first</h2>
    <p>No Kubernetes knowledge is required. The path begins with learning practice, process and service foundations, networking, DNS, trust, and containers before the first cluster sequence. For labs you provide your own disposable environment; Clusterwise never touches your machine, credentials, or cluster.</p>
    <ul class="start-checklist">
      <li><strong>A terminal</strong> you are comfortable typing into.</li>
      <li><strong>Later:</strong> a disposable systemd Linux VM, local container runtime, and single-node Kubernetes cluster for environment-specific labs.</li>
      <li><strong>A plain-text notes file or repository</strong> to keep a short learning journal and sanitized evidence.</li>
      <li><strong>No accounts, no cloud spend, no build step.</strong> The reading works fully offline.</li>
    </ul>
  </section>

  <section class="start-block" aria-labelledby="how-heading">
    <h2 id="how-heading">Lessons teach; labs are where you work</h2>
    <p>Two kinds of page do two different jobs. Keep the distinction clear as you go:</p>
    <div class="contrast-grid">
      <article><h3>Lessons, troubleshooting, interviews</h3><p>Read-only. They build the model, the vocabulary, the evidence reasoning, and the language. They change nothing on any machine. Read these before you touch a cluster.</p></article>
      <article><h3>Labs</h3><p>Work you run yourself in your own disposable environment. They carry safety context, expected state, cleanup, and recovery. Only run state-changing commands in the disposable namespaces each lab names.</p></article>
    </div>
    <p class="start-note">Inside a lesson you will meet recurring aids: a <strong>Brain Check</strong> asks you to predict before revealing an answer, a <strong>Wrong Turn</strong> corrects a plausible misconception, and a <strong>Completion Gate</strong> states what you must be able to demonstrate before moving on. Use them; they are the point, not decoration.</p>
  </section>

  <section class="start-block" aria-labelledby="path-heading">
    <h2 id="path-heading">The published path, in order</h2>
    <p>The published path spans orientation, systems foundations, the first cluster boundary, and the complete workloads-and-scheduling phase. Follow the sequence; pages marked <em>run</em> require the environment named by that lab, and unexecuted variations stay visibly labeled.</p>
    <h3>Phase 0 · Learn and aim</h3>
    {orientation_steps}
    <h3>Phase 1 · Build the machine-upward model</h3>
    {systems_steps}
    <h3>Phase 2 · Apply it to the first cluster boundary</h3>
    {cluster_steps}
    <h3>Phase 3 · Operate workloads, placement, and resources</h3>
    {workload_steps}
    <h3>Phase 4 · Trace the network end to end</h3>
    {networking_steps}
  </section>

  <section class="start-block" aria-labelledby="evidence-heading">
    <h2 id="evidence-heading">Keep a journal and preserve evidence</h2>
    <p>After each step, write a few sentences in your journal: what you predicted, what you observed, what surprised you, and one thing you still cannot explain. In the labs, save sanitized command output and a short interpretation. Redact tokens, kubeconfig content, private endpoints, and any workplace or customer identifiers. Good evidence explains what it proves; a screenshot with no explanation does not.</p>
  </section>

  <section class="start-block" aria-labelledby="next-heading">
    <h2 id="next-heading">When you finish, and when you return</h2>
    <p>Finish each module at its evidence-based gate, not when the page ends. The systems casebook, the scheduling investigation record, the workload operations record, and the networking trace record are the current path's cumulative proof. Continue through the <a href="{e(href(route, INDEX_ROUTES['curriculum']))}">curriculum overview</a> only where a module is marked available.</p>
    <p><a class="button" href="{link('lesson-learning-from-evidence')}">Begin step 1 now</a></p>
  </section>
</div>'''


def curriculum_main(project: Project, route: Path) -> str:
    phases = project.registries["phases"]
    modules = project.registries["modules"]
    phase_docs = project.documents_by_id
    published = [module for module in modules if module["id"] in phase_docs]
    phase_sections = []
    for phase in phases:
        phase_modules = [module for module in modules if module["phase_id"] == phase["id"]]
        phase_doc = phase_docs.get(phase["id"])
        title = f'<a href="{e(href(route, phase_doc.route))}">{e(phase["title"])}</a>' if phase_doc else e(phase["title"])
        module_items = []
        for module in phase_modules:
            module_doc = phase_docs.get(module["id"])
            if module_doc is not None:
                name = f'<a href="{e(href(route, module_doc.route))}">{e(module["title"])}</a>'
                badge = '<small class="status-tag status-tag--available">Available now</small>'
            else:
                name = f'<span>{e(module["title"])}</span>'
                badge = '<small class="status-tag status-tag--planned">In development</small>'
            module_items.append(f'<li>{name}{badge}</li>')
        phase_sections.append(f'<section id="{e(phase["id"])}" class="phase-summary"><header><p class="phase-number">Phase {phase["order"]}</p><h2>{title}</h2><p>{e(phase["summary"])}</p></header><ol>{"".join(module_items)}</ol></section>')
    published_note = ", ".join(sorted(module["title"] for module in published)) or "none yet"
    status_banner = (
        '<aside class="status-summary" aria-label="Curriculum completion status">'
        f'<p class="eyebrow">Honest status</p>'
        f'<p><strong>Published today: {len(published)} of {len(modules)} modules</strong> ({e(published_note)}). '
        f'The remaining {len(modules) - len(published)} modules across {sum(1 for phase in phases if phase["id"] not in phase_docs)} phases are designed and in development. '
        'Modules marked <span class="status-tag status-tag--planned">In development</span> are not yet readable; only '
        '<span class="status-tag status-tag--available">Available now</span> modules link to real content.</p>'
        f'<p><a class="text-link" href="{e(href(route, INDEX_ROUTES["start-here"]))}">Start here for the recommended path &rarr;</a></p>'
        '</aside>'
    )
    return f'<div class="index-shell"><header class="index-intro"><p class="eyebrow">13 phases · 76 modules planned</p><h1>Curriculum overview</h1><p class="lede">From learning method and Linux foundations through Kubernetes the Hard Way, production operations, communication, and a defensible capstone. This page shows the full plan and marks exactly what you can read today.</p>{status_banner}<div class="index-actions"><a href="{e(href(route, INDEX_ROUTES["prerequisites"]))}">Prerequisite map</a><a href="{e(href(route, INDEX_ROUTES["concepts"]))}">Concept map</a><a href="{e(href(route, INDEX_ROUTES["modules"]))}">Module index</a></div></header><div class="curriculum-timeline">{"".join(phase_sections)}</div></div>'


def registry_index_main(project: Project, route: Path, registry_name: str, title: str, summary: str) -> str:
    records = project.registries[registry_name]
    docs = project.documents_by_id
    items = []
    for record in records:
        doc = docs.get(record["id"])
        label = record.get("term") or record.get("title") or record["id"]
        title_html = f'<a href="{e(href(route, doc.route))}">{e(label)}</a>' if doc else e(label)
        record_summary = record.get("summary") or record.get("plain_definition") or ""
        phase = project.phases_by_id.get(record.get("phase_id", ""), {}).get("title", "")
        items.append(f'<li id="{e(record["id"])}" class="resource-row"><div><p class="resource-kind">{e(phase or registry_name.rstrip("s").title())}</p><h2>{title_html}</h2><p>{e(record_summary)}</p></div><span class="status">{e(record.get("status", "proposed"))}</span></li>')
    return f'<div class="index-shell"><header class="index-intro"><p class="eyebrow">Curriculum discovery</p><h1>{e(title)}</h1><p class="lede">{e(summary)}</p></header><ul class="resource-list resource-list--index">{"".join(items)}</ul></div>'


def resource_index_main(project: Project, route: Path, kind: str, title: str, summary: str) -> str:
    docs = sorted([doc for doc in project.documents if doc.kind == kind], key=lambda item: item.title.lower())
    return f'<div class="index-shell"><header class="index-intro"><p class="eyebrow">{e(KIND_LABELS[kind])}</p><h1>{e(title)}</h1><p class="lede">{e(summary)}</p></header>{render_resource_cards(project, route, docs)}</div>'


def prerequisites_main(project: Project, route: Path) -> str:
    deps = project.registries["dependencies"]
    rows = []
    for resource_id, capabilities in deps["capability_prerequisites"].items():
        doc = project.documents_by_id.get(resource_id)
        if not doc:
            continue
        rows.append(f'<tr><th scope="row"><a href="{e(href(route, doc.route))}">{e(doc.title)}</a></th><td>{e(" ".join(capabilities))}</td></tr>')
    revisit = "".join(f'<li><strong>{e(edge["from"])}</strong> → <strong>{e(edge["to"])}</strong><span>{e(edge["purpose"])}</span></li>' for edge in deps["future_revisit_edges"])
    return f'<div class="index-shell"><header class="index-intro"><p class="eyebrow">Learning dependencies</p><h1>Prerequisite map</h1><p class="lede">The foundation declares capability prerequisites explicitly and returns to the same concepts later at greater depth.</p></header><div class="table-scroll" role="region" aria-label="Foundation prerequisites" tabindex="0"><table><thead><tr><th>Resource</th><th>Capability required first</th></tr></thead><tbody>{"".join(rows)}</tbody></table></div><section><h2>Planned revisits</h2><ul class="relationship-list">{revisit}</ul></section></div>'


def concepts_main(project: Project, route: Path) -> str:
    items = []
    for concept in project.registries["concepts"]:
        intro = project.documents_by_id.get(concept["first_introduction"])
        intro_link = f'<a href="{e(href(route, intro.route))}">{e(intro.title)}</a>' if intro else e(concept["first_introduction"])
        reinforcement = []
        for ref in concept["reinforcement_locations"]:
            doc = project.documents_by_id.get(ref)
            reinforcement.append(f'<a href="{e(href(route, doc.route))}">{e(doc.title)}</a>' if doc else e(ref))
        items.append(f'<article id="{e(concept["id"])}" class="concept-row"><h2>{e(concept["title"])}</h2><p>{e(concept["summary"])}</p><dl><div><dt>Introduced</dt><dd>{intro_link}</dd></div><div><dt>Reinforced</dt><dd>{" · ".join(reinforcement)}</dd></div></dl></article>')
    return f'<div class="index-shell"><header class="index-intro"><p class="eyebrow">Coverage, not a glossary</p><h1>Concept map</h1><p class="lede">Each concept identifies where it begins and where it returns through observation, failure, investigation, communication, and proof.</p></header><div class="concept-list">{"".join(items)}</div></div>'


def search_main(route: Path) -> str:
    return f'''
<div class="index-shell search-page">
  <header class="index-intro">
    <p class="eyebrow">Offline, local, optional</p>
    <h1>Search Clusterwise</h1>
    <p class="lede">Search titles, terms, headings, summaries, and selected page text. The index stays in this site and no query is sent to a service.</p>
  </header>
  <form id="search-form" class="search-form" role="search">
    <label for="search-query">Search the curriculum</label>
    <div><input id="search-query" name="q" type="search" autocomplete="off" spellcheck="false"><button type="submit">Search</button></div>
  </form>
  <p id="search-status" class="search-status" aria-live="polite">Enter a term such as scheduler, assignment, or Waiting.</p>
  <ol id="search-results" class="search-results"></ol>
  <noscript><p class="no-js-note"><strong>Search needs JavaScript to read the local index.</strong> All indexes and navigation remain available. Start with <a href="{e(href(route, INDEX_ROUTES['curriculum']))}">the curriculum overview</a>, <a href="{e(href(route, INDEX_ROUTES['lessons']))}">lessons</a>, or <a href="{e(href(route, INDEX_ROUTES['vocabulary']))}">vocabulary</a>.</p></noscript>
</div>
'''


def build_site(output: Path, root: Path = ROOT) -> int:
    project = load_project(root)
    validation = validate_project(project)
    if not validation.ok:
        print(format_result(validation), file=sys.stderr)
        return 1
    template = load_template(root)
    output.mkdir(parents=True, exist_ok=True)

    route = INDEX_ROUTES["home"]
    write_page(output, route, render_page(template, route, "Clusterwise", project.registries["curriculum"]["promise"], home_main(project, route), "", "page-home"))

    route = INDEX_ROUTES["start-here"]
    start_here_summary = "New to Clusterwise? The recommended order, what you need, the difference between lessons and labs, and where to begin."
    write_page(output, route, render_page(template, route, "Start here", start_here_summary, canonical_start_here_main(project, route), simple_crumbs(route, "Start here"), "page-index"))

    route = INDEX_ROUTES["path"]
    write_page(output, route, render_page(template, route, "Learning path", project.registries["path"]["summary"], path_main(project, route), simple_crumbs(route, "Learning path"), "page-index"))

    route = INDEX_ROUTES["curriculum"]
    write_page(output, route, render_page(template, route, "Curriculum overview", "Explore all 13 Clusterwise learning phases and 76 modules.", curriculum_main(project, route), simple_crumbs(route, "Curriculum overview"), "page-index"))

    registry_pages = [
        ("phases", "phases", "Curriculum phases", "Review the broad learning journey and see which phase currently contains complete foundation material."),
        ("modules", "modules", "Module index", "Review every module-level capability area without generating shallow lesson pages."),
        ("vocabulary", "vocabulary", "Vocabulary index", "Professional language is introduced, reinforced, contrasted, and used in real investigation and communication."),
    ]
    for route_key, registry_name, title, summary in registry_pages:
        route = INDEX_ROUTES[route_key]
        parent = ("Curriculum", INDEX_ROUTES["curriculum"]) if route_key in {"phases", "modules"} else None
        main = registry_index_main(project, route, registry_name, title, summary)
        write_page(output, route, render_page(template, route, title, summary, main, simple_crumbs(route, title, parent), "page-index"))

    route = INDEX_ROUTES["prerequisites"]
    write_page(output, route, render_page(template, route, "Prerequisite map", "Declared capabilities and planned concept revisits across the published path.", prerequisites_main(project, route), simple_crumbs(route, "Prerequisite map", ("Curriculum", INDEX_ROUTES["curriculum"])), "page-index"))
    route = INDEX_ROUTES["concepts"]
    write_page(output, route, render_page(template, route, "Concept map", "Where foundation concepts are introduced and reinforced.", concepts_main(project, route), simple_crumbs(route, "Concept map", ("Curriculum", INDEX_ROUTES["curriculum"])), "page-index"))

    resource_pages = [
        ("lessons", "lesson", "Lesson index", "Complete learning units with mental models, prediction, evidence, precision, production translation, and completion gates."),
        ("labs", "lab", "Lab index", "External guided and failure exercises with context, safety, evidence, cleanup, and recovery."),
        ("troubleshooting", "troubleshooting", "Troubleshooting index", "First-response guidance that separates symptoms, evidence, hypotheses, mitigation, remediation, and verification."),
        ("hard-way", "kth", "Kubernetes the Hard Way companion", "Original context and verification around a pinned external upstream procedure."),
        ("interviews", "interview", "Interview practice", "Criteria-based explanations grounded in work you observed and performed."),
        ("portfolio", "evidence", "Portfolio evidence", "Sanitized artifacts that prove capability without fabricating production experience."),
    ]
    for route_key, kind, title, summary in resource_pages:
        route = INDEX_ROUTES[route_key]
        write_page(output, route, render_page(template, route, title, summary, resource_index_main(project, route, kind, title, summary), simple_crumbs(route, title), "page-index"))

    route = INDEX_ROUTES["search"]
    script = '<script defer src="../assets/js/search.js"></script>'
    write_page(output, route, render_page(template, route, "Search", "Search the local Clusterwise index without sending a query to a service.", search_main(route), simple_crumbs(route, "Search"), "page-index", script))

    for doc in project.documents:
        main, breadcrumbs = render_document(project, doc)
        page = render_page(template, doc.route, doc.title, doc.data["summary"], main, breadcrumbs, f"page-{doc.kind}")
        write_page(output, doc.route, page)

    assets = output / "assets"
    shutil.copytree(root / "styles", assets / "css", dirs_exist_ok=True)
    shutil.copytree(root / "static" / "js", assets / "js", dirs_exist_ok=True)
    shutil.copytree(root / "static" / "svg", assets / "svg", dirs_exist_ok=True)
    shutil.copytree(root / "static" / "downloads", assets / "downloads", dirs_exist_ok=True)
    shutil.copytree(root / "lab-system", assets / "lab-system", dirs_exist_ok=True, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    shutil.copytree(root / "static" / "brand", assets / "brand", dirs_exist_ok=True)
    shutil.copytree(root / "static" / "fonts", assets / "fonts", dirs_exist_ok=True)
    build_index(assets / "search" / "index.json", root)
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Build the complete Clusterwise static site.")
    parser.add_argument("--output", type=Path, default=ROOT / "site")
    args = parser.parse_args()
    output = args.output.resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    temp = Path(tempfile.mkdtemp(prefix=f".{output.name}-", dir=output.parent))
    try:
        status = build_site(temp)
        if status:
            return status
        if output.exists():
            shutil.rmtree(output)
        temp.replace(output)
        print(f"Built Clusterwise into {output}")
        return 0
    finally:
        if temp.exists():
            shutil.rmtree(temp)


if __name__ == "__main__":
    raise SystemExit(main())
