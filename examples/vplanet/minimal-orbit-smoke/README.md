# Minimal VPLanet stellar + secular-orbit smoke candidate

**Status:** input candidate only; not executed in this session.  
**Purpose:** check the VPLanet 2.6.2 executable, the `stellar` module, the `distorb` module, and the log/forward output boundary with one star and two planets.  
**Epistemic status:** test-only fixture; not an SBS canonical system.

The body masses and osculating orbital inputs are reduced from the pinned upstream `SSDistOrbDistRot/marsvpl` example. The stellar mass, initial physical age, Baraffe prescription and XUV saturation options follow the pinned upstream `StellarEvol` / Quickstart examples. The 100-year integration interval and reduced body list are local smoke-test choices, not source scientific claims.

The case intentionally does not choose metallicity, a wavelength-resolved stellar spectrum, absolute epoch/time scale, or a climate boundary condition. The secular orbit outputs do not provide a mean anomaly history; do not synthesize one from the logged secular elements.

## Run

After building VPLanet v2.6.2 as described in [the local environment guide](../../../environments/vplanet/README.md):

```bash
vplanet vpl.in
```

Check the log for module verification and per-body `Output Order` units. The `.forward` files are headerless. Preserve the actual log and forward files, and create the project RunManifest from the real run before interpreting any numbers. Do not commit raw time-series output under `runs/`.

## Input provenance

- VPLanet v2.6.2 Quickstart: <https://virtualplanetarylaboratory.github.io/vplanet/quickstart.html>
- VPLanet v2.6.2 secular Solar System example: <https://github.com/VirtualPlanetaryLaboratory/vplanet/tree/v2.6.2/examples/SSDistOrbDistRot>
- VPLanet v2.6.2 stellar evolution example: <https://github.com/VirtualPlanetaryLaboratory/vplanet/tree/v2.6.2/examples/StellarEvol>

This is a reduced executable smoke candidate only. It is not evidence that the solver ran successfully, that the two-planet reduction is scientifically adequate, or that any selected planet is stable/habitable.
