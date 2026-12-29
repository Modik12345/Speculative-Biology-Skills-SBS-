---
name: sbs-stage-handoff
description: Prepare or verify an SBS stage handoff. Use when closing a stage, recording DONE/PARTIAL/BLOCKED status, listing artifacts and tests, or preparing exact entry criteria for the next plan.
license: MIT
metadata:
  version: "1.0.0"
---

# SBS stage handoff

1. Read the current stage plan and the handoff template.
2. Record source branch/SHA, result branch/commit and pull-request URL.
3. List deliverables by repository path; distinguish completed artifacts from proposed or unverified integrations.
4. Report each test with exact command, PASS/FAIL/NOT RUN and evidence.
5. Never infer a passed test from a workflow file, schema example or upstream documentation.
6. Record expensive checks not run and why they are out of scope.
7. List missing inputs and state whether each blocks the next stage.
8. Use DONE only when every required deliverable and check is complete; otherwise use PARTIAL or BLOCKED.
9. Provide the next stage with exact schema IDs, immutable inputs, known limitations and a short first smoke test.
