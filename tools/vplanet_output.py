#!/usr/bin/env python3
"""Validate VPLanet text outputs against the units and order recorded in its log.

VPLanet forward files are headerless. This adapter deliberately does not infer
column meanings or convert units: it checks each file against the corresponding
`Output Order` line in the VPLanet log and the reviewed run manifest.
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
MANIFEST_SCHEMA = ROOT / "schemas" / "v1" / "vplanet-output-manifest.schema.json"

_BODY_RE = re.compile(r"^\\s*-+\\s*BODY:\\s*(?P<name>.+?)\\s*-+\\s*$", re.IGNORECASE)
_OUTPUT_RE = re.compile(r"^\\s*Output Order:\\s*(?P<columns>.+?)\\s*$", re.IGNORECASE)
_COLUMN_RE = re.compile(r"(?P<name>[A-Za-z][A-Za-z0-9_]*)\\[(?P<unit>[^\\[\\]]+)\\]")


class VPLanetOutputError(ValueError):
    """Raised when VPLanet output cannot be mapped safely."""


def _load_json(path: Path) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise VPLanetOutputError(f"cannot read JSON {path}: {exc}") from exc
    if not isinstance(value, dict):
        raise VPLanetOutputError(f"JSON root must be an object: {path}")
    return value


def _safe_relative_file(root: Path, value: str, label: str) -> Path:
    candidate = Path(value)
    if candidate.is_absolute() or ".." in candidate.parts:
        raise VPLanetOutputError(f"{label} must be a relative path inside the run directory")
    resolved_root = root.resolve()
    resolved = (root / candidate).resolve()
    if resolved != resolved_root and resolved_root not in resolved.parents:
        raise VPLanetOutputError(f"{label} escapes the run directory")
    if not resolved.is_file():
        raise VPLanetOutputError(f"{label} does not exist or is not a file: {value}")
    return resolved


def parse_log_output_orders(log_text: str) -> dict[str, list[dict[str, str]]]:
    """Return `{body_name: [{name, unit}, ...]}` from VPLanet's `.log` file."""
    orders: dict[str, list[dict[str, str]]] = {}
    current_body: str | None = None

    for line_number, line in enumerate(log_text.splitlines(), start=1):
        body_match = _BODY_RE.match(line)
        if body_match:
            current_body = body_match.group("name").strip()
            if not current_body:
                raise VPLanetOutputError(f"empty body name in log at line {line_number}")
            # VPLanet logs repeat each BODY block for initial and final system
            # snapshots. Keep the output declaration from the first block.
            orders.setdefault(current_body, [])
            continue

        output_match = _OUTPUT_RE.match(line)
        if output_match:
            if current_body is None:
                raise VPLanetOutputError(
                    f"Output Order appears before a BODY section at log line {line_number}"
                )
            tokens = output_match.group("columns").split()
            columns: list[dict[str, str]] = []
            for token in tokens:
                match = _COLUMN_RE.fullmatch(token)
                if not match:
                    raise VPLanetOutputError(
                        f"unrecognised output column {token!r} at log line {line_number}; "
                        "expected Name[unit]"
                    )
                columns.append({"name": match.group("name"), "unit": match.group("unit")})
            if not columns:
                raise VPLanetOutputError(f"empty Output Order at log line {line_number}")
            if orders[current_body] and orders[current_body] != columns:
                raise VPLanetOutputError(
                    f"conflicting Output Order declarations for body {current_body}"
                )
            orders[current_body] = columns

    if not orders:
        raise VPLanetOutputError("no BODY sections were found in the VPLanet log")
    missing = [name for name, columns in orders.items() if not columns]
    if missing:
        raise VPLanetOutputError(f"missing Output Order in log for body/bodies: {', '.join(missing)}")
    return orders


def parse_forward_file(path: Path, expected_columns: int) -> list[list[float]]:
    """Parse one headerless VPLanet forward file, requiring finite numeric rows."""
    rows: list[list[float]] = []
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except OSError as exc:
        raise VPLanetOutputError(f"cannot read forward file {path}: {exc}") from exc

    for line_number, line in enumerate(lines, start=1):
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        tokens = stripped.split()
        if len(tokens) != expected_columns:
            raise VPLanetOutputError(
                f"{path.name}:{line_number}: expected {expected_columns} columns, found {len(tokens)}"
            )
        values: list[float] = []
        for token in tokens:
            try:
                value = float(token)
            except ValueError as exc:
                raise VPLanetOutputError(
                    f"{path.name}:{line_number}: non-numeric value {token!r}"
                ) from exc
            if not math.isfinite(value):
                raise VPLanetOutputError(
                    f"{path.name}:{line_number}: non-finite value {token!r}"
                )
            values.append(value)
        rows.append(values)

    if not rows:
        raise VPLanetOutputError(f"forward file has no numeric rows: {path.name}")
    return rows


def _validate_manifest(manifest: dict[str, Any]) -> None:
    try:
        import jsonschema
    except ImportError as exc:  # pragma: no cover - requirements-ci installs jsonschema
        raise VPLanetOutputError("jsonschema is required to validate the run manifest") from exc

    schema = _load_json(MANIFEST_SCHEMA)
    validator = jsonschema.Draft202012Validator(schema)
    errors = sorted(validator.iter_errors(manifest), key=lambda error: list(error.path))
    if errors:
        detail = "; ".join(
            f"{'.'.join(str(part) for part in error.path) or '<root>'}: {error.message}"
            for error in errors
        )
        raise VPLanetOutputError(f"invalid VPLanet run manifest: {detail}")


def validate_run(run_dir: Path, manifest_name: str = "run-manifest.json") -> dict[str, Any]:
    """Validate manifest, log column metadata, forward-file shape and time order."""
    run_dir = run_dir.resolve()
    manifest_path = _safe_relative_file(run_dir, manifest_name, "manifest")
    manifest = _load_json(manifest_path)
    _validate_manifest(manifest)

    log_path = _safe_relative_file(run_dir, manifest["log_file"], "log_file")
    try:
        log_text = log_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise VPLanetOutputError(f"cannot read VPLanet log {log_path}: {exc}") from exc
    log_orders = parse_log_output_orders(log_text)

    expected_body_names = {body["name"] for body in manifest["bodies"]}
    if len(expected_body_names) != len(manifest["bodies"]):
        raise VPLanetOutputError("manifest contains duplicate body names")
    forward_files = [body["forward_file"] for body in manifest["bodies"]]
    if len(set(forward_files)) != len(forward_files):
        raise VPLanetOutputError("manifest reuses a forward file for multiple bodies")
    body_ids = [body["body_id"] for body in manifest["bodies"]]
    if len(set(body_ids)) != len(body_ids):
        raise VPLanetOutputError("manifest contains duplicate body IDs")
    if expected_body_names != set(log_orders):
        missing = sorted(expected_body_names - set(log_orders))
        unexpected = sorted(set(log_orders) - expected_body_names)
        raise VPLanetOutputError(
            f"body names differ between manifest and log; missing={missing}, unexpected={unexpected}"
        )

    summaries: list[dict[str, Any]] = []
    for body in manifest["bodies"]:
        name = body["name"]
        expected_columns = body["columns"]
        if expected_columns != log_orders[name]:
            raise VPLanetOutputError(
                f"column names/units mismatch for {name}: manifest={expected_columns}, "
                f"log={log_orders[name]}"
            )

        forward_path = _safe_relative_file(run_dir, body["forward_file"], "forward_file")
        rows = parse_forward_file(forward_path, len(expected_columns))
        if len(rows) < 2:
            raise VPLanetOutputError(
                f"forward file must contain at least two time samples: {forward_path.name}"
            )
        column_names = [column["name"] for column in expected_columns]
        time_column = manifest["time_column"]
        if time_column not in column_names:
            raise VPLanetOutputError(f"time column {time_column!r} is absent for body {name}")
        time_index = column_names.index(time_column)
        times = [row[time_index] for row in rows]
        pairs = zip(times, times[1:])
        if manifest["time_direction"] == "forward":
            monotonic = all(right > left for left, right in pairs)
        else:
            monotonic = all(right < left for left, right in pairs)
        if not monotonic:
            raise VPLanetOutputError(
                f"{time_column} must be strictly {manifest['time_direction']} in {forward_path.name}"
            )

        summaries.append({
            "body_id": body["body_id"],
            "body_name": name,
            "forward_file": body["forward_file"],
            "row_count": len(rows),
            "columns": expected_columns,
            "time_range": [times[0], times[-1]],
        })

    return {
        "validation_status": "passed",
        "fixture_only": manifest.get("fixture_only", False),
        "fixture_source": manifest.get("fixture_source"),
        "solver": manifest["solver"],
        "system_name": manifest["system_name"],
        "log_file": manifest["log_file"],
        "bodies": summaries,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)
    validate_parser = subparsers.add_parser("validate", help="validate a VPLanet run directory")
    validate_parser.add_argument("--run-dir", type=Path, required=True)
    validate_parser.add_argument("--manifest", default="run-manifest.json")
    args = parser.parse_args(argv)

    try:
        result = validate_run(args.run_dir, args.manifest)
    except VPLanetOutputError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
