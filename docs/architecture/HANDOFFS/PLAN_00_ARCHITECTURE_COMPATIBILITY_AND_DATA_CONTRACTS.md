# Handoff — Plan 00: Architecture, compatibility and data contracts

**Status: PARTIAL**  
**Date:** 2026-12-29  
**Source branch:** main  
**Source SHA:** c003c0469577af36d0eda10dc9ae7d8362f1c8b6  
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

## Confirmed upstream revisions

- Worldbuilding Codex: alainator/worldcodex@4f58f2b42fb6bdb5efbfd24839f91298670c0e39.
- K-Dense Scientific Agents: K-Dense-AI/scientific-agents@98c7fae46648724e1a43a1f2b207b0c82fcc462e.
- K-Dense Scientific Agent Skills: K-Dense-AI/scientific-agent-skills@cf1d86a151032053f89089b79f24642240b754cb.
- Geoscience Skills: SteadfastAsArt/geoscience-skills@81c17ba244debed880342cdebd2b5eb46deba8f8.
- VPLanet v2.6.2: 2d0af33671aab6e1a8e66de7bd26584f8f5aaa44.
- BurnMan v3.2: 5373809ad63b40ea76265a633872fbeb75cc3c37.
- ASPECT v3.1.0: 0d97d2d3311154ca3f01d801b18f3945dc8b8bad.
- Landlab v2.12.0: 1cc25c777dc73c1fe83645f1f1c6356f82ff56d6.
- ExoPlaSim current source: 348d4795d04759e2c1acc3624263aec339faf6a5; source metadata says 3.4.2 while latest release tag checked is v3.4.1.
- Discopt Speciation current main: 3a28368b0a0096e00304705b299b936cade770f9; release v0.2.0.

## Verification

| Check | Result | Evidence / notes |
|---|---|---|
| Repository, schema definitions, skills/frontmatter, local Markdown links and pinned Actions | PASS | Latest PR run `CI` #5 (52479053975), job `contracts-and-skills`; `python tools/validate_repo.py` printed `Repository validation passed.` |
| Contract/unit and fixture tests | PASS | `python -m unittest discover -s tests -v`; 12 tests ran, all passed (`Ran 12 tests in 0.445s`, `OK`). |
| Result-index validator | PASS (empty initial index) | `python tools/validate_results.py --report ...`; latest PR run `Validate result manifests` #5 (52479053904): 0 manifests checked, 0 errors; report uploaded as Actions artifact. |
| Pull-request GitHub Actions | PASS | `CI` run 52479053975 and `Validate result manifests` run 52479053904 both completed with conclusion `success` on the then-current PR head. |
| Release packaging workflow | NOT RUN | Tag-triggered; no release tag was created as part of Plan 00. |
| Solver smoke tests | NOT RUN | Explicitly outside Plan 00; no scientific models executed. |
| Codex/Claude live host invocation | NOT RUN | Host mapping is source-inspection/design only; no live runtime test was claimed. |

## Unresolved / why PARTIAL

1. The master-plan says the prior `PLAN_specbio_worldcodex_integration.md` was retained, but the file is absent from the checked target `main`. Search of indexed code in both connected accounts found only the references in the master-plan and Plan 00; no retrievable source copy was identified.
2. The linked Specbio skill repository is identified, but the authoritative Ellieworld project repository containing the world/biology documents and any executable project integration remains unidentified. A similarly named repository (`AzoeDesarrollos/SpecBio`) was inspected and excluded as unrelated. Its API and data model must not be inferred from this proposed SBS boundary.
3. ExoPlaSim source metadata and latest published release tag differ (3.4.2 versus v3.4.1); the actual stage run must pin the selected immutable source.
4. Per-grid Landlab component support, especially any icosphere workflow, remains untested.

These issues do not block Plan 01: the stellar-system input contract and environment policy can be used without choosing a Specbio implementation. They do block declaring the complete downstream integration chain verified.

## Plan 01 entry package

- Start from the v1 StellarSystem definition in schemas/v1/registry.schema.json.
- Recheck VPLanet v2.6.2 source/build and stage-specific modules.
- Design the VPLanet input/output adapter as a file-oriented boundary; do not install solver dependencies in CI.
- Produce a local minimal smoke case and populate a run manifest with exact units, epoch, source SHA and tool/build version.
- Do not invent a Specbio API or run later stages.
