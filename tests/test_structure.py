import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class IcmStructureTests(unittest.TestCase):
    def test_required_competition_files_exist(self):
        for relative in (
            "identity.md",
            "rules.md",
            "examples.md",
            "reference",
        ):
            self.assertTrue((ROOT / relative).exists(), relative)

    def test_entry_file_is_small_router(self):
        entry = ROOT / "AGENTS.md"
        self.assertTrue(entry.exists())
        self.assertLessEqual(len(entry.read_text(encoding="utf-8").splitlines()), 60)

    def test_local_markdown_links_resolve(self):
        missing = []
        pattern = re.compile(r"\[[^]]+\]\(([^)]+)\)")
        for source in ROOT.rglob("*.md"):
            if ".git" in source.parts:
                continue
            for target in pattern.findall(source.read_text(encoding="utf-8")):
                if "://" in target or target.startswith("#"):
                    continue
                clean = target.split("#", 1)[0]
                if clean and not (source.parent / clean).resolve().exists():
                    missing.append(f"{source.relative_to(ROOT)} -> {clean}")
        self.assertEqual([], missing)

    def test_review_template_has_required_inputs_and_human_gate(self):
        template = ROOT / "_templates" / "review" / "launch-claim.md"
        self.assertTrue(template.exists())
        text = template.read_text(encoding="utf-8").lower()
        for token in (
            "launch claim",
            "audience",
            "authentication and data boundary",
            "deployment target",
            "evidence ledger",
            "human check",
        ):
            self.assertIn(token, text)

    def test_factory_and_product_are_separate(self):
        self.assertTrue((ROOT / "reference").is_dir())
        self.assertTrue((ROOT / "_templates").is_dir())
        self.assertTrue((ROOT / "evidence").is_dir())

    def test_readme_is_cold_startable(self):
        readme_path = ROOT / "README.md"
        self.assertTrue(readme_path.exists())
        readme = readme_path.read_text(encoding="utf-8").lower()
        for token in (
            "five-minute quick start",
            "supported scenario",
            "input bundle",
            "output contract",
            "what vibe check does not do",
            "validate_critique.py",
            "demo",
            "license",
        ):
            self.assertIn(token, readme)
        self.assertTrue((ROOT / "LICENSE").is_file())
        self.assertTrue((ROOT / "docs" / "index.html").is_file())

if __name__ == "__main__":
    unittest.main()
