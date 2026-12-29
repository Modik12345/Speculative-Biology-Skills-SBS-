# Stage handoff template

Copy this file for each completed stage. Use exactly one stage status:

- DONE: every in-scope deliverable and required check is complete; no unresolved issue prevents the next stage.
- PARTIAL: substantial work is complete, but at least one promised deliverable/input/check is unresolved. State whether the next stage may proceed and under what boundary.
- BLOCKED: a missing input, permission or failed prerequisite prevents meaningful completion.

## Header

- Stage / plan:
- Status:
- Date:
- Source branch and base SHA:
- Result branch and commit SHA:
- PR:
- Responsible reviewer / author approval:

## Deliverables

For each artifact, include path, purpose, current state and links to immutable sources where appropriate.

## Contracts and decisions

List schema IDs/versions, field ownership, units, spatial/time basis, epistemic status and compatibility decisions.

## Verification

| Command/check | Result | Evidence | Notes |
|---|---|---|---|
| | PASS / FAIL / NOT RUN | | |

Do not label a check PASS unless it was actually executed and its result inspected.

## Not run

Name each expensive or out-of-scope test, why it was not run, and the stage that owns it.

## Open issues

For each issue: impact, whether it blocks the next stage, owner and required decision/input.

## Next-stage entry criteria

List exact files, immutable inputs and tests available to the next stage. State what must not be assumed.
