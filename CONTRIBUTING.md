# Contributing to Clusterwise

Clusterwise contributions must improve a learner's ability to understand, observe, investigate, recover, communicate, or prove a capability. File volume is not progress by itself.

## Start here

1. Read `docs/curriculum-architecture.md`, `docs/editorial-standard.md`, and the source contracts summarized in `docs/foundation/`.
2. Read `docs/authoring-guide.md` and the relevant lesson or lab standard.
3. Choose one reviewable work packet or content resource.
4. Inspect current changes before editing; preserve unrelated work.
5. Change authoring source, not generated `site/` files.
6. Run validation, build, tests, and the relevant manual review.
7. Commit the regenerated `site/` with the source that produced it.

## Contributor commands

```bash
make setup       # confirm the contributor environment; installs nothing
make validate    # schema, references, safety, accessibility-oriented static checks
make build       # regenerate the complete site/ directory
make test        # standard-library automated tests and generated-output parity
make serve       # serve committed site/ at http://localhost:8080
make release     # validate, test, and produce a self-contained archive
```

Direct Python alternatives are documented in `docs/testing.md`.

## Content rules

- Keep required intent in structured metadata and semantic blocks.
- Use stable IDs; do not rename or reuse them casually.
- Introduce terms before use and reinforce them later in a practical context.
- Label illustrative output honestly. Never present invented output as an observation.
- Explain what evidence proves, suggests, and does not prove.
- Keep failure corrections behind investigation prompts and staged help.
- Record primary sources for version-sensitive or operationally significant claims.
- State tested and untested environments precisely.
- Do not copy upstream procedures or recognizable educational trade dress.

## Command safety

Every significant command declares machine, user, directory, purpose, whether it changes state, and whether it is safe to rerun. State-changing or destructive work also requires scoped risk, recovery, and verification. Labs require cleanup, reset, completion, and sensitive-information guidance.

Review commands as operational actions, not syntax examples.

## Review status

The legacy production field (`proposed` through `validated`) records whether source can be published by the generator. Educational readiness lives in `curriculum/lifecycle.json`: draft, technically reviewed, lab validated, editorially reviewed, learner tested, stable, or maintenance due. Only a maintainer may advance the lifecycle record, and an unexecuted lab cannot advance beyond technically reviewed. Stable requires recorded target-learner testing.

Automation proves contract compliance, not technical truth.

## Accessibility and generated output

Use native elements first. Essential content must work by keyboard, without JavaScript, at narrow widths, under reduced motion, and in print. Each diagram needs a title, description, visible caption, and adjacent long description.

After `make build`, inspect generated HTML and the `site/` diff. Generated files are reviewable artifacts, not disposable build noise.

## Pull-request scope

Keep architecture, design, content, dependency, and generated-wide refactors separate unless they are inseparable. Describe acceptance criteria, commands executed, manual checks, known limitations, and any content that remains untested.

By contributing, you agree that your contribution is licensed under the repository's MIT License and follows the content and attribution policies.
