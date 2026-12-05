#!/usr/bin/env python3
"""Exact-rational checks for the shifted all-q strain-excess optimizer."""
from fractions import Fraction as F
from math import isqrt

A2 = F(2, 3)


def sqrt_interval(x: F, scale: int = 10**24) -> tuple[F, F]:
    assert x >= 0
    n = (x.numerator * scale * scale) // x.denominator
    k = isqrt(n)
    lo, hi = F(k, scale), F(k + 1, scale)
    assert lo * lo <= x <= hi * hi
    return lo, hi


def polynomial(q: F, theta: F, u: F) -> F:
    return ((q + 2) * u * u + 2 * (q + 1) * theta * u
            + q * theta * theta - q * A2)


def u_interval(q: F, theta: F) -> tuple[F, F]:
    disc = theta * theta + q * (q + 2) * A2
    slo, shi = sqrt_interval(disc)
    lo = (slo - (q + 1) * theta) / (q + 2)
    hi = (shi - (q + 1) * theta) / (q + 2)
    assert lo > 0
    assert polynomial(q, theta, lo) <= 0 <= polynomial(q, theta, hi)
    assert (hi + theta) ** 2 < A2
    return lo, hi


def alpha_interval(q: int, theta: F) -> tuple[F, F]:
    lo, hi = u_interval(F(q), theta)
    factor_lo = 1 - (hi + theta) ** 2 / A2
    factor_hi = 1 - (lo + theta) ** 2 / A2
    assert factor_lo > 0
    return 2 * lo**q * factor_lo, 2 * hi**q * factor_hi


def cmat_squared(q: int) -> F:
    return F(16, (q + 2) ** 2) * F(2 * q, 3 * (q + 2)) ** q


def check() -> None:
    # Exact interval roots and strict shifted improvement for rational theta.
    for theta in (F(1, 10), F(1, 4), F(1, 2)):
        for q in (1, 2, 3, 4):
            _, alpha_hi = alpha_interval(q, theta)
            assert alpha_hi * alpha_hi < cmat_squared(q)

    # The zero-shift limit is exactly the old homogeneous matrix constant.
    for q in (1, 2, 3, 4):
        u_squared = A2 * F(q, q + 2)
        alpha_zero_squared = F(16, (q + 2) ** 2) * u_squared**q
        assert alpha_zero_squared == cmat_squared(q)

    # q=2 radicand is identical to the existing closed-form shifted envelope.
    c, Q = F(1, 4), F(1)
    assert 9 * (c * c + F(16, 3) * Q) == 9 * c * c + 48 * Q

    # Interior q_* exactly solves u(q_*, theta)=kappa.
    for theta, kappa in (
        (F(1, 10), F(1, 2)),
        (F(1, 4), F(2, 5)),
        (F(1, 2), F(1, 5)),
    ):
        qstar = 2 * kappa * (kappa + theta) / (
            A2 - (kappa + theta) ** 2
        )
        assert 1 < qstar < 4
        assert polynomial(qstar, theta, kappa) == 0
        lo, hi = u_interval(qstar, theta)
        assert lo <= kappa <= hi

    # Endpoint thresholds are u(q=1) and u(q=4); verify clamp examples.
    theta = F(1, 4)
    u1_lo, u1_hi = u_interval(F(1), theta)
    u4_lo, u4_hi = u_interval(F(4), theta)
    assert u1_lo < u1_hi and u4_lo < u4_hi
    assert F(1, 10) < u1_lo       # q_* = 1
    assert F(3, 4) > u4_hi        # q_* = 4

    print("PASS: exact shifted pointwise optimizer for q=1,2,3,4")
    print("PASS: shifted coefficient is strictly below C_mat(q)")
    print("PASS: zero-shift limit recovers the unshifted all-q constant")
    print("PASS: q=2 crosswalk to the existing closed-form envelope")
    print("PASS: interior q_* and endpoint clamps are exact")
    print("SCOPE: algebraic optimizer only; no profile or blow-up certified")


if __name__ == "__main__":
    check()
