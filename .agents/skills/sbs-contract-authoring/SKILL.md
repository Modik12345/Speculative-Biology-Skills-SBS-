---
name: sbs-contract-authoring
description: Design, review, or update SBS JSON Schema contracts and scientific data interfaces. Use when changing model inputs or outputs, IDs, units, provenance, spatial grids, epochs, field references, or compatibility adapters.
license: MIT
metadata:
  version: "1.0.0"
---

# SBS contract authoring

1. Read the active stage plan, root AGENTS.md, and architecture documents before editing a contract.
2. Keep the shared record envelope stable: schema_version, epistemic status, provenance, and optional machine-validation state.
3. Keep stable IDs opaque. Do not replace IDs with display names or infer identity from labels.
4. Represent missing values explicitly; never insert plausible-looking numbers to satisfy a schema.
5. Attach units to every physical quantity and preserve reference state, uncertainty and method when applicable.
6. For spatial/time fields, require the body-fixed frame, grid/version, coordinate units, epoch/time scale, null semantics and mask semantics.
7. Keep ancestry, inherited traits and functional/ecological/environmental/cognitive annotations separate.
8. Treat schema validation as structural validation only. It does not verify physical correctness or run an adapter.
9. Add a minimal fixture that contains no fabricated scientific result, and test both valid and invalid cases.
10. Update the compatibility register and stage handoff with the exact source SHA and commands actually run.
