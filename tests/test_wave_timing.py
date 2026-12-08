import os
import runpy
import unittest
from pathlib import Path
from unittest.mock import patch

os.environ["MPLBACKEND"] = "Agg"

import matplotlib.pyplot as plt
import numpy as np


class WaveTimingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        source = Path(__file__).resolve().parents[1] / "SHM-1.py"
        with (
            patch("matplotlib.pyplot.show"),
            patch("matplotlib.animation.FuncAnimation"),
        ):
            cls.demo = runpy.run_path(str(source))
        plt.close("all")

    def test_samples_start_at_zero_and_follow_the_step(self):
        samples = np.array(list(self.demo["data_gen"]()))
        expected = np.arange(self.demo["numstep"]) * self.demo["step"]
        np.testing.assert_allclose(samples[:, 0], expected, atol=1e-12)

    def test_each_wave_matches_its_timestamp(self):
        samples = np.array(list(self.demo["data_gen"]()))
        t = samples[:, 0]
        amplitude = self.demo["amp"]
        np.testing.assert_allclose(
            samples[:, 1], amplitude * np.sin(2 * np.pi * t), atol=1e-12
        )
        np.testing.assert_allclose(
            samples[:, 2], amplitude * np.sin(4 * np.pi * t), atol=1e-12
        )
        np.testing.assert_allclose(
            samples[:, 3], samples[:, 1] * np.exp(-0.25 * t), atol=1e-12
        )


if __name__ == "__main__":
    unittest.main()
