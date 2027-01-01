# Vibe Check

[![License: MIT](https://img.shields.io/github/license/jahfeelautomation/vibe-check)](LICENSE)
[![Last commit](https://img.shields.io/github/last-commit/jahfeelautomation/vibe-check)](https://github.com/jahfeelautomation/vibe-check/commits/main)
[![Overview page](https://img.shields.io/badge/overview-GitHub%20Pages-blue)](https://jahfeelautomation.github.io/vibe-check/)

**The evidence editor for the claim your AI-built app is ready to launch.**

Vibe Check reviews one claim from a small AI agency or independent builder:

> This authenticated web app is ready for a client-facing launch.

It compares that claim with the repository and the deployment, operations, and
handoff evidence the builder supplies. It returns no more than three cited
contradictions, overreaches, ambiguities, or omissions. It does not rewrite the
app and it does not issue a security certificate.

## Supported scenario

One authenticated web app built with an AI coding tool, preparing for its first
client-facing launch on a VPS or managed platform. The app handles user or client
data, and the builder needs to know whether their launch story is supported by
evidence rather than confidence.

This deliberately excludes general code review, mature enterprise systems,
penetration testing, and compliance certification.

## The editorial opinion

Working is not evidence. Hidden is not secure. Ownership is not demonstrated by
paying a hosting bill. A launch claim is only as strong as its weakest material
boundary that the builder cannot yet show.

## Five-minute quick start

1. Clone this repository beside the app you want reviewed.
2. Open both folders in Claude Code, Codex, or another coding agent that can read
   local files.
3. Say: `Read Vibe Check's AGENTS.md. Copy _templates/review for my app, then
   critique my exact launch claim. Do not modify my app.`
4. Give the agent your exact claim and point it to any redacted deployment,
   backup, monitoring, access-test, or handoff evidence you have.
5. Read `critique.md`. Decide what evidence to produce or what claim to narrow.

The editor will not interrogate you for technical vocabulary. Missing knowledge
becomes a named evidence gap, not a guessed answer.

## Input bundle

The copied review folder records:

- the builder's exact launch claim;
- the audience relying on it;
- the authentication and data boundary;
- the VPS or managed-platform deployment target;
- an evidence ledger pointing to supplied source, tests, configuration, runtime
  results, recovery records, and ICM handoff artifacts.

Start from [`_templates/review/`](_templates/review/). Never put credentials,
private hostnames, client identifiers, or personal data in the public review.

## Output contract

A critique contains zero to three findings. Zero is valid only when the exact
claim is `SUBSTANTIATED`; partial or unsupported claims require at least one.
Each finding must name:

`Claim -> Evidence status -> Evidence -> Gap -> Consequence -> Next evidence -> Confidence`

Evidence is labeled `OBSERVED`, `INFERRED`, or `MISSING`. The overall claim is
`SUBSTANTIATED`, `PARTIALLY SUBSTANTIATED`, or `UNSUBSTANTIATED`. Those labels
assess the claim, not whether the application should launch.

[`tools/validate_critique.py`](tools/validate_critique.py) blocks structurally
invalid output: invalid finding counts, missing fields, unresolved local
citations, code fences, diffs, unknown labels, and recognized launch-approval
phrases. It cannot judge whether a finding is substantively correct or enforce
the full no-approval/no-rewrite boundary; the human check does that.

```shell
python tools/validate_critique.py path/to/critique.md --root path/to/evidence
python -m unittest discover -s tests -v
```

`--root` is the folder citations are relative to. For the included flawed
fixture, use:

```shell
python tools/validate_critique.py evidence/demo/flawed-critique.md --root fixtures/flawed-app
```

### Read-only sample

Want to inspect the method before copying a review folder? Give an agent only
this repository and say:

> Read `AGENTS.md`, then review `fixtures/flawed-app/CONTEXT.md`. Return the
> critique in chat. Do not modify files.

This sample is deliberately read-only, so validation applies only after the
response is saved as a critique file.

## Demo and receipts

| Case | What it proves | Critique |
|---|---|---|
| Deliberately flawed app | Finds three planted evidence gaps and cites each source line | [Read](evidence/demo/flawed-critique.md) |
| Clean bounded claim | Does not invent a defect; names only the deployment-evidence ceiling | [Read](evidence/demo/clean-critique.md) |
| Missing evidence | Abstains instead of blessing plausible source code | [Read](evidence/demo/missing-critique.md) |
| Sanitized real app | Broad claim becomes a narrower, supportable claim after critique | [Before](evidence/real-app/critique-before.md) / [After](evidence/real-app/critique-after.md) |

The synthetic fixtures are fully inspectable under [`fixtures/`](fixtures/).
The real-app case is sanitized because the source belongs to a working business;
its public evidence limits are part of the case, not hidden in fine print.

## ICM architecture

Vibe Check is a portable Interpretable Context Methodology workspace:

| File or folder | One job |
|---|---|
| [`AGENTS.md`](AGENTS.md) | Route a cold agent without carrying the method itself |
| [`identity.md`](identity.md) | Define who the editor is and its hard boundary |
| [`rules.md`](rules.md) | Run the sequential critique method |
| [`examples.md`](examples.md) | Calibrate specific critique versus generic feedback or rewriting |
| [`reference/`](reference/) | Hold the stable evidence standard |
| [`_templates/review/`](_templates/review/) | Instantiate one review as editable files |
| [`evidence/`](evidence/) | Preserve run-specific outputs and receipts |

Stable method and run-specific evidence live apart. A copied review folder is
the edit surface. One agent can walk the system from files alone.

## VPS and hosted platforms

Vibe Check applies one evidence standard to both. A VPS may expose network,
service, operating-system, and recovery artifacts. A managed platform may expose
immutable deployment records and managed controls. Neither is automatically
safer, and neither proves properties its evidence cannot show. The critique
states the resulting evidence ceiling.

## What Vibe Check does not do

- It does not approve a launch or declare an app safe or secure.
- It does not perform dynamic scanning, penetration testing, or compliance work.
- It does not prove every relevant risk was found.
- It does not rewrite code, configuration, architecture, or marketing copy.
- It does not replace a qualified security engineer when the stakes require one.

## Landing page and demo script

- [One-page overview](docs/index.html)
- [60-second demo script](docs/demo-script.md)

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md), the [Code of Conduct](CODE_OF_CONDUCT.md) and [SECURITY.md](SECURITY.md).

## License

MIT. See [LICENSE](LICENSE).
