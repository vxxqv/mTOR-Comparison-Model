"""Verify that the example generates all five figures in headless mode."""

import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


class ExampleTest(unittest.TestCase):
    def test_example_writes_valid_png_headers(self):
        script = Path(__file__).resolve().parents[1] / "mtor_ltp_simulation.py"
        expected = {
            "01_time_courses.png", "02_condition_comparison.png", "03_balance_heatmap.png",
            "04_mtor_trajectories.png", "05_radar_profile.png",
        }
        with TemporaryDirectory() as folder:
            copied_script = Path(folder) / script.name
            shutil.copy2(script, copied_script)
            subprocess.run([sys.executable, str(copied_script)], cwd=folder,
                           env={**os.environ, "MPLBACKEND": "Agg"}, check=True, timeout=120)
            output = Path(folder) / "outputs"
            self.assertEqual({plot.name for plot in output.glob("*.png")}, expected)
            for name in expected:
                with (output / name).open("rb") as plot:
                    self.assertEqual(plot.read(8), b"\x89PNG\r\n\x1a\n")
