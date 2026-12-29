# Execution environments

Plan 00 defines environment boundaries only. Do not install solvers or create full lockfiles in this stage. At the beginning of each owning plan, recheck upstream version, license, native dependencies, platform and the smallest valid smoke test; then create a dedicated environment and lock it.

| Name | Owner stage | Baseline / role |
|---|---|---|
| env-ci | All stages | Python 3.12+, requirements-ci.txt; JSON Schema, YAML and lightweight tests only |
| env-vplanet | 01–02 | VPLanet pinned release/source plus compiler/native dependencies |
| env-burnman | 03 | BurnMan 3.2.0; Python ≥3.10 and compatible NumPy/SciPy/SymPy |
| env-aspect | 04 | ASPECT 3.1.0; deal.II ≥9.6, C++17, selected MPI/Trilinos stack |
| env-gis | 05–09 | Selected GDAL/PROJ, raster/vector and Python GIS stack |
| env-exoplasim | 06 | Pinned ExoPlaSim source or immutable release, Fortran/C compiler, optional MPI |
| env-landlab | 07 | Landlab ≥2.12, Python ≥3.12, NumPy ≥2.1; selected grid/component tests |
| env-discopt | 08 | Discopt Speciation 0.2.0/current pinned commit, Python ≥3.12, JAX backend |

## Isolation rules

- One environment per solver or closely coupled toolchain; no global pip installs.
- Keep OS-level compiler/MPI/GDAL/PROJ versions in the environment manifest as well as Python package locks.
- Avoid creating all environments in advance. Create only the environment required by the active stage.
- Keep the lightweight CI environment separate from every solver environment.
- Record lockfile SHA-256 in each run manifest. Do not claim reproducibility from a requirements range alone.
