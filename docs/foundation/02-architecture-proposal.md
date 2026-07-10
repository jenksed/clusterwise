# Architecture proposal

Status: accepted for the foundation slice  
Related decisions: [Decision register](03-decision-register.md)

## Architecture in one sentence

Clusterwise stores curriculum and page content as validated, semantic JSON; a dependency-free Python generator renders complete HTML through a small shared template, copies local assets, and produces a committed `site/` directory that needs only a browser and HTTP server.

```mermaid
flowchart LR
    A["Curriculum registries"] --> V["Schema and relationship validation"]
    B["Structured content documents"] --> V
    C["Templates, CSS, JS, and SVG"] --> G["Python standard-library generator"]
    V --> G
    G --> S["Committed site/ static output"]
    G --> I["Offline search index"]
    I --> S
    S --> L["Local HTTP server"]
    S --> P["GitHub Pages or static host"]
    S --> R["Offline release archive"]
```

The validator and tests never claim technical correctness. They establish structural completeness, traceable relationships, safe command presentation, and reproducibility. Dated human technical review remains content metadata and a release responsibility.

## Repository structure

```text
clusterwise/
├── README.md                      learner and contributor orientation
├── CONTRIBUTING.md                contribution workflow and review rules
├── LICENSE
├── ATTRIBUTION.md
├── THIRD_PARTY_CONTENT.md
├── CONTENT_POLICY.md
├── CODE_OF_CONDUCT.md
├── Makefile                       memorable contributor commands
├── curriculum/                    cross-content registries and coverage
├── content/                       one JSON document per published resource
│   ├── phases/                    phase pages
│   ├── modules/                   module pages
│   ├── lessons/                   concept lessons
│   ├── labs/                      guided, failure, recovery, and design labs
│   ├── vocabulary/                full term records
│   ├── troubleshooting/           investigation scenarios and runbooks
│   ├── hard-way/                  original KTH companion pages
│   ├── interviews/                evaluated practice prompts
│   └── portfolio/                 evidence artifact guidance
├── schemas/                       exact JSON Schema contracts
├── templates/
│   ├── layouts/base.html          one document shell
│   └── partials/                  small static fragments where useful
├── styles/                        token-to-print CSS layers
├── scripts/                       build, validation, links, search, release
├── static/                        locally owned JS, SVG, images, downloads
├── tests/                         standard-library unit and output tests
├── docs/
│   ├── foundation/                ordered foundation deliverables
│   └── source-contracts/          supplied product and curriculum contracts
└── site/                          committed, generated learner product
```

No empty directory exists merely to resemble the target tree. New content families are added when their first complete document is added.

## Content source and metadata

Each content page is a UTF-8 JSON document. Identity, relationships, review state, learning-cycle coverage, safety, versions, sources, and learner-facing blocks remain together. Curriculum-wide registries hold stable phases, modules, concepts, terms, versions, dependencies, and coverage edges.

JSON was selected because Python can parse it without dependencies, schemas are standardized, diffs remain clear with repository formatting rules, and generated work is easy to validate. The cost is more punctuation than Markdown. Authoring examples and a formatter reduce that burden.

Learner prose is represented by a deliberately small set of semantic block types: `prose`, `heading`, `list`, `brain_check`, `wrong_turn`, `say_it_precisely`, `component_conversation`, `under_the_hood`, `memory_hook`, `command`, `output`, `break_room`, `evidence_desk`, `incident_desk`, `interview_loop`, `production_reality`, `prove_it`, `retrieval_check`, `contrast_desk`, `warning`, `note`, `diagram`, and `completion_gate`.

This is a content contract, not a runtime component system. Unknown blocks fail validation. Text values are escaped. There is no raw-HTML block.

## Generator design

`scripts/build.py` performs a linear, inspectable pipeline:

1. Resolve the repository root and create a temporary output directory.
2. Load curriculum registries and content documents with `json`.
3. Call the same structural and reference validation used by `make validate`.
4. Build a page graph, global navigation, related-resource edges, and index entries.
5. Render known semantic blocks to HTML with `html.escape` and small pure functions.
6. Insert page bodies into `templates/layouts/base.html` with `string.Template`.
7. Generate index, curriculum, prerequisite, concept-map, search, and checklist pages.
8. Generate `assets/search/index.json` from selected visible text.
9. Copy only repository-local CSS, JavaScript, SVG, images, and downloads.
10. Atomically replace `site/` after successful generation.

The script exposes no plugin API, query language, shortcode language, custom runtime, or client rendering. Page rendering is intentionally boring enough to read top to bottom.

## Template strategy

One standard-library `string.Template` file owns the document shell, metadata, skip link, header, primary navigation, main landmark, footer, and local script references. Python render functions own semantic page and block markup because control flow is clearer there than in a hand-built template language.

Trusted template files may contain HTML. Content documents may not. Every dynamic text value is escaped at the renderer boundary. Structured URLs are validated as safe relative links or `https` references before rendering.

## CSS organization

CSS remains cascade-oriented and is concatenated by ordered `<link>` elements rather than compiled:

- `tokens.css`: color, type, spacing, radius, border, shadow, motion, line length, z-index.
- `base.css`: reset, semantic defaults, focus, reduced motion, no-JS behavior.
- `layout.css`: shell, header, content grid, side table of contents, indexes.
- `typography.css`: body, headings, labels, lists, prose measure.
- `patterns.css`: instructional patterns and completion surfaces.
- `code.css`: command context, commands, output, wrapping and scrolling.
- `navigation.css`: primary, breadcrumbs, previous/next, related links, mobile menu.
- `diagrams.css`: SVG container, legend, descriptions, state styles.
- `utilities.css`: narrowly scoped reusable helpers.
- `print.css`: print navigation removal, URLs, page breaks, ink-conscious colors.

No preprocessor, utility framework, CSS-in-JS, or bundler is used.

## JavaScript policy

JavaScript enhances only behavior that cannot be achieved well with native HTML:

- `search.js` loads the local generated index after a query and renders accessible results.
- `progress.js` stores explicit learner-confirmed completion in `localStorage` and exports a local Markdown checklist.
- `navigation.js` improves narrow-screen navigation while preserving ordinary links.
- `copy.js` offers keyboard-accessible command copying and announces status.

All content, answers, navigation, command context, diagrams, and completion gates remain present without JavaScript. Scripts are small ES2019-compatible files, deferred, local, and tested for missing APIs. There are no dependencies, telemetry calls, service workers, or remote requests.

## SVG system

Source diagrams live under `static/svg/` and are copied without optimization that could remove accessibility metadata. A visual grammar defines machines, nodes, Pods, processes, services, API components, identities, network paths, storage, actions, and health states. Solid arrows mean control or request flow; dashed arrows mean observation or eventual action; double lines mark trust or managed boundaries. Text and shape both communicate state.

Every diagram has a `<title>`, `<desc>`, meaningful role/label linkage, a visible legend when conventions matter, and an adjacent long description in HTML. Motion is optional CSS enhancement and is disabled under `prefers-reduced-motion` and in print.

## Static search

The build emits `site/assets/search/index.json` with one record per page and selected heading. Each record contains title, kind, summary, terms, headings, URL, and normalized searchable text. `search.js` tokenizes a user query, scores exact title/term matches above body matches, and returns links to pages or headings.

The search page starts with curated index links and a normal form. When JavaScript is unavailable it explains that search is optional and retains those links. No library, worker, remote service, or prebuilt binary is required. Review triggers are a compressed index above 750 KiB or p95 search time above 100 ms on a representative low-power device.

## Validation

`scripts/validate.py` checks:

- valid JSON and required schema fields;
- stable ID and slug format, uniqueness, and content-family consistency;
- valid phase, module, concept, term, lesson, lab, source, and related-page references;
- acyclic lesson prerequisites and no orphaned slice resources;
- learning outcomes linked to activities and evidence;
- required learning-cycle coverage for the representative slice;
- vocabulary definitions, introduction order, reinforcement, and contrast pairs;
- supported semantic block types and required block fields;
- command machine/user/directory/purpose/state/rerun context;
- warning, scope, recovery, and verification on risky commands;
- cleanup, reset, evidence, and completion criteria in labs;
- completion gates, visual descriptions, alt text, KTH compatibility, sources, dates, and tested versions;
- placeholder/TODO markers and external asset URLs.

`scripts/link_check.py` parses generated HTML with `html.parser`, verifies every local target and fragment, reports external links without fetching them, and checks canonical relative paths.

## Testing

Tests use `unittest` and temporary directories:

- focused validation fixtures prove that duplicate IDs, broken references, missing context, unsafe commands, missing alternatives, placeholders, and cycles fail;
- build tests verify expected routes, semantics, asset locality, search records, and deterministic output;
- link tests verify pages, fragments, images, styles, and scripts;
- output tests parse representative pages for landmarks, heading order, labels, accessible details, diagram descriptions, and print CSS;
- a clean-build comparison detects drift in committed `site/`.

Manual release review covers browser keyboard operation, focus visibility, narrow layouts, zoom, reduced motion, search, local progress fallback, JavaScript disabled, print preview, and representative screen-reader structure.

## Offline behavior

Every core page, stylesheet, script, diagram, and search record is local. The build rejects remotely loaded `script`, `link`, `img`, `source`, `iframe`, font, and CSS `url()` assets. External `https` links may appear as clearly labeled optional references or lab dependencies; their absence never removes Clusterwise's explanation.

The learner serves the committed directory:

```bash
python3 -m http.server -d site 8080
```

Direct `file://` use is not promised because browser fetch restrictions affect the search index. All reading and navigation still use ordinary static files.

## Release packaging

`scripts/release.py` runs validation, builds into a temporary directory, tests, link-checks, verifies committed-output parity, writes a manifest of SHA-256 hashes, and creates a reproducible `clusterwise-<version>.zip` containing `site/`, a learner README, license, attribution, and third-party notices. File timestamps are normalized for reproducibility.

Release packages contain no authoring dependencies and no cache or progress state.

## GitHub Pages publishing

The authoritative artifact is committed `site/`, not a build performed by Pages. A minimal workflow copies `site/` to the Pages artifact after validation; it does not install a front-end toolchain or regenerate content. Relative, trailing-slash directory routes work under a repository subpath. A `<base>` element is not used.

Local serving, generic static hosting, Pages, and release archives therefore exercise the same files.

## Foundation acceptance boundary

The architecture is accepted for the slice when the content contracts can represent every required page type; a clean build produces the complete route set; validation catches intentional unsafe and broken fixtures; the committed output matches regeneration; the site works offline and without JavaScript for core learning; and manual browser review records responsive, keyboard, reduced-motion, search, and print results.

It is not evidence that all 78 modules are authored, that every Kubernetes version is supported, or that automated checks establish technical truth.
