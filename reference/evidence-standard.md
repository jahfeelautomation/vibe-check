# Evidence standard

Judge the support for a claim, not the apparent sophistication of the stack.

## Evidence hierarchy

From strongest to weakest for the exact property being claimed:

1. **Observed result:** a dated test, runtime response, restore drill, access
   denial, or other direct result tied to the reviewed version.
2. **Enforced configuration or code:** a cited control whose behavior is clear,
   plus evidence that the reviewed version is the deployed version when the
   claim concerns production.
3. **Recorded configuration:** a redacted platform, VPS, DNS, firewall, secret,
   monitoring, or backup setting tied to the deployment.
4. **Declared process:** a runbook, ICM contract, checklist, or instruction that
   says what should happen but does not prove it happened.
5. **Unrecorded assertion:** the builder says it happens.

Higher is not automatically better in every case. A direct code citation is
strong for code structure and weak for a firewall claim. Match evidence to the
property.

## Evidence labels

- `OBSERVED`: the artifact directly demonstrates the material point.
- `INFERRED`: the artifact makes the point plausible but leaves a boundary
  unobserved.
- `MISSING`: no supplied artifact supports the material point.

## Citation syntax

- Repository evidence: `relative/path.ext:line`
- Evidence-bundle record: `relative/record.md:line`
- Missing artifact: `MISSING: exact artifact or result needed`

Never cite a directory, product homepage, or vague statement such as "the code"
when a more exact location is available.

## Deployment neutrality

A VPS can expose operating-system, network, service, and recovery evidence that
some hosted platforms conceal. A hosted platform can expose immutable deploy
records and managed-control evidence that a hand-managed VPS may lack. Neither
deployment type proves safety by itself. State the evidence ceiling created by
what the platform makes observable.

## ICM evidence

When the claim includes maintainability, handoff, or ICM quality, inspect:

- whether the root routes a cold agent without hidden conversation context;
- whether each file or folder has one job;
- whether stable rules are separate from run-specific artifacts;
- whether an output is a human-editable handoff;
- whether a cold walk can complete the declared task from files alone.

An attractive folder tree is declared process. A preserved cold-walk transcript
and resulting artifact are stronger evidence.

