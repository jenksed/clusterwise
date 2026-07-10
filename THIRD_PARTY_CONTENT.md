# Third-party content inventory

The distribution contains no copied third-party prose, diagrams, images, icon libraries, JavaScript libraries, CSS libraries, or executable dependencies. The only bundled third-party assets are two OFL-licensed font files inventoried below.

Learner pages contain optional links to primary Kubernetes documentation and the Kubernetes the Hard Way upstream repository. Those linked resources are not bundled, are not required to understand the Clusterwise explanation, and retain their respective ownership and licenses.

| Item | Bundled | Use | License/owner handling |
|---|---:|---|---|
| Kubernetes documentation | No | Technical verification and optional reference links | External source records name the page and review date. |
| Kubernetes the Hard Way | No | External canonical lab procedure linked by companion pages | Immutable revision and attribution boundary are recorded. |
| Space Grotesk (latin subset, variable woff2) | Yes — `static/fonts/space-grotesk-latin-var.woff2` | Display and UI typography | SIL Open Font License 1.1; © The Space Grotesk Project Authors (Florian Karsten). Declared in `styles/fonts.css`; recorded in `ATTRIBUTION.md`. |
| JetBrains Mono (latin subset, variable woff2) | Yes — `static/fonts/jetbrains-mono-latin-var.woff2` | Commands, terminal, and code typography | SIL Open Font License 1.1; © JetBrains. Declared in `styles/fonts.css`; recorded in `ATTRIBUTION.md`. |
| System UI/monospace fonts | No separate font files | Offline-safe fallback typography | Supplied by the learner's operating environment. |

If a future contribution includes or adapts third-party material, update this file, `ATTRIBUTION.md`, `curriculum/sources.json`, asset metadata, and the relevant content record before publication.
