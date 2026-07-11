# Complete apprenticeship handback

Date: 2026-07-10

## Outcome

The canonical Clusterwise apprenticeship publishes all 15 required sequences. Every required-path unit is classified **Keep**; the generated audit contains no required-path Rebuild, Expand, or Tighten decisions. Configuration and storage, security and access, observability and incident method, controlled production change, and an integrated Field Notes incident now finish the path with dedicated evidence gates.

Curriculum implementation, deterministic output, live Kubernetes validation, browser inspection, and tests are complete in the available environments. The release gate passed after the substantive corrections; a final archive refresh after a metadata-only lifecycle correction was blocked when the approval allowance was exhausted again. One required Linux/systemd lab remains honestly below lab-validated because the macOS authoring host uses launchd and does not provide systemd-run, systemctl, journalctl, or Linux ss. No macOS substitute can prove that exact service-manager path.

## Audit movement

| Measure | Baseline | Final |
| --- | ---: | ---: |
| Required-path Rebuild | 20 | 0 |
| Required-path Expand | 16 | 0 |
| Structural warnings | 67 | 0 |

The final audit is 99 Keep, 32 Tighten, 3 Move, and 2 Make optional. All 81 required-path records are Keep. Remaining Tighten, Move, and Make optional decisions belong to support, module, or optional material and do not interrupt the required route.

## Final path

Sequences 1–10 retain and tighten the systems-to-Kubernetes progression. Sequences 11–15 are available and required:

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
- Added validation and regression tests for all 15 sequences, final evidence gates, image loading, operations overlays, security contracts, and deterministic output.
- Reduced required-page component density to the documented prediction, evidence, failure, and gate budgets without removing the causal teaching flow.
- Regenerated the committed site, search index, lifecycle snapshot, audit, and release archive.

## Live execution evidence

The disposable `kind-clusterwise-controllers` cluster ran Kubernetes v1.32.2, containerd 2.0.3, and Kind v0.32.0 on Podman 6.0.1/macOS arm64. The advanced operations labs proved:

- ConfigMap state remains process-captured until restart, while a PVC-backed task survived a Pod UID replacement.
- The workload identity could get only the named ConfigMap, could not list ConfigMaps or get the Secret, and ran as uid 10001 with RuntimeDefault seccomp, privilege escalation disabled, and all capabilities dropped.
- A dependency-outage candidate remained Running but Ready false; health returned 200, dependency readiness returned 503 with bounded JSON, EndpointSlice reported ready=false, and source restoration recovered eligibility plus HTTP 200.
- Release 2 converged to a new ReplicaSet while the PVC stayed Bound, the endpoint remained eligible, and the application reported release 2.0.
- The capstone kept FQDN resolution, Pod-direct HTTP, Pod readiness, storage, and RBAC healthy while Service targetPort 18799 failed; source repair restored targetPort 18765 and the Service request.

Foundation and transfer validation also covered kubectl context/scope, Pod spec versus status, selector scope, scheduling assignment, image startup failure, resource and selector scheduling failures, DNS scope, Service/EndpointSlice isolation, NodePort behavior, controller ownership, readiness stall, unavailable images, controlled recovery, and cleanup.

The local TLS lab fetched and inspected the current kubernetes.io certificate, then used `x509 -checkhost` to produce an explicit hostname mismatch. The Docker lab ran nginx 1.27-alpine on Docker Desktop 28.2.2, verified HTTP 200, inspected daemon-host processes with `docker top`, documented the macOS VM PID boundary, and cleaned up.

## Defects found through execution

Execution exposed and corrected these real defects:

1. Shared Kubernetes scripts resolved the repository root instead of `lab-system`.
2. Podman normalized the local image name to the `localhost/` namespace.
3. Kind could not read the Podman image store directly; image loading now uses a Docker archive.
4. Server dry-run could not validate a multi-document Namespace-plus-resource file before the namespace existed; those labs use client dry-run.
5. BusyBox `nslookup` did not reliably demonstrate resolver search expansion; application requests and explicit FQDN lookups now prove separate claims.
6. The observability outage retained an old ready Pod and Deployment-targeted exec selected it; the failure now uses a labeled Recreate candidate and candidate-specific evidence commands.
7. The capstone short-name lookup returned noisy search-suffix failures and its source grep matched ServiceAccount; it now uses an explicit Service FQDN and exact Service-document extraction.
8. The current kubernetes.io certificate includes both apex and `www`, invalidating the old mismatch example; `x509 -checkhost` now creates the intended controlled mismatch.
9. Docker Desktop PIDs belong to its Linux VM, so macOS `ps` cannot observe them; the lab now uses `docker top` and states the daemon-host boundary accurately.

## Verification

| Check | Result |
| --- | --- |
| Learning audit generation | Pass; artifacts current. |
| `make validate` | Pass; 136 documents, 428 stable IDs, zero warnings. |
| `make build` | Pass; deterministic site regenerated. |
| Generated-output check | Pass; committed `site/` equals a fresh build. |
| Full `make test` | Pass; 48/48, including loopback HTTP behavior. The final metadata-only lifecycle correction then passed the 46-test non-loopback suite. |
| Browser visual inspection | Pass at 1280×720 and 390×844; 15 sequences rendered, no page-level horizontal overflow, capstone and evidence routes retained one H1 and one dominant continuation. |
| `make release` | Pass after the substantive execution-driven corrections; archive size 1,202,258 bytes. Refresh after the final optional-lifecycle wording change was rejected when approval usage was exhausted again. |
| Disposable cleanup | Pass; all task-created namespaces and the Docker practice container were absent. |

## Lifecycle and honest boundary

Lifecycle totals are 107 editorially reviewed, 23 lab validated, 3 technically reviewed, and 3 draft. Nothing is learner tested or stable.

The technically reviewed set contains the required Debian/systemd service-manager lab, the optional unexecuted workload-pattern lab, and one pinned optional Hard Way companion. The systemd lab has an exact platform blocker on macOS; it must be executed on its named Debian 12/systemd environment before lab validation. This is validation work, not missing curriculum authoring.

No further required curriculum authoring is identified by the audit. The remaining closeout is a release-archive refresh when approval capacity returns. The remaining maturity steps are Debian/systemd execution, a second supported Kubernetes architecture, keyboard and assistive-technology user review, and target-learner observation before promoting content to learner-tested or stable.
