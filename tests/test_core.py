import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from ollama_compose.core import render_compose, validate_stack

class ComposeTests(unittest.TestCase):
    def test_requires_models(self):
        self.assertEqual(validate_stack({})[0]["rule"], "OC001")

    def test_render(self):
        text = render_compose({"models":[{"name":"qwen3:8b"}]})
        self.assertIn("ollama/ollama", text)
        self.assertIn("qwen3:8b", text)
        self.assertEqual(validate_stack({"models":[{"name":"qwen3:8b"}]}), [])

    def test_duplicate(self):
        rules = {x["rule"] for x in validate_stack({"models":[{"name":"x"},{"name":"x"}]})}
        self.assertIn("OC004", rules)

    def test_invalid_json_types_are_findings(self):
        for port in [[], {}, True]:
            with self.subTest(port=port):
                rules = {f["rule"] for f in validate_stack({"models":[{"name":[]}], "ollama":{"port":port}})}
                self.assertEqual(rules, {"OC003", "OC005"})

if __name__ == "__main__":
    unittest.main()
