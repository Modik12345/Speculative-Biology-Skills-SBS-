# Local VPLanet environment

**Owner:** Plans 01–02  
**Selected source:** VPLanet v2.6.2  
**Commit:** `2d0af33671aab6e1a8e66de7bd26584f8f5aaa44`  
**License:** MIT

This environment is local-only. Do not add VPLanet or Astropy to `requirements-ci.txt`. CI validates the adapter parser, JSON contracts and reference fixtures; it does not install or run the scientific solver.

## Toolchain

- A C compiler (GCC or Clang) and GNU Make.
- VPLanet source checked out at tag `v2.6.2`; verify the resulting commit is exactly the pin above.
- Python 3.11+ and NumPy 2.0+ through the pinned Astropy 8.0.3 dependency in `requirements-vplanet.txt`.
- Astropy is used for explicit unit-aware conversion and coordinate transformations only. It is not a dynamical solver.

No binary assets were attached to the pinned VPLanet release; build the executable from source. From a local clone:

```bash
git checkout v2.6.2
git rev-parse HEAD
make legacy
test -x bin/vplanet
bin/vplanet -H
```

The Makefile's legacy target compiles `src/*.c` with GCC and `libm`. Check that `bin/vplanet` exists after the build rather than relying only on Make's exit status: upstream recipe lines use a leading `-`, which tells Make to continue after a command failure.

Create a separate Python environment after the VPLanet checkout/build:

```bash
python3 -m venv .venv-vplanet
. .venv-vplanet/bin/activate
python -m pip install -r requirements-vplanet.txt
python -c 'import astropy; print(astropy.__version__)'
```

Do not claim a fully reproducible environment from this top-level pin alone. Record resolved package versions, Python version, compiler version, OS/native libraries and the VPLanet commit in the actual RunManifest.

## First local smoke case

The candidate input directory is `examples/vplanet/minimal-orbit-smoke/`. It combines the `stellar` module with a reduced two-planet `distorb` configuration. It is based on values and option names in the pinned upstream quickstart and `SSDistOrbDistRot` example. The input values are deliberately test-only and are not an SBS world.

From that directory, after building and adding `bin` to `PATH`:

```bash
vplanet vpl.in
```

Then validate the actual run outputs using a reviewed manifest:

```bash
python tools/vplanet_output.py validate --run-dir <actual-run-directory>
```

The current environment used to author this branch had no `vplanet` executable, no Astropy installation, and no outbound GitHub access. Therefore the solver build/run and Astropy conversion smoke are **NOT RUN** here. Do not treat the documentation-reference fixture as a solver run.
