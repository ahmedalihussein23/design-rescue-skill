# Design Rescue

An evidence-led Agent Skill for repairing an existing web interface without replacing its identity or silently breaking its behavior. Includes a read-only Python CSS audit that surfaces a few reproducible resilience and consistency checks, plus a scoped redesign workflow.

## Problem

Broad UI redesign skills can guide creative work, but a redesign still needs a concrete record of what was inspected, why a change is justified, and how the original interactions will be checked afterward. Design Rescue makes that repair loop explicit: audit → bounded plan → minimal change → behavior and viewport verification.

## What it does

- Produces a deterministic Markdown report from CSS files using Python's standard library.
- Flags missing reduced-motion, focus-visible, or media-query patterns as prompts to verify, not as conclusive defects.
- Identifies repeated CSS values as candidates for token review without rewriting source.
- Guides an agent through identity-preserving, evidence-linked, reversible UI repairs.
- Requires an interaction/route baseline and honest reporting of tests that were not run.

## Demo

Run the real audit against the included examples:

```bash
python3 skills/design-rescue/scripts/design_rescue.py tests/fixtures/generic.css
python3 skills/design-rescue/scripts/design_rescue.py tests/fixtures/resilient.css
```

The first fixture triggers the static heuristics; the second includes corresponding CSS patterns. This demo is a source-level check, not a browser-rendered visual comparison.

## Install

```bash
npx skills add ahmedalihussein23/design-rescue-skill
```

The skill is stored in `skills/design-rescue/`. If your agent needs a specific folder, install the repository and select that skill. To run the optional audit manually:

```bash
python3 skills/design-rescue/scripts/design_rescue.py path/to/styles.css
# or recursively inspect CSS files under a directory
python3 skills/design-rescue/scripts/design_rescue.py path/to/styles/ --output design-rescue-report.md
```

## Quick start

Ask your coding agent: “Audit this page with Design Rescue. Preserve existing routes and interactions. Show me evidence and a bounded redesign plan before editing; then run relevant tests and inspect mobile layout.”

The agent should read `skills/design-rescue/SKILL.md` and consult `references/audit-rubric.md` when useful.

## Compatibility

| Client | Status |
|---|---|
| Agent Skills format | `SKILL.md` metadata follows the public specification; local validation included |
| skills CLI | Install command is documented; actual public install is tested before release |
| Claude Code / Codex / Cursor / Copilot / Gemini CLI | Not individually tested in this repository; compatibility depends on each client's current skills support |
| Python audit script | Tested with Python 3.12; standard library only |

## Differentiation

Compared with broad frontend design tools such as [Impeccable](https://github.com/pbakaus/impeccable) and [Unslop](https://github.com/heydamir/unslop), this project is intentionally narrower: it pairs a read-only, reproducible CSS report with an explicit preservation-and-verification protocol for changes to an existing codebase. It does not claim better visual output or replace those tools.

## Tests

```bash
python3 -m unittest discover -s tests -v
python3 -m py_compile skills/design-rescue/scripts/design_rescue.py
```

## Limitations

The CLI does not render a page, parse CSS according to the full browser grammar, inspect JavaScript, compute contrast, or automatically rewrite CSS. Static findings must be confirmed in a real browser. The skill cannot guarantee behavior preservation; it directs the agent to run the project's actual tests and compare interactions.

## License and attribution

MIT. The workflow and implementation in this repository are original and do not bundle code from the competitors linked above.

## Contributing

Submit a reproducible fixture with the issue, expected report behavior, Python version, and command used. Keep checks deterministic and avoid collecting page contents or telemetry.
