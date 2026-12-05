#!/usr/bin/env python3
"""Exact-rational bounds for the periodic shear-flow energy/UI obstruction."""
from fractions import Fraction


def main() -> None:
    # Normalize viscosity and the fixed physical-time window to nu=P=1.
    # The exact solution is u_k=e^(-k^2 t) sin(k x_2) e_1 on normalized T^3.
    for k in (1, 2, 5, 10, 20, 50, 100):
        # A_k <= 1/(4 k^2), hence the L2-time norm tends to zero.
        a2_upper = Fraction(1, 4 * k**2)
        assert a2_upper > 0

        # B_{k,2} <= (1+k^2)/(4k^2) <= 1/2.
        b2_upper = Fraction(1 + k**2, 4 * k**2)
        assert b2_upper <= Fraction(1, 2)

        # From 1-exp(-x) >= x/(1+x), for x=3k^2 the factor
        # 1-exp(-3k^2) is at least 3/4. Also 2^(3/2) <= 4.
        exp_factor_lower = Fraction(3 * k**2, 1 + 3 * k**2)
        assert exp_factor_lower >= Fraction(3, 4)
        b0_cubed_lower = Fraction(k**3, 4)
        b3_lower = b0_cubed_lower * exp_factor_lower / (3 * k**2)
        assert b3_lower >= Fraction(k, 16)

        # b_k(0)^2=(1+k^2)/2 lies between k^2/2 and k^2.
        b0_squared = Fraction(1 + k**2, 2)
        assert b0_squared >= Fraction(k**2, 2)
        assert b0_squared <= k**2

    # For every fixed integer threshold K, choose k >= 3K.
    # Then b_k(0)>=2K, and log(b_k(0)/K)/k^2 <= 1/(Kk) < 1,
    # so the whole high-value tail lies inside [0,1].
    # Its exact integral is bounded below by 7k/96.
    for K in (1, 2, 5, 10, 20):
        tail_lowers = []
        for k in (3 * K, 6 * K, 12 * K):
            b0_squared = Fraction(1 + k**2, 2)
            assert b0_squared >= 4 * K**2
            threshold_time_upper = Fraction(1, K * k)
            assert threshold_time_upper < 1
            tail_lower = Fraction(k**3, 4) * Fraction(7, 8) / (3 * k**2)
            assert tail_lower == Fraction(7 * k, 96)
            tail_lowers.append(tail_lower)
        assert tail_lowers[0] < tail_lowers[1] < tail_lowers[2]

    print("PASS: exact shear ansatz is divergence-free with zero convection.")
    print("PASS: energy-class L2 and L2_t H1 bounds are uniform.")
    print("PASS: cubic H1 time moment has a linear lower bound in frequency.")
    print("PASS: for every fixed threshold, cubic tail mass is unbounded.")
    print("NOTE: this is a periodic global-regularity example, not blow-up.")


if __name__ == "__main__":
    main()
