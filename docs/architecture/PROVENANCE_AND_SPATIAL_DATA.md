# Provenance, units and spatial data contracts

## Record envelope

Every contract record in schema v1 carries:

- schema_version: the version of the interface, independent of solver version.
- epistemic_status: canon | derived | hypothesis | unknown.
- provenance: source kind and stable source ID, method, input references, tool/version/commit where relevant, and an explicit author decision state.
- Optional validation: a separate machine-check state (not_run | passed | failed | blocked | not_applicable).

Do not put a guessed numeric value in place of missing information. Use an explicit unknown value with a reason. Do not report a model as validated merely because its JSON validates.

## Units and quantities

- Quantity values are numeric and include a unit string; use UCUM-compatible or otherwise explicitly documented unit tokens consistently within a given adapter.
- Record the physical quantity, not just the value. Do not convert geopotential (m²/s²) to elevation (m) without a stated gravity/reference model.
- Record any reference state needed to interpret a quantity (reference temperature/pressure, wet/dry basis, standard state, datum, or normalization).
- Uncertainty must identify its meaning (standard deviation, standard error, confidence/credible interval, upper/lower limit, or qualitative bound), coverage/confidence where known, and covariance/correlation reference where material.
- Array metadata units must match the array values; never rescale/relabel a file without recording the transformation.

## Spatial metadata

Every gridded field references a SpatialContext containing:

- body_fixed_frame_id: the body-centred/body-fixed reference frame used by the source data.
- grid_id and grid_version: stable grid identity and exact grid definition.
- Coordinate axes and coordinate units.
- null_semantics and mask_semantics: distinguish missing, outside-domain, masked, below detection, and physical zero.
- Resolution/extent where applicable, plus transformation/resampling history when a grid was reprojected or resampled.

Do not assume Earth, WGS84 or EPSG:4326. A planetary grid may be spherical, cubed-sphere, icosahedral, local tangent, or solver-specific. A CRS string alone may not capture the body's rotational frame or longitude convention.

## Time and epochs

Every time-dependent dataset identifies epoch_id, time scale, calendar and time units. Record the temporal coverage, sampling/averaging interval, reference origin and whether times are model time, absolute time, orbital phase, local solar time or another explicitly named coordinate. Do not join fields merely because both have a variable called time.

## Field references and formats

Store large arrays outside Git and point to them with a FieldReference:

| Format | Intended data |
|---|---|
| NetCDF / Zarr | Multidimensional time-dependent fields and labelled arrays |
| GeoTIFF / COG | Raster grids where a valid geospatial frame is available |
| GeoPackage / GeoJSON | Vector geometries and feature attributes |
| VTK / XDMF / HDF5 | Solver-native mesh, field and checkpoint output |
| JSON / YAML | Small configuration, metadata and contract records |
| ASCII / CSV | Explicitly documented interchange tables/profiles |
| SRA | ExoPlaSim-specific arrays; preserve variable semantics and units |

A FieldReference records the variable, physical units, storage format, URI/path, dimensions, optional grid ID and SHA-256 checksum. The referenced file's provenance/metadata remains part of the run package.
