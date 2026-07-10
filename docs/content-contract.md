# Content contract

The normative machine contract is `schemas/content.schema.json`; exact fields, cross-document rules, and complete examples are documented in [Foundation Deliverable 4](foundation/04-content-contracts.md).

`scripts/validate.py` enforces the supported schema subset plus stable IDs, references, prerequisite cycles, learning-cycle coverage, vocabulary order/reinforcement, command context, destructive safety, cleanup, completion gates, diagram alternatives, KTH revisions, placeholders, and required local assets.

Passing validation means the record is structurally reviewable. It does not prove technical truth, educational quality, live-environment compatibility, or accessibility conformance.
