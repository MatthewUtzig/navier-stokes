#!/usr/bin/env python3
"""Exact-rational scaling checks for annular cutoff mode projections.

This is an exponent/integrability regression, not a numerical proof of the
Bogovskii theorem or of decay of any actual adjoint Floquet mode.
"""
from fractions import Fraction


def power_tail_converges(p: Fraction) -> bool:
    """The radial pairing integral int_R^infinity r^(1-p) dr converges iff p>2."""
    return Fraction(p) > 2


def power_projection_rate(p: Fraction) -> Fraction:
    """Both the cutoff-tail and annular-correction pairing scale as R^(2-p)."""
    p = Fraction(p)
    if not power_tail_converges(p):
        raise ValueError("power-law tail pairing is not absolutely integrable for p <= 2")
    return Fraction(2) - p


def annular_mode_l2_rate(p: Fraction) -> Fraction:
    """||phi||_{L2(R<r<2R)} = O(R^(3/2-p))."""
    p = Fraction(p)
    if p <= Fraction(3, 2):
        raise ValueError("the annular L2 power is not decaying for p <= 3/2")
    return Fraction(3, 2) - p


def critical_log_tail_rate(gamma: Fraction):
    """Integral dr/(r log(r)^gamma) converges iff gamma > 1."""
    gamma = Fraction(gamma)
    if gamma <= 1:
        return None
    return Fraction(1) - gamma  # O((log R)^(1-gamma))


def cancel_two_coordinates(matrix, defect):
    """Exact 2x2 example of a_R=-M^{-1}c_R."""
    a, b = map(Fraction, matrix[0])
    c, d = map(Fraction, matrix[1])
    u, v = map(Fraction, defect)
    determinant = a * d - b * c
    if determinant == 0:
        raise ValueError("mode/test pairing matrix is singular")
    return ((-d * u + b * v) / determinant,
            (c * u - a * v) / determinant)


def main() -> None:
    # Annular Bogovskii scaling: g_R has amplitude R^-2 on a volume O(R^3),
    # so ||g_R||_2 = O(R^-1/2); the H1 right inverse has the same gradient
    # rate, and Poincare on an annulus of diameter O(R) gives ||V_R||_2=O(R^1/2).
    g_l2_power = Fraction(-1, 2)
    grad_v_l2_power = g_l2_power
    v_l2_power = Fraction(1) + grad_v_l2_power
    assert g_l2_power == Fraction(-1, 2)
    assert grad_v_l2_power == Fraction(-1, 2)
    assert v_l2_power == Fraction(1, 2)
    assert 2 * v_l2_power == 1  # ||V_R||_2^2 = O(R)

    # For p>2, both pairing terms are O(R^(2-p)).
    p = Fraction(5, 2)
    assert annular_mode_l2_rate(p) == Fraction(-1)
    assert Fraction(1, 2) + annular_mode_l2_rate(p) == power_projection_rate(p)
    assert power_projection_rate(Fraction(9, 4)) == Fraction(-1, 4)
    assert power_projection_rate(Fraction(5, 2)) == Fraction(-1, 2)

    # p=2 is the logarithmic endpoint; no power-law tail convergence follows.
    assert power_tail_converges(Fraction(9, 4))
    assert not power_tail_converges(Fraction(2))
    assert not power_tail_converges(Fraction(7, 4))

    # For r^-2 (log r)^-gamma, gamma>1 is exactly the integrable threshold.
    gamma = Fraction(3, 2)
    assert critical_log_tail_rate(gamma) == Fraction(-1, 2)
    assert critical_log_tail_rate(Fraction(2)) == Fraction(-1)
    annular_log_rate = -gamma
    assert annular_log_rate < critical_log_tail_rate(gamma)  # annular term is smaller
    assert critical_log_tail_rate(Fraction(1)) is None
    assert critical_log_tail_rate(Fraction(1, 2)) is None

    # A nondegenerate finite-dimensional pairing matrix cancels the cutoff
    # projection defect exactly: M a_R + c_R = 0.
    matrix = [[Fraction(1), Fraction(1, 2)],
              [Fraction(1, 3), Fraction(1)]]
    defect = [Fraction(1, 4), Fraction(-1, 8)]
    a1, a2 = cancel_two_coordinates(matrix, defect)
    assert a1 == Fraction(-3, 8) and a2 == Fraction(1, 4)
    assert matrix[0][0] * a1 + matrix[0][1] * a2 + defect[0] == 0
    assert matrix[1][0] * a1 + matrix[1][1] * a2 + defect[1] == 0

    print("PASS: exact-rational annular cutoff, mode projections, and coordinate cancellation")


if __name__ == "__main__":
    main()
