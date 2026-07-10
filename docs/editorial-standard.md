# Editorial, review, and source standard

This standard combines the component policy, educational lifecycle, acceptance rules, quality rubric, and source/version review boundary. It supplements the machine schema; passing automation does not establish educational quality.

## Visible component policy

A box is a behavioral signal. Use one only when the learner should stop, inspect differently, avoid risk, correct a plausible model, attempt transfer, or choose optional depth.

The preferred visible vocabulary is **Try this** for prediction and short practice, **Evidence** for output needing interpretation, **Caution** for real risk, **Common mistake** for plausible incomplete reasoning, **Optional depth** for collapsed advanced material, and **Check your model** for retrieval or transfer.

Existing semantic block names remain supported while content is migrated, but their visual treatment must converge on this vocabulary. Normal teaching belongs in headings, prose, lists, diagrams, tables, commands, and output—not another panel.

Budget:

- Most lessons use zero to four visible callouts.
- Do not place visible callouts back to back.
- Optional depth is collapsed.
- Main teaching must occupy more space than supplemental panels.
- Caution remains exceptional.
- A lesson over budget stays below editorially reviewed until the excess is justified or removed.

## Educational lifecycle

`curriculum/lifecycle.json` records one honest current stage per page:

1. **Draft** — content exists but has not passed full review.
2. **Technically reviewed** — claims, commands, and version boundaries were checked.
3. **Lab validated** — applicable procedures were executed end to end in a named supported environment.
4. **Editorially reviewed** — the learning arc, prose, examples, component use, accessibility, and continuation meet this standard.
5. **Learner tested** — a target learner attempted the sequence and confusion points and revisions were recorded.
6. **Stable** — all applicable prior stages passed and the maintenance boundary is current.
7. **Maintenance due** — a dependency, upstream version, lab result, or learner report requires revalidation.

An unexecuted lab cannot advance beyond technically reviewed. Generated content cannot be stable merely because schema validation passes. Stable is not a synonym for published.

## Editorial acceptance

Accept a sequence only when prior capabilities were taught or recoverable; every term has a concrete referent; every command answers a question and names context, state change, output, interpretation, variation, proof boundary, and cleanup; the failure lab hides its diagnosis and compares hypotheses; source correction, convergence, and user-path verification are distinct; retrieval changes conditions; evidence requires executed work; orientation and one continuation are present; effort is honest; the page works offline, by keyboard, and without JavaScript; and the prose sounds like a technical mentor rather than a reusable template.

Reject content that compresses untaught mechanisms, provides conclusions without evidence, uses commands as a recital, reveals a diagnosis, substitutes a checklist for troubleshooting, decorates pages with panels, or can teach another subject after changing a few nouns.

## Chapter quality rubric

Score 1–5 and provide one short piece of evidence for each category:

1. Human journey coherence
2. Prerequisite handling
3. Mental-model clarity
4. Technical correctness
5. Concrete examples
6. Learner participation
7. Command and output interpretation
8. Troubleshooting realism
9. Transfer to unfamiliar cases
10. Operational relevance
11. Naturalness of writing
12. Visual support
13. Assessment quality
14. Continuity with surrounding chapters
15. Resistance to generated sameness
16. Lab reliability
17. Accessibility
18. Offline usefulness
19. Source transparency
20. Resume and re-entry experience

No important category may score below 4 before stable. Scores do not replace learner testing. A maintainer may leave a technically accurate chapter below stable indefinitely rather than inflate a score.

## Source and version review

Research substantial sequences before rewriting. Prefer Kubernetes documentation and KEPs, Kubernetes source or controller documentation, Linux man pages and kernel documentation, OCI/runtime specifications, systemd documentation, IETF RFCs, and official upstream project documentation.

For each sequence, record the supported environment and Kubernetes minor range; separate stable concepts from version-sensitive behavior; resolve conflicting sources; record only sources that changed the teaching; execute commands when possible; and re-review on a new minor, deprecation, source revision, lab result, or learner report that could affect the claim.

The current Kubernetes documentation site lists v1.36 as current and v1.32–v1.35 as available older documentation; support status is narrower than documentation availability. Use the [official release page](https://kubernetes.io/releases/) for maintained release branches and the [supported documentation versions page](https://kubernetes.io/docs/home/supported-doc-versions/) only for documentation availability. TCP refusal and reset claims use [RFC 9293](https://www.rfc-editor.org/rfc/rfc9293.html). Local Python server behavior uses the [Python `http.server` command-line documentation](https://docs.python.org/3/library/http.server.html).
