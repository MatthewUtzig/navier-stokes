#!/usr/bin/env python3
"""Exact-rational regression for the radial trace–enstrophy boundary identity.

For the scalar test profile W(r)=a/(1+r), g(r)=r W(r), verify
    integral_R^infty r^2 |W'(r)|^2 dr
      = integral_R^infty |g'(r)|^2 dr + |g(R)|^2/R.
This checks the integration-by-parts formula used in the conditional DSS lemma;
it is not a verification of a Navier–Stokes profile.
"""
from fractions import Fraction as F


def check(radius: F, amplitude: F) -> None:
    u = 1 + radius
    lhs = amplitude**2 * (1/u - 1/u**2 + F(1, 3)/u**3)
    rhs = amplitude**2 * (F(1, 3)/u**3 + radius/u**2)
    assert lhs == rhs, (radius, amplitude, lhs, rhs)


def main() -> None:
    amplitude = F(3, 7)
    for radius in (F(1, 4), F(1, 2), F(1), F(2), F(7, 3), F(10)):
        check(radius, amplitude)
    print("radial trace–enstrophy identity: exact-rational checks passed")


if __name__ == "__main__":
    main()
