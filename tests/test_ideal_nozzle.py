import math
import unittest

from scripts.ideal_nozzle import (
    area_ratio,
    calculate_operating_point,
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

    def test_baseline_operating_point(self):
        result = calculate_operating_point()
        self.assertAlmostEqual(result["stagnation_pressure_pa"], 371967.2, delta=1.0)
        self.assertAlmostEqual(result["exit_temperature_k"], 206.8966, places=3)
        self.assertAlmostEqual(result["exit_velocity_m_s"], 432.49, delta=0.02)
        self.assertAlmostEqual(result["mass_flow_per_jet_kg_s"], 0.232, delta=0.002)
        self.assertGreater(result["reynolds_number_exit_diameter"], 1.0e6)

    def test_rejects_non_physical_operating_conditions(self):
        with self.assertRaises(ValueError):
            calculate_operating_point(exit_diameter_m=0.0)
        with self.assertRaises(ValueError):
            calculate_operating_point(ambient_pressure_pa=-1.0)


if __name__ == "__main__":
    unittest.main()
