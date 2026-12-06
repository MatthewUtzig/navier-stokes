#!/usr/bin/env python3
"""Exact-rational regression for the finite-p conservative transport identity.

This checks one smooth 1D test field on a bounded interval with zero boundary
flux. It is an exact integration-by-parts regression, not a Navier--Stokes
solution, profile construction, or blow-up proof.
"""
from fractions import Fraction
from math import comb


def integral_div_v_xi_p(p: int) -> Fraction:
    # xi(x)=1+x and V(x)=x(1-x), so V'=1-2x.
    return sum(
        Fraction(comb(p, k), 1)
        * (Fraction(1, k + 1) - Fraction(2, k + 2))
        for k in range(p + 1)
    )


def integral_v_xi_p_minus_1_xi_prime(p: int) -> Fraction:
    # xi'=1; integrate V(x) * xi(x)^(p-1) exactly.
    return sum(
        Fraction(comb(p - 1, k), 1)
        * (Fraction(1, k + 2) - Fraction(1, k + 3))
        for k in range(p)
    )


def main() -> None:
    checked = 0
    for p in range(2, 65):
        a = integral_div_v_xi_p(p)
        b = integral_v_xi_p_minus_1_xi_prime(p)
        lhs = a + b
        rhs = Fraction(p - 1, p) * a
        assert lhs == rhs, (p, lhs, rhs)

        # The former 1/p coefficient is genuinely different for this
        # nondegenerate test field whenever p>2.
        if p > 2:
            old_rhs = Fraction(1, p) * a
            assert a != 0 and lhs != old_rhs, (p, lhs, old_rhs)
        checked += 1

    print(
        f"PASS: exact rational conservative-transport identity for "
        f"p=2..64 ({checked} exponents)"
    )
    print("PASS: former 1/p coefficient rejected for every p=3..64")


if __name__ == "__main__":
    main()
