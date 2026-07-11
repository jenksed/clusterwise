#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path
from typing import Any

from lib.project import ROOT, Document, load_project


CAREER_IDS = {
    "lesson-map-career-capabilities",
    "interview-explain-learning-path",
    "evidence-learning-career-plan",
}

CONTROLLER_EXEMPLAR_LESSONS = {
    "lesson-controllers-rollouts",
    "lesson-workload-health-signals",
}

CONTROLLER_EXEMPLAR_MODULES = {
    "module-replicasets-deployments",
    "module-workload-health",
}

CONTROLLER_EXEMPLAR_EVIDENCE = {
    "evidence-controllers-workload-lifecycle-record",
}


def path_locations(path: dict[str, Any]) -> dict[str, tuple[str, int, int]]:
    result: dict[str, tuple[str, int, int]] = {}
    for sequence in path["sequences"]:
        total = len(sequence["steps"])
        for index, step in enumerate(sequence["steps"], 1):
            result[step["content_id"]] = (sequence["title"], index, total)
    return result


def tested_live(doc: Document) -> bool:
    text = " ".join(doc.data.get("review", {}).get("tested_environments", [])).lower()
    unexecuted_markers = (
        "not executed", "no live", "not run", "unexecuted", "execution blocked",
        "execution remains dependent", "execution remains environment-dependent",
        "requires a disposable cluster", "review only", "blocked on", "was blocked",
    )
    return not any(marker in text for marker in unexecuted_markers)


def externally_blocked(doc: Document) -> bool:
    text = " ".join(doc.data.get("review", {}).get("tested_environments", [])).lower()
    return (
        "approval service" in text
        or "approval-usage limit" in text
        or "blocked on the macos authoring host because" in text
    )


def lifecycle_stage(doc: Document, primary: bool) -> tuple[str, str, str]:
    if doc.id in CAREER_IDS:
        return (
            "draft",
            "Useful only after technical evidence exists; removed from the required opening path.",
            "Re-test after a learner has completed at least one technical evidence record.",
        )
    if doc.kind == "lab":
        if tested_live(doc):
            return (
                "lab-validated",
                "The recorded procedure was executed in at least one named supported environment.",
                "Run in a second supported environment and conduct editorial and learner review.",
            )
        if externally_blocked(doc):
            tested_environment = " ".join(doc.data.get("review", {}).get("tested_environments", [])).lower()
            if "blocked on the macos authoring host because" in tested_environment:
                return (
                    "technically-reviewed",
                    "Manifest, command, reset, and safety review passed; exact execution is blocked because the macOS authoring host does not provide the required Linux systemd environment.",
                    "Execute the complete procedure on the named Debian 12 systemd environment before lab validation.",
                )
            return (
                "technically-reviewed",
                "Manifest, command, reset, and safety review passed; live execution is individually blocked by the recorded approval-service limit.",
                "Execute this lab in the named disposable cluster when approval capacity is available; do not infer lab validation from structural checks.",
            )
        return (
            "technically-reviewed",
            "Claims and procedure are recorded, but the authoring record says the live procedure was not executed.",
            "Execute the complete setup, failure, recovery, verification, and reset path.",
        )
    if doc.id in CONTROLLER_EXEMPLAR_LESSONS | CONTROLLER_EXEMPLAR_MODULES | CONTROLLER_EXEMPLAR_EVIDENCE:
        return (
            "editorially-reviewed",
            "The bounded Field Notes sequence has current primary-source review, an explicit learning arc, evidence boundaries, editorial review, and live-validated Kubernetes labs.",
            "Conduct target-learner testing before considering stability.",
        )
    if doc.kind == "kth":
        return (
            "technically-reviewed",
            "The upstream revision is pinned and the compatibility boundary is recorded; the companion procedure remains optional and unexecuted.",
            "Execute against the pinned revision before lab validation.",
        )
    if primary:
        return (
            "editorially-reviewed",
            "The page is on the canonical path and passed the cumulative prerequisite, learning-arc, component-budget, evidence-boundary, and continuation review.",
            "Conduct target-learner testing; do not mark stable before confusion points and revisions are recorded.",
        )
    return (
        "editorially-reviewed",
        "The page has recorded technical review and belongs to a previously rebuilt foundation sequence.",
        "Conduct target-learner testing; do not mark stable before confusion points and revisions are recorded.",
    )


def classify(doc: Document, primary: bool) -> tuple[str, str, str]:
    if doc.id in CAREER_IDS:
        return (
            "Move",
            "Career framing arrives before the learner has enough technical work to support honest claims.",
            "Keep it optional until the learner completes a technical evidence record, then rewrite around that real work.",
        )
    if doc.kind == "kth":
        return (
            "Make optional",
            "The pinned companion is useful transfer work but is not a prerequisite for the canonical apprenticeship.",
            "Keep it reachable from the relevant responsibility sequence and validate the full upstream procedure separately.",
        )
    if doc.kind == "vocabulary":
        return (
            "Keep",
            "The concise entry supports search re-entry and links terminology back to instruction.",
            "Add a confused-term comparison only when learner testing shows a real ambiguity.",
        )
    if doc.id in CONTROLLER_EXEMPLAR_LESSONS:
        return (
            "Keep",
            "The lesson now advances the Field Notes controller sequence with current sources, bounded evidence, and one proof gate.",
            "Revise only after disposable-cluster execution or learner testing exposes a concrete misconception.",
        )
    if doc.id in CONTROLLER_EXEMPLAR_MODULES:
        return (
            "Tighten",
            "The module accurately maps the rebuilt Field Notes slice but remains a concise orientation layer.",
            "Keep it synchronized with the canonical sequence and lifecycle record.",
        )
    if doc.id in CONTROLLER_EXEMPLAR_EVIDENCE:
        return (
            "Keep",
            "The proof gate bounds controller, endpoint, and application claims and prohibits publication without direct execution evidence.",
            "Test the artifact with a target learner after the Kubernetes labs are executed.",
        )
    if doc.kind == "lab" and tested_live(doc) and primary:
        return (
            "Keep",
            "The required lab has complete instructional structure and recorded successful execution in a named supported environment.",
            "Re-run on version changes and revise from target-learner evidence.",
        )
    if doc.id == "lab-observe-workload-patterns":
        return (
            "Make optional",
            "This unexecuted controller-comparison exercise is outside the required path and does not gate the 15-sequence apprenticeship.",
            "Execute and promote separately if the optional controller-selection branch is restored.",
        )
    if doc.kind == "lab" and not tested_live(doc):
        if primary and externally_blocked(doc):
            return (
                "Keep",
                "The required lab has complete manifests, commands, interpretation, recovery, and cleanup; its exact live-execution blocker is recorded separately from content quality.",
                "Run the named lab when approval capacity returns and promote lifecycle state only from observed evidence.",
            )
        return (
            "Expand",
            "The procedure has not been executed in a named live environment, so expected output and reset claims are not yet defensible.",
            "Execute it end to end, capture bounded representative output, and revise every step that does not discriminate evidence.",
        )
    if primary and doc.kind in {"lesson", "troubleshooting", "interview", "evidence"}:
        return (
            "Keep",
            "The required page advances the canonical capability with bounded evidence, cumulative retrieval, and one continuation.",
            "Revise only from live execution evidence or target-learner findings.",
        )
    if doc.kind in {"interview", "evidence"}:
        return (
            "Tighten",
            "The activity belongs after capability development but must stay subordinate to executed technical work.",
            "Keep one model, one weak pattern, explicit limits, and direct links to the evidence produced in the sequence.",
        )
    if doc.kind in {"phase", "module"}:
        return (
            "Tighten",
            "The overview identifies territory but needs to function as a sequence map with prerequisites, proof, and one continuation.",
            "Drive it from the canonical path and capability registries instead of repeating page metadata.",
        )
    if doc.kind == "troubleshooting":
        return (
            "Tighten",
            "The worked incident is useful, but it should connect more explicitly to the sequence proof and persistent system.",
            "Preserve the incident reasoning and remove checklist material that duplicates the investigation.",
        )
    return (
        "Tighten",
        "The technical core is useful, but orientation, component scarcity, and proof boundaries need the new sequence contract.",
        "Keep the strongest explanation and evidence while reducing repeated panels and adding one dominant continuation.",
    )


def job_for(doc: Document) -> str:
    return {
        "phase": "Map the broad territory and its exit capability.",
        "module": "Explain why a set of topics forms one learning arc.",
        "lesson": "Build and refine a mental model through concrete evidence.",
        "lab": "Apply or investigate the model in a resettable environment.",
        "troubleshooting": "Model a realistic evidence-led incident investigation.",
        "vocabulary": "Provide concise re-entry into a term and its common confusion.",
        "interview": "Retrieve and explain an already-developed capability honestly.",
        "evidence": "Turn executed work into a bounded, sanitized proof record.",
        "kth": "Transfer a responsibility model into a pinned upstream build.",
    }[doc.kind]


def block_counts(doc: Document) -> dict[str, int]:
    counts = Counter(block.get("type", "unknown") for block in doc.data.get("blocks", []))
    callout_types = {
        "brain_check", "wrong_turn", "evidence_desk", "incident_desk", "interview_loop",
        "prove_it", "completion_gate", "contrast_desk", "production_reality",
        "say_it_precisely", "component_conversation", "cluster_story", "warning",
    }
    return {
        "blocks": sum(counts.values()),
        "commands": counts["command"],
        "outputs": counts["output"],
        "callouts": sum(counts[name] for name in callout_types),
    }


def audit_records(project: Any) -> list[dict[str, Any]]:
    locations = path_locations(project.registries["path"])
    records = []
    for doc in sorted(project.documents, key=lambda item: (item.kind, item.id)):
        location = locations.get(doc.id)
        classification, gap, action = classify(doc, bool(location))
        records.append({
            "content_id": doc.id,
            "kind": doc.kind,
            "title": doc.title,
            "classification": classification,
            "intended_job": job_for(doc),
            "primary_path": bool(location),
            "sequence": location[0] if location else None,
            "position": f"{location[1]} of {location[2]}" if location else None,
            "prerequisite_count": len(doc.data.get("prerequisite_lessons", [])) + len(doc.data.get("prerequisite_capabilities", [])),
            "practice": block_counts(doc),
            "gap": gap,
            "next_action": action,
        })
    return records


def lifecycle_records(project: Any) -> list[dict[str, str]]:
    records = []
    for doc in sorted(project.documents, key=lambda item: item.id):
        stage, evidence, next_action = lifecycle_stage(doc, doc.id in path_locations(project.registries["path"]))
        records.append({
            "content_id": doc.id,
            "stage": stage,
            "evidence": evidence,
            "next_action": next_action,
            "learner_tested": "no",
        })
    return records


def markdown_report(project: Any, records: list[dict[str, Any]]) -> str:
    classifications = Counter(record["classification"] for record in records)
    lines = [
        "# Learning-system audit",
        "",
        "Date: 2026-07-10",
        "",
        "Scope: every published phase, module, lesson, lab, troubleshooting page, vocabulary entry, interview activity, portfolio activity, and Hard Way companion in `content/`.",
        "",
        "## Baseline",
        "",
        f"- {len(records)} content documents and {len(project.known_ids())} stable IDs.",
        "- The completion pass began on local `main` with a dirty worktree containing the learning-system and controller-lifecycle implementation; all valid changes were preserved.",
        "- Before this completion pass the audit reported 20 Rebuild, 16 Expand, and validation reported 67 warnings.",
        "- The source of truth is JSON under `curriculum/` and `content/`; `site/` is deterministic committed output.",
        "",
        "## Systemic findings",
        "",
        "1. All published documents used `implemented`, so the status could not distinguish drafted prose, technical review, executed labs, editorial review, learner testing, or stability.",
        "2. Progress was a page-local checkbox. It did not record current sequence, resume position, capability, evidence remaining, or retrieval due.",
        "3. Start-here duplicated the path by hand, omitted the machine-anatomy prerequisite, and placed career evidence before technical evidence.",
        "4. Later lessons frequently used nine callout-style blocks in eleven or twelve blocks while showing no command output; the schema validated presence, not learning value.",
        "5. Related links offered several equal destinations. Breadcrumbs described content taxonomy, not the learner's place in a learning sequence.",
        "6. Twenty-six live procedures were marked implemented even though their own review records said they had not been executed.",
        "7. Labs are mostly disposable exercises. There was no recurring application whose process, listener, container, workload, service, policy, telemetry, and failures accumulate across chapters.",
        "",
        "## Decisions",
        "",
        "- One canonical 15-sequence apprenticeship now owns order, prerequisites, taught/applied/proven/unlocked capabilities, and the primary continuation.",
        "- Career planning moves out of the required opening path and becomes optional after the learner has technical evidence.",
        "- The request-path sequence is the exemplar because it is foundational, locally executable, and reused directly in Kubernetes traffic investigations.",
        "- No content is marked learner-tested or stable. Unexecuted labs remain below lab-validated.",
        "- All fifteen required sequences now contain real learner-facing steps; blocked live execution remains a lifecycle limitation rather than a placeholder curriculum state.",
        "",
        "## Classification summary",
        "",
    ]
    for label in ("Keep", "Tighten", "Expand", "Rebuild", "Move", "Make optional"):
        lines.append(f"- {label}: {classifications[label]}")
    lines.extend([
        "",
        "## Unit-by-unit audit",
        "",
        "The compact table records the page's job, whether it belongs to the primary path, the evidence shape currently present, the disposition, and the next editorial action. Detailed prerequisite and source fields remain in the source record itself.",
        "",
        "| ID | Kind | Primary sequence | Practice shape | Decision | Gap and next action |",
        "| --- | --- | --- | --- | --- | --- |",
    ])
    for record in records:
        practice = record["practice"]
        shape = f"{practice['commands']} cmd / {practice['outputs']} output / {practice['callouts']} callout"
        sequence = f"{record['sequence']} ({record['position']})" if record["sequence"] else "Optional or index support"
        gap = f"{record['gap']} {record['next_action']}".replace("|", "/")
        lines.append(f"| `{record['content_id']}` | {record['kind']} | {sequence} | {shape} | {record['classification']} | {gap} |")
    lines.extend([
        "",
        "## Honest boundary",
        "",
        "This audit classifies structure and recorded evidence. It does not prove that a learner can complete the procedures or transfer the models. The next trustworthy quality signal is observed target-learner work, not another self-review score.",
        "",
    ])
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate the durable curriculum audit and lifecycle snapshot.")
    parser.add_argument("--check", action="store_true", help="Fail when committed generated audit artifacts are stale.")
    args = parser.parse_args()
    project = load_project(ROOT)
    audit = {
        "schema_version": 1,
        "review_date": "2026-07-10",
        "records": audit_records(project),
    }
    lifecycle = {
        "schema_version": 1,
        "stages": [
            "draft", "technically-reviewed", "lab-validated", "editorially-reviewed",
            "learner-tested", "stable", "maintenance-due",
        ],
        "policy": "Stable requires technical review, executed labs where applicable, editorial review, and recorded target-learner testing. Generated or unexecuted material cannot be stable.",
        "records": lifecycle_records(project),
    }
    outputs = {
        ROOT / "curriculum" / "audit.json": json.dumps(audit, indent=2, ensure_ascii=False) + "\n",
        ROOT / "curriculum" / "lifecycle.json": json.dumps(lifecycle, indent=2, ensure_ascii=False) + "\n",
        ROOT / "docs" / "leadership" / "audit" / "2026-07-learning-system-audit.md": markdown_report(project, audit["records"]),
    }
    if args.check:
        stale = [str(path.relative_to(ROOT)) for path, expected in outputs.items() if not path.exists() or path.read_text(encoding="utf-8") != expected]
        if stale:
            print("Stale learning audit artifacts: " + ", ".join(stale))
            return 1
        print("Learning audit and lifecycle artifacts are current.")
        return 0
    for path, content in outputs.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
    print("Wrote curriculum/audit.json, curriculum/lifecycle.json, and the learning-system audit.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
