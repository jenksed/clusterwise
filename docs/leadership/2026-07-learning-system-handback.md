# Learning-system rebuild handback

Date: 2026-07-10

## Discovery

- Repository root: `/Users/jenksed/Projects/clusterwise`.
- Baseline working tree: clean; local `main` eight commits ahead of `origin/main`.
- Source of truth: `curriculum/`, `content/`, templates, styles, scripts, static assets; `site/` is committed deterministic output.
- Framework: Python 3.11+ standard library static generator, semantic multi-page HTML, CSS, and minimal vanilla JavaScript. No package installation or remote runtime.
- Baseline commands: `make setup`, `make validate`, and `make test` all passed; validation reported 26 pages with unexecuted live procedures.
- Existing work preserved: the machine-upward Phase 0–4 content, brand system, diagrams, source records, tests, prior phase audits, and local commits.

## Problems found

- All 109 published documents used `implemented`, hiding the difference between prose existence, technical review, executed labs, editorial review, learner testing, and stability.
- Start-here duplicated path order by hand, omitted the machine-anatomy prerequisite, and placed career evidence before technical evidence.
- Breadcrumbs and related links described content taxonomy rather than learning position and primary continuation.
- Progress was one local checkbox per page, with no current sequence, resume point, capability, or evidence context.
- Later lessons often used nine callout-style panels in eleven or twelve blocks while showing no command output.
- Twenty-six records admitted their procedures had not been executed.
- Labs were mostly disposable and unrelated; earlier work did not become the subject of later container, controller, networking, or incident work.
- Failure titles sometimes disclosed the diagnosis.
- The mobile exemplar had real horizontal overflow from long source revisions; the table of contents listed nearly every command.

The complete unit classification lives in `docs/leadership/audit/2026-07-learning-system-audit.md`: 18 Keep, 54 Tighten, 9 Expand, 24 Rebuild, 3 Move, and 1 Make optional.

## Architecture

- One canonical 15-sequence apprenticeship now owns order. Ten sequences are available; configuration/storage, security/access, observability, production operations, and integrated proof remain planned without placeholder pages.
- `curriculum/capabilities.json` defines 32 available/planned capability nodes.
- Each sequence declares required, taught, applied, proven, and unlocked capabilities plus ordered required/optional steps.
- The page interface renders quiet sequence orientation, step position, prerequisite capability, current capability, lifecycle boundary, and one primary continuation.
- Search adds sequence position and assumptions. Optional resources say they are outside the required route.
- Local progress records the last visited step, resume context, evidence-gate checks, and path completion without an account or telemetry.
- Career mapping, interview practice, portfolio prompts, and the Hard Way companion are subordinate to developed technical capability.
- The educational lifecycle distinguishes draft, technically reviewed, lab validated, editorially reviewed, learner tested, stable, and maintenance due. No content is marked learner tested or stable.

## Implementation

Added source:

- canonical path, capability, audit, and lifecycle registries;
- a generated unit-by-unit audit and lifecycle snapshot tool;
- curriculum architecture, editorial/source/lifecycle standard, persistent lab specification, quality review, and this handback;
- the Field Notes recurring API, worker, job, unreliable dependency, non-root Dockerfile, Kubernetes base, and tests;
- a generated `/path/` route and locally shipped lab-system assets.

Modified source:

- project loading and validation;
- document rendering, breadcrumbs, metadata disclosure, next action, and related-resource disclosure;
- start/home/path generation, search index, progress/resume JavaScript, responsive/print styles, contributor documentation, README, and tests;
- the request-path lesson, guided trace lab, and ambiguous failure lab.

No source files were moved, merged, or removed. `site/` was regenerated rather than hand-edited. The schema file itself was not widened; custom registry validation was added in the existing validation layer because these are curriculum registries rather than page-document fields.

## Educational improvement

- The required path now begins with evidence discipline and machine anatomy before processes, services, request paths, containers, or Kubernetes.
- Career work no longer interrupts the required technical opening.
- The exemplar uses the same Field Notes process that later becomes a container and Kubernetes workload.
- The local chapter now requires route, listener-owner, TCP, API-response, refusal, recovery, cleanup, and bounded communication evidence.
- Representative API output explicitly says it proves one request reached one process and does not prove every replica, dependency, or future request.
- The failure lab title and setup no longer disclose the failed boundary.
- The exemplar stays within the four-callout lesson budget and no longer stacks callouts.
- Every primary page has incoming sequence logic and a dominant outgoing action.
- Search re-entry, home resume, path completion, collapsed metadata, collapsed related resources, and a shorter structural table of contents reduce orientation noise.

## Validation

- `make validate`: passes with 69 warnings. Twenty-six are honest unexecuted-procedure warnings; the remainder expose callout-budget/back-to-back debt in unreworked chapters.
- `make build`: passes; deterministic committed output regenerated.
- `make test`: 31 tests pass, up from 23. Coverage includes path/capability/lifecycle invariants, output structure, local assets, search context, orientation, progress, two Field Notes HTTP tests, links, offline assets, reproducibility, and negative mutations.
- `make release`: passes and creates `release/clusterwise-0.1.0-foundation.zip`; release tests and manifest generation succeed.
- Exemplar live lab: listener, route, TCP, `/api/status` HTTP 200, curl error 7 after stop, source-process recovery, restored HTTP 200, and cleanup executed on the named macOS arm64 environment.
- Browser review: 1440×900 desktop and 390×844 mobile; no final horizontal overflow; mobile menu, local path-aware search, home resume, and path completion verified.
- Accessibility/offline: landmarks, one H1, diagram descriptions, keyboard-visible native controls, no-JavaScript content, reduced motion, print, local assets, and broken-link/remote-asset checks pass. No screen-reader user test was conducted.
- Kubernetes manifests were structurally reviewed but not applied; no disposable cluster was available in this pass.

## Quality review and remaining work

The request-path exemplar scores 4–5 in all 20 rubric categories; evidence appears in `docs/leadership/audit/2026-07-exemplar-quality-review.md`. It remains below stable because target-learner testing, Linux/x86_64 execution, assistive-technology user review, and a blind transfer variant are missing.

Remaining weaknesses:

- Twenty-four Phase 3/4 pages are explicitly classified Rebuild; the 69 validation warnings make that debt visible rather than hiding it.
- Nine unexecuted labs need complete live setup, failure, recovery, verification, and reset runs.
- The preferred six-box vocabulary is documented, but legacy semantic block names still render while content migrates.
- Field Notes is wired fully into the local request-path exemplar and designed for later checkpoints; existing container and Kubernetes labs have not all been rewritten to use it.
- The path knows capability completion but does not yet schedule retrieval due dates.
- No target learner has attempted the new end-to-end path.

Recommended next sequence: rebuild **controllers and workload lifecycle** around Field Notes. It has the highest leverage and the clearest current debt: Deployment/ReplicaSet ownership, probe behavior, rollout failure, source correction, convergence, and independent user-path verification can all reuse the persistent application and the request-path model already validated here.
