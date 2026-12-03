# Competitive positioning — Design Rescue

Checked 2026-12-03 against the competitors' public repositories and skill files.

| Project | Observed scope | Design Rescue boundary |
|---|---|---|
| [Unslop](https://github.com/heydamir/unslop) | Targets AI-looking interfaces, derives direction from the existing product, and guides ordered UI repairs; its skill references saving a snapshot before changes. | Design Rescue is narrower and adds a deterministic read-only CSS report plus an explicit behavior/route verification contract. It is not claimed to produce more original visual design. |
| [Impeccable](https://github.com/pbakaus/impeccable) | Broad design vocabulary and commands for creating, critiquing, auditing, polishing, animating, and documenting interfaces; includes scripts and multiple agent integrations. | Design Rescue is a small repair workflow for existing codebases with a standard-library audit script; it does not aim to match Impeccable's breadth or command set. |
| [Taste Skill](https://github.com/Leonxlnx/taste-skill) | Design-oriented skill focused on visual taste and frontend results. | Design Rescue focuses on observable source checks and behavior-preserving review gates rather than a broad visual-direction library. Validate this positioning against the current upstream README before changing scope. |

## What this project adds

1. A repeatable, offline CSS check with an explicit report and no source mutation.
2. Findings are framed as verification prompts, not as conclusive visual or WCAG judgments.
3. A redesign workflow records existing routes/interactions and asks for regression evidence after changes.

## Known limits of the comparison

- This is a feature-scope comparison, not a head-to-head model benchmark.
- Install counts and recent growth were not measured for these competitors in this note.
- Public repository stars are volatile and are intentionally omitted rather than inferred.
- No claim is made that competitors lack behavior preservation or deterministic checks; the proposed contribution is the specific compact combination above.
