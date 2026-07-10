# Handoff to Fable: finish the core tranche and implement the brand pack

## Mission

Continue the Clusterwise Pass 1 build from the current working tree. The priority is to complete as much substantive, job-relevant curriculum as possible through Kubernetes networking while preserving the project's evidence, safety, accessibility, offline, and validation standards. In parallel, implement the new Clusterwise visual identity from the `clusterwise_brand_pack/` folder at the repository root.

Do not replace depth with page count. Each completed module should teach the mental model, give the learner meaningful practice, connect the skill to real work and interviews, and produce evidence the learner can keep.

## Repository state at handoff

- Branch: `main`.
- `main` is three commits ahead of `origin/main`:
  - `f5d633f feat: add Start Here orientation and honest curriculum status`
  - `c671ba1 content: complete orientation and systems foundations`
  - `222fe07 content: complete Kubernetes foundations`
- Phases 0-2 are committed and were successfully built and tested.
- The current working tree contains **partial, uncommitted Phase 3 work**. Preserve it and continue from it; do not discard or overwrite it wholesale.
- The new `clusterwise_brand_pack/` folder is also untracked. Treat the pack as user-provided source material and preserve its originals.

Before changing anything, run `git status --short --branch` and read the existing diffs. Existing modifications belong to the current curriculum work.

## What is already complete

Phases 0-2 cover learning/career orientation, systems foundations, and Kubernetes foundations. The last verified snapshot produced 67 HTML pages from 52 content documents and 235 stable IDs. The automated suite passed 23 tests, deterministic generation, internal-link checks, and an inventory of 20 external references.

Live-cluster exercises remain honestly labeled unexecuted where Docker/disposable-cluster access was unavailable. Do not convert `implemented` to `validated` without actual execution evidence.

Useful context:

- `README.md`
- `docs/pass-1/00-baseline.md`
- `docs/pass-1/curriculum-production-ledger.md`
- `docs/foundation/02-architecture-proposal.md`
- `docs/foundation/04-content-contracts.md`
- `docs/authoring-guide.md`
- the original Pass 1/Pass 2 prompt attachments, if available in the session

## Phase 3 is scaffolded, not complete

The current worktree adds Phase 3 registry/source/concept/vocabulary changes plus these seven content records:

- `content/phases/workloads-scheduling.json`
- `content/modules/replicasets-deployments.json`
- `content/modules/workload-health.json`
- `content/modules/jobs-scheduled-work.json`
- `content/modules/stateful-node-scoped-workloads.json`
- `content/modules/scheduling.json`
- `content/modules/resource-management.json`

These module records currently reference content that has not been authored yet, so the tree should not be presented, committed, or handed to learners as a completed Phase 3. Finish the missing records and assets, then validate. If work must stop before that, restore honest registry statuses instead of leaving incomplete modules labeled as fully implemented.

Expected lesson IDs:

- `lesson-controllers-rollouts`
- `lesson-workload-health-signals`
- `lesson-jobs-completion-semantics`
- `lesson-stateful-daemon-workloads`
- `lesson-scheduling-constraints`
- `lesson-requests-limits-pressure`

Expected lab IDs:

- `lab-rollout-probe-recovery`
- `lab-observe-workload-patterns`
- `lab-scheduling-resource-pressure`

Also add the Phase 3 troubleshooting, interview, and evidence records referenced by the tranche design, including `interview-explain-workloads-scheduling` and `evidence-workloads-scheduling-record`. Add any required downloadable manifests under `static/downloads/`.

Create the six original instructional diagrams required by the module records:

1. Deployment -> ReplicaSet -> Pod revisions and rolling update.
2. Startup/readiness/liveness/external-verification responsibilities.
3. Job and CronJob completion/retry/concurrency timeline.
4. StatefulSet identity versus DaemonSet eligible-node coverage.
5. Scheduler constraints, feasible nodes, scoring, and assignment.
6. Requests/limits, scheduling fit, throttling, OOM, QoS, pressure, and eviction.

Keep labs safe and honest. Use disposable namespaces, avoid real data and external side effects, never induce memory pressure on shared nodes, and never suggest destructive controller bypasses as the first response. If no disposable cluster is available, complete manifest/static review and mark execution as unexecuted with the exact reason.

## Continue through Phase 4

After Phase 3 is coherent and passing, build the assigned Kubernetes networking modules with the same depth:

- Pod networking
- Services and EndpointSlices
- DNS in Kubernetes
- North-south access
- NetworkPolicy

Each module needs a substantive lesson, guided practice, a seeded failure/recovery path where appropriate, an original visual, operational communication practice, interview connection, production translation, and evidence guidance. Update Start Here and the curriculum status/path only after the corresponding material truly exists.

## Implement the brand pack

The source of truth is the root folder `clusterwise_brand_pack/`. Read all of:

- `clusterwise_brand_pack/README.md`
- `clusterwise_brand_pack/brand-tokens.json`
- `clusterwise_brand_pack/COLOR_TOKENS.css`
- `clusterwise_brand_pack/04_brand_guide/Clusterwise_Brand_Guide.pdf`

The identity is learner-first and technically credible. The tagline is **Kubernetes, understood.** The promise is to make Kubernetes understandable, practical, and engaging without making it feel trivial.

Implement these approved design rules:

- Deep Navy `#0F172A` and Warm White `#F7F7F7` do most of the work.
- Cluster Blue `#2563EB` carries actions.
- Spark Yellow `#FBBF24` signals discovery.
- Signal Aqua `#22D3EE` marks progress and feedback.
- Display/UI type: Space Grotesk, with bold or semibold headings.
- Technical/code type: JetBrains Mono for commands, snippets, environment labels, terminal interfaces, and lesson metadata.
- The fonts are not included. Preserve the project's offline/no-CDN rule: either add properly licensed local font files with attribution or use an intentional local/system fallback stack. Do not fetch fonts at runtime.
- Use the horizontal lockup for the header and landing contexts.
- Use simplified Otto for identity, avatars, app icons, favicons, or marks below 96px.
- Use expressive Otto for learning moments such as lessons, onboarding, and empty states; do not turn the mascot into decorative clutter.
- Keep clear space around the mark equal to Otto's eye width.
- Prefer navy on warm white or white on navy.
- Do not distort, rotate, outline, recolor individual arms, add gradients/drop shadows, or add extra Kubernetes/node/cube/wheel symbols to the logo.
- Do not use the fully equipped mascot as a tiny favicon.

Implementation approach:

1. Inventory existing variables in `styles/tokens.css` and map the brand palette into semantic tokens rather than scattering raw hex values.
2. Update source CSS and `templates/layouts/base.html`; never hand-edit generated files under `site/`.
3. Copy only the production assets the site actually uses into a stable location under `static/`, preferring the supplied SVGs for scalable interface use and the supplied favicon/social PNGs where appropriate. Leave the original brand-pack folder intact.
4. Add an accessible brand mark to the header/landing experience, with correct alternative text or an accessible name and decorative treatment where repeated.
5. Add the supplied favicon/app/social metadata assets where the static architecture supports them.
6. Use Otto purposefully in Start Here, learning guidance, progress/evidence moments, or empty states. It should support comprehension and tone, not compete with diagrams or technical content.
7. Preserve the meaning and contrast of warning, danger, success, code, focus, links, and status states. Brand colors alone must not be the only signal.
8. Verify WCAG 2.2 AA contrast, keyboard focus, narrow/mobile layout, no-JavaScript reading, print CSS, offline behavior, and image sizing. Do not let the new logo make the header oversized or destabilize navigation.
9. Update `ATTRIBUTION.md` / `THIRD_PARTY_CONTENT.md` for any font or asset licensing decisions, and document the brand implementation where maintainers will find it.

Brand implementation is a real integration task, not a superficial logo swap. The result should feel like one coherent learning product across the home page, navigation, module/lesson/lab pages, diagrams, code blocks, callouts, completion gates, evidence pages, mobile, and print.

## Product and authoring constraints

- Static multi-page HTML, modern CSS, minimal vanilla JavaScript, and local SVG/assets.
- No framework, SPA, hydration, CDN, analytics, account system, or hosted search.
- Core reading, diagrams, navigation, and search assets remain offline-capable.
- The curriculum remains readable and navigable without JavaScript.
- Never edit `site/` by hand. It is committed generated output.
- Preserve original explanations and diagrams; use primary/upstream references for technical traceability.
- Explain why before piling on commands.
- Commands need context, safety, expected state, failure signals, investigation, recovery, cleanup, and verification.
- Keep evidence and redaction guidance suitable for a public portfolio.
- Keep content statuses honest: `implemented` means the required content exists; `validated` requires documented human execution/review evidence.

## Required verification and handback

Run the normal project sequence after coherent source changes:

```bash
make validate
make build
make test
```

Review the generated diff, not only exit codes. Serve `site/` locally and visually inspect representative home, phase, module, lesson, lab, troubleshooting, evidence, interview, vocabulary, and search pages at desktop and mobile widths. Also test keyboard navigation, visible focus, no-JavaScript reading, print preview, favicon/logo rendering, and local-asset/offline behavior.

At handback, report:

- exactly which curriculum records and brand surfaces were completed;
- test/build/link results and generated page/stable-ID counts;
- which labs were actually executed, in what environment, and which remain unexecuted;
- any technical claims or visual/accessibility items still needing human review;
- any font licensing or fallback decision;
- all remaining gaps through Phase 4;
- the final `git status` and commits created, without pushing unless explicitly authorized.

