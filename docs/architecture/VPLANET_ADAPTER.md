# VPLanet adapter and stellar/orbital model boundary

**Checked:** 2026-12-29  
**Selected solver:** VPLanet 2.6.2  
**Source tag:** `v2.6.2`  
**Source commit:** `2d0af33671aab6e1a8e66de7bd26584f8f5aaa44`  
**License:** MIT

## Decision and responsibility

VPLanet is the only selected stellar and orbital evolution solver for this stage. Use its command-line, file-oriented interface. Do not introduce a second N-body integrator or a separate stellar-evolution solver. Astropy is a supporting Python library for unit-aware quantities and coordinate transformations; it is not an orbital integrator and must not be used to replace VPLanet dynamics.

The pinned VPLanet release is the latest published release observed on 2026-12-29. It has no downloadable binary assets, so a local source build is required. The v2.6.2 tag points to the source commit recorded above. The only commit observed on upstream `main` after that tag changed README badges/counts, not solver code.

Astropy is pinned separately at **8.0.3**, source commit `b31ef844b284a16ce40ad44468de233ccf8be052` (BSD-3-Clause). Its tagged project metadata requires Python >=3.11 and NumPy >=2.0. The Python dependency is kept out of `requirements-ci.txt` and the lightweight CI environment.

## VPLanet interface contract

A run consists of a primary input file (normally `vpl.in`), one body input file per participating body, a log, and one headerless time-series file per body. The primary file selects the system name, body-file list, input/output units, integration direction, stop time and output cadence. Body files select the physical modules and `saOutputOrder`.

Important format rules:

- Input option names are case-sensitive. Only one option is allowed per line; array options may continue with `$`, and `#` starts a comment.
- `sUnitMass`, `sUnitLength`, `sUnitTime` and `sUnitAngle` set default I/O units. A negative prefix on supported options/outputs requests a VPLanet custom unit.
- The `.forward`/`.backward` files have no column headers. Their column order is the body's `saOutputOrder`; the matching `.log` records the output names and units.
- The log's initial and final snapshots repeat body sections. A parser must not assume there is only one `BODY` block per body.
- The log records system conditions in SI units unless the relevant option/output uses a VPLanet custom-unit prefix. Preserve the actual output-unit label; do not infer units from a field name.
- `dAge` is the physical stellar age at the start of the run. `Time` is the simulator's integration-time counter. They are not interchangeable. The run's absolute reference epoch and time scale must come from an author/source input and be recorded separately.

The adapter manifest records the pinned solver identity, body IDs/names, forward-file paths, and an exact list of output names/units. `tools/vplanet_output.py` compares that manifest with the `Output Order` entries in the log and validates every headerless row. It rejects missing/extra bodies, unit/order disagreement, non-finite values, malformed rows, reused/escaping paths and a non-monotonic time axis.

The parser deliberately **does not** convert units or infer scientific meaning. It preserves the exact VPLanet unit strings. Astropy conversions must be explicit, with source and target units recorded by the producing adapter. The parser is a validated file-format boundary, not proof that the solver ran and not yet a full `StellarSystem` result assembler.

## Module selection and capability boundary

| VPLanet module | Documented role | SBS use / limitation |
|---|---|---|
| `stellar` | Pre-main-sequence and main-sequence stellar evolution. `BARAFFE` follows Baraffe et al. (2015) for luminosity, effective temperature, radius and radius of gyration; `PROXIMA`, `SINEWAVE` and `NONE` are also available. | Candidate for stellar bolometric/XUV evolution. It is not a wavelength-resolved spectral synthesis model. No documented metallicity input/output was found in the pinned help interface; do not infer [Fe/H] from spectral type or temperature. |
| `flare` | Stellar flare frequency distribution and XUV flare emission. | Add only if flare forcing is required. Does not provide a complete optical/UV/IR spectral energy distribution. |
| `distorb` | Second- or fourth-order secular evolution of multi-planet orbits. | Use only where secular assumptions are appropriate. It is not a general close-encounter or resonant N-body integrator. Record the selected secular model and its validity limits. |
| `spinbody` (`SpiNBody`) | N-body orbital integration. | The correct VPLanet-side candidate for cases that need direct N-body treatment, including resonance-sensitive dynamics. **Not verified by an SBS smoke run yet.** The upstream `SS_NBody` example README at the pinned tag itself marks that example as broken; that does not prove the module is universally broken, but it means the example cannot be cited as a passing verification. |
| `binary` | Orbital evolution of circumbinary planets. | Candidate for a circumbinary architecture only after a case-specific smoke run. Do not generalize this to arbitrary hierarchical multi-star systems or assume climate-model compatibility. |
| `eqtide` | Tidal evolution of a two-body system. | Use only where the physical interaction fits its two-body model and the required tidal parameters are sourced. |
| `distrot` | Evolution of a planet's rotational axis under orbital evolution and stellar torque. | Candidate for obliquity/precession histories; record model assumptions and do not silently substitute it for a full spin-state or climate model. |

The help output documents `Instellation` as total incident flux on a planet from luminous interior bodies (W/m²). This can support a **bolometric total-flux history** where the selected module combination emits it. It is not a source-resolved spectral-flux history: multiple stars' spectral contributions must not be reconstructed from a single summed scalar.

The `DistOrb` help also warns that, for the RD4 null model, mutual inclinations above 35 degrees (especially with significant eccentricity) need caution; for the DistOrb-null model, values above 10 degrees are suspect. The same help describes `SpiNBody` as accurate for any mutual inclination. Treat these as model-specific cautions, not universal stability guarantees.

## SBS output mapping

The v1 `StellarSystem` registry has been extended compatibly (new fields are optional) to represent:

- stellar metallicity and rotation-period measurements;
- spectrum, stellar evolution history and activity history as either a file/field reference or an explicit unknown;
- a system time context distinct from stellar physical age;
- source spectra and per-body bolometric, spectral and XUV irradiation histories;
- the VPLanet solver reference and selected module list;
- separate orbital stability and resonance assessments;
- body spin state and tidal assessment.

Use `UnknownValue` whenever an input/history is not available. For example, a VPLanet model can supply bolometric luminosity and effective temperature, but a wavelength-resolved spectrum remains an external/author input or a separately approved derived approximation. An approximate blackbody spectrum is not a default and has not been selected for this world.

A stability or resonance status of `unsupported`, `blocked` or `unknown` is valid data; it must not be replaced with a reassuring result. Every orbital element must share a declared epoch and reference frame. The producer must preserve source units, method, provenance, uncertainty or a reason for its absence.

The climate-model compatibility limitation from Plan 00 remains in force: ExoPlaSim 3.4.x has no verified multi-star/N-body forcing bridge in the checked baseline. A VPLanet multi-star bolometric result does not by itself establish climate-model ingestion of multiple source spectra.

## Reference fixture and test case

`tests/fixtures/vplanet-output/documentation-example/` is a parser reference fixture copied from the published VPLanet 2.6.2 quickstart excerpt. It contains excerpts of the documented log and forward-file rows and is marked `fixture_only: true`. It validates parsing of the real documented header convention; it is **not** a run performed by SBS.

`examples/vplanet/minimal-orbit-smoke/` is a proposed reduced solar-system smoke input based on VPLanet's published secular-orbit example. It uses Solar System values only to test the executable interface and is explicitly not a canonical SBS system. Run it locally only after building the pinned executable. A RunManifest must be created from the actual run; no success or numerical output is implied by the presence of the input files.

## Outstanding verification and author inputs

The following remain unverified or blocked:

1. Build the pinned VPLanet source and execute the local multi-planet smoke input; record actual compiler/build details, source SHA, units, epoch, log and RunManifest.
2. Execute a dedicated minimal `spinbody` case before relying on N-body results for resonant or high-inclination systems.
3. Select an author-approved star/system architecture, absolute reference epoch/time scale, orbital initial conditions and uncertainty sources.
4. Supply or approve the provenance and representation of stellar spectra, including whether a blackbody approximation is acceptable.
5. Supply metallicity/activity data or explicitly accept unknown values.
6. Only after the architecture is specified, calculate stability windows, resonance status, tidal evolution, irradiation histories and a candidate-planet shortlist.

No canonical star, planet, orbit, stable window, spectrum or irradiation history is asserted by this stage branch.
