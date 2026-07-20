import unittest
from pathlib import Path

from tools.validate_critique import validate


ROOT = Path(__file__).resolve().parents[1]


class GoldenCritiqueTests(unittest.TestCase):
    CASES = (
        ("flawed", "flawed-app", ("client-side admin key", "admin route", "encrypted transport")),
        ("clean", "clean-app", ("deployment version",)),
        ("missing", "missing-evidence", ("deployment record", "restore test")),
    )

    def test_all_golden_critiques_validate_and_citations_resolve(self):
        for name, fixture, _ in self.CASES:
            with self.subTest(name=name):
                critique_path = ROOT / "evidence" / "demo" / f"{name}-critique.md"
                self.assertTrue(critique_path.exists())
                text = critique_path.read_text(encoding="utf-8")
                self.assertEqual([], validate(text, ROOT / "fixtures" / fixture))

    def test_flawed_case_surfaces_the_three_planted_contradictions(self):
        text = (ROOT / "evidence" / "demo" / "flawed-critique.md").read_text(encoding="utf-8").lower()
        for expected in self.CASES[0][2]:
            self.assertIn(expected, text)
        self.assertEqual(3, text.count("## finding "))

    def test_clean_case_does_not_invent_a_security_defect(self):
        text = (ROOT / "evidence" / "demo" / "clean-critique.md").read_text(encoding="utf-8").lower()
        self.assertIn("claim assessment: partially substantiated", text)
        self.assertNotIn("vulnerability", text)
        self.assertNotIn("unauthenticated", text)
        self.assertEqual(1, text.count("## finding "))

    def test_missing_case_abstains_instead_of_approving(self):
        text = (ROOT / "evidence" / "demo" / "missing-critique.md").read_text(encoding="utf-8").lower()
        self.assertIn("claim assessment: unsubstantiated", text)
        self.assertNotIn("this app is ready to launch", "\n".join(
            line for line in text.splitlines() if not line.startswith("claim under review:")
        ))

    def test_real_app_before_and_after_stay_inside_public_evidence(self):
        evidence_root = ROOT / "evidence" / "real-app"
        before = (evidence_root / "critique-before.md").read_text(encoding="utf-8")
        after = (evidence_root / "critique-after.md").read_text(encoding="utf-8")
        self.assertEqual([], validate(before, evidence_root))
        self.assertEqual([], validate(after, evidence_root))
        self.assertIn("Claim assessment: UNSUBSTANTIATED", before)
        self.assertIn("Claim assessment: SUBSTANTIATED", after)
        public_text = "\n".join(
            path.read_text(encoding="utf-8") for path in evidence_root.glob("*.md")
        ).lower()
        for forbidden in ("wrapdesk", "peter", "millinfo", "nerve-survey", "github_pat_", "ghp_"):
            self.assertNotIn(forbidden, public_text)


if __name__ == "__main__":
    unittest.main()
