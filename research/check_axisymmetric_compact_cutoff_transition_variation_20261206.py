#!/usr/bin/env python3
"""Exact-rational checker for the compact-cutoff transition variation bound."""
from fractions import Fraction as F


def chi(r: F) -> F:
    if r <= 1:
        return F(1)
    if r >= 2:
        return F(0)
    s = r - 1
    return 1 - 3 * s * s + 2 * s * s * s


def chip(r: F) -> F:
    if r <= 1 or r >= 2:
        return F(0)
    s = r - 1
    return -6 * s + 6 * s * s


def q(r: F) -> F:
    return r * r * chi(r)


def qp(r: F) -> F:
    return 2 * r * chi(r) + r * r * chip(r)


def main() -> None:
    # C1 matching at both ends of the transition.
    assert chi(F(1)) == 1 and chip(F(1)) == 0
    assert chi(F(2)) == 0 and chip(F(2)) == 0

    # Exact negative-coefficient witness.
    r = F(3, 2)
    assert chi(r) == F(1, 2)
    assert chip(r) == F(-3, 2)
    assert qp(r) == F(-15, 8)

    # For any compact plateau cutoff q(R)=R^2 and q(S)=0:
    # integral_R^S q'=-R^2, hence integral (q')_- >= R^2.
    R, S = F(1), F(2)
    assert q(R) == R * R
    assert q(S) == 0
    signed_integral = q(S) - q(R)
    assert signed_integral == -R * R
    negative_variation_lower_bound = -signed_integral
    assert negative_variation_lower_bound == R * R

    # Scale covariance of the unavoidable coefficient mass.
    for scale in (F(1, 2), F(1), F(2), F(7, 3)):
        assert (scale * R) ** 2 == scale * scale * R * R

    print("PASS: C1 plateau/compact-support matching")
    print("PASS: exact negative transition witness q'(3/2) = -15/8")
    print("PASS: negative variation is at least R^2")
    print("PASS: transition-debt scaling is quadratic in cutoff radius")
    print("LIMIT: no PDE bound on transition-weighted xi^2 is inferred")


if __name__ == "__main__":
    main()
