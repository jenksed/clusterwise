# Content contracts

Status: accepted for implementation  
Machine contract: [`schemas/content.schema.json`](../../schemas/content.schema.json)  
Contract version: 1

The JSON Schema file is normative for document shape, types, required fields, enumerations, stable-ID patterns, and allowed semantic blocks. The cross-document rules in this document are normative where JSON Schema cannot express curriculum order, reference existence, safety relationships, or review policy.

Complete schema-valid examples are stored under [`schemas/examples/`](../../schemas/examples/). They are content-model examples, not published or technically validated learning material.

## Shared record contract

Every record contains:

| Field | Meaning |
|---|---|
| `schema_version` | Integer migration boundary; currently `1`. |
| `kind` | One of the ten resource families. |
| `id` | Immutable, globally unique, kind-prefixed stable ID. |
| `title`, `slug`, `summary` | Human label, stable route segment, and discovery text. |
| `status` | `proposed`, `accepted`, `drafting`, `implemented`, or `validated`. |
| `source_ids` | Stable source records supporting claims or provenance. |
| `attribution_status` | Originality/attribution review state. |
| `review` | Dated technical review owner, tested environments, and Kubernetes version scope. |

IDs are never reused. Slugs may change only with a generated redirect and link review. A content record may move status forward only when the previous gate's evidence exists; `validated` is a release claim, not an author preference.

## Phase contract

The phase record adds ordered journey position, learner outcomes, module IDs, a phase completion gate, and learner-facing semantic blocks. Every module ID must exist and point back to the phase. Phase order is unique. Example: [`phase.json`](../../schemas/examples/phase.json).

## Module contract

The module record carries every curriculum review field: phase/order, effort, prerequisite lessons/capabilities, outcomes, introduced/reinforced concepts and vocabulary, contrast pairs, misconception, visual requirement, guided/failure/communication exercises, interview and production connections, evidence IDs, completion gate, safety notes, lessons, labs, and page blocks.

Every exercise references at least one outcome ID from the coverage registry. Introduced vocabulary must identify a first-introduction lesson; reinforced vocabulary must already be introduced in curriculum order. Example: [`module.json`](../../schemas/examples/module.json).

## Lesson contract

The lesson record implements the full lesson contract:

- identity, phase, module, type, difficulty, effort, status;
- prerequisite lessons and prerequisite capabilities;
- learning outcomes and introduced/reinforced concepts;
- introduced/reinforced vocabulary and contrast pairs;
- misconception, required visual, and required patterns;
- guided activity, external lab references, and failure exercise;
- communication, interview, production, and evidence connections;
- completion gate, cleanup requirement, safety classification;
- source, attribution, review, tested environment, and Kubernetes relevance;
- related-resource links and semantic blocks.

The build does not mechanically render one section per metadata field. Metadata governs completeness; the block sequence governs learner-facing composition. A complete concept lesson must include orientation, outcomes, a mental model, prediction, visual, activity/inspection, evidence reasoning, misconception correction, precise language, production translation, interview practice, proof, and completion gate across metadata and blocks. Example: [`lesson.json`](../../schemas/examples/lesson.json).

## Lab contract

The lab record defines type, objective, environment, architectures, operating systems, Kubernetes assumptions, tools, resources, prerequisites, time, difficulty, scenario, initial/end state, concepts, vocabulary, credential/cost/destructive risks, checkpoints, failure signals, investigation guidance, evidence, completion, cleanup/reset, redaction, production/interview connections, related resources, and blocks.

Every significant command uses a `command` block with:

```text
machine, user, directory, purpose,
changes_state, safe_to_rerun,
risk, recovery, verification (when relevant)
```

Rules beyond shape:

- `changes_state: true` requires `risk`, `recovery`, and `verification`.
- `safe_to_rerun: false` requires an explicit recovery path.
- destructive commands require a nearby danger warning, narrowed scope, recovery, and verification.
- every lab has non-empty cleanup, reset, evidence, and completion criteria.
- blind incidents expose symptoms and staged investigation prompts before remediation.
- commands are never grouped when the group hides meaningful state changes.

Example: [`lab.json`](../../schemas/examples/lab.json).

## Vocabulary contract

Vocabulary records include plain and technical definitions, correct use, misuse, related and contrast terms, first introduction, reinforcement locations, troubleshooting/incident/support/interview use, production relevance, optional pronunciation/acronym, scope limitations, and explicit progression stages.

Validation rejects missing definitions, unknown locations, self-references, use before introduction, no reinforcement, and an important contrast that is declared but never tested. Example: [`vocabulary.json`](../../schemas/examples/vocabulary.json).

## Troubleshooting scenario contract

A scenario records phase/module, symptoms, scope and impact questions, evidence, hypotheses, safe tests, mitigations, remediation, verification, communication prompt, related resources, and page blocks.

The author must separate observation, suggestion, hypothesis, mitigation, remediation, and verification. A scenario cannot call an unverified hypothesis a root cause. Example: [`troubleshooting.json`](../../schemas/examples/troubleshooting.json).

## Interview exercise contract

An interview record contains the main question, follow-ups, capabilities evaluated, criteria, strong-answer shape, warning signs, practice method, related resources, and blocks. It offers evaluation criteria rather than a memorization script. Example: [`interview.json`](../../schemas/examples/interview.json).

## Evidence artifact contract

An evidence record identifies capabilities proven, artifact format, capture steps, required elements, redactions, credibility checks, portfolio/interview use, completion criteria, related resources, and blocks. Every evidence artifact must state what would make it credible and what must never be published. Example: [`evidence.json`](../../schemas/examples/evidence.json).

## KTH compatibility record contract

A KTH record includes immutable upstream repository/document/revision, compatibility date, architectures and operating systems tested, deviations, attribution boundary, preparation, checkpoints, failure signals, production translation, related resources, and original companion blocks.

Publication rejects placeholder revisions, untested claims phrased as tested, missing attribution boundaries, or copied upstream procedure presented as Clusterwise work. Example: [`kth.json`](../../schemas/examples/kth.json).

## Source record contract

A source record identifies source type, publisher, URL when applicable, immutable revision or retrieval identity, license, allowed/actual usage, access date, and version sensitivity. Original supplied contracts use an empty URL and a repository-preserved copy. Primary technical claims prefer official Kubernetes documentation or upstream project material. Example: [`source.json`](../../schemas/examples/source.json).

## Semantic block contract

The authoring vocabulary is deliberately finite:

| Block family | Allowed types | Required meaning |
|---|---|---|
| Exposition | `prose`, `note`, `under_the_hood`, `memory_hook`, `production_reality`, `retrieval_check` | Titled paragraphs; analogies include a precise model in the prose. |
| Structure | `heading`, `list` | Valid heading level/anchor or ordered/unordered items. |
| Retrieval | `brain_check` | Prompt, accessible answer, and reasoning. |
| Correction | `wrong_turn`, `say_it_precisely`, `contrast_desk` | Plausibility, correct portion, correction, consequence, or explicit contrast. |
| Relationship | `component_conversation` | Conceptual notice, dialogue, and precise model. |
| Practice | `break_room`, `evidence_desk`, `incident_desk`, `interview_loop`, `prove_it`, `completion_gate` | A bounded prompt and observable learner action. |
| Safety | `warning` | Severity, visible label, and scoped message. |
| System evidence | `command`, `output`, `diagram` | Full execution context, output variability, or text alternative/long description. |

Unknown types fail closed. Content cannot include arbitrary HTML, script, style, event attributes, iframe, remote image, or remote font records.

## Curriculum relationship rules

1. All references resolve to a globally unique ID of the expected kind.
2. Phase, module, and lesson ordering is deterministic.
3. Lesson prerequisite edges are acyclic.
4. Every slice lesson and lab is reachable from a phase and module.
5. Every outcome maps to an activity and at least one evidence or completion observation.
6. Every important concept has declared learning-cycle coverage; the foundation concept covers Encounter through Prove and names its future Revisit.
7. Vocabulary appears no earlier than its first introduction and is reinforced in a later page or lab.
8. Every related relationship is either symmetric or explicitly typed as directional by the generator.
9. A page references no unpublished required resource in a stable release.
10. Version-sensitive content has a dated review, explicit relevance, primary source, and tested-environment statement.

## Schema evolution

Schema changes require:

1. an ADR or focused decision update;
2. a new integer schema version when instances become incompatible;
3. a deterministic migration script;
4. updated examples and negative fixtures;
5. regenerated committed output;
6. authoring-guide and release-note updates.

The generator may read the current schema version only. It must report an actionable migration error for older or newer records rather than guessing.
