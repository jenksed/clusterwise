# Visual language

Clusterwise uses the Clusterwise brand system: Deep Navy structure and text on Warm White, Cluster Blue actions and relationships, Spark Yellow discovery moments, Signal Aqua progress accents on dark surfaces, verified green, caution amber, failure/destructive red, evidence surfaces, and navy command blocks. The system is reading-first, not a dashboard.

The normative tokens, layouts, navigation, commands, labs, patterns, SVG grammar, responsive rules, accessibility, and print behavior are in [Foundation Deliverable 6](foundation/06-visual-system.md). The brand implementation below supersedes that deliverable's original warm-cream palette.

## Brand implementation (2026-07)

- **Source of truth**: `clusterwise_brand_pack/` at the repository root (preserved unmodified). Production copies of the assets the site actually uses live in `static/brand/`.
- **Semantic tokens**: `styles/tokens.css` maps the five brand colors onto semantic tokens (`--ink`, `--paper`, `--cluster-blue`, `--discovery`, `--progress`, plus state tokens). Components consume semantic names only; raw brand hex values appear nowhere else in CSS.
- **State semantics preserved**: success stays green, warnings stay amber, danger stays red. Spark Yellow carries discovery moments (memory hooks, blockquote accents); Signal Aqua carries progress/feedback accents and dark-surface focus (`--focus-on-dark`) and is never body-text-on-light (its text-capable family member is `--progress`, cyan-700).
- **Typography**: Space Grotesk (display/UI/body) and JetBrains Mono (commands, terminal, metadata) are bundled as latin-subset variable woff2 in `static/fonts/`, declared in `styles/fonts.css`, OFL 1.1, no CDN. Fallback stacks preserve the geometric character offline.
- **Otto usage**: simplified Otto is the header mark and favicon family; expressive Otto appears only at onboarding moments (home release card, Start Here orientation). Otto does not appear in technical diagrams or repeated page furniture.
- **Logo rules honored**: no distortion, rotation, outlines, shadows, recolored arms, gradients, or added Kubernetes symbols; navy on warm white or white on navy only.
- **Diagram palette**: every instructional SVG in `static/svg/` uses the brand-mapped palette (navy ink, Cluster Blue relationships, slate neutrals, state colors as above) applied 2026-07; new diagrams must use the same values.

Every new SVG requires a title, description, semantic labels, state words/shapes, a visible legend where conventions matter, and an adjacent HTML long description. Diagrams must remain understandable without motion and in print.
