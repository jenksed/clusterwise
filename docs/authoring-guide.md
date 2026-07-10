# Authoring guide

Clusterwise source is structured JSON so intent, relationships, safety, and review state can be inspected without building the site.

## Add one resource

1. Choose the correct folder under `content/` and copy the matching schema-valid example from `schemas/examples/` as a structural reference.
2. Assign an immutable kind-prefixed ID and unique slug.
3. Connect the resource to phase/module/concept/vocabulary/coverage registries and, if it belongs in the required route, to exactly one sequence in `curriculum/path.json`.
4. Write complete, original learner material using only semantic block types in the content contract.
5. Record primary sources, version scope, review date, tested environments, and honest status.
6. Run `python3 scripts/generate_learning_audit.py`, review the generated disposition and lifecycle stage, then run `make validate`, `make build`, and `make test`.
7. Inspect the source diff and generated page at narrow/wide widths, by keyboard, without JavaScript, and in print.

## Writing rules

- Start from the learner outcome and misconception, not from commands.
- Ask for prediction before revealing an answer the learner can reason about.
- Label representative output; never fabricate observed evidence.
- Write what an observation proves, suggests, and does not prove.
- Introduce a term before using it as assumed language and reinforce it later.
- Keep analogies and component dialogue followed by the precise model.
- Preserve investigation difficulty while making scope, safety, and reset clear.
- Use original prose and diagrams. Link to upstream procedures rather than reproducing them.

Unknown blocks and raw HTML fail closed. See [content contracts](content-contract.md) and [instructional patterns](instructional-patterns.md).

Sequence order, capability prerequisites, proof, and continuation are not repeated inside page prose. Declare them in `curriculum/path.json` and `curriculum/capabilities.json`; the surrounding interface renders the useful local context. Follow the [four-callout budget and acceptance rules](editorial-standard.md).
