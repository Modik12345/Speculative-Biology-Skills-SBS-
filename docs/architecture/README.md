# Architecture

## Contract ownership

The producer owns the meaning, units, coordinate/time basis, provenance and validation evidence for every field it writes. The consumer may reject or transform an input, but any transformation must be represented by a new output and provenance record. The schema registry is maintained centrally; the stage that first produces each record owns the implementation and its fixture.

| Contract | Producer / owner | Main implementation | First consumers |
|---|---|---|---|
| `StellarSystem` | Plan 01 | VPLanet file adapter; stellar/orbital context | Planetary baseline |
| `PlanetaryBaseline` | Plan 02 | Orbital/planet parameter synthesis from Plan 01 and author inputs | BurnMan, ASPECT |
| `PlanetInteriorOutput` | Plan 02 | BurnMan adapter; layer, phase and radial profiles | ASPECT, surface geology |
| `GeodynamicOutput` | Plan 03 | ASPECT adapter; time-dependent solver fields and diagnostics | Initial surface, climate |
| `InitialSurfaceMap` | Plan 04 | Geological/surface assembly adapter | ExoPlaSim |
| `WorldClimateOutput` | Plan 05 | ExoPlaSim adapter; climate means/variability and forcing metadata | Hydrology, biogeography |
| `WorldHydrologyOutput` | Plan 06 | Landlab adapter; flow, catchments, erosion and storage | Geochemistry, biogeography |
| `WorldGeochemistryOutput` | Plan 07 | Discopt Speciation adapter; equilibrium species and phase fields | Biogeography |
| `WorldBiogeographyInput` | Plan 08 | Spatial registry assembling previous outputs | Specbio |
| `WorldBiologyOutput` | Plans 09–10 | Specbio portability adapter and biology workflow | Worldbuilding Codex |
| `GenerativePhenomenon` | Plan 12 | Cross-domain phenomenon registry and audit | Codex, integration tests |
| `RunManifest` | Every stage | Run wrapper / producing stage | Provenance, result validation and release |

An adapter is not considered implemented until it has a minimal fixture-based round trip or an explicit solver smoke test. This table assigns future ownership; it does not mark those adapters as implemented.

## Architecture documents

| Document | Responsibility |
|---|---|
| [Host compatibility](HOST_COMPATIBILITY.md) | Codex, Claude Code and portable Agent Skills |
| [Compatibility register](COMPATIBILITY_REGISTER.md) | Pinned upstreams, version discrepancies and integration status |
| [VPLanet adapter](VPLANET_ADAPTER.md) | Plan 01 VPLanet v2.6.2 interface, output mapping, capability limits and local run boundary |
| [Classification policy](DATA_CLASSIFICATION.md) | Phylogeny, inherited traits and functional/ecological annotations |
| [Provenance and spatial metadata](PROVENANCE_AND_SPATIAL_DATA.md) | Common metadata, units, grids, epochs and field references |
| [Local execution and artifacts](LOCAL_EXECUTION_AND_ARTIFACTS.md) | Isolated environments, local runs and artifact handling |
| [Specbio boundary](SPECBIO_IO_BOUNDARY.md) | What SBS expects from and provides to Specbio |
| [Stage handoff template](STAGE_HANDOFF_TEMPLATE.md) | Repeatable stage completion record |
| [Plan 00 handoff](HANDOFFS/PLAN_00_ARCHITECTURE_COMPATIBILITY_AND_DATA_CONTRACTS.md) | Findings, deliverables, checks and unresolved inputs |

The versioned contracts are defined in [schemas/v1/registry.schema.json](../../schemas/v1/registry.schema.json). They are interface contracts, not solver outputs or proof that an adapter has run.
