import importlib.util
from pathlib import Path
import tempfile
import unittest

SCRIPT = Path(__file__).parents[1] / "skills/design-rescue/scripts/design_rescue.py"
spec = importlib.util.spec_from_file_location("design_rescue", SCRIPT)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

class AuditTests(unittest.TestCase):
    def test_demo_spacing_token_has_closed_clamp_expression(self):
        demo = SCRIPT.parents[3] / "demo" / "index.html"
        source = demo.read_text(encoding="utf-8")
        self.assertIn("--space:clamp(1rem,3vw,2rem)", source)
        self.assertNotIn("--space:clamp(1rem,3vw,2rem;font", source)

    def test_flags_missing_resilience_rules(self):
        report = module.audit([(Path("demo.css"), "body { color: #fff; padding: 8px; }")])
        self.assertIn("prefers-reduced-motion", report)
        self.assertIn(":focus-visible", report)
        self.assertIn("No CSS media query", report)
        self.assertIn("static heuristic", report)

    def test_repeated_css_values_are_evidence_not_edits(self):
        values = ["8px"] * 3 + ["16px"] * 3 + [f"{n}px" for n in range(1, 9)]
        css = "\n".join(f".x{i} {{ padding: {value}; }}" for i, value in enumerate(values))
        report = module.audit([(Path("many.css"), css)])
        self.assertIn("Review whether repeated values represent stable design tokens", report)
        self.assertNotIn("modified", report.lower())

    def test_no_source_mutation(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "page.css"
            original = ".x { color: red; }"
            p.write_text(original)
            module.audit([(p, p.read_text())])
            self.assertEqual(p.read_text(), original)

    def test_empty_input_is_explained(self):
        self.assertIn("No CSS files were found", module.audit([]))

if __name__ == "__main__":
    unittest.main()
