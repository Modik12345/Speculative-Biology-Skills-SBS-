# Local execution and artifact policy

## Environment separation

Each scientific tool receives its own isolated environment. Do not install every solver into one Python environment and do not make a solver a dependency of repository CI. The environment is declared/created in the stage that first needs it; Plan 00 records the boundaries but does not build solver lockfiles or run simulations.

| Environment | Contents / constraints | Execution |
|---|---|---|
| env-ci | Python 3.12+, JSON Schema validator and YAML parser; no scientific solvers | GitHub Actions and local lightweight checks |
| env-vplanet | Pinned VPLanet source/release, compiler and any required native libraries | Local |
| env-burnman | BurnMan 3.2.0, Python ≥3.10; NumPy/SciPy/SymPy/Matplotlib constraints | Local |
| env-aspect | ASPECT 3.1.0, deal.II ≥9.6, C++17 compiler, MPI/Trilinos and build configuration where selected | Local; expensive |
| env-gis | Selected GDAL/PROJ/GeoPandas/raster/vector tooling with native-library versions captured | Local |
| env-exoplasim | Pinned ExoPlaSim source/release, Python and Fortran/C toolchain; MPI only when the chosen run requires it | Local |
| env-landlab | Landlab ≥2.12, Python ≥3.12, NumPy ≥2.1; pin exact build for the selected grid/components | Local |
| env-discopt | Discopt Speciation 0.2.0 / pinned commit, Python ≥3.12, JAX backend and numerical dependencies | Local |

A Python minor version is part of an environment contract. The BurnMan lower bound does not imply that one shared environment is best; Landlab and Discopt's current requirements make separate environments safer until integration tests establish otherwise.

## Run directory

Raw and intermediate outputs live under the ignored path:

~~~text
runs/<planet_id>/<stage_id>/<run_id>/
├── config/
├── inputs/
├── logs/
├── raw/
├── derived/
├── reports/
└── run-manifest.json
~~~

A run manifest records at minimum: run_id, stage/planet/system IDs, source commit and worktree cleanliness, exact argv/command, solver/tool versions and build, environment and lock hash, input and output checksums, operating system/CPU/RAM, grid/resolution, epochs/time coverage, units, start/end/runtime, exit status, validation outcomes and known limitations.

Never commit large solver binaries, meshes, raw fields, checkpoints, caches or whole environment directories.

## What goes to GitHub

- Commit reviewed schemas, code, small fixtures, configuration templates, reports that contain no large raw results, and small result-index records.
- Put full scientific outputs in versioned release assets or a documented object/artifact store, referenced by immutable URL plus SHA-256.
- Actions artifacts are temporary CI diagnostics, not the canonical store for long-lived scientific data.
- The result index references the immutable run manifest and its input/output artifacts. The manifest is the provenance record; a plot alone is not sufficient.
- A missing artifact/checksum or absent run manifest is a failed validation, not a warning to ignore.

## CI boundaries

CI validates documentation and skill format, JSON/YAML schemas, internal references, tests, result manifests and checksums for small fixtures. It does not install ASPECT, GCMs or other heavy solvers, and it does not claim that a numerical model ran. Each scientific stage defines its own local smoke-test command and minimum-cost validation before full runs.
