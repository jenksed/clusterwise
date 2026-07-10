# Ground-truth synthesis

Status: accepted foundation contract  
Sources: Clusterwise Engineering Foundation Prompt and Clusterwise Curriculum Plan  
Scope: technical foundation and one representative vertical slice

## Product objective

Clusterwise is an original, open-source Kubernetes apprenticeship delivered as a rich static website. It teaches from the machine upward and repeatedly asks a learner to understand, name, predict, observe, apply, break, investigate, recover, communicate, translate, prove, and revisit technical concepts.

The product succeeds when a learner can build and inspect a real external environment, diagnose it from evidence, explain findings precisely, and preserve sanitized proof of capability.

## Learner outcome

A completing learner can operate across Linux, networking, PKI, containers, Kubernetes, storage, security, observability, production operations, incident response, and professional communication. Evidence is practical: diagrams, investigation notes, runbooks, recovery records, design reviews, and interview-ready explanations—not page views or artificial points.

## Product boundaries

Clusterwise provides instruction, diagrams, commands with context, checkpoints, expected state, failure signals, investigation guidance, cleanup, vocabulary practice, communication work, and evidence prompts. Labs run in the learner's own terminal, VMs, clusters, or cloud environment.

Clusterwise does not execute commands, access credentials, provision clusters, grade work automatically, host accounts, provide an AI tutor, imitate Kubernetes the Hard Way, or behave as an LMS. Search and optional local progress are client-side enhancements; core learning remains usable without JavaScript.

## Curriculum scale

The source curriculum defines 13 phases (0–12), 78 module-level capability areas, a curriculum-wide professional-language track, 15 critical contrast pairs, 10 lab modes, and a capstone. The foundation deliberately implements one complete representative slice rather than expanding all modules.

The foundation slice is the Phase 2 scheduling responsibility flow: the scheduler selects a node, the API server records the assignment, the kubelet observes the assignment, and the container runtime creates the containers. It includes one concept lesson, guided inspection lab, failure lab, troubleshooting scenario, vocabulary, KTH companion, interview exercise, evidence artifact, and supporting indexes.

## Non-negotiable constraints

- Static, multi-page, semantic HTML; modern CSS; minimal vanilla JavaScript; local SVG and assets.
- No site or front-end framework, SPA, hydration, client-side rendering, CDN, remote font, hosted search, analytics, or required external API.
- Learners read the committed `site/` output with a browser and basic HTTP server; they do not build it.
- Contributors use a small Python standard-library generator with human-readable structured content.
- Generated output is committed and reproducible.
- Core content works offline and without JavaScript.
- Accessibility targets WCAG 2.2 AA where practical and includes print, keyboard, zoom, reduced-motion, alternatives, and native semantics.
- Commands carry machine, user, directory, purpose, state-change, rerun, risk, recovery, and verification context as applicable.
- Technical, version, source, testing, KTH compatibility, attribution, and review status remain explicit.
- One content-complete slice precedes broad curriculum generation.

## Major risks

### Technical

- A home-grown generator could become an undocumented framework. It is constrained to loading JSON, validating references, rendering known semantic blocks, and copying local assets.
- A schema can create false confidence. Automated checks verify structure and relationships, while technical correctness remains a dated human-review field.
- Offline search can become heavy as the curriculum grows. The first release uses a compact generated JSON index and must be re-evaluated against measured size and search latency.
- Committed generated output can drift from source. Reproducibility tests compare a clean build to `site/`.
- Browser behavior, print pagination, and accessibility cannot be proven by static checks alone. Representative manual review is a release gate.

### Instructional

- Repeated patterns may feel mechanical. The contract requires completeness, but authors choose only patterns that serve the topic and vary composition.
- Helpful failure labs may disclose the solution too early. Failure content separates scenario, evidence prompts, staged hints, recovery, and debrief.
- Analogies and component dialogue may be mistaken for literal mechanics. Each is labeled as a learning device and followed by the precise model.
- Vocabulary could become glossary memorization. Terms are introduced, reinforced, contrasted, and used in evidence, incident, support, and interview contexts.
- The representative scheduler slice is later than the curriculum's recommended first-review boundary. It proves the engineering system; the first expansion returns to Linux, networking, PKI, UTM, and KTH readiness.

### Legal and attribution

- Kubernetes the Hard Way is upstream material. Clusterwise links and records reviewed upstream revision, writes original companion explanations, and distinguishes the two boundaries.
- Head First and roadmap.sh may inform principles or coverage analysis only. No wording, diagrams, characters, organization, branding, trade dress, or exercises are copied.
- Included assets require provenance and licensing records. No asset enters `site/` without an attribution or an explicit original-work record.
- Version-sensitive technical claims require primary sources and review dates.

## Initial assumptions

1. Python 3.11 or newer is available to contributors; learners only require a browser and simple HTTP server.
2. Repository-authored JSON is trusted input, but all text is HTML-escaped and raw HTML is not an authoring feature.
3. The initial Kubernetes lab targets a local cluster with `kubectl` and at least one schedulable node; exact tested versions are recorded in content.
4. GitHub Pages publishes the committed `site/` directory through a small workflow or branch configuration; the site contains no host-specific routing.
5. Optional progress uses `localStorage`, is opt-in per lesson, and never defines completion without learner confirmation.
6. The curriculum overview's recommended first boundary is an expansion priority, not a requirement to replace the engineering prompt's named foundation slice.
7. No remote content is required for comprehension; external links are references and lab dependencies only.

## Requirement-to-deliverable traceability

| Requirement | Planned source | Published or verification evidence |
|---|---|---|
| Static, framework-free multi-page site | Architecture proposal; decision register; `scripts/build.py` | Committed `site/`; dependency review |
| Human- and LLM-reviewable content | Content contracts; JSON schemas; authoring guide | Representative source documents; validation fixtures |
| Full learning cycle | Curriculum coverage records; lesson/lab metadata | Lesson, guided lab, failure lab, communication and evidence pages |
| Curriculum discoverability | Curriculum, phase, module, concept, prerequisite metadata | Overview and index pages; breadcrumbs; previous/next/related links |
| Professional vocabulary track | Vocabulary schema and curriculum registry | Vocabulary index/entry; introduction and reinforcement checks |
| Safe external labs | Lab contract; command schema; safety classifications | Context-rich commands, cleanup/reset, safety validation |
| Visual instruction | Visual system and SVG language | Accessible architecture diagram with description and print fallback |
| Offline search | Search decision and generated index | Local search page and script; offline/search tests |
| Optional progress | Progress decision and completion-gate metadata | Local-only control; printable checklist; no-JS fallback |
| Accessibility and responsive behavior | Visual system; accessibility guide | Static checks plus keyboard, mobile, reduced-motion, print review |
| Original content and attribution | Content policy; source and KTH contracts | Attribution registers; compatibility notice; source metadata checks |
| KTH companion boundaries | KTH compatibility schema | Companion page naming upstream document/revision and deviations |
| Reproducible generated output | Build architecture; generated-output decision | Build tests and committed `site/` comparison |
| Contributor experience | Work packets; README; authoring/testing/release guides | `make validate`, `make build`, `make test`, `make serve`, `make release` |
| Honest completion | Completion gates and validation strategy | Validation report with results, limitations, and open risks |

## Recorded source tension

The curriculum overview recommends a first review boundary centered on teaching method, Linux services, networking, PKI, UTM, KTH jumpbox, a blind failure, communication, and portfolio evidence. The engineering contract names the scheduling responsibility flow as the preferred implementation slice.

Resolution: implement the scheduling flow because it exercises the required page types, semantic patterns, Kubernetes relationships, and failure reasoning in a compact dependency chain. Do not treat it as a curriculum-sequence change. Publish it under Phase 2 with explicit prerequisites and make the curriculum-recommended Phase 0/1/7 boundary the first expansion. This preserves both intent with no subject deletion or reordering.
