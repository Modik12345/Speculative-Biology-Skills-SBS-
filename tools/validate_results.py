#!/usr/bin/env python3
"""Validate published run-manifest records in results/index."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker
from referencing import Registry, Resource

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--report", type=Path, help="Optional Markdown report path.")
    args = parser.parse_args()

    schema_path = ROOT / "schemas" / "v1" / "registry.schema.json"
    registry_schema = json.loads(schema_path.read_text(encoding="utf-8"))
    schema_registry = Registry().with_resource(
        registry_schema["$id"], Resource.from_contents(registry_schema)
    )
    validator = Draft202012Validator(
        {"$ref": f'{registry_schema["$id"]}#/$defs/RunManifest'},
        registry=schema_registry,
        format_checker=FormatChecker(),
    )

    index_dir = ROOT / "results" / "index"
    records = sorted(index_dir.rglob("*.json")) if index_dir.exists() else []
    issues: list[str] = []
    checked = 0

    for path in records:
        checked += 1
        try:
            manifest = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            issues.append(f"{path.relative_to(ROOT)}: cannot read JSON: {exc}")
            continue

        for error in sorted(validator.iter_errors(manifest), key=lambda e: list(e.path)):
            location = ".".join(str(part) for part in error.path) or "$"
            issues.append(f"{path.relative_to(ROOT)} [{location}]: {error.message}")

        if manifest.get("run_status") == "completed" and not manifest.get("outputs"):
            issues.append(f"{path.relative_to(ROOT)}: completed run has no output artifacts.")
        for group in ("inputs", "outputs"):
            for artifact in manifest.get(group, []):
                if not artifact.get("checksum_sha256"):
                    issues.append(
                        f"{path.relative_to(ROOT)}: {group} artifact "
                        f"{artifact.get('artifact_id', '<unknown>')} has no SHA-256."
                    )

    status = "PASS" if not issues else "FAIL"
    lines = [
        "# Run-index validation",
        "",
        f"- Status: {status}",
        f"- Manifests checked: {checked}",
        f"- Errors: {len(issues)}",
        "",
    ]
    lines.extend(f"- {issue}" for issue in issues)
    if not records:
        lines.append("- No run manifests have been published yet; schema and validator are ready.")

    report = "\n".join(lines) + "\n"
    print(report, end="")
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(report, encoding="utf-8")
    return 1 if issues else 0


if __name__ == "__main__":
    raise SystemExit(main())
