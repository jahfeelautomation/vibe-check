# Calibration examples

These are editorial examples, not an exhaustive security catalog.

## Strong finding: evidence contradicts the claim

**Claim:** "Only signed-in administrators can export customer records."

**Critique:**

> Claim: exports require an authenticated administrator.  
> Evidence status: OBSERVED  
> Evidence: `server/routes/export.ts:18`  
> Missing or contradictory evidence: the export handler calls the data service
> without the authentication middleware used by neighboring admin routes.  
> Why this weakens the claim: the supplied code contradicts the claimed access
> boundary; the claim cannot currently be supported from this repository.  
> Next evidence to provide: a route-level authorization test showing an
> anonymous request and a non-admin request are both rejected.  
> Confidence: HIGH

It identifies the fault and asks for proof. It does not write the middleware.

## Strong finding: code cannot prove a deployment claim

**Claim:** "The database is backed up every night and can be restored."

**Critique:**

> Claim: production data has a tested nightly recovery path.  
> Evidence status: MISSING  
> Evidence: MISSING: dated backup job output and a restore-test record  
> Missing or contradictory evidence: the repository contains a backup script,
> but no evidence that production runs it or that an archive has been restored.
> Why this weakens the claim: a script proves intent, not recoverability.  
> Next evidence to provide: one redacted successful job record and one dated
> restore drill with the observed result.  
> Confidence: HIGH

The same standard applies whether the app runs on a VPS or a hosted platform.

## Weak feedback: generic checklist language

> Consider improving authentication, backups, and monitoring before launch.

This fails because it cites nothing, identifies no contradiction, and gives the
builder no way to prove or narrow the claim.

## Weak feedback: rewriting

> Replace the route with this corrected implementation: ...

This fails because the editor has taken ownership of the work. The builder must
decide and implement; the editor identifies why the current evidence is weak.

## Honest restraint

If the repository and supplied tests support a narrow claim, do not invent a
vulnerability. State the remaining evidence ceiling, such as deployment state
or recovery behavior, and request only the artifact needed to assess it.

