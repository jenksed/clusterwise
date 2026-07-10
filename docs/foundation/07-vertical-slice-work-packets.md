# Vertical-slice work breakdown

Status: accepted for implementation  
Slice: scheduler selection → API assignment → kubelet observation → runtime container creation

Each packet is intended for one focused agent run and must leave the repository buildable or clearly document why the build does not yet exist. Generated output changes are isolated to packets that deliberately build or verify `site/`.

## CW-FND-001 — Repository policy and contributor shell

- **Goal:** Establish the deliberate repository root, licensing/policy files, memorable contributor commands, and source-of-truth preservation.
- **Value:** A contributor can understand what Clusterwise is, what it is not, and where source versus output lives before touching code.
- **Scope:** README, contribution/code-of-conduct, license, attribution/content policies, `.gitignore`, Makefile command placeholders that fail with actionable messages until later packets, and preserved source contracts.
- **Explicit exclusions:** Generator logic, visual styling, curriculum content, generated `site/`, CI publishing.
- **Dependencies:** Foundation Deliverables 1–7 accepted.
- **Expected files:** `README.md`, `CONTRIBUTING.md`, `LICENSE`, `ATTRIBUTION.md`, `THIRD_PARTY_CONTENT.md`, `CONTENT_POLICY.md`, `CODE_OF_CONDUCT.md`, `.gitignore`, `Makefile`, `docs/source-contracts/*`.
- **Acceptance criteria:** README separates learner and contributor workflows; policies state KTH/Head First/roadmap.sh boundaries; no framework or dependency setup is introduced; source contracts are preserved verbatim with provenance note.
- **Validation commands:** `git diff --check`; `rg -n "Astro|React|Next.js|CDN|analytics" README.md CONTRIBUTING.md CONTENT_POLICY.md` reviewed in context.
- **Manual review:** Follow the README from a fresh-reader perspective and identify product promise, learner serving command, contributor commands, generated-output rule, and content boundaries in under five minutes.
- **Risks:** Boilerplate policies could overclaim project governance or license ownership.
- **Completion evidence:** Policy checklist in the packet notes and clean whitespace check.

## CW-FND-002 — Registries, schemas, and validation core

- **Goal:** Turn the accepted content contracts into loadable curriculum registries and actionable validation.
- **Value:** Authors and LLM-assisted changes fail early on missing metadata, broken references, unsafe commands, and invalid learning relationships.
- **Scope:** Curriculum registries for the slice; schema loader; stable-ID/reference/order/prerequisite/coverage/vocabulary/block/command/safety/offline-asset checks; validation CLI.
- **Explicit exclusions:** HTML generation, page design, broad curriculum population, full JSON Schema engine.
- **Dependencies:** CW-FND-001 and Deliverable 4.
- **Expected files:** `curriculum/*.json`, `schemas/content.schema.json`, `scripts/lib/{loaders,contracts,validation}.py`, `scripts/validate.py`.
- **Acceptance criteria:** Valid registries pass; duplicate IDs, missing references, prerequisite cycles, use-before-introduction, missing reinforcement, unknown blocks, missing diagram descriptions, risky commands without recovery, labs without cleanup/gates, placeholders, and remote required assets fail with file/field context.
- **Validation commands:** `python3 scripts/validate.py`; `python3 -m json.tool schemas/content.schema.json >/dev/null`.
- **Manual review:** Introduce one temporary fixture error at a time and confirm the message names the invariant and correction; revert fixture mutations afterward.
- **Risks:** Custom checks may imply standards completeness or produce hard-to-action aggregated output.
- **Completion evidence:** Passing valid run plus negative fixture test results in CW-FND-009.

## CW-FND-003 — Generator, routing, and semantic shell

- **Goal:** Produce complete multi-page HTML from validated content using only the Python standard library.
- **Value:** Learners receive ordinary static files; contributors avoid duplicated chrome and routing.
- **Scope:** Page graph; route map; base template; semantic block renderers; escaping; URL validation; breadcrumbs; primary/previous/next/related navigation; indexes generated from data; atomic output.
- **Explicit exclusions:** Finished CSS, search scoring, progress behavior, final lesson prose, release archive.
- **Dependencies:** CW-FND-002.
- **Expected files:** `templates/layouts/base.html`, `scripts/lib/{model,routes,render}.py`, `scripts/build.py`, provisional `site/` only for local inspection.
- **Acceptance criteria:** Known block types render valid semantic structures; unknown types fail; dynamic text is escaped; all required route families exist; no absolute host dependency or client rendering appears; repeat builds are deterministic.
- **Validation commands:** `python3 scripts/build.py --output /tmp/clusterwise-site`; `python3 scripts/link_check.py /tmp/clusterwise-site` once the checker exists.
- **Manual review:** Read representative generated HTML without CSS/JS and verify landmarks, heading order, answers, warnings, command context, diagram descriptions, and navigation remain coherent.
- **Risks:** Renderer functions may become a hidden framework or fail to escape a URL/attribute boundary.
- **Completion evidence:** Route manifest, HTML inspection notes, and deterministic directory hashes.

## CW-FND-004 — Visual foundation and architecture SVG

- **Goal:** Implement the accepted field-notes visual system and the major scheduling handoff diagram.
- **Value:** Learners can study comfortably, distinguish instructional purposes, and understand the component flow visually and textually.
- **Scope:** Token/base/layout/type/pattern/code/navigation/diagram/utility/print CSS; original accessible SVG; no-JS and reduced-motion rules.
- **Explicit exclusions:** Raster illustration library, custom fonts, theme switcher, decorative animation, every future SVG primitive as an asset.
- **Dependencies:** CW-FND-003 and Deliverables 5–6.
- **Expected files:** `styles/*.css`, `static/svg/scheduler-kubelet-runtime-flow.svg`.
- **Acceptance criteria:** Warm readable visual identity; visible focus; states not color-only; code scrolls; patterns remain distinct without card overload; SVG has title/desc/labels/legend and works without motion; print CSS preserves warnings and descriptions.
- **Validation commands:** `python3 scripts/build.py`; static asset/offline checks from `scripts/validate.py`; CSS brace/token tests in CW-FND-009.
- **Manual review:** Wide, 768px, 390px, 200% zoom, forced/reduced motion where supported, grayscale/print preview, and unstyled HTML comparison.
- **Risks:** Contrast or print clipping defects; diagram complexity on small screens.
- **Completion evidence:** Browser screenshots/notes and documented contrast measurements for token pairs.

## CW-FND-005 — Complete representative learning content

- **Goal:** Author technically credible, non-placeholder content for every required slice resource.
- **Value:** An actual learner can understand, observe, break, investigate, recover, communicate, and prove the scheduler/kubelet/runtime boundary.
- **Scope:** Phase/module; concept lesson; guided inspection lab; assisted/failure lab; vocabulary entry plus reinforcement; troubleshooting; KTH companion; interview exercise; evidence/portfolio page; primary source records; learning-cycle coverage.
- **Explicit exclusions:** Hundreds of curriculum pages, full KTH procedure, cloud lab, automated grading, curriculum resequencing.
- **Dependencies:** CW-FND-002 through CW-FND-004; primary Kubernetes/upstream technical verification.
- **Expected files:** `content/{phases,modules,lessons,labs,vocabulary,troubleshooting,hard-way,interviews,portfolio}/*.json`, `curriculum/{coverage,sources}.json`.
- **Acceptance criteria:** No filler or fake observed output; lesson demonstrates all named instructional capabilities; commands have context and safe cleanup; failure path withholds correction until investigation; KTH revision is immutable and boundary explicit; evidence redaction is concrete; every claim has bounded source/review metadata.
- **Validation commands:** `python3 scripts/validate.py`; `python3 scripts/build.py`; `python3 scripts/link_check.py site`.
- **Manual review:** Perform a cold-read against the 17 final learner questions; separately review every command for context, effect, rerun safety, recovery, verification, and redaction.
- **Risks:** Current-version drift, an untested lab claim, early solution disclosure, or prose that feels mechanically generated.
- **Completion evidence:** Source review matrix, content-validation output, and explicit tested/not-tested statements.

## CW-FND-006 — Discovery, offline search, and optional progress

- **Goal:** Make the slice navigable through indexes, relationships, offline search, and a non-infrastructural progress enhancement.
- **Value:** Learners can find material by journey, kind, concept, term, or query and can privately track proven completions.
- **Scope:** Home/curriculum/prerequisite/concept maps; all required indexes; generated search records; local scoring/rendering; curated no-JS fallback; explicit local completion controls and printable/downloadable checklist.
- **Explicit exclusions:** Hosted search, fuzzy-search dependency, accounts, sync, telemetry, points, page-visit completion.
- **Dependencies:** CW-FND-003 and CW-FND-005.
- **Expected files:** `scripts/search_index.py`, `static/js/{search,progress,navigation,copy}.js`, generator index renderers, generated `site/**`.
- **Acceptance criteria:** Search works over HTTP with no network; exact title/term matches rank first; result links target pages/headings; empty/no-result states announce correctly; core indexes and content work without JS; progress changes only after explicit action and handles unavailable storage.
- **Validation commands:** `python3 scripts/build.py`; `python3 -m unittest tests.test_output`; browser search checklist in CW-FND-010.
- **Manual review:** Search “scheduler,” “assignment,” “scheduled not running,” and a nonsense query; disable JS; deny local storage; use controls by keyboard; print the checklist.
- **Risks:** Index growth, inaccessible dynamic results, or completion theater.
- **Completion evidence:** Query/result matrix, no-network browser evidence, and no-JS comparison.

## CW-FND-007 — Link, offline, and generated-output controls

- **Goal:** Make the built artifact internally complete, host-agnostic, and reproducible.
- **Value:** A cloned or extracted site does not contain broken routes or invisible remote requirements.
- **Scope:** HTML/link/fragment/asset parser; external-link inventory; remote-asset rejection; atomic canonical build; committed `site/`; parity check.
- **Explicit exclusions:** Network-based external link availability gate, production deploy, service worker.
- **Dependencies:** CW-FND-003 through CW-FND-006.
- **Expected files:** `scripts/link_check.py`, `scripts/check_generated.py`, `site/**`.
- **Acceptance criteria:** Every local file and fragment resolves; every required asset is local; external links are inventoried but not fetched; two clean builds match; committed `site/` matches a fresh build.
- **Validation commands:** `python3 scripts/link_check.py site`; `python3 scripts/check_generated.py`; `rg -n "https?://" site --glob '*.css' --glob '*.js' --glob '*.svg'` reviewed for forbidden loads.
- **Manual review:** Disconnect network, start a local server, traverse each page family and use search.
- **Risks:** Generated-output churn, path bugs under GitHub repository subpaths, or missed URLs inside CSS/SVG.
- **Completion evidence:** Link summary, external inventory, parity hash, offline traversal notes.

## CW-FND-008 — Contributor, release, and Pages workflow

- **Goal:** Document authoring/review/release operations and create a self-contained release package plus static Pages publish path.
- **Value:** A new contributor can extend the system safely; maintainers can ship the exact reviewed artifact.
- **Scope:** Authoring/testing/accessibility/attribution/release guides; `make` interface; reproducible ZIP/manifest; minimal Pages workflow publishing committed output.
- **Explicit exclusions:** Automated technical approval, package registries, framework installs, deploy to a live repository, signed releases unless credentials are later supplied.
- **Dependencies:** CW-FND-007.
- **Expected files:** `docs/{architecture,authoring-guide,lesson-standard,lab-standard,accessibility,attribution-process,testing,release-process}.md`, `scripts/release.py`, `.github/workflows/pages.yml`, finalized `Makefile`.
- **Acceptance criteria:** `make setup/validate/build/test/serve/clean/release` are documented and memorable; `setup` installs nothing; archive contains learner essentials and hashes; workflow publishes `site/` without rebuilding content or adding frameworks.
- **Validation commands:** `make validate`; `make build`; `make test`; `make release`; archive listing and hash verification.
- **Manual review:** Follow authoring and release guides as a new contributor; inspect workflow permissions and artifact path.
- **Risks:** Make portability, overbroad workflow permissions, non-reproducible ZIP timestamps.
- **Completion evidence:** Release archive manifest, command transcript, workflow review note.

## CW-FND-009 — Automated tests and negative fixtures

- **Goal:** Prove the build and validators detect required failure classes and preserve representative output semantics.
- **Value:** Contributors receive fast, meaningful feedback; review does not depend on confidence alone.
- **Scope:** Unit tests for loader/validator/renderer/routes/search/link checker/release; minimal negative fixtures or mutations; deterministic-output and semantic HTML assertions.
- **Explicit exclusions:** Claim of full WCAG conformance, full browser matrix, live Kubernetes integration, external URL uptime.
- **Dependencies:** CW-FND-002 through CW-FND-008.
- **Expected files:** `tests/test_{validation,build,links,output,release}.py`, `tests/fixtures/*`.
- **Acceptance criteria:** Tests fail for duplicate ID, broken reference, cycle, vocabulary order/reinforcement, unsafe command, missing cleanup/gate/alt/description, placeholder, remote asset, broken fragment, and source/output drift; valid slice passes.
- **Validation commands:** `python3 -m unittest discover -s tests -v`; `make test`; `git diff --check`.
- **Manual review:** Read each test name as a requirement statement and confirm every failure message remains actionable.
- **Risks:** Tests mirror implementation rather than behavior or make fixtures too broad.
- **Completion evidence:** Named test output and coverage-to-requirement table in validation report.

## CW-FND-010 — Browser and human release review

- **Goal:** Inspect the real built artifact in a browser across interaction, responsive, print, offline, and no-JS states.
- **Value:** The release is usable by a learner, not merely structurally valid.
- **Scope:** Local HTTP serving; desktop/mobile/tablet viewport inspection; keyboard navigation; focus; search; details; copy; local progress; 200% zoom; reduced motion; JavaScript disabled; network offline; print preview/PDF-oriented inspection.
- **Explicit exclusions:** Formal third-party accessibility certification, exhaustive OS/browser coverage, live lab execution without a supplied cluster.
- **Dependencies:** CW-FND-009 and in-app browser skill.
- **Expected files:** Only focused fixes discovered during review and validation notes; regenerate `site/` after source fixes.
- **Acceptance criteria:** No horizontal page overflow at representative widths; code/table regions contain their own overflow; all functions are keyboard reachable; focus visible; core content/navigation survives no JS; search works offline over HTTP; print retains warnings/context/descriptions; reduced motion stops optional movement.
- **Validation commands:** `make serve` plus browser inspection; rerun `make validate && make test` after fixes.
- **Manual review:** Use the exact checklist above and record page, viewport/state, result, and evidence for every item.
- **Risks:** Browser-control limits around print or disabled JavaScript; visual review can miss screen-reader nuances.
- **Completion evidence:** Review matrix and representative screenshots where useful.

## CW-FND-011 — Foundation validation report

- **Goal:** Close the foundation with an honest, evidence-backed report and next packet recommendation.
- **Value:** Maintainers know what is proven, what is not, and whether expansion is responsible.
- **Scope:** Build/test/schema/link/external/offline/accessibility/keyboard/motion/search/mobile/print/no-JS/output/dependency results; known limitations; open risks; recommendation for curriculum-first expansion.
- **Explicit exclusions:** Claims not supported by executed checks; complete-curriculum roadmap decomposition.
- **Dependencies:** CW-FND-001 through CW-FND-010.
- **Expected files:** `docs/foundation/09-validation-report.md` (Deliverable 8 is implementation represented by source/output; Deliverable 9 is this report).
- **Acceptance criteria:** Every required report category has a result and evidence; skipped checks explain why and impact; no placeholder remains; next packet targets the curriculum overview's Phase 0/1/7 review boundary.
- **Validation commands:** Final `make validate`; `make build`; `make test`; generated parity and `git diff --check`.
- **Manual review:** Compare the report to the foundation definition of done and reject any completion claim that relies only on file existence.
- **Risks:** Report drift after final fixes or optimistic wording.
- **Completion evidence:** Final command transcript, browser review matrix, limitations, and explicit release recommendation.

## Dependency order

```text
001 → 002 → 003 → 004 → 005 → 006 → 007 → 008 → 009 → 010 → 011
```

Parallel work is intentionally limited in the foundation because content contracts, routes, visual semantics, and validation rules establish interfaces that later packets consume. Once these interfaces are validated, future content packets can proceed in parallel by module without changing the platform.
