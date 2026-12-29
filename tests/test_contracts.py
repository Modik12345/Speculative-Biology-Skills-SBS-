from __future__ import annotations

import json
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker
from referencing import Registry, Resource

ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = ROOT / "schemas" / "v1" / "registry.schema.json"


class ContractRegistryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
        cls.registry = Registry().with_resource(
            cls.schema["$id"], Resource.from_contents(cls.schema)
        )

    def validator(self, name: str) -> Draft202012Validator:
        return Draft202012Validator(
            {"$ref": f'{self.schema["$id"]}#/$defs/{name}'},
            registry=self.registry,
            format_checker=FormatChecker(),
        )

    def test_registry_is_valid_json_schema(self) -> None:
        Draft202012Validator.check_schema(self.schema)
        for name, definition in self.schema["$defs"].items():
            with self.subTest(contract=name):
                Draft202012Validator.check_schema(definition)

    def test_unknown_stellar_input_is_explicit_and_valid(self) -> None:
        path = ROOT / "tests" / "fixtures" / "contracts" / "stellar-system.unknown-input.json"
        fixture = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(list(self.validator("StellarSystem").iter_errors(fixture)), [])

    def test_missing_provenance_is_rejected(self) -> None:
        path = ROOT / "tests" / "fixtures" / "contracts" / "stellar-system.unknown-input.json"
        fixture = json.loads(path.read_text(encoding="utf-8"))
        fixture.pop("provenance")
        self.assertTrue(list(self.validator("StellarSystem").iter_errors(fixture)))

    def test_contract_catalog_is_complete(self) -> None:
        expected = {
            "StellarSystem", "PlanetaryBaseline", "PlanetInteriorOutput",
            "GeodynamicOutput", "InitialSurfaceMap", "WorldClimateOutput",
            "WorldHydrologyOutput", "WorldGeochemistryOutput",
            "WorldBiogeographyInput", "WorldBiologyOutput",
            "GenerativePhenomenon", "RunManifest",
        }
        self.assertTrue(expected.issubset(self.schema["$defs"]))

    def test_traits_and_functions_are_separate(self) -> None:
        organism = self.schema["$defs"]["WorldBiologyOutput"]["allOf"][1]["properties"]["organisms"]["items"]["properties"]
        self.assertIn("trait_annotations", organism)
        self.assertIn("functional_annotations", organism)
        self.assertNotEqual(organism["trait_annotations"], organism["functional_annotations"])

    def test_generators_do_not_require_one_phenomenon_per_biome(self) -> None:
        required = self.schema["$defs"]["GenerativePhenomenon"]["allOf"][1]["required"]
        self.assertNotIn("biome_ids", required)


if __name__ == "__main__":
    unittest.main()
