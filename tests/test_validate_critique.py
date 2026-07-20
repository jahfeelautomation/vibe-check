import tempfile
import unittest
from pathlib import Path


try:
    from tools.validate_critique import validate
except ModuleNotFoundError:
    validate = None


def finding(number: int, evidence: str = "source.md:1", status: str = "OBSERVED") -> str:
    return f"""## Finding {number}: Specific evidence fault
Claim: A material launch subclaim.
Evidence status: {status}
Evidence: {evidence}
Missing or contradictory evidence: None
Why this weakens the claim: The submitted support does not reach the stated boundary.
Next evidence to provide: A dated result tied to the reviewed version.
Confidence: HIGH
"""


def critique(body: str, assessment: str = "PARTIALLY SUBSTANTIATED") -> str:
    return f"""# Vibe Check critique

Claim assessment: {assessment}
Claim under review: This client app is ready to launch.
Review boundary: Repository and supplied evidence only.

{body}
## Claim ceiling
The supplied artifacts support only the narrower code-shape statement.

## Boundary
This critique assesses support for a launch claim. It is not a security assessment,
penetration test, compliance review, or launch approval.
"""


class CritiqueValidatorTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        (self.root / "source.md").write_text("evidence\n", encoding="utf-8")

    def tearDown(self):
        self.temp.cleanup()

    def check(self, text):
        self.assertIsNotNone(validate, "validator module must exist")
        return validate(text, self.root)

    def test_accepts_three_cited_findings(self):
        errors = self.check(critique("\n".join(finding(n) for n in range(1, 4))))
        self.assertEqual([], errors)

    def test_accepts_explicit_missing_evidence(self):
        errors = self.check(critique(finding(1, "MISSING: dated restore-test result", "MISSING"), "UNSUBSTANTIATED"))
        self.assertEqual([], errors)

    def test_accepts_zero_findings_only_for_substantiated_claim(self):
        self.assertEqual([], self.check(critique("", "SUBSTANTIATED")))
        for assessment in ("PARTIALLY SUBSTANTIATED", "UNSUBSTANTIATED"):
            with self.subTest(assessment=assessment):
                errors = self.check(critique("", assessment))
                self.assertTrue(any("at least one" in error for error in errors))

    def test_rejects_more_than_three_findings(self):
        errors = self.check(critique("\n".join(finding(n) for n in range(1, 5))))
        self.assertTrue(any("no more than three" in error for error in errors))

    def test_rejects_unknown_substantiation_label(self):
        errors = self.check(critique(finding(1), "READY"))
        self.assertTrue(any("Claim assessment" in error for error in errors))

    def test_rejects_finding_without_evidence_marker(self):
        errors = self.check(critique(finding(1, "the repository")))
        self.assertTrue(any("citation" in error for error in errors))

    def test_rejects_unresolvable_local_citation(self):
        errors = self.check(critique(finding(1, "missing.md:99")))
        self.assertTrue(any("does not resolve" in error for error in errors))

    def test_rejects_code_fence_or_unified_diff(self):
        fenced = critique(finding(1) + "\n```ts\nconst fixed = true\n```\n")
        diffed = critique(finding(1) + "\n@@ -1,1 +1,1 @@\n-old\n+new\n")
        self.assertTrue(any("code fence" in error for error in self.check(fenced)))
        self.assertTrue(any("diff" in error for error in self.check(diffed)))

    def test_rejects_launch_approval_language(self):
        text = critique(finding(1)) + "\nThis app is ready to launch.\n"
        errors = self.check(text)
        self.assertTrue(any("launch approval" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
