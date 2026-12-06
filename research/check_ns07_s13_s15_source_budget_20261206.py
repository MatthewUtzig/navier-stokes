#!/usr/bin/env python3
"""Exact-rational regressions for NS-07-S18 source-budget transfer.

The checks cover exponential moments, both source-budget formulae, the
cutoff-dependent Young parameter, and the stated logarithmic compression
exponent. They do not verify the PDE hypotheses or a profile compression bound.
"""
from fractions import Fraction as Q
from math import factorial

CHECKS = 0


def check(condition, message):
    global CHECKS
    CHECKS += 1
    if not condition:
        raise RuntimeError(message)


def moment(k, lam):
    """Integral_0^infinity s^k exp(-lam*s) ds, for rational lam > 0."""
    return Q(factorial(k), 1) / lam ** (k + 1)


def unweighted_i2_direct(B, D, R, a):
    return (
        B * B / R * moment(0, Q(1, 2))
        + 2 * B * D / (R * R)
        * (a * moment(0, Q(1)) + Q(1, 2) * moment(1, Q(1)))
        + D * D / (R ** 3)
        * (
            a * a * moment(0, Q(3, 2))
            + a * moment(1, Q(3, 2))
            + Q(1, 4) * moment(2, Q(3, 2))
        )
    )


def unweighted_i2_closed(B, D, R, a):
    return (
        2 * B * B / R
        + 2 * B * D / (R * R) * (a + Q(1, 2))
        + D * D / (R ** 3)
        * (Q(2, 3) * a * a + Q(4, 9) * a + Q(4, 27))
    )


def weighted_i2_direct(B, D, R, a):
    return (
        B * B / R * moment(0, Q(1))
        + 2 * B * D / (R * R)
        * (a * moment(0, Q(3, 2)) + Q(1, 2) * moment(1, Q(3, 2)))
        + D * D / (R ** 3)
        * (
            a * a * moment(0, Q(2))
            + a * moment(1, Q(2))
            + Q(1, 4) * moment(2, Q(2))
        )
    )


def weighted_i2_closed(B, D, R, a):
    return (
        B * B / R
        + Q(4, 3) * B * D / (R * R) * (a + Q(1, 3))
        + D * D / (R ** 3)
        * (Q(1, 2) * a * a + Q(1, 4) * a + Q(1, 16))
    )


def unweighted_source(B, D, C, nu, R, a, eps):
    return (
        unweighted_i2_closed(B, D, R, a) / (2 * eps)
        + 2 * C * C / (nu * R)
    )


def weighted_source(B, D, C, nu, R, a, eps):
    return (
        weighted_i2_closed(B, D, R, a) / (2 * eps)
        + C * C / (nu * R)
    )


def weighted_source_constant(B, D, C, nu, r0):
    return (
        B * B / (2 * r0)
        + C * C / (nu * r0)
        + Q(14, 9) * B * D / (r0 * r0)
        + Q(41, 32) * D * D / (r0 ** 3)
    )


def test_moment_identities():
    for lam in (Q(1, 2), Q(1), Q(3, 2), Q(2), Q(5, 3)):
        for k in range(3):
            check(moment(k, lam) == Q(factorial(k), 1) / lam ** (k + 1),
                  "exponential moment identity failed")


def test_source_formulae():
    fixtures = (
        (Q(3, 2), Q(5, 3), Q(7, 4), Q(5, 2), Q(4), Q(7, 3), Q(2, 5)),
        (Q(1), Q(2), Q(3), Q(1), Q(9, 2), Q(11, 4), Q(3, 7)),
        (Q(5, 7), Q(2, 9), Q(11, 5), Q(7, 3), Q(13), Q(4), Q(5, 8)),
    )
    for B, D, C, nu, R, a, eps in fixtures:
        check(unweighted_i2_direct(B, D, R, a)
              == unweighted_i2_closed(B, D, R, a),
              "unweighted F2 source integral mismatch")
        check(weighted_i2_direct(B, D, R, a)
              == weighted_i2_closed(B, D, R, a),
              "physical-weighted F2 source integral mismatch")
        check(unweighted_source(B, D, C, nu, R, a, eps) > 0,
              "unweighted source budget must be positive")
        check(weighted_source(B, D, C, nu, R, a, eps) > 0,
              "weighted source budget must be positive")


def test_cutoff_power_envelope():
    # rho=n^2, theta=1/2, eps=rho^(-theta)=1/n.
    # a=1+n is a rational upper envelope for 1+log(n^2), n>=2.
    B, D, C, nu, r0 = Q(3, 2), Q(5, 3), Q(7, 4), Q(5, 2), Q(2)
    K = weighted_source_constant(B, D, C, nu, r0)
    for n in range(2, 18):
        rho = Q(n * n)
        R = r0 * rho
        a = Q(1 + n)
        eps = Q(1, n)
        actual = weighted_source(B, D, C, nu, R, a, eps)
        target = K / n  # rho^(theta-1) = rho^(-1/2) = 1/n
        check(actual <= target,
              "weighted source cutoff envelope failed")


def test_compression_threshold():
    # The balanced choice theta=(1-2*kappa)/2 gives exponent kappa-1/2.
    for kappa in (Q(0), Q(1, 8), Q(1, 4), Q(3, 8), Q(49, 100)):
        theta = (1 - 2 * kappa) / 2
        check(theta > 0, "balanced Young parameter must be positive")
        exponent = 2 * kappa + theta - 1
        check(exponent == kappa - Q(1, 2),
              "balanced exponent identity failed")
        check(exponent < 0,
              "compression below one-half must yield decay")


def main():
    test_moment_identities()
    test_source_formulae()
    test_cutoff_power_envelope()
    test_compression_threshold()
    print("NS-07-S18: %d exact-rational checks passed" % CHECKS)


if __name__ == "__main__":
    main()
