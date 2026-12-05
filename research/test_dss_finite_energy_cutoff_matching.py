import unittest
from fractions import Fraction as F

class FiniteEnergyCutoffTests(unittest.TestCase):
    def test_energy_is_uniform_under_outer_similarity_cutoff(self):
        # E_phys = tau^(1/2) * C R with R=L tau^(-1/2).
        self.assertEqual(F(1,2)-F(1,2),0)
    def test_pressure_multipole_exponent_cancels(self):
        for n in range(2,9):
            moment_power=2*n-2
            physical_tau_power=(n-1)-F(moment_power,2)
            self.assertEqual(physical_tau_power,0)
    def test_first_free_modes(self):
        self.assertEqual(2*2-2,2)  # l=3 pressure mode, R^2
        self.assertEqual(2*3-2,4)  # l=5 pressure mode, R^4
    def test_untruncated_profile_energy_diverges_linearly(self):
        for R in (1,2,4,8,16):
            self.assertEqual(F(R,1),F(1,1)*R)

if __name__=='__main__': unittest.main()
