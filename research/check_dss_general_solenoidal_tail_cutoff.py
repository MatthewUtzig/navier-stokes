#!/usr/bin/env python3
"""Exact-rational regression for the general solenoidal tail cutoff.

This checks axisymmetric spherical harmonics P_l on S^2. It verifies
Delta_S P_l = -l(l+1)P_l, mean-zero solvability of Delta_S phi=A_r,
and cancellation of the radial and tangential divergence terms in
W0 = chi(r) r^-1 A - chi'(r) grad_S phi.

It is an algebraic regression only; the general proof is in
DSS_GENERAL_SOLENOIDAL_TAIL_LAPLACIAN_L2.md.
"""
from fractions import Fraction as F


def trim(p):
    p = list(p)
    while p and p[-1] == 0:
        p.pop()
    return p


def add(p, q):
    out = [F(0)] * max(len(p), len(q))
    for i, a in enumerate(p):
        out[i] += a
    for i, a in enumerate(q):
        out[i] += a
    return trim(out)


def scale(p, c):
    return trim([F(c) * a for a in p])


def mul_x(p):
    return [F(0)] + list(p)


def derivative(p):
    return trim([F(i) * p[i] for i in range(1, len(p))])


def delta_s(p):
    """Axisymmetric Laplace--Beltrami: d/dmu ((1-mu^2) d/dmu)."""
    dp = derivative(p)
    weighted = add(dp, scale([F(0), F(0)] + dp, -1))
    return derivative(weighted)


def legendre(n):
    if n == 0:
        return [F(1)]
    if n == 1:
        return [F(0), F(1)]
    p0, p1 = [F(1)], [F(0), F(1)]
    for k in range(2, n + 1):
        first = scale(mul_x(p1), F(2 * k - 1, k))
        second = scale(p0, F(k - 1, k))
        p2 = add(first, scale(second, -1))
        p0, p1 = p1, p2
    return p1


def evaluate(p, x):
    value = F(0)
    for coefficient in reversed(p):
        value = value * x + coefficient
    return value


def integral_minus_one_one(p):
    total = F(0)
    for power, coefficient in enumerate(p):
        if power % 2 == 0:
            total += coefficient * F(2, power + 1)
    return total


def assert_zero(poly, message):
    if any(coefficient != 0 for coefficient in poly):
        raise AssertionError(message)


def main():
    eigen_checks = 0
    mean_checks = 0
    divergence_checks = 0

    # Legendre modes give smooth, non-tangential divergence-free examples:
    # A_r = l(l+1) P_l, A_T = grad_S P_l, phi = -P_l.
    for ell in range(1, 13):
        lam = ell * (ell + 1)
        psi = legendre(ell)
        lap = delta_s(psi)
        assert_zero(add(lap, scale(psi, lam)),
                    f"Delta_S P_{ell} != -ell(ell+1) P_{ell}")
        eigen_checks += 1

        # The radial angular component has zero mean, so the spherical
        # Poisson correction phi=-P_l is admissible.
        assert integral_minus_one_one(scale(psi, lam)) == 0
        assert_zero(add(delta_s(scale(psi, -1)), scale(psi, -lam)),
                    f"Delta_S(-P_{ell}) != ell(ell+1)P_{ell}")
        mean_checks += 1

        for mu in (F(-2, 3), F(0), F(1, 2)):
            psi_mu = evaluate(psi, mu)
            for radius in (F(1, 2), F(1), F(3, 2)):
                for chi in (F(0), F(1, 3), F(1)):
                    for chip in (F(-1, 2), F(0), F(2, 3)):
                        radial_div = lam * psi_mu * (
                            chi / (radius * radius) + chip / radius
                        )
                        # Tangential divergence of chi*a plus the
                        # correction -chi' grad_S(phi), with phi=-P_l.
                        tangential_div = (
                            (chi / radius + chip) / radius
                        ) * evaluate(lap, mu)
                        if radial_div + tangential_div != 0:
                            raise AssertionError(
                                f"divergence failed for ell={ell}, "
                                f"mu={mu}, r={radius}, chi={chi}, chi'={chip}"
                            )
                        divergence_checks += 1

    # Confirm that the l=1 example is genuinely non-tangential and that
    # the naive scalar cutoff has a nonzero divergence defect.
    p1 = legendre(1)
    mu = F(1, 2)
    naive_defect = 2 * evaluate(p1, mu) * F(1, 1)
    if naive_defect == 0:
        raise AssertionError("l=1 naive cutoff example was accidentally tangential")

    print(
        "PASS: "
        f"{eigen_checks} Legendre eigen identities, "
        f"{mean_checks} mean-zero/Poisson checks, "
        f"{divergence_checks} exact-rational divergence cancellations; "
        "non-tangential l=1 defect detected."
    )


if __name__ == "__main__":
    main()
