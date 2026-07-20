# Review instance contract

One job: hold the evidence and critique for one launch claim.

## Inputs

- Working: [launch-claim.md](launch-claim.md)
- Working: [evidence-ledger.md](evidence-ledger.md)
- Working: the repository or exported evidence paths named in the ledger
- Reference: [../../identity.md](../../identity.md)
- Reference: [../../rules.md](../../rules.md)
- Reference: [../../reference/evidence-standard.md](../../reference/evidence-standard.md)

## Process

1. Freeze the exact claim and boundary in `launch-claim.md`.
2. Classify only supplied artifacts in `evidence-ledger.md`.
3. Write zero to three findings into `critique.md`; zero is allowed only when
   the exact frozen claim is `SUBSTANTIATED`.
4. Run `../../tools/validate_critique.py critique.md --root <evidence-root>`.

## Output

- [critique.md](critique.md)

## Human check

Reject any finding that cannot point to evidence or name the missing evidence,
and reject any passage that fixes the work or approves the launch.
