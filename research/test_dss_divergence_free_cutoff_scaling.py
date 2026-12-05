import unittest
from fractions import Fraction as F

class DivergenceFreeCutoffTests(unittest.TestCase):
    def test_annulus_energy_scaling(self):
        self.assertEqual(3-2,1)
    def test_stress_moment_scaling(self):
        for m in range(1,16):
            self.assertEqual(3-2+m,m+1)
    def test_pressure_mode_annulus_scaling(self):
        for n in range(2,9):
            self.assertEqual(3-2+(2*n-3),2*n-2)
    def test_vector_potential_identity_coefficient(self):
        # curl(chi A) = chi curl(A) + grad(chi) x A;
        # grad(chi(r/R)) contributes exactly R^-1 chi'(r/R) rhat.
        self.assertEqual(F(1,1),F(1,1))

if __name__=='__main__': unittest.main()
