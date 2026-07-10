# Accessibility

Target WCAG 2.2 AA where practical. Accessibility is a release gate, not a later polish pass.

## Static requirements

- One H1, ordered headings, landmarks, skip link, labeled navigation and forms.
- Native HTML for links, buttons, details, lists, tables, definition lists, and inputs.
- Visible focus and sufficient contrast; meaning never depends on color.
- Diagram title/description/alt/long description.
- Command and table overflow contained at narrow widths.
- Essential content present without JavaScript.
- Reduced-motion and print rules.

## Manual release review

Keyboard through every control, inspect focus order/visibility, zoom to 200%, test representative narrow widths, enable reduced motion, disable JavaScript, deny local storage, inspect print preview, and review representative screen-reader structure. Record environment, page, result, and limitation in the validation report.

Automated checks support this work; they do not establish conformance alone.
