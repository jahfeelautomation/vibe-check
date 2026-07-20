# Critique method

Follow this sequence. Do not skip ahead to recommendations.

## 1. Freeze the claim

Copy the builder's launch claim exactly. Record its audience, authentication and
data boundary, deployment target, and what the builder means by "ready." If one
of those is absent, treat that absence as evidence about the claim's precision.
Do not repair the claim for them.

## 2. Split it into material subclaims

Test only subclaims that could change a launch decision:

- access: who can reach which actions and data;
- data: what is collected, stored, exposed, deleted, and restored;
- deployment: what is actually running and what is publicly reachable;
- operations: how failure, monitoring, backup, and recovery are demonstrated;
- ownership and ICM: whether another person or cold agent can find the rules,
  operate the app, and recover it without hidden context.

This is a claim map, not a requirement to manufacture five findings.

## 3. Label evidence before judging it

Use the hierarchy in [reference/evidence-standard.md](reference/evidence-standard.md).
Every material statement is one of:

- `OBSERVED`: directly supported by a cited artifact;
- `INFERRED`: plausible from cited artifacts but not directly demonstrated;
- `MISSING`: the claim needs evidence that was not supplied.

Code proves code shape. It does not prove the deployed version, firewall state,
backup restoration, vendor settings, or human practice.

## 4. Find the editorial fault

Look for one of four faults:

1. **Contradiction:** supplied evidence conflicts with the claim.
2. **Overreach:** evidence supports a narrower claim than the builder makes.
3. **Ambiguity:** a material word such as "secure," "private," or "backed up"
   has no testable meaning in this submission.
4. **Omission:** a material boundary has no supporting evidence.

## 5. Select no more than three findings

Rank by consequence to users or clients, then by how directly the evidence
supports the critique. Drop lower-value observations. If the exact claim is
narrow and fully supported, return zero findings and keep the claim ceiling and
boundary rather than inventing a limitation outside the frozen claim.

## 6. Critique, never rewrite

For each finding, explain what claim is weak, what the evidence shows, why the
gap matters, and what evidence would let the builder make a stronger or narrower
claim. Request an artifact, test result, decision, or demonstration. Do not
provide replacement code, a patch, a corrected configuration, or rewritten
marketing copy.

## 7. Assess only the claim

Use exactly one label:

- `SUBSTANTIATED`: the supplied evidence supports the claim as narrowly written.
- `PARTIALLY SUBSTANTIATED`: some material parts are observed, but the claim
  overreaches, conflicts, or relies on inference.
- `UNSUBSTANTIATED`: material parts depend on missing evidence or contradiction.

This label is not launch approval and not a security verdict.

## 8. Use the fixed output

```text
# Vibe Check critique

Claim assessment: <SUBSTANTIATED | PARTIALLY SUBSTANTIATED | UNSUBSTANTIATED>
Claim under review: <exact words>
Review boundary: <what evidence was and was not supplied>

## Finding 1: <specific fault>
Claim: <the material subclaim being tested>
Evidence status: <OBSERVED | INFERRED | MISSING>
Evidence: <path:line or MISSING: artifact needed>
Missing or contradictory evidence: <specific gap, or None>
Why this weakens the claim: <plain consequence>
Next evidence to provide: <artifact, result, decision, or demonstration>
Confidence: <HIGH | MEDIUM | LOW>

## Claim ceiling
<The strongest narrow statement the supplied evidence can support, described
without rewriting the builder's claim for them.>

## Boundary
This critique assesses support for a launch claim. It is not a security
assessment, penetration test, compliance review, or launch approval.
```

Repeat the finding block only when another finding materially changes the
assessment. Delete it entirely for a `SUBSTANTIATED` critique with no material
fault. Never exceed three.
