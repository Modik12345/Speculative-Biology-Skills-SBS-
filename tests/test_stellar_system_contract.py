from __future__ import annotations

import json
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker
from referencing import Registry, Resource

ROOT = Path(__file__).resolve().parents[1]
REGISTRY_PATH = ROOT / "schemas" / "v1" / "registry.schema.json"
FIXTURE_PATH = ROOT / "tests" / "fixtures" / "contracts" / "stellar-system.unknown-input.json"


class StellarSystemPlan01ContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.schema = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
        cls.registry = Registry().with_resource(
            cls.schema["$id"], Resource.from_contents(cls.schema)
        )
        cls.validator = Draft202012Validator(
            {"$ref": f'{cls.schema["$id"]}#/$defs/StellarSystem'},
            registry=cls.registry,
            format_checker=FormatChecker(),
        )

    def test_explicit_unknown_stellar_system_is_valid(self) -> None:
        fixture = json.loads(FIXTURE_PATH.read_text(encoding="utf-8"))
        self.assertEqual(list(self.validator.iter_errors(fixture)), [])

    def test_unknown_stellar_inputs_are_not_replaced_with_numeric_defaults(self) -> None:
        fixture = json.loads(FIXTURE_PATH.read_text(encoding="utf-8"))
        star = fixture["stars"][0]
        for field in (
            "mass", "radius", "age", "luminosity", "effective_temperature",
            "metallicity", "stellar_rotation_period", "spectrum",
            "evolution_history", "activity_history",
        ):
            with self.subTest(field=field):
                self.assertEqual(star[field]["status"], "unknown")
        self.assertEqual(fixture["radiation_environment"]["status"], "unknown")
        self.assertEqual(fixture["orbital_solution"]["stability_assessment"]["status"], "unknown")
        self.assertEqual(fixture["orbital_solution"]["resonance_assessment"]["status"], "unknown")

    def test_plan01_schema_extensions_are_present(self) -> None:
        defs = self.schema["$defs"]
        star_properties = defs["Star"]["properties"]
        system_properties = defs["StellarSystem"]["allOf"][1]["properties"]
        body_properties = system_properties["bodies"]["items"]["properties"]
        orbital_properties = system_properties["orbital_solution"]["properties"]
        self.assertIn("metallicity", star_properties)
        self.assertIn("spectrum", star_properties)
        self.assertIn("time_context", system_properties)
        self.assertIn("radiation_environment", system_properties)
        self.assertIn("spin_state", body_properties)
        self.assertIn("tidal_assessment", body_properties)
        self.assertIn("stability_assessment", orbital_properties)
        self.assertIn("resonance_assessment", orbital_properties)
        self.assertIn("DataAvailability", defs)

    def test_eccentricity_can_be_unit_annotated_or_explicitly_unknown(self) -> None:
        validator = Draft202012Validator(
            {"$ref": f'{self.schema["$id"]}#/$defs/OrbitalElement/properties/eccentricity'},
            registry=self.registry,
            format_checker=FormatChecker(),
        )
        unknown = {"status": "unknown", "reason": "No orbit has been selected."}
        self.assertEqual(list(validator.iter_errors(unknown)), [])
        self.assertEqual(list(validator.iter_errors({"value": 0.1, "unit": "1"})), [])
        self.assertTrue(list(validator.iter_errors(-0.1)))


if __name__ == "__main__":
    unittest.main()
