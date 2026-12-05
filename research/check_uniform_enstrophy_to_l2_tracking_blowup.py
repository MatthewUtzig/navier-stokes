#!/usr/bin/env python3
"""Exact algebraic checks for the DSS enstrophy-floor/tracking note.

This script checks constants, the one-variable factorization, the radial tail
comparison, and similarity exponents. It does not verify the PDE identity,
the profile existence theorem, the interval certificate, or the tracking
estimate.
"""
from fractions import Fraction as F


def poly_mul(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def main():
    # 27(4w+1)^4 - 16384 w^3 = (4w-3)^2(432w^2+56w+3).
    linear = [F(1), F(4)]
    lhs = poly_mul(poly_mul(poly_mul(linear, linear),
                            poly_mul(linear, linear)), [F(27)])
    lhs[3] -= F(16384)
    rhs = poly_mul([F(9), F(-24), F(16)],
                   [F(3), F(56), F(432)])
    assert lhs == rhs

    # C_S = 2^(2/3) * 3^(-1/2) * pi^(-2/3).
    # C_str = C_S^(3/2) / (3 sqrt(3)) = 2 * 3^(-9/4) * pi^(-1).
    cs = {2: F(2, 3), 3: F(-1, 2), "pi": F(-2, 3)}
    cs32 = {base: power * F(3, 2) for base, power in cs.items()}
    cstr = dict(cs32)
    cstr[3] -= F(3, 2)
    assert cstr == {2: F(1), 3: F(-9, 4), "pi": F(-1)}

    # C_str^(-1) * (4 nu / 3)^(3/4) = 3 sqrt(6) pi nu^(3/4).
    inv_cstr = {2: F(-1), 3: F(9, 4), "pi": F(1)}
    threshold_factor = {2: F(3, 2), 3: F(-3, 4), "nu": F(3, 4)}
    xstar = {
        base: inv_cstr.get(base, F(0)) + threshold_factor.get(base, F(0))
        for base in set(inv_cstr) | set(threshold_factor)
    }
    assert xstar == {
        2: F(1, 2), 3: F(3, 2), "pi": F(1), "nu": F(3, 4)
    }

    # For r >= 1, r^2/(1+r)^4 <= r^(-2), giving the stated tail integral.
    for r in (F(1), F(2), F(5), F(17, 3), F(100)):
        assert r**4 <= (1 + r)**4

    # Similarity gradient L2 scaling: tau^(-1) * tau^(3/4) = tau^(-1/4).
    assert F(-1) + F(3, 4) == F(-1, 4)
    # A physical tracking exponent kappa-1/4 rescales to kappa.
    for kappa in (F(1, 4), F(1, 2), F(1), F(3, 2)):
        assert (kappa - F(1, 4)) + F(1, 4) == kappa

    # Tail radius R0 = 16 pi C1^2 / X_*^2 makes 4 pi C1^2 / R0 = X_*^2/4.
    assert F(4, 16) == F(1, 4)

    print("PASS: exact quartic factorization for the threshold minimization")
    print("PASS: exact Sobolev/Betchov coefficient exponent algebra")
    print("PASS: exact X_* = 3 sqrt(6) pi nu^(3/4) exponent algebra")
    print("PASS: radial tail domination and similarity L2 scaling")
    print("SCOPE: algebraic checks only; no PDE/certificate/tracking proof encoded")


if __name__ == "__main__":
    main()
