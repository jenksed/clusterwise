# Attribution

Clusterwise learner prose, instructional patterns, page composition, CSS, JavaScript, diagrams, and build tooling in this repository are original project work unless a record says otherwise.

Technical facts are verified against primary or upstream sources recorded in `curriculum/sources.json`. A source reference supports traceability; it does not transfer ownership of Clusterwise's original explanation to the referenced publisher.

## External names and projects

- **Kubernetes** is an external open-source project of The Linux Foundation/CNCF ecosystem. Clusterwise is not affiliated with or endorsed by Kubernetes or the CNCF.
- **Kubernetes the Hard Way** is an external project maintained in its upstream repository. Clusterwise companion pages identify the exact upstream document and immutable revision reviewed.
- **Head First** and **O'Reilly** are external brands. Clusterwise does not use their names as product branding or copy their text, exercises, characters, diagrams, page designs, covers, or trade dress.
- **roadmap.sh** may inform private topic-coverage analysis only. Clusterwise does not copy its diagrams, wording, node descriptions, resource organization, page organization, or visual presentation.

## Assets

The instructional SVG diagrams and interface composition are original Clusterwise work under the repository license. No remote font, icon set, stock image, or third-party runtime asset is fetched at runtime.

- **Clusterwise brand identity** (Otto the octopus mascot, logo lockups, favicons, and social imagery) is project-owned brand material supplied in `clusterwise_brand_pack/` (preserved originals) with the production copies the site uses under `static/brand/`.
- **Space Grotesk** (© 2020 The Space Grotesk Project Authors, designed by Florian Karsten) is bundled as a latin-subset variable `woff2` under the SIL Open Font License 1.1. Source: https://github.com/floriankarsten/space-grotesk
- **JetBrains Mono** (© 2020 JetBrains) is bundled as a latin-subset variable `woff2` under the SIL Open Font License 1.1. Source: https://github.com/JetBrains/JetBrainsMono

Both font files live in `static/fonts/` and are served locally; the CSS in `styles/fonts.css` declares them with offline-safe system fallbacks and no CDN or runtime fetch.

See `THIRD_PARTY_CONTENT.md` for the distribution inventory and `docs/attribution-process.md` for review procedure.
