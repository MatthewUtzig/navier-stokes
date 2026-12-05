import unittest
from fractions import Fraction as F
from check_dss_first_global_stf_moments import check_sample

class FirstGlobalSTFMoments(unittest.TestCase):
    def test_rank_three_matches_local_resonance(self):
        i3,_,K=check_sample(F(2),F(1),F(3),F(6))
        self.assertEqual(i3,F(2,105)*F(2)*(-31*K+14))
    def test_rank_five_is_independent_of_beta_and_nu(self):
        a=check_sample(F(2),F(1),F(1),F(0))[1]
        b=check_sample(F(2),F(1),F(7),F(13))[1]
        self.assertEqual(a,b)
    def test_resonance_ratio_removes_rank_three_but_not_rank_five(self):
        alpha=F(60); sigma2=F(31,60)*alpha*alpha
        K=F(3,4)*alpha*alpha-sigma2
        self.assertEqual(-31*K+14*sigma2,0)
        self.assertNotEqual(F(2,15)*alpha*K,0)
    def test_multiple_rational_samples(self):
        for vals in ((F(1),F(1),F(1),F(0)),(F(3),F(2),F(5),F(9))):
            check_sample(*vals)

if __name__=='__main__': unittest.main()
