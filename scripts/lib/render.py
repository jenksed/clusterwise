from __future__ import annotations

import html
import json
import os
import posixpath
from pathlib import Path
from string import Template
from typing import Any, Iterable

from .project import Document, Project, ROOT, rel_asset_prefix, slugify


KIND_LABELS = {
    "phase": "Curriculum phase",
    "module": "Module",
    "lesson": "Concept lesson",
    "lab": "External lab",
    "vocabulary": "Vocabulary",
    "troubleshooting": "Troubleshooting",
    "kth": "Kubernetes the Hard Way companion",
    "interview": "Interview practice",
    "evidence": "Portfolio evidence",
}

KIND_INDEX_ROUTES = {
    "phase": Path("curriculum/phases/index.html"),
    "module": Path("curriculum/modules/index.html"),
    "lesson": Path("lessons/index.html"),
    "lab": Path("labs/index.html"),
    "vocabulary": Path("vocabulary/index.html"),
    "troubleshooting": Path("troubleshooting/index.html"),
    "kth": Path("hard-way/index.html"),
    "interview": Path("interviews/index.html"),
    "evidence": Path("portfolio/index.html"),
}

PRIMARY_NAV = (
    ("Start here", Path("start-here/index.html")),
    ("Learning path", Path("path/index.html")),
    ("Curriculum", Path("curriculum/index.html")),
    ("Labs", Path("labs/index.html")),
    ("Vocabulary", Path("vocabulary/index.html")),
    ("Troubleshooting", Path("troubleshooting/index.html")),
    ("Search", Path("search/index.html")),
)


def e(value: Any) -> str:
    return html.escape(str(value), quote=True)


def safe_external_href(value: str) -> str:
    if value == "" or value.startswith("https://"):
        return value
    raise ValueError(f"Unsafe external URL: {value!r}")


def href(current_route: Path, target_route: Path, fragment: str = "") -> str:
    value = posixpath.relpath(target_route.as_posix(), current_route.parent.as_posix() or ".")
    if fragment:
        value += f"#{fragment}"
    return value


def render_primary_nav(current_route: Path) -> str:
    items = []
    current_top = current_route.parts[0] if len(current_route.parts) > 1 else ""
    for label, route in PRIMARY_NAV:
        target_top = route.parts[0]
        current = current_top == target_top or (current_route == Path("index.html") and False)
        attr = ' aria-current="page"' if current else ""
        items.append(f'<li><a href="{e(href(current_route, route))}"{attr}>{e(label)}</a></li>')
    return '<ul class="primary-nav__list">' + "".join(items) + "</ul>"


def render_breadcrumbs(current_route: Path, crumbs: list[tuple[str, Path | None]]) -> str:
    items = []
    for index, (label, route) in enumerate(crumbs):
        if route is None or index == len(crumbs) - 1:
            items.append(f'<li aria-current="page">{e(label)}</li>')
        else:
            items.append(f'<li><a href="{e(href(current_route, route))}">{e(label)}</a></li>')
    return '<nav class="breadcrumbs" aria-label="Breadcrumb"><ol>' + "".join(items) + "</ol></nav>"


def render_list(items: Iterable[Any], ordered: bool = False, class_name: str = "") -> str:
    tag = "ol" if ordered else "ul"
    class_attr = f' class="{e(class_name)}"' if class_name else ""
    return f"<{tag}{class_attr}>" + "".join(f"<li>{e(item)}</li>" for item in items) + f"</{tag}>"


def render_definition_list(items: list[tuple[str, Any]], class_name: str = "meta-list") -> str:
    pairs = []
    for label, value in items:
        if value is None or value == "" or value == []:
            continue
        display = ", ".join(map(str, value)) if isinstance(value, list) else str(value)
        pairs.append(f"<div><dt>{e(label)}</dt><dd>{e(display)}</dd></div>")
    return f'<dl class="{e(class_name)}">' + "".join(pairs) + "</dl>"


def _section_open(block_type: str, title: str, anchor: str, tag: str = "section") -> str:
    label = block_type.replace("_", " ").title()
    return f'<{tag} id="{e(anchor)}" class="pattern pattern--{e(block_type)}"><p class="pattern__label">{e(label)}</p><h2>{e(title)}</h2>'


def render_block(block: dict[str, Any], anchor: str, asset_prefix: str, page_id: str, index: int) -> str:
    block_type = block["type"]
    title = block.get("title", "")
    if block_type in {"prose", "note", "under_the_hood", "memory_hook", "production_reality", "retrieval_check"}:
        class_name = "content-section" if block_type == "prose" else f"pattern pattern--{block_type}"
        label = "" if block_type == "prose" else f'<p class="pattern__label">{e(block_type.replace("_", " ").title())}</p>'
        paragraphs = "".join(f"<p>{e(item)}</p>" for item in block["paragraphs"])
        return f'<section id="{e(anchor)}" class="{e(class_name)}">{label}<h2>{e(title)}</h2>{paragraphs}</section>'
    if block_type == "heading":
        level = int(block["level"])
        return f'<h{level} id="{e(block["id"])}">{e(block["text"])}</h{level}>'
    if block_type == "list":
        return render_list(block["items"], ordered=block["style"] == "ordered", class_name="learning-list")
    if block_type in {"evidence_desk", "incident_desk", "interview_loop", "prove_it", "completion_gate"}:
        content = _section_open(block_type, title, anchor)
        content += f'<p class="pattern__prompt">{e(block["prompt"])}</p>{render_list(block["items"])}'
        if block.get("redact"):
            content += f'<h3>Redact or protect</h3>{render_list(block["redact"])}'
        if block_type == "completion_gate":
            progress_id = f"{page_id}:completion"
            content += f'<div class="progress-control"><label><input type="checkbox" data-progress-id="{e(progress_id)}"> Mark locally after you can prove this gate</label><p class="progress-note">Stored only in this browser when local storage is available. This check does not grade or verify your work.</p></div>'
        return content + "</section>"
    if block_type == "brain_check":
        content = _section_open(block_type, title, anchor)
        content += f'<p class="pattern__prompt">{e(block["prompt"])}</p><details><summary>Compare your prediction</summary><p><strong>Answer:</strong> {e(block["answer"])}</p>{render_list(block["reasoning"])}</details>'
        return content + "</section>"
    if block_type == "wrong_turn":
        content = _section_open(block_type, title, anchor, "aside")
        content += f'<blockquote>{e(block["claim"])}</blockquote><dl class="reasoning-list"><div><dt>Why it sounds plausible</dt><dd>{e(block["why_plausible"])}</dd></div><div><dt>Accurate part</dt><dd>{e(block["accurate_part"])}</dd></div><div><dt>More precise model</dt><dd>{e(block["correction"])}</dd></div><div><dt>Why it matters operationally</dt><dd>{e(block["operational_consequence"])}</dd></div></dl>'
        return content + "</aside>"
    if block_type == "say_it_precisely":
        content = _section_open(block_type, title, anchor)
        content += f'<div class="precision-grid"><div><h3>Avoid</h3><p>{e(block["avoid"])}</p></div><div><h3>Prefer</h3><p>{e(block["prefer"])}</p></div></div><p><strong>Why:</strong> {e(block["why"])}</p>'
        return content + "</section>"
    if block_type == "component_conversation":
        lines = "".join(f'<li><strong>{e(line["speaker"])}:</strong> {e(line["line"])}</li>' for line in block["lines"])
        return f'<figure id="{e(anchor)}" class="pattern pattern--component_conversation"><figcaption><span class="pattern__label">Component Conversation</span><strong>{e(title)}</strong><span>{e(block["conceptual_notice"])}</span></figcaption><ol class="conversation">{lines}</ol><p class="precise-model"><strong>Precise model:</strong> {e(block["precise_model"])}</p></figure>'
    if block_type == "contrast_desk":
        content = _section_open(block_type, title, anchor)
        content += f'<div class="contrast-grid"><article><h3>{e(block["left_label"])}</h3><p>{e(block["left_text"])}</p></article><article><h3>{e(block["right_label"])}</h3><p>{e(block["right_text"])}</p></article></div><p class="pattern__prompt"><strong>Test the distinction:</strong> {e(block["test"])}</p>'
        return content + "</section>"
    if block_type == "break_room":
        content = _section_open(block_type, title, anchor)
        content += f'<p>{e(block["scenario"])}</p><p class="inline-warning"><strong>Safety:</strong> {e(block["safety"])}</p><h3>Initial symptoms</h3>{render_list(block["symptoms"])}<details><summary>Reset procedure</summary><p>{e(block["reset"])}</p></details>'
        return content + "</section>"
    if block_type == "cluster_story":
        content = _section_open(block_type, title, anchor, "article")
        content += f'<p>{e(block["scenario"])}</p><h3>Timeline</h3>{render_list(block["timeline"], ordered=True)}<h3>Known facts</h3>{render_list(block["known_facts"])}<p><strong>Your role:</strong> {e(block["learner_role"])}</p>'
        return content + "</article>"
    if block_type == "warning":
        icon = "!" if block["severity"] == "danger" else "i"
        return f'<aside id="{e(anchor)}" class="warning warning--{e(block["severity"])}" aria-labelledby="{e(anchor)}-title"><span class="warning__mark" aria-hidden="true">{icon}</span><div><p class="pattern__label">{e(block["severity"].title())}</p><h2 id="{e(anchor)}-title">{e(title)}</h2><p>{e(block["text"])}</p></div></aside>'
    if block_type == "diagram":
        src = asset_prefix + block["src"]
        descriptions = render_list(block["long_description"], ordered=True)
        return f'<figure id="{e(anchor)}" class="diagram"><img src="{e(src)}" alt="{e(block["alt"])}" loading="lazy"><figcaption>{e(title)}</figcaption><details class="diagram__description"><summary>Read the diagram description</summary>{descriptions}</details></figure>'
    if block_type == "command":
        context = block["context"]
        code_id = f"command-{slugify(page_id)}-{index}"
        state = "Yes" if context["changes_state"] else "No"
        rerun = "Yes" if context["safe_to_rerun"] else "No"
        meta_items = [("Machine", context["machine"]), ("User", context["user"]), ("Directory", context["directory"]), ("Purpose", context["purpose"]), ("Changes state", state), ("Safe to rerun", rerun)]
        content = f'<section id="{e(anchor)}" class="command-block {"command-block--stateful" if context["changes_state"] else "command-block--read-only"}"><header><div><p class="pattern__label">Command context</p><h2>{e(title)}</h2></div><button class="copy-button js-only" type="button" data-copy-target="{e(code_id)}">Copy command</button></header>{render_definition_list(meta_items, "command-meta")}'
        if context.get("risk"):
            content += f'<p class="command-risk"><strong>Risk:</strong> {e(context["risk"])}</p>'
        content += f'<pre class="command" tabindex="0"><code id="{e(code_id)}">{e(block["command"])}</code></pre><p>{e(block["explanation"])}</p><p class="expected"><strong>Expected state:</strong> {e(block["expected_state"])}</p>'
        if context.get("recovery"):
            content += f'<p><strong>Recovery:</strong> {e(context["recovery"])}</p>'
        if context.get("verification"):
            content += f'<p><strong>Verification:</strong> {e(context["verification"])}</p>'
        return content + "</section>"
    if block_type == "output":
        return f'<section id="{e(anchor)}" class="output-block"><p class="pattern__label">Output</p><h2>{e(title)}</h2><pre><code>{e(block["output"])}</code></pre><p><strong>Interpretation:</strong> {e(block["interpretation"])}</p><p class="variability"><strong>What may vary:</strong> {e(block["variability_note"])}</p></section>'
    raise ValueError(f"Unsupported block type: {block_type}")


def _block_entries(blocks: list[dict[str, Any]]) -> list[tuple[dict[str, Any], str]]:
    used: dict[str, int] = {}
    entries = []
    for index, block in enumerate(blocks):
        if block.get("type") == "heading":
            anchor = block["id"]
        else:
            base = slugify(block.get("title", f"section-{index + 1}")) or f"section-{index + 1}"
            used[base] = used.get(base, 0) + 1
            anchor = base if used[base] == 1 else f"{base}-{used[base]}"
        entries.append((block, anchor))
    return entries


def _link_for_id(project: Project, current_route: Path, ref: str) -> tuple[str, str] | None:
    doc = project.documents_by_id.get(ref)
    if doc:
        return doc.title, href(current_route, doc.route)
    for registry_name, index_route in (("vocabulary", Path("vocabulary/index.html")), ("concepts", Path("curriculum/concepts/index.html")), ("modules", Path("curriculum/modules/index.html")), ("phases", Path("curriculum/phases/index.html"))):
        for record in project.registries.get(registry_name, []):
            if record.get("id") == ref:
                title = record.get("term") or record.get("title") or ref
                return str(title), href(current_route, index_route, ref)
    return None


def learning_location(project: Project, content_id: str) -> tuple[dict[str, Any], int] | None:
    for sequence in project.registries["path"]["sequences"]:
        for index, step in enumerate(sequence["steps"]):
            if step["content_id"] == content_id:
                return sequence, index
    return None


def capability_titles(project: Project, capability_ids: list[str]) -> list[str]:
    titles = {record["id"]: record["title"] for record in project.registries["capabilities"]}
    return [titles[capability_id] for capability_id in capability_ids if capability_id in titles]


def lifecycle_stage(project: Project, content_id: str) -> str:
    for record in project.registries["lifecycle"]["records"]:
        if record["content_id"] == content_id:
            return record["stage"]
    return "draft"


def render_learning_context(project: Project, doc: Document, current_route: Path) -> str:
    location = learning_location(project, doc.id)
    if not location:
        return (
            '<aside class="learning-context learning-context--optional" aria-label="Learning location">'
            '<div><p class="learning-context__path">Optional resource</p>'
            '<p>This page is outside the required route. Use it after the underlying capability has been developed.</p></div>'
            f'<a href="{e(href(current_route, Path("path/index.html")))}">Return to the learning path</a>'
            '</aside>'
        )
    sequence, index = location
    total = len(sequence["steps"])
    requires = capability_titles(project, sequence["requires"])
    building = capability_titles(project, sequence["teaches"])
    requires_text = "; ".join(requires) if requires else "No prior technical capability; begin here."
    building_text = "; ".join(building)
    return (
        f'<aside class="learning-context" aria-label="Learning location" data-path-step="{e(doc.id)}" '
        f'data-path-title="{e(project.registries["path"]["title"])}" data-sequence-title="{e(sequence["title"])}" '
        f'data-step-position="{index + 1}" data-step-total="{total}">'
        '<div class="learning-context__location">'
        f'<p class="learning-context__path">{e(sequence["title"])} <span>Step {index + 1} of {total}</span></p>'
        f'<p>{e(sequence["why_now"])}</p></div>'
        '<dl><div><dt>Bring</dt><dd>' + e(requires_text) + '</dd></div>'
        '<div><dt>Building</dt><dd>' + e(building_text) + '</dd></div></dl>'
        f'<a href="{e(href(current_route, Path("path/index.html"), sequence["id"]))}">View this sequence</a>'
        '</aside>'
    )


def next_primary_step(project: Project, content_id: str) -> tuple[Document | None, dict[str, Any] | None, str] | None:
    sequences = project.registries["path"]["sequences"]
    for sequence_index, sequence in enumerate(sequences):
        for step_index, step in enumerate(sequence["steps"]):
            if step["content_id"] != content_id:
                continue
            if step_index + 1 < len(sequence["steps"]):
                next_step = sequence["steps"][step_index + 1]
                return project.documents_by_id[next_step["content_id"]], sequence, next_step["mode"]
            for later in sequences[sequence_index + 1:]:
                if later["status"] == "available" and later["steps"]:
                    next_step = later["steps"][0]
                    return project.documents_by_id[next_step["content_id"]], later, next_step["mode"]
                if later["status"] == "planned":
                    return None, later, "planned"
            return None
    return None


def render_next_action(project: Project, doc: Document, current_route: Path) -> str:
    next_step = next_primary_step(project, doc.id)
    if next_step is None:
        return (
            '<section class="next-action"><p class="pattern__label">Primary continuation</p>'
            '<h2>Return to the recommended path</h2><p>This resource is optional or supporting material. Resume from your current sequence.</p>'
            f'<a class="button" href="{e(href(current_route, Path("path/index.html")))}">Open the learning path</a></section>'
        )
    next_doc, sequence, mode = next_step
    if next_doc is None and sequence is not None:
        return (
            '<section class="next-action next-action--planned"><p class="pattern__label">Published path complete</p>'
            f'<h2>Next sequence: {e(sequence["title"])}</h2><p>{e(sequence["why_now"])} This sequence is planned and is not presented as complete instruction yet.</p>'
            f'<a class="button" href="{e(href(current_route, Path("path/index.html"), sequence["id"]))}">Review what comes next</a></section>'
        )
    assert next_doc is not None and sequence is not None
    verbs = {
        "learn": "Build the next part of the model.",
        "practice": "Predict, run, and interpret the next observation.",
        "investigate": "Use competing hypotheses to investigate a realistic failure.",
        "integrate": "Combine the sequence into one worked investigation.",
        "explain": "Retrieve the capability and explain it without inflating the evidence.",
        "prove": "Turn executed work into a bounded evidence record.",
    }
    return (
        '<section class="next-action"><p class="pattern__label">Primary continuation</p>'
        f'<h2>Next: {e(next_doc.title)}</h2><p>{e(verbs[mode])}</p>'
        f'<a class="button" href="{e(href(current_route, next_doc.route))}">Continue in {e(sequence["title"])}</a></section>'
    )


def render_sources(project: Project, doc: Document, current_route: Path) -> str:
    items = []
    for source_id in doc.data.get("source_ids", []):
        source = project.sources_by_id.get(source_id)
        if not source:
            continue
        url = safe_external_href(str(source.get("url", "")))
        title = e(source["title"])
        title_html = f'<a href="{e(url)}">{title}</a>' if url else title
        items.append(f'<li>{title_html}<span>{e(source.get("revision", ""))} · reviewed {e(source.get("accessed", ""))}</span></li>')
    if not items:
        return ""
    return '<section id="sources" class="source-notes"><h2>Sources and review boundary</h2><p>Sources support technical traceability. Clusterwise explanations and examples are original unless stated otherwise.</p><ul>' + "".join(items) + "</ul></section>"


def render_related(project: Project, doc: Document, current_route: Path) -> str:
    refs: list[str] = []
    for field_name in ("related_ids", "external_lab_ids", "evidence_ids"):
        for ref in doc.data.get(field_name, []):
            if ref not in refs and ref != doc.id:
                refs.append(ref)
    links = []
    for ref in refs:
        linked = _link_for_id(project, current_route, ref)
        if linked:
            label, link = linked
            links.append(f'<li><a href="{e(link)}">{e(label)}</a></li>')
    if not links:
        return ""
    return '<details class="related"><summary>Explore nearby resources</summary><ul>' + "".join(links) + "</ul></details>"


def _document_crumbs(project: Project, doc: Document) -> list[tuple[str, Path | None]]:
    crumbs: list[tuple[str, Path | None]] = [("Home", Path("index.html"))]
    location = learning_location(project, doc.id)
    if location:
        sequence, _index = location
        crumbs.append(("Learning path", Path("path/index.html")))
        crumbs.append((sequence["title"], Path("path/index.html")))
        crumbs.append((doc.title, None))
        return crumbs
    if doc.kind in {"phase", "module", "lesson"}:
        crumbs.append(("Curriculum", Path("curriculum/index.html")))
    else:
        crumbs.append((KIND_LABELS[doc.kind], KIND_INDEX_ROUTES[doc.kind]))
    if doc.kind == "module":
        phase_doc = project.documents_by_id.get(doc.data.get("phase_id", ""))
        if phase_doc:
            crumbs.append((phase_doc.title, phase_doc.route))
    if doc.kind == "lesson":
        phase_doc = project.documents_by_id.get(doc.data.get("phase_id", ""))
        module_doc = project.documents_by_id.get(doc.data.get("module_id", ""))
        if phase_doc:
            crumbs.append((phase_doc.title, phase_doc.route))
        if module_doc:
            crumbs.append((module_doc.title, module_doc.route))
    crumbs.append((doc.title, None))
    return crumbs


def render_document(project: Project, doc: Document) -> tuple[str, str]:
    route = doc.route
    data = doc.data
    entries = _block_entries(data["blocks"])
    toc_items = []
    for block, anchor in entries:
        title = block.get("title") or block.get("text")
        if title and block.get("type") in {"prose", "heading", "diagram", "retrieval_check", "completion_gate"}:
            toc_items.append(f'<li><a href="#{e(anchor)}">{e(title)}</a></li>')
    toc = '<nav class="page-toc" aria-label="On this page"><h2>On this page</h2><ol>' + "".join(toc_items) + '<li><a href="#sources">Sources</a></li></ol></nav>'
    review = data["review"]
    metadata = [
        ("Content type", KIND_LABELS[doc.kind]),
        ("Review stage", lifecycle_stage(project, doc.id)),
        ("Difficulty", data.get("difficulty")),
        ("Guidance", data.get("lab_type")),
        ("Estimated effort", data.get("estimated_effort") or data.get("estimated_time")),
        ("Technical review", review.get("last_technical_review")),
        ("Kubernetes scope", review.get("kubernetes_versions")),
    ]
    header = f'<header class="page-intro"><p class="eyebrow">{e(KIND_LABELS[doc.kind])}</p><h1>{e(doc.title)}</h1><p class="lede">{e(data["summary"])}</p><details class="page-meta"><summary>Scope, effort, and review boundary</summary>{render_definition_list(metadata)}</details></header>'
    blocks = "".join(render_block(block, anchor, rel_asset_prefix(route), doc.id, index) for index, (block, anchor) in enumerate(entries))
    context = render_learning_context(project, doc, route)
    body = f'{context}<div class="page-shell"><article class="lesson-content">{header}{blocks}{render_next_action(project, doc, route)}{render_related(project, doc, route)}{render_sources(project, doc, route)}</article><aside class="toc-rail">{toc}</aside></div>'
    breadcrumbs = render_breadcrumbs(route, _document_crumbs(project, doc))
    return body, breadcrumbs


def render_resource_cards(project: Project, current_route: Path, docs: list[Document]) -> str:
    if not docs:
        return '<p class="empty-state">No complete resources are published in this family yet.</p>'
    items = []
    for doc in docs:
        meta = doc.data.get("lab_type") or doc.data.get("difficulty") or doc.data.get("status")
        items.append(f'<li class="resource-row"><div><p class="resource-kind">{e(KIND_LABELS[doc.kind])}</p><h3><a href="{e(href(current_route, doc.route))}">{e(doc.title)}</a></h3><p>{e(doc.data["summary"])}</p></div><span class="status">{e(meta)}</span></li>')
    return '<ul class="resource-list">' + "".join(items) + "</ul>"


def render_page(template: Template, route: Path, title: str, description: str, main: str, breadcrumbs: str, body_class: str, page_scripts: str = "") -> str:
    prefix = rel_asset_prefix(route)
    return template.substitute(
        description=e(description),
        canonical_path=e(route.as_posix()),
        page_title=e(f"{title} · Clusterwise" if title != "Clusterwise" else title),
        root_prefix=e(prefix),
        body_class=e(body_class),
        primary_nav=render_primary_nav(route),
        breadcrumbs=breadcrumbs,
        main=main,
        footer_meta="Foundation release 0.1.0 · No analytics · Progress stays in your browser.",
        page_scripts=page_scripts,
    )


def load_template(root: Path = ROOT) -> Template:
    return Template((root / "templates" / "layouts" / "base.html").read_text(encoding="utf-8"))


def searchable_text(value: Any) -> str:
    parts: list[str] = []
    if isinstance(value, str):
        parts.append(value)
    elif isinstance(value, list):
        for item in value:
            parts.append(searchable_text(item))
    elif isinstance(value, dict):
        for key, item in value.items():
            if key not in {"command", "output", "source_ids", "review"}:
                parts.append(searchable_text(item))
    return " ".join(part for part in parts if part)
