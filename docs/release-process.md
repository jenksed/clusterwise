# Release process

1. Confirm every included record's review status and known limitations.
2. Run `make validate`, `make build`, and `make test`.
3. Inspect source and generated diffs; do not hand-edit `site/`.
4. Complete and record browser, accessibility-oriented, offline, and print review.
5. Run `make release`.
6. Inspect `release/clusterwise-<version>.zip`, verify `MANIFEST.sha256`, and serve the extracted `site/` offline.
7. Update the validation report and changelog/release notes before publishing.

The release script runs tests, performs a clean build, checks source/output parity and local links, copies license/attribution notices, normalizes ZIP timestamps, and writes SHA-256 hashes.

GitHub Pages publishes the committed `site/` artifact. It does not regenerate content, so the host and the learner clone use the same files.
