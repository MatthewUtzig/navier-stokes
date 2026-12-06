#!/usr/bin/env python3
"""Exact-rational regression checks for the DSS no-log shell-enstrophy algebra.

This checks constants and scaling identities only. It does not verify the
analytic hypotheses, a DSS profile, or Navier--Stokes blow-up.
"""
from fractions import Fraction as Q


def radial_error_integral(R: Q) -> Q:
    # Integral_R^{2R} r^-4 dr = 7/(24 R^3).
    return Q(1, 3) * (R ** -3 - (2 * R) ** -3)


def main() -> None:
    for R in (Q(1), Q(2), Q(7, 3), Q(10)):
        assert radial_error_integral(R) == Q(7, 24) * R ** -3

    # 4*pi times the radial integral gives 7*pi/(6 R^3);
    # keep pi symbolic and verify its rational coefficient.
    assert 4 * Q(7, 24) == Q(7, 6)

    # M2 >= 4 P c/(3 Cv) implies M2/(8 P R) >= c/(6 Cv R).
    assert Q(4, 3) / 8 == Q(1, 6)

    # The shell-error requirement 7*pi*Cw^2/(6 R^3)
    # <= c/(6 Cv R) is equivalent to Cw^2/R^2 <= c/(7*pi*Cv).
    # Verify the coefficient after clearing positive denominators.
    assert Q(7, 6) * Q(1, 7) == Q(1, 6)

    # For phi_R(y)=R^(-3/2) phi(y/R), L2 norm is invariant and
    # curl(phi_R)=R^(-5/2)(curl phi)(y/R).
    # Pairing against U(R z) therefore scales as R^(1/2) U(R z),
    # i.e. as R^(-1/2) times the pairing against the rescaled field R U(Rz).
    assert Q(3) - Q(5, 2) == Q(1, 2)
    assert Q(3) - Q(3) == 0

    # Landau interpolation: an O(r^-2) C0 remainder with bounded C2
    # gives an O(r^-1) first-derivative remainder (square-root exponent).
    assert Q(2) * Q(1, 2) == Q(1)

    print("PASS: radial shell coefficient, enstrophy threshold, cutoff scaling,")
    print("      and no-log interpolation exponents (exact rational arithmetic).")
    print("LIMIT: analytic profile hypotheses and all blow-up transfer steps")
    print("       remain conditional and are not machine-verified here.")


if __name__ == "__main__":
    main()
