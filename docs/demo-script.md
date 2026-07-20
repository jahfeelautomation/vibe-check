# 60-second demo script

**0:00 - 0:08**

"I built an authenticated client app with AI. It runs. My claim was that it was
ready to launch. Vibe Check edits that claim instead of trusting it."

**0:08 - 0:20**

Show `fixtures/flawed-app/launch-claim.md`, then the three small source files.

"The bundle says admins alone can delete records, no privileged secret reaches
the browser, and traffic is encrypted. The supplied evidence cannot support all
three."

**0:20 - 0:34**

Show `evidence/demo/flawed-critique.md`.

"Vibe Check returns only the three consequential faults. Each one points to the
claim, the exact evidence, why the claim overreaches, and the next evidence the
builder must produce. It never writes the fix."

**0:34 - 0:45**

Run:

`python tools/validate_critique.py evidence/demo/flawed-critique.md --root fixtures/flawed-app`

"The validator checks the promises a machine can check: structure, citations,
the finding limit, and recognized prohibited patterns. Human review still
enforces the no-rewrite and no-launch-blessing boundary. It does not pretend to
verify security."

**0:45 - 0:55**

Show the clean and missing-evidence critiques side by side.

"A clean case does not get fake findings. A missing-evidence case gets an honest
abstention."

**0:55 - 1:00**

"Working is not evidence. Vibe Check shows exactly where the launch claim stops
being supportable."
