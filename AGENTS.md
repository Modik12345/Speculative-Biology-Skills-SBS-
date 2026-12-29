# Repository instructions

## Scope and authority

- Read the master plan and the current stage plan before changing project architecture.
- Work only inside the active stage. Do not start downstream scientific modelling as an incidental task.
- Treat the author-approved master plan and stage plans as the project requirements. Do not silently rewrite canon, assumptions, or scientific inputs.
- Keep unknowns explicit. Do not fabricate upstream repositories, versions, solver capability, numerical outputs, or test results.
- Open a stage branch and a pull request; do not make stage changes directly on main.

## Bounded research and source reuse

- Research only what is required to satisfy an explicit task or acceptance criterion in the active stage. Do not expand the investigation into adjacent topics merely because they might be interesting or useful later.
- Reuse sources, URLs, repository paths, versions, and compatibility findings already recorded in the repository or current handoff. Do not search for or fetch the same source again unless its contents may have changed, the existing reference is broken/incomplete, or the task explicitly requires independent re-verification.
- Do not repeatedly search for an item after a reasonable, documented search has failed. Record the search scope, queries/locations checked, date, and outcome once; mark the item as unavailable/unverified and continue with the work that can be completed.
- Do not invent additional search avenues, mirror hunts, speculative filenames, or alternative sources to eliminate every unknown. Further investigation of a documented gap requires an explicit instruction from the user or a concrete reason that could materially change an active-stage decision.
- Distinguish "not found in the sources checked" from "does not exist". Never present a bounded negative search as proof of non-existence.
- When a required external source is unavailable, use only verified available material, preserve provenance, mark missing facts as unknown, and define a limited fixture/placeholder only if the active plan permits it. Do not fabricate canon or block unrelated acceptance criteria indefinitely.

## Stage boundaries and stop conditions

- A task is bounded by the single active stage named by the user or the current approved handoff. Do not perform work from a later stage in the same run/chat unless the user explicitly asks for it.
- Do not automatically start, partially implement, research, scaffold, or prepare the next plan after completing the active plan. This prohibition includes "while we're here" improvements and downstream tasks that appear to be obvious follow-ups.
- Once the active stage's acceptance criteria are met, run only its required verification, update its handoff/status, summarize completed work and remaining out-of-scope items, and STOP. Wait for the user's explicit instruction before opening or starting another stage.
- If the active stage cannot be completed, report the exact blocker, evidence, and smallest required user decision. Do not silently switch to another stage.
- A mention of later plans in documentation is for dependency tracking only; it is not authorization to execute them.

## Data and science

- Every scientific value must carry units, a method/source, provenance, uncertainty or an explicit reason why uncertainty is unavailable, and an epistemic status.
- Keep canon, derived, hypothesis, and unknown distinct. Software validation status is not epistemic status.
- Distinguish ancestry/phylogeny from inherited traits and from ecological, functional, environmental, or cognitive annotations.
- Every map/array must declare its body-fixed reference frame, grid/version, coordinate units, epoch/time basis, resolution, mask and null semantics. Never assume Earth coordinates or EPSG:4326.
- Never translate a model output into a different physical quantity by relabelling units. In particular, ASPECT dynamic topography is not automatically an absolute DEM, and ExoPlaSim topomap stores geopotential height (m²/s²), not elevation in metres.
- A skill or expert profile is not a numerical solver. A file-format agreement is not proof that a data adapter works.

## Skills and host compatibility

- Canonical project skills live in .agents/skills/<skill-name>/SKILL.md and follow the Agent Skills format.
- Host-specific commands, hooks, permissions, and orchestration are separate adapters. Do not copy Claude Code configuration and claim it is native Codex functionality.
- Reuse the Worldbuilding Codex responsibility model by reference; do not import its runtime files or alter its canon.
- The upstream designing-worlds skill currently calls for one paradox per biome. That instruction conflicts with SBS Plan 00: do not require or generate physical contradictions or a paradox per biome.
- Keep expert profiles and library-specific skills pinned to the source repository and commit recorded in the compatibility register.

## Verification and changes

- Run repository/schema/fixture checks after changing contracts or skills.
- Record exactly which checks ran, their commands, results, and what was not run.
- Keep raw solver outputs under ignored runs/; commit only small reviewed fixtures and manifests/index records.
- Update the active stage handoff before declaring a stage complete.
