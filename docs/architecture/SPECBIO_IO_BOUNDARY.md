# Specbio I/O boundary — status: design only / implementation unverified

## Verified upstream skill

The Specbio source linked from the master-plan is [wizzeh/skills](https://github.com/wizzeh/skills), pinned for this inspection to commit `c22571cddec23943a31f88e24ce0b7e0be3dd7c2` (2026-09-05).

- [`skills/specbio/SKILL.md`](https://github.com/wizzeh/skills/blob/c22571cddec23943a31f88e24ce0b7e0be3dd7c2/skills/specbio/SKILL.md), blob `7e2b13743764adf18a10fa47e850f31097a71a05`.
- [`skills/specbio/references/constraints.md`](https://github.com/wizzeh/skills/blob/c22571cddec23943a31f88e24ce0b7e0be3dd7c2/skills/specbio/references/constraints.md), blob `cb3072f9449f7684825315a9fae07e176cbc474a`.
- Repository root license is **GPL-3.0** (blob `f288702d2fa16d3cdf0035b15a9fcbc552cd88e7`). The target SBS repository is MIT-licensed. Plan 00 therefore records upstream links and hashes but does not vendor or copy the upstream skill text. Recheck licensing before any derivative adaptation or redistribution.

## What this skill actually is

The checked skill is a portable organism-design workflow for the specific Ellieworld setting. It asks the agent to read the project's phylogeny, naming-morpheme, bestiary and world/ecology documents; then it follows niche selection → phylogenetic placement → organism design → naming → physical-constraint validation → evolutionary critique. Its output is a detailed Markdown organism profile, not a generic structured data API.

The linked `wizzeh/skills` repository tree contains the skill and its `constraints.md` reference, but not the other linked worldbuilding documents (`phylogeny.md`, `naming-morphemes.md`, `mat-bestiary.md`, `ocean-ecology.md`, `ellieworld.md` and the IR-photosynthesis design). The skill names these documents as inputs but does not vendor them into its own public tree. No executable biology package, CLI, solver or native JSON input/output schema was found in that source repository. It must not be described as a numeric solver or as a complete self-contained Ellieworld project.

The constraints reference hard-codes Ellieworld facts including 1.95 g gravity, tidal locking, IR-only stellar illumination, atmospheric pressure/composition, ocean mixing and mineral/biomaterial constraints. These are world-profile values, not universal biology rules. Plan 09 already states that they must be preserved in an Ellieworld profile/regression fixture while the portable skill is made world-agnostic. Plan 00 does not carry out that refactor.

## Ellieworld provenance and evidence limits

Ellieworld is the specific speculative world for which the upstream Specbio skill was authored. It is not, based on the inspected materials, a separate software package or solver dependency. The upstream `constraints.md` is a compact summary of selected planetary/environmental assumptions; it is not the complete world canon and does not contain the phylogeny, naming lexicon, bestiary or full ecology.

The historical SBS integration plan is now preserved at [`docs/speculative-biology-skills/reference/PLAN_specbio_worldcodex_integration.md`](../speculative-biology-skills/reference/PLAN_specbio_worldcodex_integration.md). This historical design document is distinct from the original Ellieworld worldbuilding source. The latter remains unidentified in the accessible public source tree. The missing original documents must not be reconstructed from inference or replaced with invented taxa.

For Plans 09–10, a partial regression fixture may be made only from explicitly documented constraint facts and must be labelled `PARTIAL`; a full Ellieworld biology regression requires the canonical world/biology documents or an author-approved export. This does not block Plan 00 contract architecture or Plan 01.

## Intended place in the SBS stage chain

The master-plan assigns Specbio the specialist biological stage after the planetary environment and spatial biogeography have been assembled:

`WorldBiogeographyInput → Specbio skill/workflow → WorldBiologyOutput`

The input is not a climate-only biome label. It is a versioned spatial/temporal registry containing biome and ecoregion geometry, environmental envelopes, substrate/chemistry context, barriers and corridors, time coverage, grid identity and confidence/provenance.

The output is expected to describe lineage/phylogeny, organisms, inherited-trait annotations, functional/ecological roles, population or range distributions, environmental tolerances and provenance. Those axes must remain independently queryable. The current upstream skill supplies an organism prose template and qualitative evolutionary workflow; the structured record and adapter belong to the future SBS integration.

## SBS-side contract in Plan 00

Plan 00 provides proposed SBS-side boundary types:

- Input: `WorldBiogeographyInput`.
- Output: `WorldBiologyOutput`.
- Shared stable IDs: `universe_id`, `planet_id`, `epoch_id`, `grid_id`, `biome_id`, `lineage_id`, `organism_id`.
- Shared metadata: field references, units, uncertainty, time/spatial context, provenance and epistemic status.

These are SBS contracts, not a claim that the upstream Specbio skill currently accepts or emits these JSON objects. The intended mapping is an adapter around a skill workflow, not an invented solver API.

## Gate before Plan 09 implementation

1. Ask the author to identify the authoritative Ellieworld source or provide a canonical export of the missing biology/world documents. If not available, proceed only with a clearly labelled partial fixture; do not infer missing canon.
2. Use the historical integration plan already preserved at `docs/speculative-biology-skills/reference/PLAN_specbio_worldcodex_integration.md`; do not search for it as an external upstream repository.
3. Inspect real records, naming conventions, phylogeny representation, existing persistence, IDs, license boundaries and tests.
4. Inventory every Ellieworld-specific assumption in the existing skill/docs; move those into a versioned Ellieworld world profile without deleting the data.
5. Define world-agnostic inputs and structured organism/lineage/ecology outputs against the SBS schemas.
6. Keep the current Ellieworld design as a regression fixture and add at least one radically different world input test.
7. Test skill discovery and behavior in Codex and any Claude Code adapter separately; do not claim host parity from Markdown portability alone.

The missing original Ellieworld documents block a complete evidence-based fixture and a fully verified Specbio port/refactor. They do not block Plan 00 architecture, Plan 01 stellar-system work, or other stages that do not consume Ellieworld biology.
