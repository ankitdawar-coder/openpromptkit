import tempfile
import unittest
from pathlib import Path

from openpromptkit.core import create_prompt, validate_prompt, render_prompt, search_prompts, parse_prompt

class TestCore(unittest.TestCase):
    def test_create_and_validate(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "example.md"
            create_prompt(path, "Example", "ai,video")
            ok, errors = validate_prompt(path)
            self.assertTrue(ok)
            self.assertEqual(errors, [])

    def test_render(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "example.md"
            path.write_text(
                "---\ntitle: Example\ndescription: Test\ntags: ai\n---\nHello {{name}}!",
                encoding="utf-8",
            )
            self.assertEqual(render_prompt(path, {"name": "World"}), "Hello World!")

    def test_search_by_tag(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "example.md"
            create_prompt(path, "Example", "ai,video")
            results = search_prompts(Path(d), tag="video")
            self.assertEqual(len(results), 1)

    def test_search_by_keyword(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "example.md"
            create_prompt(path, "Example", "ai,video")
            self.assertEqual(len(search_prompts(Path(d), keyword="cooking")), 1)

    def test_parse_without_front_matter(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "plain.md"
            path.write_text("Hello world", encoding="utf-8")
            metadata, body = parse_prompt(path)
            self.assertEqual(metadata, {})

if __name__ == "__main__":
    unittest.main()
