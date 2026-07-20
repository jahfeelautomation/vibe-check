# Vibe Check Editor Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a competition-ready ICM editor that critiques whether an AI-built web app's launch claim is supported by supplied evidence without rewriting code or issuing a security certification.

**Architecture:** A small five-file ICM specialist routes one repeatable editorial pass: extract the launch claim, classify evidence as observed/inferred/missing, select at most three consequential weaknesses, and request the next evidence. A stdlib Python validator enforces only structural guarantees: output schema, finding count, citation syntax, allowed labels, and no code fences or diffs. Test fixtures demonstrate flawed, clean, and missing-evidence behavior; a sanitized real-app case supplies authentic evidence.

**Tech Stack:** Markdown, Python 3 standard library, `unittest`, static HTML/CSS.

---

### Task 1: Create the ICM routing skeleton

**Files:**
- Create: `AGENTS.md`
- Create: `CONTEXT.md`
- Create: `identity.md`
- Create: `rules.md`
- Create: `examples.md`
- Create: `reference/CONTEXT.md`
- Create: `reference/evidence-standard.md`

- [ ] **Step 1: Write the cold-walk structure test**

Create `tests/test_structure.py` with assertions that the five competition files exist, `AGENTS.md` stays under 60 lines, routing links resolve, and the reference layer is separate from run artifacts.

- [ ] **Step 2: Run the test and verify it fails**

Run: `python -m unittest tests.test_structure -v`

Expected: FAIL because the ICM files do not exist.

- [ ] **Step 3: Write the smallest pipeline-form contracts**

`AGENTS.md` routes review, examples, references, and validation. `CONTEXT.md` defines one sequence: intake, critique, human check. `identity.md`, `rules.md`, and `examples.md` each perform exactly the job named by the Competition 9 brief.

- [ ] **Step 4: Run the structure test**

Run: `python -m unittest tests.test_structure -v`

Expected: PASS.

- [ ] **Step 5: Commit**

Run: `git add AGENTS.md CONTEXT.md identity.md rules.md examples.md reference tests/test_structure.py && git commit -m "feat: scaffold launch-claim editor ICM"`

### Task 2: Build the deterministic critique validator with TDD

**Files:**
- Create: `tools/validate_critique.py`
- Create: `tests/test_validate_critique.py`

- [ ] **Step 1: Write failing validator tests**

Cover these behaviors:

```python
def test_accepts_three_cited_findings(self): ...
def test_rejects_more_than_three_findings(self): ...
def test_rejects_unknown_substantiation_label(self): ...
def test_rejects_finding_without_evidence_marker(self): ...
def test_rejects_code_fence_or_unified_diff(self): ...
def test_rejects_launch_approval_language(self): ...
```

- [ ] **Step 2: Run the focused tests and verify failure**

Run: `python -m unittest tests.test_validate_critique -v`

Expected: FAIL because `tools.validate_critique` does not exist.

- [ ] **Step 3: Implement the validator**

Expose `validate(text: str, root: Path) -> list[str]`. Require `Claim assessment: SUBSTANTIATED | PARTIALLY SUBSTANTIATED | UNSUBSTANTIATED`, one to three numbered findings, `Evidence status: OBSERVED | INFERRED | MISSING`, a citation or explicit `MISSING:` marker per finding, and the fixed finding fields. Reject fenced code, diff hunks, and explicit launch approval phrases. Resolve local `path:line` citations against the supplied evidence bundle when possible.

- [ ] **Step 4: Run focused and full tests**

Run: `python -m unittest tests.test_validate_critique -v`

Run: `python -m unittest discover -s tests -v`

Expected: PASS.

- [ ] **Step 5: Commit**

Run: `git add tools tests/test_validate_critique.py && git commit -m "feat: enforce critique structure without certifying security"`

### Task 3: Create reusable intake and output templates

**Files:**
- Create: `_templates/review/launch-claim.md`
- Create: `_templates/review/evidence-ledger.md`
- Create: `_templates/review/critique.md`
- Create: `_templates/review/CONTEXT.md`

- [ ] **Step 1: Extend structure tests for template completeness**

Require the review template to contain the launch claim, audience, authentication/data boundary, deployment target, evidence ledger, and human check.

- [ ] **Step 2: Run and verify failure**

Run: `python -m unittest tests.test_structure -v`

Expected: FAIL on missing templates.

- [ ] **Step 3: Add copy-to-instantiate templates**

The critique template must use exactly these fields per finding: Claim, Evidence status, Evidence, Missing or contradictory evidence, Why this weakens the claim, Next evidence to provide, Confidence.

- [ ] **Step 4: Run tests and validate the blank template's example output**

Run: `python -m unittest discover -s tests -v`

Expected: PASS.

- [ ] **Step 5: Commit**

Run: `git add _templates tests/test_structure.py && git commit -m "feat: add reusable launch-claim review template"`

### Task 4: Add test fixtures and golden critiques

**Files:**
- Create: `fixtures/flawed-app/`
- Create: `fixtures/clean-app/`
- Create: `fixtures/missing-evidence/`
- Create: `evidence/demo/flawed-critique.md`
- Create: `evidence/demo/clean-critique.md`
- Create: `evidence/demo/missing-critique.md`
- Create: `tests/test_golden_critiques.py`

- [ ] **Step 1: Write golden-output tests**

Assert all three critiques pass structural validation, citations resolve, the flawed case names the planted contradictions, the clean case does not invent a security defect, and the missing case remains unsubstantiated rather than approving launch.

- [ ] **Step 2: Run and verify failure**

Run: `python -m unittest tests.test_golden_critiques -v`

Expected: FAIL because fixtures and critiques are absent.

- [ ] **Step 3: Add minimal fixtures and critiques**

The flawed fixture includes a public client secret, an unauthenticated admin route, and a deployment claim contradicted by its configuration. The clean fixture demonstrates bounded claims with evidence. The missing-evidence fixture contains plausible code but no deployment or recovery artifacts.

- [ ] **Step 4: Run the full suite**

Run: `python -m unittest discover -s tests -v`

Expected: PASS.

- [ ] **Step 5: Commit**

Run: `git add fixtures evidence/demo tests/test_golden_critiques.py && git commit -m "test: prove critique behavior on three launch claims"`

### Task 5: Add a sanitized real-app case study

**Files:**
- Create: `evidence/real-app/evidence-ledger.md`
- Create: `evidence/real-app/critique-before.md`
- Create: `evidence/real-app/critique-after.md`
- Create: `evidence/real-app/README.md`

- [ ] **Step 1: Select bounded evidence from one Bryan-owned AI-built app**

Use only facts that can be re-verified in the local repository. Remove client names, product names, routes, secrets, and infrastructure identifiers from public artifacts.

- [ ] **Step 2: Write the original claim and evidence ledger**

Separate observed, inferred, and missing evidence. Do not claim runtime behavior from static code.

- [ ] **Step 3: Produce before and after critiques**

The before critique identifies up to three weaknesses. The after critique assesses the narrower revised claim after the evidence bundle is improved; it does not claim the app is secure or approved for launch.

- [ ] **Step 4: Validate citations and sanitization**

Run: `python tools/validate_critique.py evidence/real-app/critique-before.md --root evidence/real-app`

Run: `python tools/validate_critique.py evidence/real-app/critique-after.md --root evidence/real-app`

Run a targeted forbidden-identifier and secret-pattern scan.

Expected: validators pass and scan returns no private identifier or secret.

- [ ] **Step 5: Commit**

Run: `git add evidence/real-app && git commit -m "docs: add sanitized real launch-claim edit"`

### Task 6: Package the repository for a cold user

**Files:**
- Create: `README.md`
- Create: `LICENSE`
- Create: `docs/index.html`
- Create: `docs/demo-script.md`
- Create: `.gitignore`

- [ ] **Step 1: Write README acceptance checks**

Extend `tests/test_structure.py` to require a five-minute quick start, exact supported scenario, input bundle, output contract, exclusions, validator command, demo links, and license.

- [ ] **Step 2: Run and verify failure**

Run: `python -m unittest tests.test_structure -v`

Expected: FAIL because packaging is absent.

- [ ] **Step 3: Write README, landing page, and 60-second demo script**

Lead with the problem and a real critique. State plainly that Vibe Check edits evidence claims and does not perform penetration testing, certify security, or approve launch. Keep VPS and hosted platforms under one evidence standard; deployment type changes available evidence, not truth.

- [ ] **Step 4: Run full tests and link checks**

Run: `python -m unittest discover -s tests -v`

Run the repository link checker from `tests/test_structure.py`.

Expected: PASS.

- [ ] **Step 5: Commit**

Run: `git add README.md LICENSE docs .gitignore tests/test_structure.py && git commit -m "docs: package Vibe Check for cold use"`

### Task 7: Cold-walk and final verification

**Files:**
- Create: `evidence/cold-walk/transcript.md`
- Create: `evidence/cold-walk/fix-log.md`
- Modify only files implicated by the cold walk.

- [ ] **Step 1: Run a fresh-agent cold walk from README only**

The agent receives no private explanation. Preserve its transcript, including mistakes.

- [ ] **Step 2: Record and apply any resulting fixes**

Every fix-log item names the observed failure, changed file, and verification result.

- [ ] **Step 3: Run final automated verification**

Run: `python -m unittest discover -s tests -v`

Run: `python tools/validate_critique.py evidence/demo/flawed-critique.md --root fixtures/flawed-app`

Run: `python tools/validate_critique.py evidence/demo/clean-critique.md --root fixtures/clean-app`

Run: `python tools/validate_critique.py evidence/demo/missing-critique.md --root fixtures/missing-evidence`

Expected: all commands PASS.

- [ ] **Step 4: Verify the static landing page in Chrome**

Serve `docs/`, open the actual local URL, verify the intended path and visible critique, refresh to confirm stable rendering, and test one broken/invalid link path.

- [ ] **Step 5: Request focused security/claims review and commit**

Provide the adviser the focused diff plus test and browser evidence. Resolve substantive issues, rerun verification, then commit the evidence and fix log.

Run: `git add evidence/cold-walk . && git commit -m "test: document cold walk and final verification"`

