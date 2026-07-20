# Vibe Check review pipeline

One job: edit the claim that an AI-built, authenticated web app is ready for a
client-facing launch by testing that claim against supplied evidence.

## Inputs

- Working: a copied review folder created from `_templates/review/`
- Working: the app repository and any deployment or operations evidence named
  in that review folder
- Reference: [identity.md](identity.md)
- Reference: [rules.md](rules.md)
- Reference: [reference/evidence-standard.md](reference/evidence-standard.md)
- Calibration only when needed: [examples.md](examples.md)

## Process

1. Read the builder's exact launch claim and scope.
2. Map its material subclaims to observed, inferred, or missing evidence.
3. Return no more than three consequential weaknesses in the claim.
4. Ask for the next evidence that could strengthen or narrow each weak point.
5. Validate the critique with `tools/validate_critique.py`.

## Output

- One `critique.md` inside the copied review folder

## Human check

Confirm that every finding points to supplied evidence or explicitly names what
is missing, and that none of the findings rewrites code or approves the launch.

