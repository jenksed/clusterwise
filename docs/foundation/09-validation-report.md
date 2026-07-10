# Deliverable 9 — Foundation Validation Report

**Report date:** 2026-07-09  
**Release candidate:** `0.1.0-foundation`  
**Recommendation:** Accept the platform and vertical slice as an implemented foundation; do not label the curriculum or live labs validated.

## Executive result

Clusterwise now has a complete, dependency-free static publishing foundation and one coherent instructional slice. Source validation, deterministic build, 23 automated tests, internal links, offline asset controls, generated-output parity, keyboard interactions, narrow-screen behavior, local search, local progress, and reproducible release packaging pass.

The most important open item is live Kubernetes execution. `kubectl` and `kind` are installed and a `kind-k8slab` context exists, but the Docker daemon was unavailable during review. The two labs and related procedures therefore remain `implemented`; six source-validation warnings make that limitation visible. No live-cluster validation result is claimed.

## Final automated validation

The final reproduction run completed on Python 3.14.6. It checked 10 complete content documents and 132 stable IDs, rendered 24 HTML pages, passed all 23 tests, inventoried six external references without fetching them, and produced a 115,319-byte release archive. The archive SHA-256 is `a27e778ff540a80c2a405d9f768f17b0572f3fbb9820487e73a002962bda9559`.

| Area | Result | Evidence and interpretation |
|---|---|---|
| Environment | Pass | Python 3.11+ and required standard-library capabilities are available; setup installs nothing. |
| Source/schema validation | Pass with 6 warnings | All ten content contracts, registries, IDs, relationships, prerequisites, review metadata, source pins, safety fields, and vocabulary rules pass. Six records correctly warn that live procedures are unexecuted. |
| Build | Pass | A clean build renders 24 HTML pages and a ten-record static search index. |
| Automated tests | Pass — 23 tests | Unit and behavior tests cover validation failures, deterministic rendering, output semantics, search, internal links, offline requirements, no-JS baseline, print/reduced-motion CSS, and reproducible release bytes. |
| Generated-output parity | Pass | A temporary clean build matches committed `site/` byte-for-byte. |
| Internal links and fragments | Pass | All local paths and fragments across 24 HTML pages resolve. |
| External references | Inventory only — 6 URLs | References are recorded but deliberately not fetched as a build gate. They point to official Kubernetes documentation and the pinned Kubernetes the Hard Way upstream location. |
| Required assets | Pass | No remote CSS, script, font, SVG, image, download, or search dependency is required. |
| Static accessibility checks | Pass | Landmarks, skip links, heading structure, labels, descriptions, native disclosure controls, focus CSS, print CSS, and reduced-motion CSS are asserted. This is not a formal WCAG certification. |
| Command and lab safety | Pass | Command purpose, environment, privilege, destructive risk, expected state, failure signals, gates, safety, and cleanup are contractually required and validated. |
| Dependency review | Pass | Zero third-party runtime or build packages; no package lockfiles, framework runtime, CDN, analytics, hosted search, or remote font. |
| Release | Pass | Reproducible ZIP generated with 47 files, fixed timestamps, local learner assets, legal/attribution files, and `MANIFEST.sha256`. |
| Whitespace/placeholders | Pass | Final tracked source is free of unresolved authoring placeholders outside the verbatim source-contract archive and negative test fixtures; `git diff --check` passes. |

## Negative test coverage

The test suite treats validator failures as product requirements, not incidental implementation detail.

| Failure class | Expected result |
|---|---|
| Duplicate source ID | Rejected with the conflicting ID and files. |
| Missing or wrong-kind reference | Rejected at source validation. |
| Dependency cycle | Rejected with the cycle path. |
| Vocabulary used before introduction | Rejected unless the record explicitly permits prior knowledge. |
| Missing reinforcement or coverage relationship | Rejected by registry and relationship checks. |
| Missing command safety/context fields | Rejected before rendering. |
| Missing cleanup, completion gate, alt text, or adjacent description | Rejected by the relevant contract. |
| Unresolved authoring placeholder | Rejected in publishable content. |
| Required remote asset | Rejected by offline/link validation. |
| Broken local fragment | Rejected by link validation. |
| Source and committed output drift | Rejected by generated-output parity. |
| Non-reproducible release | Rejected by byte-comparison test. |

## Browser and human review matrix

The built site was served from `site/` over local HTTP in Chrome. The bundled in-app browser could not attach to a tab after its documented recovery sequence, so the local Mac browser was controlled as the scoped fallback. A separate QA tab was used.

| Review | Result | Evidence |
|---|---|---|
| Desktop home and lesson layout | Pass | Hero, release boundary, navigation, article hierarchy, patterns, and code regions rendered without overlap or clipping. |
| Keyboard disclosure | Pass | A native `details` answer opened with Return and retained a visible focus ring. |
| Search | Pass | Query `assignment` returned ten local results; the exact vocabulary record ranked first, the URL query updated, and the status message announced the result count. |
| Local progress | Pass | Checkbox state changed, an accessible status message confirmed the change, and the value survived reload in the same browser. |
| Narrow home/menu | Pass | At an approximately 500-pixel window width, the hero stacked, the Menu control was visible, and its keyboard-operable navigation grid exposed all primary routes. |
| Narrow lesson | Pass | Content became one column with no page-level horizontal overflow; long command content remained contained. |
| Narrow guided lab | Pass | Danger warning, command metadata, and steps stacked and remained readable. |
| Copy control | Pass | The button changed to `Copied` and an `aria-live` message announced success. |
| Print | Partial pass | Chrome print preview recognized 11 pages. Static tests prove navigation/chrome suppression, disclosure expansion, command wrapping, and break avoidance; a complete page-by-page visual preview was not captured. |
| Core no-JavaScript path | Static pass | Tests inspect generated HTML and CSS to confirm essential content/navigation exists without script. JavaScript was not disabled through browser settings during this run. |
| Reduced motion | Static pass | The stylesheet responds to `prefers-reduced-motion`; the operating-system preference was not changed during review. |
| Offline use | Structural and functional pass | All required assets/search data are local, links pass, and search worked over localhost. Browser network emulation was not toggled. |
| 200% zoom | Not executed live | Narrow-width behavior and contained overflow passed, but a dedicated 200% browser zoom session was not performed. |

## Technical and instructional review boundary

- The vertical slice is original Clusterwise instruction; upstream material is linked for traceability rather than copied.
- The Kubernetes the Hard Way bridge is pinned to commit `52eb26dad1a3e9e8083a899bc854421eb4842a73`, its worker bootstrap document, and the curriculum's Kubernetes 1.32.3 baseline.
- Current official Kubernetes source records were reviewed on 2026-07-09 for the target concepts.
- The architecture correctly distinguishes automation evidence from human technical review and from live procedural execution.
- The slice intentionally introduces the responsibility handoff in Phase 2; the deeper scheduling treatment remains in Phase 3. Future expansion must preserve that spiral rather than duplicate or flatten it.

## Known limitations and open risks

1. **Live lab execution is blocked by the unavailable Docker daemon.** Expected outputs and troubleshooting logic are evidence-based but have not yet been reproduced in this release environment.
2. **Browser review is representative, not exhaustive.** No Safari/Firefox matrix, screen-reader session, dedicated 200% zoom run, OS reduced-motion toggle, or live JavaScript-disabled session was performed.
3. **Print review is incomplete.** Print-aware CSS is tested and Chrome produced an 11-page preview, but every printed page was not visually inspected.
4. **Offline evidence is structural plus localhost-functional.** Browser network-off emulation was not toggled, though required remote assets are rejected and static search executed locally.
5. **External URL availability is not a release gate.** The build inventories six external references without making network uptime part of reproducibility.
6. **GitHub Pages is configured, not deployed.** The workflow has not run in a remote repository and no production URL is claimed.
7. **The curriculum registry is not authored curriculum.** All 13 phases and 76 modules are mapped for traceability, but only the selected vertical slice has complete learning artifacts.
8. **No formal accessibility conformance claim is made.** Automated and keyboard checks reduce risk but do not replace assistive-technology and human auditing.

## Release recommendation

The foundation is ready to hand to contributors and to publish as an explicitly labeled `0.1.0-foundation` artifact. It is suitable for validating the authoring model, learner experience, offline delivery, maintenance workflow, and review discipline. It is not suitable for claims that Clusterwise is curriculum-complete or that its labs are operationally validated.

Before changing any affected record from `implemented` to `validated`, start Docker (or supply another disposable Kubernetes environment), execute both lab paths from prerequisites through cleanup, capture expected/failure evidence, and record reviewer/date/version metadata.

The next content packet should return to the curriculum-first prerequisite boundary: Linux services and networking, PKI/TLS, the UTM lab environment, and the Kubernetes the Hard Way jumpbox path. That work should reuse the established contracts and visual patterns instead of expanding the platform surface unless a learner need proves a gap.

## Reproduction commands

From the repository root:

```bash
make setup
make validate
make build
make test
python3 scripts/link_check.py site
make release
git diff --check
```

Serve the committed learner artifact with:

```bash
python3 -m http.server -d site 8080
```

The reproducible artifact is written to `release/clusterwise-0.1.0-foundation.zip`.
