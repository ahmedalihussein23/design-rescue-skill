# Design Rescue audit rubric

Use this as a review checklist, not as an automated score. Mark a finding **observed** only when supported by source, browser output, or a test; otherwise mark it **hypothesis**.

## Priority

- **P0 — blocking:** interaction or content is unusable; major accessibility barrier; broken layout at a supported width.
- **P1 — high:** hierarchy obscures the primary task; keyboard focus is not visible; text or controls fail the documented design requirements.
- **P2 — polish:** inconsistent spacing/type/color, generic decoration, or motion that does not support comprehension.

## Review areas

1. Product identity and audience: Does the visual direction follow the actual product and content?
2. Hierarchy: Can a first-time visitor identify the page purpose and primary action?
3. Typography: Are font roles, sizes, line lengths, and contrast readable at tested widths?
4. Layout: Do content and controls reflow without horizontal overflow?
5. Consistency: Are repeated values/components represented by usable tokens or shared components?
6. Accessibility: Is focus visible? Are semantics, labels, contrast, and reduced-motion behavior checked?
7. Motion: Does motion communicate state or hierarchy? Is it interruptible and reduced when requested?
8. Behavior preservation: Are pre-existing routes and interactions still exercised after edits?

## Report fields

For each issue record `priority`, `status (observed|hypothesis)`, `evidence`, `user impact`, `bounded fix`, and `verification`. Avoid unsupported claims such as “WCAG compliant” unless the relevant checks and scope are documented.
