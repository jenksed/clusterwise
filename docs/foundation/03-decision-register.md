# Architecture decision register

Status: accepted for implementation  
Decision date: 2026-07-09  
Review owner: Clusterwise maintainers

Reversibility describes migration cost, not importance. “Difficult” decisions shape authored content or public URLs and require explicit maintainer approval to change.

| ID | Decision | Reversibility |
|---|---|---|
| ADR-001 | Content source format | Difficult |
| ADR-002 | Metadata format | Difficult |
| ADR-003 | Build-script language | Moderate |
| ADR-004 | Template strategy | Reversible |
| ADR-005 | Markdown parsing | Difficult |
| ADR-006 | HTML sanitization | Difficult |
| ADR-007 | Dependency policy | Moderate |
| ADR-008 | Static search | Reversible |
| ADR-009 | Syntax highlighting | Reversible |
| ADR-010 | SVG organization | Moderate |
| ADR-011 | Local progress | Reversible |
| ADR-012 | Validation strategy | Moderate |
| ADR-013 | Link checking | Reversible |
| ADR-014 | Accessibility testing | Moderate |
| ADR-015 | Offline distribution | Difficult |
| ADR-016 | GitHub Pages publishing | Reversible |
| ADR-017 | Print behavior | Moderate |
| ADR-018 | Versioning | Moderate |
| ADR-019 | KTH compatibility tracking | Difficult |
| ADR-020 | Attribution tracking | Difficult |
| ADR-021 | Generated output in version control | Moderate |
| ADR-022 | Release packaging | Reversible |
| ADR-023 | Content review status | Difficult |
| ADR-024 | Test fixtures | Reversible |

## ADR-001 — Content source format

- **Context:** Lesson intent, learning-cycle stages, semantic instructional patterns, commands, evidence, and review metadata must be inspectable without a build.
- **Selected approach:** One UTF-8 structured JSON document per resource, using a small enumerated set of semantic content blocks.
- **Alternatives considered:** Markdown with front matter; HTML plus metadata sidecars; YAML; a database or headless CMS.
- **Decision rationale:** JSON is standard, deterministic, schema-friendly, supported by Python without packages, and easy for reviewers and LLMs to produce under explicit contracts.
- **Benefits:** No parser dependency; metadata and prose stay together; strict block validation; safe default escaping.
- **Costs:** More punctuation than Markdown; multiline prose is less fluid; authors must learn the block vocabulary.
- **Risks:** The block model could grow into a private framework or make every page look identical.
- **Exit strategy:** Write a converter from the versioned JSON contract to a replacement format; retain stable IDs and URLs.
- **Review trigger:** Author feedback shows routine prose editing is materially hindered, or more than three new block types are proposed in one release.

## ADR-002 — Metadata format

- **Context:** Phases, modules, concepts, vocabulary, versions, prerequisites, coverage, sources, and content documents need exact machine-checkable fields.
- **Selected approach:** JSON registries and JSON Schema 2020-12 contracts; a standard-library validator enforces the supported contract subset and cross-file rules.
- **Alternatives considered:** YAML, TOML, CSV, Python objects, or schema-less convention.
- **Decision rationale:** JSON avoids an authoring dependency and maps directly to published search data and Python values.
- **Benefits:** Portable tooling; explicit types; deterministic formatting; one data model.
- **Costs:** Comments are unavailable; schema evolution needs discipline.
- **Risks:** Custom validation may diverge from full JSON Schema semantics.
- **Exit strategy:** Adopt a standards-complete validator at contributor build time while retaining the schemas and instances unchanged.
- **Review trigger:** Schema features required by the contracts exceed the custom validator or false validation results appear.

## ADR-003 — Build-script language

- **Context:** The generator must be small, transparent, cross-platform, and irrelevant to learners.
- **Selected approach:** Python 3.11+ standard library.
- **Alternatives considered:** Dependency-free Node.js, POSIX shell, Make-only generation, Rust binary.
- **Decision rationale:** Python has strong standard-library support for JSON, HTML escaping/parsing, files, archives, hashing, HTTP serving, and tests.
- **Benefits:** One contributor runtime; readable scripts; no package installation; good portability.
- **Costs:** Contributors need Python; version compatibility must be maintained.
- **Risks:** Business logic could accumulate in one large script.
- **Exit strategy:** Keep I/O contracts stable and port small pure rendering and validation functions to another language.
- **Review trigger:** Supported contributor environments cannot reliably provide Python 3.11, or build time exceeds 10 seconds for the full curriculum.

## ADR-004 — Template strategy

- **Context:** Shared document chrome must not be duplicated across hundreds of pages, but a template dependency is unnecessary for the initial logic.
- **Selected approach:** One `string.Template` document shell plus explicit Python render functions and small static partials.
- **Alternatives considered:** Jinja2, Mustache, manual full-page strings, a custom template language.
- **Decision rationale:** Standard-library substitution handles the stable shell; control flow remains ordinary readable Python.
- **Benefits:** No dependency; clear escaping boundary; few moving parts.
- **Costs:** Python renderer changes are needed for new page structures.
- **Risks:** Renderer functions may mix presentation and data preparation.
- **Exit strategy:** Move the same prepared view models to Jinja2 or another narrow template engine.
- **Review trigger:** Templates exceed renderer readability, designers cannot safely change structure, or repeated markup remains in three or more renderers.

## ADR-005 — Markdown parsing approach

- **Context:** Markdown is familiar, but reliable tables, attributes, semantic patterns, and sanitization would add a parser and extension policy.
- **Selected approach:** Do not parse Markdown in the foundation. Author semantic blocks in JSON and render escaped text, lists, code, and known patterns.
- **Alternatives considered:** Python-Markdown; CommonMark; Mistune; a custom Markdown subset.
- **Decision rationale:** Avoids dependency and dialect decisions while preserving structured instructional semantics.
- **Benefits:** Predictable HTML; no raw-HTML ambiguity; exact command and pattern contracts.
- **Costs:** Higher authoring ceremony and no free-form Markdown ecosystem.
- **Risks:** Contributors may embed Markdown punctuation expecting it to render.
- **Exit strategy:** Add a standards-based Markdown field inside selected safe blocks, with sanitization and a migration tool.
- **Review trigger:** Sustained contributor evidence shows block prose is a bottleneck and a narrow Markdown dependency can be justified.

## ADR-006 — HTML sanitization strategy

- **Context:** LLM-assisted and human-authored content must not inject markup or scripts into generated pages.
- **Selected approach:** No raw HTML in content; escape every dynamic text value with `html.escape`; validate URLs and enumerated attributes; trust only repository templates and static SVG after review.
- **Alternatives considered:** Allow trusted HTML; sanitize with Bleach; Markdown HTML passthrough; browser-side sanitization.
- **Decision rationale:** The safest and simplest sanitizer is an authoring model that cannot express arbitrary HTML.
- **Benefits:** Strong XSS boundary; no security dependency; deterministic semantics.
- **Costs:** Unusual markup needs a reviewed renderer change.
- **Risks:** Unsafe URL schemes or SVG scripts could bypass text escaping.
- **Exit strategy:** If rich HTML becomes necessary, add a narrow allowlist sanitizer and security tests before enabling it.
- **Review trigger:** A required learning experience cannot be represented safely or the static-asset threat model changes.

## ADR-007 — Dependency policy

- **Context:** The product must remain understandable, offline, and durable.
- **Selected approach:** Zero runtime and build package dependencies for the foundation; Python standard library and browser platform APIs only. Every future dependency requires a written problem, insufficiency analysis, lifecycle, security/offline impact, and replacement plan.
- **Alternatives considered:** A small pinned requirements file; vendored libraries; npm tooling.
- **Decision rationale:** Current requirements are met by standards and small project code.
- **Benefits:** No install step; minimal supply-chain surface; long-term reproducibility.
- **Costs:** Project code owns rendering, validation, and search behavior.
- **Risks:** Reimplementing mature functionality poorly.
- **Exit strategy:** Add one narrow, pinned build-time dependency when measured complexity or correctness warrants it.
- **Review trigger:** A project-owned implementation exceeds 300 focused lines for a solved standards problem or shows correctness/security defects.

## ADR-008 — Static search approach

- **Context:** Search must work offline with minimal JavaScript and direct links while remaining optional.
- **Selected approach:** Generate a compact JSON index; load and score it in a local vanilla script after query submission.
- **Alternatives considered:** Lunr, Pagefind, FlexSearch, per-page browser search, a server index.
- **Decision rationale:** The slice needs only title, term, heading, summary, and selected body matching; a library is premature.
- **Benefits:** Transparent relevance; no binary or package; local and host-agnostic.
- **Costs:** Basic stemming and typo tolerance; full index download on first search.
- **Risks:** Index size and latency may grow with the curriculum.
- **Exit strategy:** Preserve generated records and replace scoring with a measured static-search library.
- **Review trigger:** Compressed index exceeds 750 KiB, p95 search exceeds 100 ms, or relevance testing repeatedly fails common queries.

## ADR-009 — Syntax highlighting approach

- **Context:** Commands and output require clear visual distinction without remote assets or heavy client code.
- **Selected approach:** Semantic command/output classes and no token-level syntax highlighting in the foundation.
- **Alternatives considered:** Pygments at build time; Prism or Highlight.js in the browser; custom tokenizers.
- **Decision rationale:** Command meaning and execution context matter more than decorative token colors.
- **Benefits:** Smaller pages; no dependency; accessible and printable code.
- **Costs:** Long YAML or shell samples have less scanning assistance.
- **Risks:** Complex configuration examples may become harder to read.
- **Exit strategy:** Add build-time Pygments with a local stylesheet and plain-code fallback.
- **Review trigger:** Usability tests identify token scanning as a learning barrier in multiple production-sized examples.

## ADR-010 — SVG source and output organization

- **Context:** Diagrams are a core learning medium and must remain accessible, printable, searchable, versioned, and original.
- **Selected approach:** Hand-authored standalone SVG in `static/svg/`, copied byte-for-byte to `site/assets/svg/`, with adjacent HTML long descriptions.
- **Alternatives considered:** Inline every SVG; raster diagrams; Mermaid rendered at runtime; a design-tool export pipeline.
- **Decision rationale:** Standalone SVG is diffable, reusable, local, and does not require JavaScript.
- **Benefits:** Crisp responsive/print output; accessible metadata; small assets.
- **Costs:** Cross-page CSS cannot style external SVG internals; authoring needs visual discipline.
- **Risks:** SVG can contain scripts or external references.
- **Exit strategy:** Introduce a reviewed SVG build/optimization step while preserving source and descriptions.
- **Review trigger:** Reuse demands inline styling, asset duplication grows, or security review requires automated sanitization.

## ADR-011 — Local progress approach

- **Context:** Progress is useful but must not create infrastructure, surveillance, or completion theater.
- **Selected approach:** Optional explicit completion toggles stored by stable ID in `localStorage`, plus a printable/downloadable checklist. No automatic completion.
- **Alternatives considered:** No progress; cookies; learner-edited YAML; accounts and sync.
- **Decision rationale:** Local storage is an unobtrusive enhancement and failure does not affect content.
- **Benefits:** Private, simple, offline, removable, no backend.
- **Costs:** Device-local and resettable; needs accessible state messaging.
- **Risks:** Learners may equate a checkbox with demonstrated competence.
- **Exit strategy:** Remove the script and retain completion gates/checklists; stable IDs allow future learner-owned files.
- **Review trigger:** Users misunderstand completion, storage creates accessibility/privacy concerns, or cross-device demand becomes a product-boundary discussion.

## ADR-012 — Validation strategy

- **Context:** LLM-assisted content requires structural, relationship, safety, attribution, and accessibility-oriented controls.
- **Selected approach:** Layered standard-library validation: document contract checks, graph/reference checks, semantic block checks, command safety checks, and generated-output checks.
- **Alternatives considered:** JSON Schema only; ad hoc tests; third-party linter stack; manual review only.
- **Decision rationale:** Cross-file learning and safety invariants exceed JSON Schema while still benefiting from explicit schemas.
- **Benefits:** Actionable errors; fixture-tested rules; one `make validate` command.
- **Costs:** Custom rule maintenance; validators cannot prove truth.
- **Risks:** Rules may become overfitted or produce false confidence.
- **Exit strategy:** Retain rule descriptions and migrate individual layers to standards-based tools as warranted.
- **Review trigger:** False positives block ordinary authoring, false negatives reach releases, or rule count becomes hard to navigate.

## ADR-013 — Link-checking strategy

- **Context:** Static navigation depends on correct local files, fragments, and assets; offline releases cannot tolerate broken internals.
- **Selected approach:** Parse built HTML with `html.parser`, resolve local URLs, validate target files and IDs, and inventory external links without requiring network access.
- **Alternatives considered:** LinkChecker, lychee, browser crawler, network-only CI.
- **Decision rationale:** Internal correctness is deterministic and dependency-free; external availability is unstable and separate from release readability.
- **Benefits:** Fast offline check; fragment coverage; no flaky network gate.
- **Costs:** It does not prove external sites are live.
- **Risks:** Parser logic may miss CSS or script-generated URLs.
- **Exit strategy:** Add a scheduled external-link checker and/or mature local crawler while keeping offline checks.
- **Review trigger:** Broken URL classes escape validation or external-link rot becomes material.

## ADR-014 — Accessibility testing

- **Context:** WCAG 2.2 AA is a release requirement and needs static, automated browser, and human review.
- **Selected approach:** Static semantic checks plus representative keyboard, zoom, reduced-motion, JavaScript-disabled, print, and screen-reader-structure review; record results in each validation report.
- **Alternatives considered:** Axe-only automation; manual-only testing; conformance claim based on markup.
- **Decision rationale:** No single method detects all accessibility failures.
- **Benefits:** Practical coverage; clear evidence; native HTML remains favored.
- **Costs:** Manual review time and environment variability.
- **Risks:** The slice may be reviewed but later pages regress.
- **Exit strategy:** Add a pinned browser accessibility engine when the dependency and CI environment are justified.
- **Review trigger:** Page families expand, regressions repeat, or a formal conformance target is set.

## ADR-015 — Offline distribution

- **Context:** The core curriculum must remain complete after clone or archive without third-party availability.
- **Selected approach:** All required HTML, CSS, JS, SVG, images, fonts, downloads, and search data are local; releases include a hash manifest and learner instructions.
- **Alternatives considered:** Progressive web app caching; CDN with fallbacks; online-first hosting; monolithic downloadable PDF.
- **Decision rationale:** Static local files are the most durable, inspectable, and host-independent model.
- **Benefits:** True offline reading; privacy; simple hosting; archival value.
- **Costs:** Repository/release size and no automatic remote updates.
- **Risks:** External lab dependencies may still be mistaken for view dependencies.
- **Exit strategy:** Add optional caches or online features without weakening the complete local baseline.
- **Review trigger:** A proposed core asset cannot be distributed locally or archive size threatens ordinary cloning.

## ADR-016 — GitHub Pages publishing

- **Context:** Pages is one deployment target, but it must not become the build authority.
- **Selected approach:** Validate and publish the committed `site/` artifact with a minimal Pages workflow; use relative links compatible with repository subpaths.
- **Alternatives considered:** Build in Actions; `gh-pages` branch; Pages-native Jekyll; manual upload.
- **Decision rationale:** Publishing the same files learners clone prevents host-only behavior.
- **Benefits:** Reproducible target; no Pages framework; previewable changes.
- **Costs:** Generated diffs are committed; workflow still requires GitHub infrastructure for hosted deployment.
- **Risks:** Subpath or trailing-slash mistakes can appear only on Pages.
- **Exit strategy:** Publish `site/` to any static host or branch without content changes.
- **Review trigger:** GitHub changes Pages requirements or another canonical host is selected.

## ADR-017 — Print behavior

- **Context:** Lessons, labs, command context, diagrams, and checklists must remain useful on paper and in PDFs.
- **Selected approach:** Dedicated local print CSS: hide interactive chrome, expand essential details, preserve URLs where useful, avoid pattern/code splits, use ink-conscious tokens, and retain warnings through borders and labels.
- **Alternatives considered:** Separate printable pages; generated PDFs; browser defaults.
- **Decision rationale:** One semantic page with print adaptation avoids content drift.
- **Benefits:** No duplicate source; accessible browser print; offline.
- **Costs:** Pagination varies by browser and paper size.
- **Risks:** Wide tables, code, and diagrams may clip.
- **Exit strategy:** Add purpose-built downloadable worksheets or generated PDFs for specific artifacts.
- **Review trigger:** Representative lab printing clips content or users need stable pagination.

## ADR-018 — Versioning

- **Context:** Site releases, schemas, content review dates, Kubernetes relevance, and KTH compatibility evolve independently.
- **Selected approach:** Semantic version the product; integer-version each schema; record tested Kubernetes environments and review dates per content item; do not imply unsupported compatibility.
- **Alternatives considered:** Date-only releases; one global version; no version policy.
- **Decision rationale:** Separate dimensions prevent a site release number from masquerading as technical validation.
- **Benefits:** Honest support statements; migration hooks; clear changelogs.
- **Costs:** More metadata and maintenance.
- **Risks:** Stale fields may create false assurance.
- **Exit strategy:** Convert metadata to another release convention while retaining historical reviews.
- **Review trigger:** Kubernetes cadence or curriculum release practice makes semantic versioning misleading.

## ADR-019 — KTH compatibility tracking

- **Context:** Clusterwise accompanies an external canonical project and must preserve attribution and tested compatibility.
- **Selected approach:** Every KTH companion declares upstream repository, document path, immutable commit/release, reviewed date, architectures, operating systems, deviations, and attribution state.
- **Alternatives considered:** Link to `main`; copy upstream steps; track only a release name; informal notes.
- **Decision rationale:** Immutable references make compatibility claims auditable without claiming ownership.
- **Benefits:** Clear boundary; reproducible review; drift detection.
- **Costs:** Regular upstream review and multiple environment records.
- **Risks:** Links or procedures age; upstream may have no release cadence.
- **Exit strategy:** Migrate records to an upstream manifest while retaining immutable history.
- **Review trigger:** Upstream changes relevant documents or a supported architecture/OS changes.

## ADR-020 — Attribution tracking

- **Context:** Originality and license boundaries must remain reviewable across text, diagrams, code, and assets.
- **Selected approach:** Global attribution and third-party registers plus stable source records referenced by each content item and asset; adaptation status is explicit.
- **Alternatives considered:** Page footnotes only; Git history; informal README credits.
- **Decision rationale:** Structured provenance supports LLM review and release auditing without citation-heavy learner pages.
- **Benefits:** Legal clarity; traceability; easier replacement or removal.
- **Costs:** Authoring overhead and review discipline.
- **Risks:** Missing records can look complete if checks are weak.
- **Exit strategy:** Export stable source records to SPDX or another standard inventory.
- **Review trigger:** Third-party assets are introduced, licensing changes, or distribution requirements expand.

## ADR-021 — Generated output version control

- **Context:** Learners must read the curriculum immediately after cloning and should not need project tooling.
- **Selected approach:** Commit complete `site/`; tests compare a clean generated tree with the committed tree.
- **Alternatives considered:** Ignore output and build on deploy; release-only artifacts; store generated files on a branch.
- **Decision rationale:** The published artifact is part of the product contract.
- **Benefits:** Instant use; transparent review; offline clone; deterministic deploy.
- **Costs:** Larger diffs and merge conflicts; discipline against hand-editing output.
- **Risks:** Source/output drift.
- **Exit strategy:** If repository scale demands it, publish signed release artifacts and keep a verified snapshot policy.
- **Review trigger:** Generated output dominates repository size or merge cost despite deterministic builds.

## ADR-022 — Release packaging

- **Context:** Downloaded releases must be self-contained, attributable, and verifiable.
- **Selected approach:** Reproducible ZIP containing `site/`, learner README, license, attribution notices, and SHA-256 manifest; normalized paths and timestamps.
- **Alternatives considered:** Tarball only; GitHub-generated source archive; container image; installer.
- **Decision rationale:** ZIP is widely accessible and needs no installation.
- **Benefits:** Portable offline package; integrity receipt; generic hosting.
- **Costs:** Script and manifest maintenance.
- **Risks:** Platform metadata or timestamps can break reproducibility.
- **Exit strategy:** Add tar formats or signed manifests without altering `site/`.
- **Review trigger:** Reproducibility fails across supported systems or package size becomes excessive.

## ADR-023 — Content review status

- **Context:** File existence and automated validation do not mean content is technically or instructionally ready.
- **Selected approach:** Enumerated lifecycle `proposed`, `accepted`, `drafting`, `implemented`, `validated`, with separate technical-review date/reviewer, tested environments, and attribution status. Only `validated` content enters stable releases; foundation content may declare `implemented` until final report closes review.
- **Alternatives considered:** Draft/published boolean; Git branch state; issue labels only.
- **Decision rationale:** Multiple independent gates make completion claims explicit.
- **Benefits:** Honest readiness; queryable work; clear reviewer responsibility.
- **Costs:** Status updates can become stale.
- **Risks:** Authors may advance status without evidence.
- **Exit strategy:** Map states to a future editorial workflow while preserving review receipts.
- **Review trigger:** Maintainers routinely interpret states differently or review queues require finer separation.

## ADR-024 — Test-fixture strategy

- **Context:** Validation must demonstrate that failures are detected, not merely pass valid content.
- **Selected approach:** Minimal JSON and generated-HTML fixtures for one invariant each, supplemented by programmatic mutations of valid representative records.
- **Alternatives considered:** Copy full content trees; snapshots only; no negative tests.
- **Decision rationale:** Focused fixtures make errors legible and avoid stale duplicated curriculum.
- **Benefits:** Fast tests; intentional coverage; easy rule additions.
- **Costs:** Fixtures are synthetic and cannot prove realistic technical content.
- **Risks:** Programmatic mutations may test implementation details instead of contracts.
- **Exit strategy:** Add corpus and property-based tests if scale or defect history justifies dependencies.
- **Review trigger:** A validator regression escapes despite a fixture, or fixtures become harder to understand than the rules.

## Decision enforcement

Changes to a difficult decision require a new superseding ADR, a content/source migration plan, validation changes, and a review of public URLs or authored content impact. Reversible decisions may change in a focused work packet with before/after evidence and updated costs, risks, and exit strategy.
