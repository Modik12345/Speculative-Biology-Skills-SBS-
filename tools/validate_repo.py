#!/usr/bin/env python3
"""Lightweight repository, Agent Skill and JSON Schema validation."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator, FormatChecker
from referencing import Registry, Resource

ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = ROOT / "schemas" / "v1" / "registry.schema.json"
REQUIRED_CONTRACTS = {
    "StellarSystem", "PlanetaryBaseline", "PlanetInteriorOutput",
    "GeodynamicOutput", "InitialSurfaceMap", "WorldClimateOutput",
    "WorldHydrologyOutput", "WorldGeochemistryOutput",
    "WorldBiogeographyInput", "WorldBiologyOutput",
    "GenerativePhenomenon", "RunManifest",
}


def fail(errors: list[str]) -> int:
    for error in errors:
        print(f"ERROR: {error}", file=sys.stderr)
    print(f"Repository validation failed ({len(errors)} error(s)).", file=sys.stderr)
    return 1


def check_skill_files(errors: list[str]) -> None:
    skill_files = sorted((ROOT / ".agents" / "skills").glob("*/SKILL.md"))
    if not skill_files:
        errors.append("No canonical skills found under .agents/skills.")
        return

    for path in skill_files:
        text = path.read_text(encoding="utf-8")
        if not text.startswith("---\n"):
            errors.append(f"{path.relative_to(ROOT)}: missing YAML frontmatter.")
            continue
        parts = text.split("---", 2)
        if len(parts) != 3:
            errors.append(f"{path.relative_to(ROOT)}: malformed frontmatter delimiters.")
            continue
        try:
            meta = yaml.safe_load(parts[1]) or {}
        except yaml.YAMLError as exc:
            errors.append(f"{path.relative_to(ROOT)}: invalid YAML: {exc}")
            continue

        name = meta.get("name")
        description = meta.get("description")
        expected = path.parent.name
        if not isinstance(name, str) or name != expected:
            errors.append(f"{path.relative_to(ROOT)}: name must equal directory name {expected!r}.")
        if not isinstance(name, str) or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
            errors.append(f"{path.relative_to(ROOT)}: name does not satisfy Agent Skills naming rules.")
        if not isinstance(description, str) or not description.strip() or len(description) > 1024:
            errors.append(f"{path.relative_to(ROOT)}: description must be non-empty and <=1024 characters.")
        compatibility = meta.get("compatibility")
        if compatibility is not None and (not isinstance(compatibility, str) or len(compatibility) > 500):
            errors.append(f"{path.relative_to(ROOT)}: compatibility must be a string <=500 characters.")


def check_markdown_links(errors: list[str]) -> None:
    candidates = [
        ROOT / "README.md",
        ROOT / "AGENTS.md",
        *(ROOT / "docs" / "architecture").rglob("*.md"),
        *(ROOT / ".agents" / "skills").rglob("SKILL.md"),
    ]
    pattern = re.compile(r"!?(?:\[[^\]]*\])\(([^)]+)\)")
    for source in candidates:
        if not source.is_file():
            errors.append(f"Required documentation file is missing: {source.relative_to(ROOT)}")
            continue
        for target in pattern.findall(source.read_text(encoding="utf-8")):
            target = target.strip().split("#", 1)[0].split("?", 1)[0]
            if not target or "://" in target or target.startswith("mailto:"):
                continue
            if target.startswith("<") and target.endswith(">"):
                target = target[1:-1]
            resolved = (source.parent / target).resolve()
            if not resolved.exists():
                errors.append(
                    f"{source.relative_to(ROOT)}: broken local link to {target!r}"
                )


def check_workflow_pins(errors: list[str]) -> None:
    workflows = sorted((ROOT / ".github" / "workflows").glob("*.yml"))
    if not workflows:
        errors.append("No GitHub Actions workflows were found.")
        return
    uses_pattern = re.compile(r"^\s*uses:\s*[^\s]+@([^\s#]+)", re.MULTILINE)
    for workflow in workflows:
        text = workflow.read_text(encoding="utf-8")
        for revision in uses_pattern.findall(text):
            if not re.fullmatch(r"[0-9a-f]{40}", revision):
                errors.append(
                    f"{workflow.relative_to(ROOT)}: action is not pinned to a full commit SHA ({revision})."
                )


def main() -> int:
    errors: list[str] = []
    for path in ("README.md", "AGENTS.md", ".gitignore", "requirements-ci.txt",
                 "schemas/v1/registry.schema.json", "tools/validate_results.py"):
        if not (ROOT / path).is_file():
            errors.append(f"Required file is missing: {path}")

    if "/runs/" not in (ROOT / ".gitignore").read_text(encoding="utf-8"):
        errors.append(".gitignore must exclude /runs/.")

    check_skill_files(errors)
    check_markdown_links(errors)
    check_workflow_pins(errors)

    try:
        schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(schema)
        definitions = schema.get("$defs", {})
        missing = REQUIRED_CONTRACTS - set(definitions)
        if missing:
            errors.append(f"Schema registry is missing definitions: {sorted(missing)}")
        registry = Registry().with_resource(
            schema["$id"], Resource.from_contents(schema)
        )
        for name in sorted(REQUIRED_CONTRACTS - {"RunManifest"}):
            contract_validator = Draft202012Validator(
                {"$ref": f'{schema["$id"]}#/$defs/{name}'},
                registry=registry,
                format_checker=FormatChecker(),
            )
            if name == "WorldBiologyOutput":
                properties = definitions[name]["allOf"][1]["properties"]["organisms"]["items"]["properties"]
                if "trait_annotations" not in properties or "functional_annotations" not in properties:
                    errors.append("WorldBiologyOutput must keep trait and functional annotations separate.")
        fixture_path = ROOT / "tests" / "fixtures" / "contracts" / "stellar-system.unknown-input.json"
        fixture = json.loads(fixture_path.read_text(encoding="utf-8"))
        validator = Draft202012Validator(
            {"$ref": f'{schema["$id"]}#/$defs/StellarSystem'},
            registry=registry,
            format_checker=FormatChecker(),
        )
        fixture_errors = sorted(validator.iter_errors(fixture), key=lambda e: list(e.path))
        for error in fixture_errors:
            errors.append("StellarSystem fixture: " + error.message)
        phenomenon_required = definitions["GenerativePhenomenon"]["allOf"][1]["required"]
        if "biome_ids" in phenomenon_required:
            errors.append("GenerativePhenomenon must not require a phenomenon for every biome.")
    except Exception as exc:  # report a useful CI error for malformed registry/references
        errors.append(f"Schema registry validation raised {type(exc).__name__}: {exc}")

    return fail(errors) if errors else (print("Repository validation passed.") or 0)


if __name__ == "__main__":
    raise SystemExit(main())
