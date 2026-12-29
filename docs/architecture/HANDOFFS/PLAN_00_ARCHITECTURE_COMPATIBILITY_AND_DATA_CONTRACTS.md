# Handoff — Plan 00: Architecture, compatibility and data contracts

**Status: DONE (Plan 00 scope)**  
**Date:** 2026-12-29  
**Base branch:** main  
**Base SHA:** c003c0469577af36d0eda10dc9ae7d8362f1c8b6  
**Result branch:** stage/00-architecture-compatibility-and-data-contracts  
**Pull request:** https://github.com/Modik12345/Speculative-Biology-Skills-SBS-/pull/1 (draft)  
**Scope:** architecture, host compatibility, metadata and schemas only. No scientific calculation or next-stage modelling.

## Completed artifacts

- Root AGENTS.md, README.md, .gitignore and lightweight CI requirements.
- Host compatibility decision for Codex, Claude Code and portable Agent Skills.
- Upstream compatibility register with exact repository commit and inspected-file SHAs.
- Independent biological classification axes and epistemic status policy.
- Common provenance, unit, spatial and temporal metadata definitions.
- Local environment boundaries and large-artifact policy.
- Explicit Specbio input/output boundary based on the verified Ellieworld skill, marked design-only/unverified; source SHA and GPL-3.0 license recorded.
- Stage handoff template and this handoff.
- Versioned JSON Schema registry with eleven data contracts plus a run manifest.
- Two canonical portable skills for contract authoring and stage handoffs.
- Lightweight repository, schema and result-index validation tools; CI, result-validation and release workflows.

## Additional Specbio source

- `wizzeh/skills@c22571cddec23943a31f88e24ce0b7e0be3dd7c2`; Specbio SKILL.md blob `7e2b13743764adf18a10fa47e850f31097a71a05`; constraints blob `cb3072f9449f7684825315a9fae07e176cbc474a`; upstream root license GPL-3.0.
- Historical SBS integration plan recovered from the author's Library and added unchanged to this branch at `docs/speculative-biology-skills/reference/PLAN_specbio_worldcodex_integration.md`.

## Confirmed upstream revisions

- Worldbuilding Codex: alainator/worldcodex@4f58f2b42fb6bdb5efbfd24839f91298670c0e39.
- K-Dense Scientific Agents: K-Dense-AI/scientific-agents@98c7fae46648724e1a43a1f2b207b0c82fcc462e.
- K-Dense Scientific Agent Skills: K-Dense-AI/scientific-agent-skills@cf1d86a151032053f89089b79f24642240b754cb.
- Geoscience Skills: SteadfastAsArt/geoscience-skills@81c17ba244debed880342cdebd2b5eb46deba8f8.
- VPLanet v2.6.2: 2d0af33671aab6e1a8e66de7bd26584f8f5aaa44.
- BurnMan v3.2: 5373809ad63b40ea76265a633872fbeb75cc3c37.
- ASPECT v3.1.0: 0d97d2d3311154ca3f01d801b18f3945dc8b8bad.
- Landlab v2.12.0: 1cc25c777dc73c1fe83645f1f1c6356f82ff56d6.
- ExoPlaSim: PyPI latest 3.4.2 (2025-01-02); official docs identify 3.4.2; inspected GitHub release tag v3.4.1; inspected source commit 348d4795d04759e2c1acc3624263aec339faf6a5 declares 3.4.2 in pyproject metadata. These channels are recorded separately; exact install artifact/commit must be pinned.
- Discopt Speciation current main: 3a28368b0a0096e00304705b299b936cade770f9; release v0.2.0.

## Verification

| Check | Result | Evidence / notes |
|---|---|---|
| Repository, schema definitions, skills/frontmatter, local Markdown links and pinned Actions | PASS | PR run `CI` #12 (52482139352), job `contracts-and-skills`; `python tools/validate_repo.py` completed successfully on head `f459811cebb201645090caed04f719fd33f882fc`. |
| Contract/unit and fixture tests | PASS | Same CI job: `python -m unittest discover -s tests -v`; 12 tests ran, all passed (`Ran 12 tests in 0.516s`, `OK`). |
| Result-index validator | PASS (empty initial index) | PR run `Validate result manifests` #12 (52482139214): 0 manifests checked, 0 errors; report uploaded as Actions artifact. |
| Pull-request GitHub Actions | PASS | CI run 52482139352 and Validate result manifests run 52482139214 both completed with conclusion `success`. |
| Release packaging workflow | NOT RUN — not a Plan 00 blocker | Tag-triggered; no release tag was created. Workflow definition is present; release artifact packaging belongs to a future release. |
| Solver smoke tests | NOT RUN — out of scope | Plan 00 explicitly does not run scientific models; adapters are accurately marked designed/unverified. |
| Codex/Claude live host invocation | NOT RUN — not claimed | Plan 00 defines the host boundary and responsibility mapping from source inspection. It does not claim end-to-end live host parity. |

## Resolved findings and remaining limits

1. **Historical integration plan:** restored from the author's saved project materials and committed unchanged to `docs/speculative-biology-skills/reference/PLAN_specbio_worldcodex_integration.md`. The prior absence from `main` was a missing-copy issue, not a missing or unknown source document.
2. **Ellieworld provenance:** the public upstream `wizzeh/skills` repository contains an Ellieworld-specific Agent Skill and condensed planetary constraints, but not the source world's full phylogeny, naming lexicon, bestiary or world/ecology documents. No authoritative public Ellieworld repository was identified in the checked sources. This limits a complete legacy fixture in Plans 09–10; it is not a blocker to Plan 00 or Plan 01. The later plans now explicitly require a `PARTIAL` fixture when canonical source material is unavailable and prohibit invented canon.
3. **ExoPlaSim versions:** PyPI's latest published package is 3.4.2 (2025-01-02), and the official docs are labelled 3.4.2. The inspected GitHub release tag v3.4.1 and source commit metadata are separate version channels. The PyPI sdist SHA-256 is recorded in the compatibility register; Plan 05 must pin and verify that archive or an immutable source commit.
4. **Landlab grid evidence:** the official IcosphereGlobalGrid example demonstrates `FlowAccumulator` with `DepressionFinderAndRouter`. This is limited evidence only. Erosion, hillslope diffusion, sediment transport/deposition and coastline components remain untested on the SBS target grid; Plan 06 owns their component-level smoke tests, scaling checks and water/sediment budgets.

**Closure decision:** the Plan 00 acceptance criteria are met: architecture, contracts, host responsibility mapping, version/status register, environment boundaries, artifact policy, repository layout, CI/validation workflows and handoff are present and validated. The NOT RUN items above do not violate Plan 00's scope; they remain explicit future execution/verification tasks. PR #1 remains Draft and awaits author review/merge; `main` has not been modified.

## Plan 01 entry package

- Start from the v1 StellarSystem definition in schemas/v1/registry.schema.json.
- Recheck VPLanet v2.6.2 source/build and stage-specific modules.
- Design the VPLanet input/output adapter as a file-oriented boundary; do not install solver dependencies in CI.
- Produce a local minimal smoke case and populate a run manifest with exact units, epoch, source SHA and tool/build version.
- Do not invent a Specbio API or run later stages.
