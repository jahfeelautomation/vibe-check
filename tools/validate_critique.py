#!/usr/bin/env python3
"""Validate Vibe Check's structural promises.

This validator cannot decide whether a critique is correct or whether an app is
safe. It enforces the small output contract that can be checked deterministically.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


ASSESSMENTS = {
    "SUBSTANTIATED",
    "PARTIALLY SUBSTANTIATED",
    "UNSUBSTANTIATED",
}
EVIDENCE_STATUSES = {"OBSERVED", "INFERRED", "MISSING"}
CONFIDENCE_LEVELS = {"HIGH", "MEDIUM", "LOW"}
REQUIRED_FIELDS = (
    "Claim",
    "Evidence status",
    "Evidence",
    "Missing or contradictory evidence",
    "Why this weakens the claim",
    "Next evidence to provide",
    "Confidence",
)

FINDING_HEADING = re.compile(r"^## Finding (\d+):\s+.+$", re.MULTILINE)
CITATION = re.compile(r"(?P<path>[A-Za-z0-9_./\\-]+\.[A-Za-z0-9]+):(?P<line>\d+)\b")
APPROVAL = re.compile(
    r"\b(?:this|the) (?:app|application|project|build) is "
    r"(?:safe|secure|ready to (?:launch|deploy|ship)|production[- ]ready)\b|"
    r"\bapproved for launch\b|\bsafe to (?:deploy|ship)\b",
    re.IGNORECASE,
)


def _field(block: str, name: str) -> str | None:
    match = re.search(rf"^{re.escape(name)}:\s*(.+)$", block, re.MULTILINE)
    return match.group(1).strip() if match else None


def _finding_blocks(text: str) -> list[tuple[int, str]]:
    headings = list(FINDING_HEADING.finditer(text))
    blocks = []
    for index, heading in enumerate(headings):
        end = headings[index + 1].start() if index + 1 < len(headings) else len(text)
        claim_ceiling = text.find("\n## Claim ceiling", heading.end(), end)
        if claim_ceiling != -1:
            end = claim_ceiling
        blocks.append((int(heading.group(1)), text[heading.start():end]))
    return blocks


def _approval_lines(text: str) -> list[str]:
    matches = []
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith(("Claim under review:", "Claim:")):
            continue
        if "not a security" in stripped.lower() or "not launch approval" in stripped.lower():
            continue
        if APPROVAL.search(stripped):
            matches.append(stripped)
    return matches


def _validate_citation(value: str, root: Path, finding_number: int) -> list[str]:
    errors = []
    if value.startswith("MISSING:"):
        return errors
    citations = list(CITATION.finditer(value.replace("`", "")))
    if not citations:
        return [f"Finding {finding_number}: Evidence needs a path:line citation or MISSING: marker."]
    for citation in citations:
        relative = citation.group("path").replace("\\", "/")
        candidate = (root / relative).resolve()
        try:
            candidate.relative_to(root.resolve())
        except ValueError:
            errors.append(f"Finding {finding_number}: citation escapes the evidence root: {relative}")
            continue
        if not candidate.is_file():
            errors.append(f"Finding {finding_number}: citation does not resolve: {relative}")
            continue
        line_number = int(citation.group("line"))
        line_count = len(candidate.read_text(encoding="utf-8").splitlines())
        if line_number < 1 or line_number > line_count:
            errors.append(
                f"Finding {finding_number}: citation line {line_number} is outside {relative} ({line_count} lines)."
            )
    return errors


def validate(text: str, root: Path) -> list[str]:
    """Return structural validation errors. An empty list means pass."""
    errors: list[str] = []
    root = Path(root)

    assessment = re.search(r"^Claim assessment:\s*(.+)$", text, re.MULTILINE)
    assessment_value = assessment.group(1).strip() if assessment else None
    if assessment_value not in ASSESSMENTS:
        errors.append("Claim assessment must use SUBSTANTIATED, PARTIALLY SUBSTANTIATED, or UNSUBSTANTIATED.")

    blocks = _finding_blocks(text)
    if not blocks and assessment_value != "SUBSTANTIATED":
        errors.append("A PARTIALLY SUBSTANTIATED or UNSUBSTANTIATED critique must contain at least one numbered finding.")
    if len(blocks) > 3:
        errors.append("The critique may contain no more than three findings.")
    expected_numbers = list(range(1, len(blocks) + 1))
    actual_numbers = [number for number, _ in blocks]
    if actual_numbers != expected_numbers:
        errors.append(f"Finding numbers must be sequential from 1; found {actual_numbers}.")

    for number, block in blocks:
        values = {name: _field(block, name) for name in REQUIRED_FIELDS}
        for name, value in values.items():
            if not value:
                errors.append(f"Finding {number}: missing required field '{name}'.")
        status = values.get("Evidence status")
        if status and status not in EVIDENCE_STATUSES:
            errors.append(f"Finding {number}: invalid Evidence status '{status}'.")
        confidence = values.get("Confidence")
        if confidence and confidence not in CONFIDENCE_LEVELS:
            errors.append(f"Finding {number}: invalid Confidence '{confidence}'.")
        evidence = values.get("Evidence")
        if evidence:
            errors.extend(_validate_citation(evidence, root, number))
            if status == "MISSING" and not evidence.startswith("MISSING:"):
                errors.append(f"Finding {number}: MISSING evidence status requires a MISSING: marker.")

    for section in ("## Claim ceiling", "## Boundary"):
        if section not in text:
            errors.append(f"Missing required section: {section}")

    if "```" in text or "~~~" in text:
        errors.append("Critiques may not contain a code fence; request evidence instead of rewriting.")
    if re.search(r"^@@\s+-\d", text, re.MULTILINE):
        errors.append("Critiques may not contain a unified diff; identify the fault without patching it.")
    if _approval_lines(text):
        errors.append("Critique contains launch approval language; assess the claim, not the launch.")

    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate a Vibe Check critique.")
    parser.add_argument("critique", type=Path)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    args = parser.parse_args(argv)

    text = args.critique.read_text(encoding="utf-8")
    errors = validate(text, args.root)
    if errors:
        print("VALIDATION FAILED", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1
    print("VALIDATION PASSED: structure and citations are bounded; human boundary review is still required.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
