# Deliverable 8 — Vertical Slice Implementation

**Status:** Implemented, built, and reviewed as a foundation slice  
**Slice:** Scheduler selection → API assignment state → kubelet observation → container runtime action  
**Curriculum location:** Phase 2, module `module-first-cluster`  
**Review date:** 2026-07-09

## What this deliverable proves

The repository now contains one complete path through the Clusterwise learning system. A learner can enter from the phase or module page, study the responsibility handoff, inspect the concept through an original diagram, perform a guided observation lab, investigate a scheduled-but-not-running failure, practice professional language, rehearse an interview explanation, and preserve portfolio evidence. The same source records also produce local navigation, static search, optional local progress, print output, and a reproducible offline release.

This slice proves the platform and instructional contracts. It does not claim that the remaining 13-phase curriculum has been authored or that the lab procedures have been executed against a live cluster.

## Implemented learning path

| Step | Learner purpose | Source record | Generated route |
|---|---|---|---|
| 1 | Orient to the phase | `content/phases/kubernetes-foundations.json` | `phases/kubernetes-foundations/` |
| 2 | Understand the module outcomes and prerequisites | `content/modules/first-cluster.json` | `modules/first-cluster/` |
| 3 | Learn the responsibility boundary | `content/lessons/from-scheduled-to-running.json` | `lessons/from-scheduled-to-running/` |
| 4 | Observe the successful handoff | `content/labs/observe-scheduling-handoff.json` | `labs/observe-scheduling-handoff/` |
| 5 | Investigate the failure state | `content/labs/scheduled-not-running.json` | `labs/scheduled-not-running/` |
| 6 | Apply the troubleshooting framework | `content/troubleshooting/scheduled-not-running.json` | `troubleshooting/scheduled-not-running/` |
| 7 | Use the term precisely | `content/vocabulary/assignment.json` | `vocabulary/assignment/` |
| 8 | Connect the boundary to Kubernetes the Hard Way | `content/hard-way/worker-responsibility-boundary.json` | `hard-way/worker-responsibility-boundary/` |
| 9 | Explain the system aloud | `content/interviews/explain-scheduling-handoff.json` | `interviews/explain-scheduling-handoff/` |
| 10 | Preserve proof of work | `content/portfolio/scheduling-handoff-record.json` | `portfolio/scheduling-handoff-record/` |

## Curriculum and source foundations

- `curriculum/phases.json` registers all 13 phases from the supplied curriculum overview.
- `curriculum/modules.json` registers 76 module records without pretending the modules are fully authored.
- Separate registries define concepts, vocabulary, contrasts, coverage, dependencies, versions, and source records.
- Every implemented content record includes authorship, technical review, instructional review, version, source, relationship, and prerequisite metadata required by its contract.
- Kubernetes technical records are reviewed against current official documentation and pinned by review date and target version.
- The Kubernetes the Hard Way bridge is pinned to commit `52eb26dad1a3e9e8083a899bc854421eb4842a73` and the exact upstream worker-bootstrap document; no upstream prose is copied into the lesson.

## Learner-facing implementation

The generated `site/` contains 24 semantic HTML pages and only local required assets. The experience includes:

- a homepage, curriculum map, about page, search page, and nine content-family entry routes;
- breadcrumb and previous/next relationships generated from source IDs rather than handwritten URLs;
- an original scheduler–kubelet–runtime SVG with adjacent text description;
- reusable compare, state, sequence, boundary, decision, vocabulary, warning, command, gate, reflection, troubleshooting, interview, and evidence patterns;
- command blocks with purpose, environment, privilege, destructive-risk, expected state, failure signals, and copy control;
- guided and investigation labs with prerequisites, safety, cleanup, completion gates, hints, evidence, and troubleshooting;
- static search over title, summary, concepts, vocabulary, keywords, and body text;
- optional browser-local completion state that remains explicitly non-authoritative;
- print CSS, reduced-motion handling, visible keyboard focus, skip links, native disclosure elements, and a complete no-JavaScript reading path.

## Maintainer-facing implementation

The platform uses Python's standard library for source loading, validation, rendering, search indexing, link checking, deterministic output comparison, tests, and release packaging. No Python package, Node package, framework, CDN, hosted search service, analytics service, account system, or remote font is required.

Key implementation surfaces are:

- `schemas/content.schema.json` and `schemas/examples/` for the ten content contracts;
- `scripts/lib/project.py` for loading and referential registries;
- `scripts/lib/validation.py` for structural, relationship, safety, review, and placeholder rules;
- `scripts/lib/render.py` and `templates/` for semantic page generation;
- `scripts/build.py`, `scripts/search_index.py`, `scripts/link_check.py`, and `scripts/check_generated.py` for the static artifact;
- `tests/` for positive, negative, deterministic, offline, semantic, and release behavior;
- `.github/workflows/pages.yml` for publishing the reviewed committed `site/` artifact without rebuilding content in deployment;
- `scripts/release.py` for the reproducible offline ZIP and checksum manifest.

## Acceptance evidence

| Foundation claim | Evidence |
|---|---|
| Source contracts are machine-enforced | Valid source passes; negative tests cover duplicate IDs, broken references, cycles, vocabulary ordering, missing safety/review fields, placeholders, remote assets, and broken fragments. |
| The learner artifact is static and offline-capable | All required HTML, CSS, JavaScript, SVG, YAML, and search data resolve locally; external URLs are references only. |
| Generated output is reviewable | `site/` is committed-ready, deterministic, and compared byte-for-byte with a fresh build. |
| Core learning survives without JavaScript | Essential navigation, explanations, answers, warnings, diagrams, and lab instructions are present in generated HTML; scripts only enhance interaction. |
| Operational material is treated cautiously | Every command exposes context and safety metadata; destructive examples are classified and the failure lab includes cleanup. |
| The release is reproducible | The ZIP uses a fixed timestamp/order and includes `MANIFEST.sha256`; the release test builds twice and compares bytes. |
| The experience works at narrow widths | Browser review confirmed one-column content, contained command regions, and a keyboard-operable narrow-screen menu. |

## Honest status boundary

The content status remains **implemented**, not **validated**. The live Kubernetes procedures were not executed because the installed Docker daemon was unavailable, so the existing kind context could not be used. The validators surface this as six explicit warnings rather than silently elevating review status. No cluster was created, changed, or deleted during foundation work.

The complete validation evidence, limitations, and release recommendation are recorded in `docs/foundation/09-validation-report.md`.
