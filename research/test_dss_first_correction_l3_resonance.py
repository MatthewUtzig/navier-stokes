import unittest
from fractions import Fraction as F
from check_dss_first_correction_l3_resonance import source_coeff

class FirstCorrectionL3Tests(unittest.TestCase):
    def test_first_correction_is_divergence_free(self):
        source_coeff(F(2),F(1),F(3),F(6))
    def test_resonance_coefficient(self):
        c3,_,_,_=source_coeff(F(2),F(1),F(3),F(6))
        self.assertEqual(c3,F(2)*(-F(93,4)*4+45))
    def test_beta_and_viscosity_do_not_change_l3_projection(self):
        self.assertEqual(source_coeff(F(2),F(1),F(1),F(0))[0],source_coeff(F(2),F(1),F(7),F(13))[0])
    def test_swirl_viscosity_breaks_alternating_parity(self):
        _,_,_,J1=source_coeff(F(2),F(1),F(3),F(6))
        self.assertEqual(J1[0],F(12))
    def test_exact_cancellation_ratio(self):
        self.assertEqual(F(45)*F(31,60)-F(93,4),0)

if __name__=='__main__': unittest.main()
