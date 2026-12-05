import unittest
from fractions import Fraction as F

from check_dss_log_periodic_hodge_gap import (
    check_floquet_gap,
    check_mode_family,
    defect,
    floquet_gap_constant,
    poloidal_curl,
    poloidal_kinetic,
    toroidal_curl,
    toroidal_kinetic,
)


class FloquetHodgeGapTests(unittest.TestCase):
    def test_exact_mode_family(self):
        self.assertTrue(check_mode_family(max_ell=40))

    def test_only_stokeslet_mode_has_zero_defect(self):
        self.assertEqual(
            defect(poloidal_kinetic(2, F(0)), poloidal_curl(2, F(0))),
            F(0),
        )
        for x in (F(1, 1000), F(1, 4), F(1), F(9)):
            self.assertGreater(
                defect(poloidal_kinetic(2, x), poloidal_curl(2, x)),
                F(0),
            )
        self.assertGreater(
            defect(toroidal_kinetic(2, F(0)), toroidal_curl(2, F(0))),
            F(0),
        )

    def test_log_derivative_is_controlled(self):
        for ell in range(1, 25):
            lam = ell * (ell + 1)
            for x in (F(0), F(1, 100), F(1, 2), F(2), F(10)):
                lp = poloidal_kinetic(lam, x)
                dp = defect(lp, poloidal_curl(lam, x))
                lt = toroidal_kinetic(lam, x)
                dt = defect(lt, toroidal_curl(lam, x))
                self.assertGreaterEqual(dp, x * lp)
                self.assertGreaterEqual(dt, x * lt)

    def test_non_stokeslet_spectral_gap(self):
        for ell in range(2, 30):
            lam = ell * (ell + 1)
            for x in (F(0), F(1, 100), F(1), F(25)):
                lp = poloidal_kinetic(lam, x)
                dp = defect(lp, poloidal_curl(lam, x))
                self.assertGreaterEqual(dp, F(80, 21) * lp)
        for ell in range(1, 30):
            lam = ell * (ell + 1)
            lt = toroidal_kinetic(lam, F(0))
            dt = defect(lt, toroidal_curl(lam, F(0)))
            self.assertGreaterEqual(dt, F(2, 3) * lt)

    def test_floquet_gap_for_certified_frequency_floor(self):
        self.assertEqual(floquet_gap_constant(F(1, 3)), F(1, 9))
        self.assertEqual(floquet_gap_constant(F(2)), F(2, 3))
        self.assertEqual(check_floquet_gap(F(1, 3), max_ell=24), F(1, 9))

    def test_reject_nonpositive_frequency_floor(self):
        for value in (F(0), F(-1, 10)):
            with self.assertRaises(ValueError):
                floquet_gap_constant(value)


if __name__ == "__main__":
    unittest.main()
