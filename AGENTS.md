# Repository instructions

## Scope and authority

- Read the master plan and the current stage plan before changing project architecture.
- Work only inside the active stage. Do not start downstream scientific modelling as an incidental task.
- Treat the author-approved master plan and stage plans as the project requirements. Do not silently rewrite canon, assumptions, or scientific inputs.
- Keep unknowns explicit. Do not fabricate upstream repositories, versions, solver capability, numerical outputs, or test results.
- Open a stage branch and a pull request; do not make stage changes directly on main.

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
