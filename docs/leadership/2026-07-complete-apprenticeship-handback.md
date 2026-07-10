# Complete apprenticeship handback

Date: 2026-07-10

## Outcome

The canonical Clusterwise apprenticeship now publishes all 15 required sequences. Every required path unit is classified **Keep**; the generated audit contains no required-path Rebuild, Expand, or Tighten decisions. The path finishes with configuration and storage, security and access, observability and incident method, controlled production change, and an integrated Field Notes incident with a dedicated evidence gate.

The implementation is complete at the curriculum, source, rendering, deterministic-build, and structural-test boundaries. Full environment validation is not complete: the approval service reached its usage limit and rejected the remaining commands that require local socket binding or unsandboxed Podman/Kind access. Those labs remain technically reviewed rather than falsely marked lab validated.

## Audit movement

| Measure | Baseline | Final |
| --- | ---: | ---: |
| Required-path Rebuild | 20 | 0 |
| Required-path Expand | 16 | 0 |
| Structural warnings | 67 | 0 |

The complete final audit is 99 Keep, 32 Tighten, 3 Move, and 2 Make optional. All 81 required-path records are Keep. Remaining Tighten, Move, and Make optional decisions belong to support, module, or optional material and do not interrupt the required route.

## Final path

Sequences 1–10 retain and tighten the systems-to-Kubernetes progression. Sequences 11–15 are now available and required:

1. Manage configuration and storage.
2. Enforce identity and access boundaries.
3. Observe the distributed system and investigate incidents.
4. Operate controlled production change.
5. Resolve and defend an integrated Kubernetes incident.

Each sequence declares ordered required steps, cumulative capabilities, a recurring Field Notes checkpoint, an evidence boundary, and a final proof gate. Validation locks the advanced step order, published status, required assets, and evidence gates against regression.

## Implementation delivered

- Added 24 advanced lessons, labs, troubleshooting guides, and evidence records.
- Added reusable Field Notes operations Kustomizations for configuration, Secret delivery, persistent storage, ServiceAccount/RBAC, observability, release change, dependency failure, and an integrated Service-port failure.
- Extended the Field Notes status contract with environment, theme, release, and a non-secret credential-presence signal.
- Added current official Kubernetes source records for configuration, Secrets, persistent volumes, identity, RBAC, admission, observability, logging, node drain, and upgrades.
- Added validation and regression tests for all 15 published sequences, final evidence gates, local image loading, operations overlays, security contracts, and deterministic output.
- Reduced required-page component density to the documented prediction, evidence, failure, and gate budgets without removing the causal teaching flow.
- Regenerated the complete committed site and search index.

## Live execution evidence

The disposable `kind-clusterwise-controllers` cluster ran Kubernetes v1.32.2 on Podman 6.0.1/macOS arm64. Live work verified controller convergence, replacement ownership, readiness-stall behavior, endpoint eligibility, HTTP behavior, rollback/source recovery, unavailable-image transfer, scheduling assignment versus startup failure, selector/scope repair, resource-pressure scheduling evidence, and Service/EndpointSlice failure isolation.

Execution exposed and corrected five real defects: the shared lab directory path, Podman image-name normalization, Kind image transfer through a Podman archive, inappropriate server dry-run for Namespace-plus-resource manifests, and the DNS lab's assumption that BusyBox `nslookup` would demonstrate search-list expansion reliably.

The remaining exact learner-path executions are the corrected DNS rerun, the complete foundation and scheduling command transcripts, and the five new advanced Field Notes operations labs. Their sources, manifests, commands, failure arms, verification targets, safety notes, reset steps, and cleanup paths passed review and offline rendering, but their lifecycle stage remains technically reviewed.

## Verification

| Check | Result |
| --- | --- |
| Learning audit generation | Pass; artifacts current. |
| `make validate` | Pass; 136 documents, 428 stable IDs, zero warnings. |
| `make build` | Pass; deterministic site regenerated. |
| Generated-output check | Pass; committed `site/` equals a fresh build. |
| Non-loopback test suite | Pass; 46/46. |
| `git diff --check` | Pass. |
| Full `make test` | 46 assertions pass; two Field Notes HTTP tests cannot bind `127.0.0.1` in the sandbox. |
| Browser visual inspection | Blocked: `file://` is disallowed and the localhost server requires the same rejected socket-binding escalation. |
| Release gate | Not rerun because it invokes the same full suite and would stop on the two environment errors. |

## Exact external blocker

The approval service rejected required escalations with: `You've hit your usage limit ... try again at 8:18 PM.` The rejection explicitly prohibited workaround or indirect execution. This blocked the remaining Podman/Kind commands, the localhost visual-inspection server, the two socket-based application tests, and therefore the release wrapper. No representative output was relabeled as observed, no test was weakened, and no lab was advanced beyond its evidence.

## Lifecycle and remaining validation

Lifecycle totals are 107 editorially reviewed, 20 technically reviewed, 6 lab validated, and 3 draft. Nothing is learner tested or stable.

When approval capacity returns, the bounded closeout is:

1. Execute the remaining required labs in the named disposable cluster and revise only from observed differences.
2. Run the two local HTTP tests, full `make test`, and `make release` outside the socket-restricted sandbox.
3. Inspect the built path at desktop and mobile widths, then perform keyboard and assistive-technology review.
4. Conduct target-learner observation before promoting any unit to learner tested or stable.

No further required curriculum authoring is identified by the audit. Remaining work is validation evidence, not another broad content pass.
