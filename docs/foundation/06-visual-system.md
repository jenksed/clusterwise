# Visual system

Status: accepted for implementation  
Working name: **Field Notes for Systems Thinking**

Clusterwise should feel like a calm engineer's field notebook: warm paper, precise diagrams, strong evidence labels, dark but readable command surfaces, and restrained moments of visual play. The interface is a book-like learning environment, not a dashboard.

## Direction

The system balances three voices:

1. **Study:** warm, generous, low-glare surfaces for long reading.
2. **Evidence:** crisp labels, monospace data, explicit state, and bounded claims.
3. **Action:** unmistakable safety, context, verification, and completion cues.

Kubernetes blue is a relationship accent, not a background identity. Green means verified success only. Amber signals caution or incomplete confidence. Red is reserved for real failure and destructive scope.

## Tokens

Tokens use CSS custom properties and semantic names. Components never choose raw colors directly.

### Color

| Token | Foundation value | Use |
|---|---|---|
| `--paper` | `#f7f3e8` | Page background |
| `--surface` | `#fffdf7` | Primary reading surface |
| `--surface-raised` | `#ffffff` | Evidence and instructional surfaces |
| `--ink` | `#20251f` | Main text |
| `--ink-muted` | `#596158` | Secondary text |
| `--line` | `#c9c8bb` | Neutral boundaries |
| `--line-strong` | `#767c73` | High-definition structure |
| `--cluster-blue` | `#326b9b` | Links, flow, selected navigation |
| `--cluster-blue-soft` | `#dceaf5` | Prediction and relationship tint |
| `--verified` | `#26734d` | Confirmed success |
| `--verified-soft` | `#dcefe4` | Success tint |
| `--caution` | `#8a5b00` | Warning and uncertainty |
| `--caution-soft` | `#fff0c9` | Caution tint |
| `--danger` | `#a53232` | Destructive/failure state |
| `--danger-soft` | `#f8dfdc` | Failure tint |
| `--terminal` | `#17201c` | Command/output background |
| `--terminal-ink` | `#eef6ee` | Command text |
| `--focus` | `#8b36c7` | Visible keyboard focus ring |

All foreground/background pairs are measured against WCAG AA targets. Muted text is not used for essential labels smaller than normal body size. High-contrast and forced-colors modes keep native boundaries and system colors.

### Typography

- UI and prose: `ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif`.
- Code and machine evidence: `ui-monospace, "SFMono-Regular", Consolas, "Liberation Mono", monospace`.
- No remote or bundled font in the foundation; this reduces licensing, size, and rendering variability.
- Body size uses `clamp(1rem, 0.97rem + 0.18vw, 1.125rem)` with 1.65 line-height.
- Prose measure is `68ch`; command/evidence regions may extend to `88ch`.
- Heading scale is restrained: H1 2.25–3.4rem, H2 1.55–2rem, H3 1.2–1.4rem.
- Labels are 0.78–0.85rem, semibold, and letter-spaced only at short lengths.

### Spacing

An eight-step fluid scale controls rhythm:

```css
--space-1: .25rem;
--space-2: .5rem;
--space-3: .75rem;
--space-4: 1rem;
--space-5: 1.5rem;
--space-6: 2rem;
--space-7: 3rem;
--space-8: clamp(4rem, 8vw, 7rem);
```

Dense metadata may use steps 1–3. Prose uses 4–6. Page sections use 6–8. Components do not add arbitrary one-off margins.

### Shape, line, shadow, motion, and layers

- Radius: 4px for evidence, 10px for instructional surfaces, pill shapes only for short status labels.
- Border: 1px neutral, 2px semantic, 4px leading rail for warnings/pattern identity.
- Shadow: one restrained raised shadow, never required to identify a boundary; removed in print.
- Motion: 140ms for control feedback, 320ms for optional flow clarification. No continuous decorative motion.
- Reduced motion: transitions become effectively instant and all path animations stop.
- Z-index: base `0`, sticky header `20`, narrow navigation `30`, focus/skip link `50`. No arbitrary escalation.
- Minimum target: 44 by 44 CSS pixels for primary interactive controls where practical.

## Layout system

### Site shell

The shell contains a visible-on-focus skip link, compact brand/mission, primary navigation, breadcrumb trail, main landmark, and project footer. The header is sticky only when it does not consume excessive vertical space; it becomes static in print.

Wide lesson and lab pages use a three-part grid:

```text
┌─────────────────────────────────────────────────────────┐
│ Header and primary navigation                           │
├──────────────┬─────────────────────────────┬────────────┤
│ Local trail  │ Main reading column         │ On page    │
│ / module     │ max 68ch prose              │ contents   │
│ context      │ wider evidence when needed  │            │
└──────────────┴─────────────────────────────┴────────────┘
```

The left rail is informational, not required navigation. At medium widths the left rail folds into the introduction and the table of contents remains. At narrow widths both become normal document sections.

### Page families

- **Home:** clear promise, “start here,” learning cycle, current slice, offline instructions, and curriculum scale without marketing theatrics.
- **Curriculum/phase/module:** journey context, outcomes, gates, dependency relationships, and ordered resource list.
- **Lesson:** reading-first composition with a quiet metadata header and varied instructional rhythm.
- **Lab:** persistent context banner, environment/safety sheet, numbered procedure, evidence/checkpoints, cleanup/reset.
- **Vocabulary:** definition-first page, usage/misuse contrast, curriculum appearances, and context practice.
- **Index:** search/filter enhancement over complete semantic lists grouped by phase/type.
- **Diagram:** figure, legend, adjacent long description, and related concept links.
- **Print:** single-column, black/neutral text, visible URLs, expanded essential disclosures.

## Navigation

Primary navigation exposes Curriculum, Lessons, Labs, Vocabulary, Troubleshooting, Hard Way, Interviews, Portfolio, and Search. On narrow screens, a native button controls a menu; without JavaScript, the links remain visible in document flow.

Every content page has:

- breadcrumbs inside a `nav` labeled “Breadcrumb”;
- an on-page table of contents when three or more H2 sections exist;
- previous/next links labeled with relationship and title;
- related resource lists grouped by kind;
- “introduced here,” “reinforced here,” “appears in KTH,” and “production relevance” relationships where data exists.

The current link uses text/underline plus `aria-current="page"`; color alone never identifies it.

## Command and output blocks

A command is an operational object, not a fake terminal decoration.

The visible order is:

1. Command title and optional copy control.
2. Context grid: machine, user, directory, purpose.
3. State grid: changes state, safe to rerun, risk.
4. Command text.
5. Explanation and expected state.
6. Recovery and verification when relevant.

Read-only context uses neutral/blue labels. State-changing commands have amber borders. Destructive commands use a danger label and never collapse warning, recovery, or verification.

Copy feedback enters an `aria-live="polite"` status. The command remains selectable and readable when JavaScript or clipboard access is unavailable. Horizontal scrolling is confined to the `<pre>` region.

Output blocks use a different label and slightly softer terminal surface. Every sample output states that names, timestamps, hashes, ordering, and formatting may vary. Invented illustrative output is labeled “representative shape,” never “observed output.”

## Lab page system

Labs announce guidance level at the title: Guided, Assisted Investigation, Blind Incident, Recovery, or Design. The label and opening copy explain how much help is intentionally available.

Before the first command, the page shows:

- environment and supported/tested scope;
- time and difficulty;
- tools/resources/prerequisites;
- initial and desired end state;
- credential, cost, and destructive risks;
- current-context confirmation;
- reset and cleanup summary.

Steps are ordered sections, not one enormous command transcript. Each checkpoint has an observable state and “what this proves / does not prove.” Failure labs visually separate scenario, evidence, hints, correction, verification, and debrief so the answer is not adjacent to the first symptom.

## Instructional surfaces

Patterns share a small visual grammar rather than a grid of generic cards:

- a top label answers “what kind of thinking happens here?”;
- a leading rail or line style communicates category;
- internal typography and semantic elements communicate the task;
- icons, when used, are original simple SVG marks and decorative only when the text label exists;
- patterns can interrupt the prose width when evidence needs space, but never create a dashboard mosaic.

Prediction is blue, misconception correction is amber, evidence is neutral/charcoal, verified completion is green, destructive failure is red, and production boundary is violet-gray. These colors never replace labels.

## SVG language

### Primitives

| Concept | Shape and label rule |
|---|---|
| Physical machine | Wide rectangle, double baseline, “machine” subtitle |
| Virtual machine | Rectangle inside a dotted host boundary |
| Kubernetes node | Rounded rectangle with top node bar |
| Control-plane node | Node with small compass marker and explicit label |
| Worker node | Node with workbench marker and explicit label |
| Pod | Rounded capsule containing one or more container shapes |
| Container | Small solid-outline rectangle inside a Pod |
| Process | Circle with PID-style notch; always text-labeled |
| systemd service | Process circle inside a service badge |
| API object | Paper shape with folded corner |
| API server | Gate shape labeled API server |
| Controller | Circular-arrow ring |
| Scheduler | Route-selection fork |
| Kubelet | Node-local eye-and-wrench abstract mark |
| Runtime | Nested container crank mark |
| Certificate/key | Certificate page / key silhouette with text identity |
| User/workload identity | Person / hexagonal principal badge |
| Endpoint | Filled dot with host:port or service label |
| Route/network path | Directed line with hop labels |
| DNS lookup | Question path and answer return path |
| Volume | Short cylinder with mount line |
| External system | Square outside the system boundary |
| Managed boundary | Wide dashed enclosure with owner label |
| Learner action | Hand cursor marker with numbered action |
| Failure boundary | Red dashed enclosure plus “failed” text |

### Lines and arrows

- Solid arrow: direct request, control message, or data path explicitly labeled.
- Dashed arrow: observation, watch, eventual reaction, or conceptual association.
- Double line: trust or managed-service boundary.
- Dot-ended line: metadata/reference relationship, not flow.
- Arrow labels use verbs: “records assignment,” “observes assigned Pod,” “requests container creation.”
- Direction never relies on animation; arrowheads and labels remain static.

### State

- Healthy: check shape plus “healthy.”
- Failed: cross shape plus “failed.”
- Degraded: split amber marker plus “degraded.”
- Unknown: question marker plus “unknown.”
- Desired state: blue dashed outline and label.
- Observed state: charcoal solid outline and label.

No state is color-only. Semantic diagrams use a legend. Spacing is based on an 8-unit grid, connectors do not pass through labels, and crossing lines use bridge marks only when unavoidable.

### Accessible figure contract

Each SVG includes `role="img"`, `<title>`, and `<desc>`. The HTML `<figure>` repeats a concise caption and supplies an adjacent expandable long description that names components, sequence, state, and exceptions. SVG text remains actual text where practical. A diagram is not the only location of a required explanation.

## Mobile and responsive behavior

Breakpoints follow content stress rather than named devices:

- Below roughly 72rem, side rails reduce or fold into content.
- Below roughly 52rem, the shell becomes one reading column and navigation uses its narrow treatment.
- Below roughly 38rem, metadata grids, contrasts, and command context stack.

Body text never drops below 1rem. The page does not disable zoom. Tables use a labeled scroll region when they cannot reflow; priority tables also offer a stacked representation only when semantics remain equivalent. Code scrolls inside its own region. Diagrams scale to width and long descriptions remain adjacent. Touch targets retain spacing.

## Accessibility requirements

- One H1; ordered headings; `header`, labeled `nav`, `main`, `aside`, and `footer` landmarks.
- Skip link appears on focus and targets `main`.
- Focus uses a 3px high-contrast ring with offset and survives forced colors.
- Native links, buttons, details, inputs, tables, lists, and definition lists precede custom behavior.
- Every form control has a persistent label; errors connect through text and focus.
- `aria-live` is reserved for copy/search/progress status, not routine page load.
- Answers, warnings, command context, and cleanup never depend on hover.
- Reduced-motion media query removes transitions and path animation.
- Text alternatives describe purpose, sequence, state, and conclusion—not every decorative pixel.
- Reading order matches visual order at every layout.
- Contrast is verified for normal, large, focus, code, warning, and disabled/secondary text.

## Print behavior

Print CSS targets Letter and A4 without assuming either. It:

- removes primary navigation controls, local progress controls, copy buttons, and decorative motion;
- prints the project/page title, source route, review date, and page count where browser support allows;
- changes backgrounds to white and text to near-black while retaining semantic border styles;
- expands Brain Check answers, reset procedures, and essential details;
- keeps headings with following content and avoids splitting warnings, command context, figures, and short patterns;
- allows long commands to wrap with an explicit continuation treatment when horizontal clipping would occur;
- constrains diagrams to page width and prints their captions/long descriptions;
- appends external URLs only in reference/source sections, not after every link;
- leaves completion checkboxes empty and usable on paper.

Printed pages state that commands should be verified against the current online/local source before execution if the printout lacks a recent review date.

## Quality review

The system is ready for a page family only when the page remains coherent as unstyled semantic HTML, at 200% zoom, in narrow layout, with keyboard alone, with reduced motion, without JavaScript, and in print preview. Visual polish cannot compensate for a failure in any of those states.
