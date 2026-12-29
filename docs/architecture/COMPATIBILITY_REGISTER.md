# Compatibility register

Checked on **2026-12-29**. A version, source commit, or schema reference is evidence of what was inspected; it is not evidence that the SBS adapter was executed. Recheck pinned versions at the start of the stage that installs or runs each tool.

## Skill hosts and expert guidance

| Source | Checked revision | Role | Status in SBS |
|---|---|---|---|
| [Worldbuilding Codex](https://github.com/alainator/worldcodex) | 4f58f2b42fb6bdb5efbfd24839f91298670c0e39 (master, 2026-05-03) | Claude Code commands/hooks/agents and worldbuilding skills | Reference-only; host-specific adapter required |
| [K-Dense Scientific Agents](https://github.com/K-Dense-AI/scientific-agents) | 98c7fae46648724e1a43a1f2b207b0c82fcc462e (main, 2026-10-02) | Expert profiles; selected AGENTS.md files | Consultation-only; not solvers |
| [K-Dense Scientific Agent Skills](https://github.com/K-Dense-AI/scientific-agent-skills) | cf1d86a151032053f89089b79f24642240b754cb (main, 2026-12-28) | Library/workflow-specific portable skills | Reference-only; distinct from Scientific Agents |
| [Geoscience Skills](https://github.com/SteadfastAsArt/geoscience-skills) | 81c17ba244debed880342cdebd2b5eb46deba8f8 (main, 2026-12-20) | Selected GIS/geoscience procedures | Router + selected skills only; MIT upstream |

### Exact Worldbuilding Codex files inspected

All listed blob SHAs were fetched from the checked tree above.

| Path | Blob SHA |
|---|---|
| CLAUDE.md | a28a5918baea484fabef4019ff6885ce1894b22b |
| .claude/settings.json | bf0c40440d4236db4b0363b3d847f562ffcc2a18 |
| .claude/commands/civilization-build.md | 83871ceb98c9978636be6b2a422f0595167c6338 |
| .claude/hooks/bootstrap.md | 2928fe28a37adb223d249b3eb9ecbba548167244 |
| .claude/hooks/skill-eval.md | 5244add85ad9f2919341539e434b1d42682c6886 |
| .claude/skills/designing-worlds/SKILL.md | 5e99106830fa9737cfee820f9561c853b89c304c |
| .claude/skills/planning-worldbuilding/SKILL.md | b1f05734193ad80b98ffb05a31bfe7efdcc53c99 |
| .claude/skills/interrogating-design/SKILL.md | 5a8fac1bf1209976fafb91e46fd5a0c996f77f36 |
| .claude/skills/canon-rules/SKILL.md | bfb77690900e7c7ed8c7369fa2cdaffb123dfbc5 |
| .claude/skills/auditing-physics/SKILL.md | 25816c942617a05c643e8a07568f87decbd8e6dd |
| .claude/skills/auditing-canon/SKILL.md | f5349387068ee2f87ab40bc86f9757bf37f8f041 |
| .claude/skills/writing-science/SKILL.md | 5f1d4b98a768b5f3074eefd10800fd37cf1f68b0 |
| .claude/skills/verifying-completion/SKILL.md | 5ed498222ab5bc90a951c941624476fbd8640905 |

### Exact K-Dense expert-profile files inspected

Each file is pinned to K-Dense-AI/scientific-agents@98c7fae46648724e1a43a1f2b207b0c82fcc462e.

| Profile | Path | Blob SHA |
|---|---|---|
| Astronomer | scientific-agents/astronomer/AGENTS.md | 08fc8742834a025ce778c46bb1d496196b9ce7ea |
| Stellar astrophysicist | scientific-agents/stellar-astrophysicist/AGENTS.md | 9edfae815070930bfb00d379dcd731e19b1e4ef1 |
| Astrodynamicist | scientific-agents/astrodynamicist/AGENTS.md | 0d094d70cf91970fd8a853ae26b3a901c5ef062d |
| Planetary geologist | scientific-agents/planetary-geologist/AGENTS.md | 0caf9a98a6be973003103f6adf71509470611d3b |
| Geophysicist | scientific-agents/geophysicist/AGENTS.md | a7ff0a2be2b712b064416fa7d950299ba442d521 |
| Petrologist | scientific-agents/petrologist/AGENTS.md | 80639680eea4a3ce64d97648796017f7472a55a1 |
| Geochemist | scientific-agents/geochemist/AGENTS.md | 85ce5cb679cc0e43369722285f7f374c03242f68 |
| Hydrologist | scientific-agents/hydrologist/AGENTS.md | ec3e2e2ed7dc41faedbd65c77ce2dc3b76fd24b1 |
| Climatologist | scientific-agents/climatologist/AGENTS.md | fbd2bbe266c3b4fd4c16833dfdcc76d53e2bdc52 |
| Astrobiologist | scientific-agents/astrobiologist/AGENTS.md | 57e26ecef80f176b15b9640bd440a5f703e3efc7 |
| Biogeochemist | scientific-agents/biogeochemist/AGENTS.md | 665fcc2e4a78fcace3d76cc230a2d61a6bd3c6ec |
| Volcanologist | scientific-agents/volcanologist/AGENTS.md | 66a60e922e69dae73ff8defe1ad13eb714e763c8 |

### Specbio organism-design skill

- Repository: [wizzeh/skills](https://github.com/wizzeh/skills), branch `main`, inspected commit `c22571cddec23943a31f88e24ce0b7e0be3dd7c2` (2026-09-05).
- [`skills/specbio/SKILL.md`](https://github.com/wizzeh/skills/blob/c22571cddec23943a31f88e24ce0b7e0be3dd7c2/skills/specbio/SKILL.md) blob SHA: `7e2b13743764adf18a10fa47e850f31097a71a05`.
- [`skills/specbio/references/constraints.md`](https://github.com/wizzeh/skills/blob/c22571cddec23943a31f88e24ce0b7e0be3dd7c2/skills/specbio/references/constraints.md) blob SHA: `cb3072f9449f7684825315a9fae07e176cbc474a`.
- Repository root `LICENSE` blob SHA `f288702d2fa16d3cdf0035b15a9fcbc552cd88e7`: **GPL-3.0**. SBS root license is MIT; do not copy this skill or its constraint prose into the MIT repository unless licensing/permission is resolved. Current work keeps links and source pins only.
- The skill is explicitly for Ellieworld. It requires world-specific documents (phylogeny, naming morphemes, mat bestiary, planet/ecology notes) which are not present in the inspected `wizzeh/skills` tree. The skill describes a prose organism profile and validation checklist; it is not a standalone biological solver or a general input/output API.
- It hard-codes Ellieworld parameters such as 1.95 g surface gravity, tidal lock, IR-only illumination, atmospheric/ocean conditions and chemistry. Those parameters must become an Ellieworld profile/fixture in Plan 09, not global defaults.
- Plan 09 in the target repository explicitly defines the world-agnostic refactor and preservation of Ellieworld regression fixtures. Plan 00 creates the SBS-side boundary only; no refactor is performed here.

### Other selected skill sources

- K-Dense root AGENTS.md blob 9d9a12efedffba81a23fe209ef9ce2cc427e7368; the repo explicitly says skills are narrow package/workflow-specific skills and excludes broad orchestrators.
- uncertainty-and-units/SKILL.md blob 28bcc333961e29f41681a7b7afdd01f402d54646; phylogenetics/SKILL.md blob c09caa7c1918a8049318ed145916f1bf342e7c4d. These are consultation material, not bundled dependencies.
- Geoscience root AGENTS.md blob bdfc75dc21a52666507d6e2ac9d8de920e94412c; router using-geoscience-skills/SKILL.md blob e97f2cd32c368b510c1369deb725c52e0124c210; landlab/SKILL.md blob 7d11932a1e1398941ecaa8c797480f90c7948cb7; pyrolite/SKILL.md blob 3d1f4cae48ec34313ebfaeea14b840f442d1c581; xarray/SKILL.md blob 3b65ad474c5e090f47e07b47bdc6ebaafdb8fd64. Do not install the whole skill catalog to use these procedures.

## Numerical tools and interface assessment

| Tool | Upstream evidence checked | Intended role | SBS integration status / caveat |
|---|---|---|---|
| [VPLanet](https://github.com/VirtualPlanetaryLaboratory/vplanet) | Release v2.6.2, commit 2d0af33671aab6e1a8e66de7bd26584f8f5aaa44, 2026-12-18 | Stellar evolution, orbital/rotational evolution and planetary-system constraints | **File adapter — designed only.** Pin the executable/build and input files in Plan 01; not run here. |
| [BurnMan](https://github.com/geodynamics/burnman) | Release v3.2 / PyPI 3.2.0, commit 5373809ad63b40ea76265a633872fbeb75cc3c37, 2026-12-15; Python ≥3.10, NumPy 2, SciPy, SymPy, Matplotlib | Mineral physics and interior P–T–X calculations | **File adapter — designed only.** The master plan's BurnMan→ASPECT ASCII-profile boundary must be smoke-tested; do not assume a direct in-memory API bridge. |
| [ASPECT](https://github.com/geodynamics/aspect) | Release v3.1.0, commit 0d97d2d3311154ca3f01d801b18f3945dc8b8bad, 2026-09-19; deal.II ≥9.6, C++17 | Mantle convection/geodynamics | **File adapter — designed only.** Compiled solver and dependencies stay local; dynamic topography is not an absolute DEM. |
| [ExoPlaSim](https://github.com/alphaparrot/ExoPlaSim) | PyPI latest release and official docs: 3.4.2 (PyPI release 2025-01-02; docs 3.4.2); inspected GitHub release tag: v3.4.1; checked source commit 348d4795d04759e2c1acc3624263aec339faf6a5 has project metadata 3.4.2; Python ≥3.8 | Global climate model | **File adapter — designed only.** Do not conflate PyPI version, GitHub release tag and source checkout metadata. Prefer the pinned PyPI 3.4.2 source distribution or an immutable commit. `topomap` is geopotential (m²/s²), not elevation in metres; `landmap` supplies the land mask. Multi-star/N-body forcing is not available in the 3.4.x baseline. |
| [Landlab](https://github.com/landlab/landlab) | Release v2.12.0, commit 1cc25c777dc73c1fe83645f1f1c6356f82ff56d6, 2026-12-03. Current master identifies as 2.12.1.dev0, Python ≥3.12, NumPy ≥2.1 | Surface processes, flow routing and landscape evolution | **Custom/file adapter — limited documented evidence; SBS compatibility not validated.** Official examples demonstrate `FlowAccumulator` with `DepressionFinderAndRouter` on `IcosphereGlobalGrid`; this does not establish support for all erosion, hillslope or sediment components. Test each selected component in Plan 06. |
| [Discopt Speciation](https://github.com/jkitchin/discopt-speciation) | Release v0.2.0, 2026-10-21; current main commit 3a28368b0a0096e00304705b299b936cade770f9; Python ≥3.12; discopt[jax]≥0.17, NumPy, Pydantic, PyYAML, SciPy | Aqueous/solid/gas chemical equilibrium and speciation | **Custom adapter — designed only.** Equilibrium is not reaction kinetics or transport. Bundled thermodynamic databases carry attribution/terms that must remain attached to redistributed data. |
| GIS / spatial processing | No single upstream runtime/version selected in Plan 00 | CRS/grid transformation, raster/vector inspection and reprojection | **Custom adapter — unverified.** Tool versions and native libraries (GDAL/PROJ etc.) are chosen in the stage that needs them. |

### Version notes that override stale plan assumptions

- Landlab 2.12.0 is a published release; its current source tree has moved to 2.12.1.dev0 and declares Python ≥3.12 and NumPy ≥2.1. The project baseline for the next installable Landlab environment is Python 3.12+ and NumPy ≥2.1; do not describe the current branch as the 2.12.0 release.
- **Landlab grid evidence:** the official [IcosphereGlobalGrid example](https://landlab.csdms.io/tutorials/grids/icosphere_example_models.html) demonstrates `FlowAccumulator` together with `DepressionFinderAndRouter` and ocean-node outlet boundary setup. This confirms only that demonstrated workflow. It does not validate all raster-oriented or surface-evolution components; erosion, hillslope diffusion, sediment transport/deposition and coastline components remain individually unverified on the target grid. Landlab documentation also notes scalability limitations for `DepressionFinderAndRouter` on large datasets. Plan 06 owns component-level tests and budget/continuity validation.
- **ExoPlaSim version semantics:** PyPI lists 3.4.2 as the latest published package (released 2025-01-02), and the [official API documentation](https://exoplasim.readthedocs.io/en/latest/) identifies 3.4.2. The inspected GitHub release tag is v3.4.1; the checked source commit 348d4795d04759e2c1acc3624263aec339faf6a5 has project metadata 3.4.2. These are different version channels, not evidence that PyPI 3.4.2 is unpublished. For reproducible installs, the PyPI source archive is `exoplasim-3.4.2.tar.gz` with SHA-256 `fae502a92f5997ffd18b0bb85b9f0f0677857c62c5d1293f605c9799026f64c2`; PyPI currently reports no build provenance for that file. Pin and verify the source distribution or an immutable source commit before a real run.
- BurnMan v3.2.0 is a real 2026 release; the PyPI release page and repository release tag use different formatting (3.2.0 vs v3.2).
- VPLanet v2.6.2, ASPECT v3.1.0 and Discopt Speciation v0.2.0 are confirmed published tags/releases.

## Unresolved sources

- The historical `PLAN_specbio_worldcodex_integration.md` is preserved in `docs/speculative-biology-skills/reference/` on the Plan 00 stage branch. It was present in the author's saved project materials; it had simply not been copied to GitHub when the first Plan 00 inspection occurred.
- The public Specbio skill source is identified as `wizzeh/skills/skills/specbio`. It is an Ellieworld-specific Agent Skill, not a software solver/API. The complete Ellieworld worldbuilding documents referenced by the skill are not present in the inspected public tree. No authoritative public Ellieworld project repository has yet been identified; this is a scoped public-source search, not proof that no private, unindexed or renamed source exists.
- The exact official ExoPlaSim feature roadmap for multi-star/N-body climate forcing was not accepted as verified in Plan 00. Treat that capability as unsupported/unverified until the required forcing interface is tested.

These are explicit unknowns, not implied compatibility.


### Follow-up search for the missing Specbio project source

The old plan was subsequently recovered from the author's saved project materials and added to the Plan 00 branch at [`docs/speculative-biology-skills/reference/PLAN_specbio_worldcodex_integration.md`](../speculative-biology-skills/reference/PLAN_specbio_worldcodex_integration.md). Its absence from the initial `main` checkout was a missing-copy issue, not loss of the source.

A repository-name search returned [AzoeDesarrollos/SpecBio](https://github.com/AzoeDesarrollos/SpecBio). Its README describes a small project for simulating populations from Primer's equations; searches of its default branch found no Ellieworld, phylogeny, naming, bestiary or SBS integration material. It is not the Specbio/Ellieworld source intended by this project and is excluded.

The Ellieworld primary biology/world documents remain an author-provided downstream input for a complete fixture and verified Plan 09–10 refactor. Their absence does not block Plan 00 architecture or Plan 01 stellar-system work.


## Plan 01 re-verification — 2026-12-29

- **VPLanet:** confirmed that `v2.6.2` remains the latest published release on this check. Tag `v2.6.2` resolves to `2d0af33671aab6e1a8e66de7bd26584f8f5aaa44`; the release has no binary assets; source license is MIT. The only commit observed on upstream `main` after the tag changes README badges/counts. The local environment must build the pinned source. A source pin does not imply a built executable or a passing SBS run.
- **Astropy:** selected auxiliary release `8.0.3`, commit `b31ef844b284a16ce40ad44468de233ccf8be052`, BSD-3-Clause; upstream metadata requires Python >=3.11 and NumPy >=2.0. It is isolated in `requirements-vplanet.txt`, not the lightweight CI requirements. Astropy is for explicit unit-aware conversion/coordinate transformations, not an orbital integrator.
- **Documented VPLanet boundaries:** `stellar` provides bolometric/XUV stellar evolution outputs such as luminosity, effective temperature and radius, not a wavelength-resolved spectrum; `distorb` is a secular method and has documented mutual-inclination cautions; `spinbody` is VPLanet's N-body module but the pinned `SS_NBody` example README marks that particular example broken. SBS must run a dedicated local smoke before claiming it works. Total `Instellation` is not a source-resolved spectrum.
- **SBS implementation status:** the output parser and documentation-reference fixture are implemented and covered by tests. The VPLanet executable build/run, Astropy conversion, full end-to-end StellarSystem assembly, and a real RunManifest are **NOT RUN** in the authoring environment. See [VPLanet adapter](VPLANET_ADAPTER.md) and Plan 01 handoff.
