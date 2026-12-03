#!/usr/bin/env python3
"""Read-only CSS consistency and resilience audit; Python standard library only."""
from __future__ import annotations
import argparse
from collections import Counter, defaultdict
from pathlib import Path
import re
import sys

COLOR_RE = re.compile(r"#[0-9a-fA-F]{3,8}\b|\b(?:rgb|hsl)a?\([^)]*\)", re.I)
DECL_RE = re.compile(r"(?P<prop>[\w-]+)\s*:\s*(?P<value>[^;{}]+)")
RULE_RE = re.compile(r"([^{}]+)\{([^{}]*)\}")


def read_css(paths: list[Path]) -> list[tuple[Path, str]]:
    found: list[tuple[Path, str]] = []
    for path in paths:
        if path.is_dir():
            found.extend((p, p.read_text(encoding="utf-8", errors="replace")) for p in sorted(path.rglob("*.css")) if p.is_file())
        elif path.is_file() and path.suffix.lower() == ".css":
            found.append((path, path.read_text(encoding="utf-8", errors="replace")))
    return found


def audit(files: list[tuple[Path, str]]) -> str:
    issues: list[dict[str, str]] = []
    values: dict[str, Counter[str]] = defaultdict(Counter)
    locations: dict[tuple[str, str], list[str]] = defaultdict(list)
    all_text = "\n".join(text for _, text in files)
    for path, text in files:
        for selector, body in RULE_RE.findall(text):
            for decl in DECL_RE.finditer(body):
                prop, value = decl.group("prop").strip().lower(), decl.group("value").strip()
                line = text.count("\n", 0, decl.start()) + 1
                if prop in {"color", "background", "background-color", "border-color", "fill", "stroke"}:
                    for color in COLOR_RE.findall(value):
                        key = (prop, color.lower())
                        values[prop][color.lower()] += 1
                        locations[key].append(f"{path}:{line} ({selector.strip()[:50]})")
                if prop in {"margin", "margin-top", "margin-right", "margin-bottom", "margin-left", "padding", "padding-top", "padding-right", "padding-bottom", "padding-left", "gap", "font-size"} and re.search(r"\d+(?:\.\d+)?(?:px|rem|em)", value):
                    values[prop][value] += 1
    for prop, counts in sorted(values.items()):
        repeated = [(v, n) for v, n in counts.items() if n >= 3]
        if len(counts) >= 8 and len(repeated) >= 2:
            sample = ", ".join(f"`{v}` ({n}x)" for v, n in sorted(repeated, key=lambda x: (-x[1], x[0]))[:5])
            issues.append({"priority":"P2", "evidence":f"{prop}: {sample}", "suggestion":"Review whether repeated values represent stable design tokens; do not tokenize one-off values automatically."})
    checks = [
        ("prefers-reduced-motion", "P1", "No `prefers-reduced-motion` rule found in the supplied CSS.", "Check whether non-essential motion is disabled or reduced for users who request reduced motion."),
        (":focus-visible", "P1", "No `:focus-visible` selector found in the supplied CSS.", "Inspect rendered keyboard focus; the project may provide focus styles elsewhere."),
        ("@media", "P1", "No CSS media query found in the supplied CSS.", "Verify responsive behavior at supported viewport widths; breakpoints may be handled elsewhere."),
    ]
    for needle, priority, evidence, suggestion in checks:
        if needle not in all_text:
            issues.append({"priority":priority,"evidence":evidence,"suggestion":suggestion})
    lines = ["# Design Rescue — CSS Audit", "", f"Files inspected: **{len(files)}**", "", "This is a static heuristic report. Findings are prompts for verification, not proof of a rendered defect.", ""]
    if not files:
        lines += ["No CSS files were found. Pass one or more `.css` files or directories.", ""]
    elif not issues:
        lines += ["No configured heuristics triggered. This does not establish visual quality, accessibility conformance, or responsive correctness.", ""]
    else:
        for i, issue in enumerate(issues, 1):
            lines += [f"## {i}. [{issue['priority']}] {issue['evidence']}", "", f"Suggested verification: {issue['suggestion']}", ""]
    lines += ["## Limits", "", "- Does not render pages, inspect JavaScript, calculate color contrast, or modify files.", "- CSS syntax parsing is intentionally lightweight; nested/complex syntax may not be interpreted as a browser would.", "- Run browser, accessibility, and interaction tests before applying a redesign.", ""]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="+", type=Path, help="CSS files or directories (recursive)")
    parser.add_argument("-o", "--output", type=Path, help="Write the report here; default is stdout")
    args = parser.parse_args()
    files = read_css(args.paths)
    report = audit(files)
    if args.output:
        args.output.write_text(report, encoding="utf-8")
    else:
        sys.stdout.write(report)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
