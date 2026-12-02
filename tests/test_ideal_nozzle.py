import math
import unittest

from scripts.ideal_nozzle import (
    area_ratio,
    stagnation_to_static_pressure_ratio,
    stagnation_to_static_temperature_ratio,
)


class IdealNozzleTests(unittest.TestCase):
    def test_sonic_area_ratio_is_one(self):
        self.assertAlmostEqual(area_ratio(1.0), 1.0)

    def test_mach_1_5_air_reference_ratios(self):
        self.assertAlmostEqual(area_ratio(1.5), 1.17617, places=4)
        self.assertAlmostEqual(stagnation_to_static_pressure_ratio(1.5), 3.6710, places=3)
        self.assertAlmostEqual(stagnation_to_static_temperature_ratio(1.5), 1.45)

    def test_rejects_subsonic_mach(self):
        with self.assertRaises(ValueError):
            area_ratio(0.9)

    def test_rejects_invalid_gamma(self):
        with self.assertRaises(ValueError):
            stagnation_to_static_pressure_ratio(1.5, 1.0)

    def test_rejects_non_finite_inputs(self):
        with self.assertRaises(ValueError):
            area_ratio(math.inf)


if __name__ == "__main__":
    unittest.main()
