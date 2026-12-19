import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "check_data.py"


class CheckDataTest(unittest.TestCase):
    def test_missing_input_is_reported(self):
        with tempfile.TemporaryDirectory() as directory:
            result = subprocess.run(
                [sys.executable, str(SCRIPT), directory], capture_output=True, text=True
            )
        self.assertEqual(result.returncode, 1)
        self.assertIn("Missing 15 of 15 files", result.stdout)
        self.assertIn("event_complete.parquet", result.stdout)

    def test_filenames_present_does_not_claim_content_validation(self):
        names = (
            "away_team", "pbp", "away_team_score", "event", "home_team", "home_team_score",
            "round", "season", "time", "tournament", "venue", "odds", "statistics", "power", "votes",
        )
        with tempfile.TemporaryDirectory() as directory:
            for name in names:
                (Path(directory) / f"{name}_complete.parquet").touch()
            result = subprocess.run(
                [sys.executable, str(SCRIPT), directory], capture_output=True, text=True
            )
        self.assertEqual(result.returncode, 0)
        self.assertIn("file contents were not checked", result.stdout)

    def test_missing_directory_is_an_error(self):
        with tempfile.TemporaryDirectory() as directory:
            result = subprocess.run(
                [sys.executable, str(SCRIPT), str(Path(directory) / "missing")],
                capture_output=True,
                text=True,
            )
        self.assertEqual(result.returncode, 2)
        self.assertIn("Not a directory", result.stderr)


if __name__ == "__main__":
    unittest.main()
