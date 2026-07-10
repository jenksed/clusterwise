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
    lesson = project.documents_by_id["lesson-from-scheduled-to-running"]
    lab = project.documents_by_id["lab-observe-scheduling-handoff"]
    return f'''
<section class="hero">
  <div class="hero__content">
    <p class="eyebrow">Open-source Kubernetes apprenticeship</p>
    <h1>Build from the machine upward.</h1>
    <p class="hero__lede">Learn to observe Kubernetes, investigate failures from evidence, explain findings precisely, and preserve credible proof of what you can do.</p>
    <div class="hero__actions">
      <a class="button" href="{e(href(route, lesson.route))}">Start the foundation lesson</a>
      <a class="text-link" href="{e(href(route, INDEX_ROUTES['curriculum']))}">Explore all 13 phases</a>
    </div>
  </div>
  <aside class="hero__note" aria-label="Current release scope">
    <p class="pattern__label">Foundation release</p>
    <h2>One complete responsibility trace</h2>
    <p>Follow a Pod from scheduler selection to kubelet and runtime action, then investigate a failure after assignment.</p>
    <a href="{e(href(route, lab.route))}">View the guided lab</a>
  </aside>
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


def curriculum_main(project: Project, route: Path) -> str:
    phases = project.registries["phases"]
    modules = project.registries["modules"]
    phase_docs = project.documents_by_id
    phase_sections = []
    for phase in phases:
        phase_modules = [module for module in modules if module["phase_id"] == phase["id"]]
        phase_doc = phase_docs.get(phase["id"])
        title = f'<a href="{e(href(route, phase_doc.route))}">{e(phase["title"])}</a>' if phase_doc else e(phase["title"])
        module_items = "".join(f'<li><span>{e(module["title"])}</span><small>{e(module["status"])}</small></li>' for module in phase_modules)
        phase_sections.append(f'<section id="{e(phase["id"])}" class="phase-summary"><header><p class="phase-number">Phase {phase["order"]}</p><h2>{title}</h2><p>{e(phase["summary"])}</p></header><ol>{module_items}</ol></section>')
    return f'<div class="index-shell"><header class="index-intro"><p class="eyebrow">13 phases · 76 modules</p><h1>Curriculum overview</h1><p class="lede">From learning method and Linux foundations through Kubernetes the Hard Way, production operations, communication, and a defensible capstone.</p><div class="index-actions"><a href="{e(href(route, INDEX_ROUTES["prerequisites"]))}">Prerequisite map</a><a href="{e(href(route, INDEX_ROUTES["concepts"]))}">Concept map</a><a href="{e(href(route, INDEX_ROUTES["modules"]))}">Module index</a></div></header><div class="curriculum-timeline">{"".join(phase_sections)}</div></div>'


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
    write_page(output, route, render_page(template, route, "Prerequisite map", "Declared capabilities and planned concept revisits for the foundation slice.", prerequisites_main(project, route), simple_crumbs(route, "Prerequisite map", ("Curriculum", INDEX_ROUTES["curriculum"])), "page-index"))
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
