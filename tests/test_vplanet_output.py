from __future__ import annotations

import json
import shutil
import tempfile
import unittest
from pathlib import Path

from tools.vplanet_output import VPLanetOutputError, parse_log_output_orders, validate_run

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "tests" / "fixtures" / "vplanet-output" / "documentation-example"


class VPLanetOutputAdapterTests(unittest.TestCase):

    def test_dimensionless_output_column_preserves_empty_unit(self) -> None:
        log_text = (
            "----- BODY: Earth -----\\n"
            "Output Order: Time[year] Eccentricity[] Inc[deg]\\n"
        )
        columns = parse_log_output_orders(log_text)["Earth"]
        self.assertEqual(columns[1], {"name": "Eccentricity", "unit": ""})
    def test_documented_headerless_output_fixture_validates(self) -> None:
        result = validate_run(FIXTURE)
        self.assertEqual(result["validation_status"], "passed")
        self.assertTrue(result["fixture_only"])
        self.assertEqual(result["bodies"][0]["row_count"], 4)
        self.assertEqual(result["bodies"][0]["columns"][1]["unit"], "LSUN")
        self.assertEqual(result["bodies"][1]["columns"][2]["unit"], "bars")

    def test_forward_file_column_count_must_match_log(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            run_dir = Path(temp_dir) / "run"
            shutil.copytree(FIXTURE, run_dir)
            output = run_dir / "solarsystem.sun.forward"
            output.write_text("0.0 0.0 99\n1.0 0.0 99\n", encoding="utf-8")
            with self.assertRaisesRegex(VPLanetOutputError, "expected 2 columns"):
                validate_run(run_dir)

    def test_declared_units_must_match_vplanet_log(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            run_dir = Path(temp_dir) / "run"
            shutil.copytree(FIXTURE, run_dir)
            manifest_path = run_dir / "run-manifest.json"
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            manifest["bodies"][0]["columns"][1]["unit"] = "W"
            manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
            with self.assertRaisesRegex(VPLanetOutputError, "column names/units mismatch"):
                validate_run(run_dir)

    def test_forward_time_must_be_strictly_increasing(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            run_dir = Path(temp_dir) / "run"
            shutil.copytree(FIXTURE, run_dir)
            output = run_dir / "solarsystem.sun.forward"
            output.write_text("1.0 0.0\n0.0 0.0\n", encoding="utf-8")
            with self.assertRaisesRegex(VPLanetOutputError, "strictly forward"):
                validate_run(run_dir)

    def test_forward_file_requires_at_least_two_time_samples(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            run_dir = Path(temp_dir) / "run"
            shutil.copytree(FIXTURE, run_dir)
            output = run_dir / "solarsystem.sun.forward"
            output.write_text("0.0 0.0\n", encoding="utf-8")
            with self.assertRaisesRegex(VPLanetOutputError, "at least two time samples"):
                validate_run(run_dir)

    def test_manifest_paths_cannot_escape_run_directory(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            run_dir = Path(temp_dir) / "run"
            shutil.copytree(FIXTURE, run_dir)
            manifest_path = run_dir / "run-manifest.json"
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            manifest["bodies"][0]["forward_file"] = "../outside.forward"
            manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
            with self.assertRaisesRegex(VPLanetOutputError, "relative path"):
                validate_run(run_dir)


if __name__ == "__main__":
    unittest.main()
