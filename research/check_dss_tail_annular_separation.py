#!/usr/bin/env python3
"""Exact-rational scaling regression for the DSS annular separation lemma.

This checks the powers of R used in the proof. It is not a proof of the
functional-analytic maximal-regularity theorem or of any candidate profile.
"""
from fractions import Fraction as F


def check() -> None:
    # Choose R=16**k so all powers below are rational for delta=3/4.
    for k in range(1, 9):
        R = 16**k
        test_l1 = F(64**k)                   # ||phi_R||_1 ~ R**(3/2)
        test_laplacian_l1 = F(1, 4**k)       # ||Delta phi_R||_1 ~ R**(-1/2)
        test_l2_squared = F(1, R**3) * R**3 # ||phi_R||_2**2 ~ R**(-3) R**3
        remainder = F(1, 2**(7*k))          # |V| ~ R**(-1-delta), delta=3/4

        leading_pairing = F(1, R) * test_l1
        remainder_time_pairing = remainder * test_l1
        laplacian_pairing = remainder * test_laplacian_l1

        assert leading_pairing == 4**k       # R**(1/2), grows
        assert remainder_time_pairing == F(1, 2**k)  # R**(1/2-delta), decays
        assert laplacian_pairing == F(1, 2**(9*k))   # R**(-3/2-delta), decays
        assert test_l2_squared == 1

    # At delta=1/2, the time-distribution pairing is O(1), not o(1).
    for k in range(1, 9):
        test_l1 = F(64**k)
        endpoint_remainder = F(1, 2**(6*k))  # R**(-1-delta), delta=1/2
        endpoint_time_pairing = endpoint_remainder * test_l1
        assert endpoint_time_pairing == 1

    print("PASS: annular test scaling; delta=3/4 remainder terms vanish")
    print("PASS: delta=1/2 endpoint remains O(1)")
    print("NOTE: scaling regression only; no PDE certificate is verified")


if __name__ == "__main__":
    check()
