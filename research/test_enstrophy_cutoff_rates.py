import unittest
from fractions import Fraction as F

from check_enstrophy_cutoff_rates import TailExponents, analyze


class EnstrophyCutoffRateTests(unittest.TestCase):
    def test_critical_candidate_closes_enstrophy_cutoff(self):
        result = analyze(TailExponents(F(1), F(2), F(3), F(2)))
        self.assertTrue(result["enstrophy_cutoff_closes"])
        self.assertEqual(result["powers"]["drift_cutoff"], "-1")
        self.assertEqual(result["powers"]["transport_cutoff"], "-3")
        self.assertEqual(result["powers"]["diffusion_cutoff"], "-3")
        self.assertEqual(result["powers"]["stretching_tail"], "-3")

    def test_critical_velocity_is_not_guaranteed_l2(self):
        result = analyze(TailExponents(F(1), F(2), F(3), F(2)))
        self.assertFalse(result["velocity_l2_guaranteed"])
        self.assertEqual(result["powers"]["velocity_energy_shell"], "1")

    def test_vorticity_borderline_fails(self):
        result = analyze(TailExponents(F(1), F(3, 2), F(3), F(2)))
        self.assertFalse(result["conditions"]["vorticity_l2"])
        self.assertFalse(result["conditions"]["drift_boundary_vanishes"])
        self.assertFalse(result["enstrophy_cutoff_closes"])

    def test_gradient_vorticity_borderline_fails(self):
        result = analyze(TailExponents(F(1), F(2), F(3, 2), F(2)))
        self.assertFalse(result["conditions"]["gradient_vorticity_l2"])
        self.assertFalse(result["enstrophy_cutoff_closes"])

    def test_transport_borderline_fails(self):
        result = analyze(TailExponents(F(-2), F(2), F(3), F(2)))
        self.assertEqual(result["powers"]["transport_cutoff"], "0")
        self.assertFalse(result["conditions"]["transport_boundary_vanishes"])

    def test_diffusion_borderline_fails(self):
        result = analyze(TailExponents(F(1), F(2), F(0), F(2)))
        self.assertEqual(result["powers"]["diffusion_cutoff"], "0")
        self.assertFalse(result["conditions"]["diffusion_boundary_vanishes"])

    def test_stretching_borderline_fails(self):
        result = analyze(TailExponents(F(1), F(1), F(3), F(1)))
        self.assertEqual(result["powers"]["stretching_tail"], "0")
        self.assertFalse(result["conditions"]["stretching_integrable"])

    def test_strictly_faster_decay_also_closes(self):
        result = analyze(TailExponents(F(2), F(3), F(4), F(3)))
        self.assertTrue(result["enstrophy_cutoff_closes"])


if __name__ == "__main__":
    unittest.main()
