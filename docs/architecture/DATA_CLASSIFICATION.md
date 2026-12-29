# Classification and canon policy

This policy is required before biological records are designed. A single taxonomy or tag must not collapse ancestry, inherited state, ecological role and environmental exposure into one category.

## Independent axes

### 1. Phylogenetic / lineage axis

Represents hypotheses or evidence about descent and branching relationships.

- Stable key: lineage_id.
- Parentage is a directed ancestry relation, not inferred from superficial resemblance or shared habitat.
- Store a tree/network reference, inference method, input sequence/character dataset, rooting, sampling and uncertainty where relevant.
- A gene tree is not automatically a species tree. A missing tree does not imply absence of ancestry.
- Horizontal gene transfer, hybridisation, reticulation and uncertain branching must be representable; do not force every history into a fully resolved bifurcating tree.

### 2. Inherited-trait axis

Describes traits carried by an organism or lineage and the evidence for how they arise or are transmitted.

- Stable key: trait_id; attach observations to organism_id and, when supported, lineage_id.
- Keep phenotype/observation, genotype or mechanistic basis, inheritance mode and environmental/developmental plasticity separate.
- Inheritance mode is an evidence-backed annotation (for example vertical, horizontal, maternal, symbiotic, epigenetic, developmental or unknown), not a shortcut for assigning phylogeny.
- A shared trait alone does not establish a common recent ancestor.

### 3. Functional, ecological, environmental and cognitive annotations

These are contextual relationships, not ancestry labels.

- Functional role: what the organism/process does in a stated context (trophic role, metabolism, substrate use, symbiosis, engineering of habitat).
- Ecological relation: interaction, resource flow, competition, predation, mutualism, dispersal, succession or disturbance.
- Environmental envelope: measured or inferred tolerances and dependencies against named fields and units (temperature, pressure, salinity, pH, redox, water activity, radiation, substrate, etc.).
- Cognitive annotation: sensory, learning, memory, prediction, communication and decision capabilities with evidence and species/individual context.
- These annotations may vary over life stage, season, epoch, environment and population.

## Epistemic status

Every assertion uses one of four epistemic states:

| Status | Meaning |
|---|---|
| canon | Explicitly approved as part of the project's current canon |
| derived | Produced by an identified method from stated inputs and assumptions |
| hypothesis | Plausible but not yet sufficiently constrained/verified |
| unknown | No defensible value is currently available |

A software check result (passed/failed) is a separate validation field. It must not promote a hypothesis to canon.

## Identity rules

- universe_id, system_id, planet_id, epoch_id, grid_id, run_id, biome_id, lineage_id, and organism_id are stable identifiers.
- IDs are opaque and immutable. Human-readable names/labels may change and are not keys.
- Parent references must resolve within a known universe and must not create self-parenting or cycles in lineage graphs.
- A split, merge, or reinterpretation creates a new version/relationship record; it does not silently recycle an ID.

## Generative phenomena guardrail

A phenomenon is a separately modelled/observed effect with stated conditions and mechanism status. It is not a licence to introduce a physical contradiction. Do not require one phenomenon per biome. Full generative-phenomenon modelling and audits belong to Plan 12; the v1 schema is intentionally a thin interface only.
