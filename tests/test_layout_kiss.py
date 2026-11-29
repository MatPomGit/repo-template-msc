from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]

class LayoutTests(unittest.TestCase):
    def test_no_redundant_root_directories(self):
        for name in ("pages", "equipment", "software", "reviews"):
            self.assertFalse((ROOT / name).exists(), name)
        self.assertTrue((ROOT / "site/index.md").is_file())
        self.assertTrue((ROOT / "config/dependencies.yaml").is_file())
        self.assertIn("site_dir: build/site", (ROOT / "mkdocs.yml").read_text())

if __name__ == "__main__":
    unittest.main()
