"""Repository artifact checks, not methodological or runtime validation."""
import json
import re
import unittest
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]


class RepositoryChecks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = json.loads((ROOT / "method-catalog.json").read_text(encoding="utf-8"))

    def test_catalog_edition_and_counts(self):
        self.assertIn("v2.0", self.catalog["source"]["title"])
        self.assertEqual(self.catalog["source"]["author"], "Avery Rijos")
        self.assertEqual(self.catalog["source"]["license"], "https://creativecommons.org/licenses/by/4.0/")
        for family, count in (("domains", 8), ("components", 64), ("operations", 143)):
            ids = [entry["id"] for entry in self.catalog[family]]
            self.assertEqual(len(ids), count)
            self.assertEqual(len(set(ids)), count, f"Duplicate IDs in {family}")

    def test_catalog_operation_membership(self):
        components = {component["id"] for component in self.catalog["components"]}
        for op in self.catalog["operations"]:
            with self.subTest(operation=op["id"]):
                self.assertIn(op["component_id"], components)
                self.assertEqual(op["id"].rsplit(".", 1)[0], op["component_id"])
                self.assertIsInstance(op["operation_page"], int)
                self.assertIsInstance(op["quick_reference_page"], int)
                self.assertTrue(op["quick_reference"])

    def test_original_example_extraction(self):
        spec = (ROOT / "docs/architecture/meap-specification.md").read_text(encoding="utf-8")
        example = spec.split("## 17. Worked Python example", 1)[1]
        example = example.split("```python\n", 1)[1].split("\n```", 1)[0] + "\n"
        self.assertEqual((ROOT / "examples/meap_example.py").read_text(encoding="utf-8"), example)

    def test_local_markdown_paths(self):
        """Check local inline-link paths outside fenced blocks, not external URLs or anchors."""
        for document in sorted(ROOT.rglob("*.md")):
            if ".git" in document.parts or ".venv" in document.parts:
                continue
            text = document.read_text(encoding="utf-8")
            text = re.sub(r"(?ms)^```[^\n]*\n.*?^```[^\n]*$", "", text)
            text = re.sub(r"`[^`\n]*`", "", text)
            for target in re.findall(r"\]\(([^\n)]+)\)", text):
                if target.startswith(("#", "mailto:")):
                    continue
                parsed = urlsplit(target)
                if parsed.scheme or parsed.netloc or not parsed.path:
                    continue
                with self.subTest(doc=str(document.relative_to(ROOT)), target=target):
                    self.assertTrue((document.parent / unquote(parsed.path)).exists())


if __name__ == "__main__":
    unittest.main()
