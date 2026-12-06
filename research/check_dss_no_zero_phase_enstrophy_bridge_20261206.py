#!/usr/bin/env python3
"""Exact-rational checks for the no-zero-phase/enstrophy bridge.

The script checks substitutions and compatibility constants only. It does
not prove PR #786's weighted uniqueness estimate or the div-curl identity.
"""
from fractions import Fraction as Q

KAPPA = Q(1225, 1579776)
UPPER_COMPATIBILITY = Q(44, 105)


def bridge(m_min: Q, c_omega_sq: Q, nu: Q):
    assert m_min > 0 and c_omega_sq > 0 and nu > 0
    b_lower = m_min**2
    gamma = KAPPA * b_lower**2 / c_omega_sq**2
    lhs_from_gap = (Q(1, 4) + nu * gamma) * b_lower
    lhs_polynomial = (
        Q(1, 4) * m_min**2
        + nu * KAPPA * m_min**6 / c_omega_sq**2
    )
    assert lhs_from_gap == lhs_polynomial
    return b_lower, gamma, lhs_polynomial


def check_phasewise_moment_order(m_min: Q, b_values):
    b_lower = m_min**2
    for b in b_values:
        assert b >= b_lower
        assert b**3 >= b_lower**2 * b


def compatibility_boundary(lhs: Q, c_omega_sq: Q):
    return lhs / (UPPER_COMPATIBILITY * c_omega_sq)


def main():
    cases = (
        (Q(1, 2), Q(1), Q(1)),
        (Q(3, 4), Q(5, 3), Q(2, 1)),
        (Q(2, 5), Q(7, 4), Q(3, 2)),
    )
    for m_min, c_omega_sq, nu in cases:
        b_lower, gamma, lhs = bridge(m_min, c_omega_sq, nu)
        check_phasewise_moment_order(
            m_min,
            (b_lower, b_lower + Q(1, 10), 2 * b_lower, 3 * b_lower),
        )
        c1 = compatibility_boundary(lhs, c_omega_sq)
        upper = UPPER_COMPATIBILITY * c1 * c_omega_sq
        assert lhs == upper
        assert lhs <= UPPER_COMPATIBILITY * (c1 + Q(1, 1000)) * c_omega_sq
        assert lhs > UPPER_COMPATIBILITY * (c1 - Q(1, 1000)) * c_omega_sq
        print(
            "PASS",
            f"m_min={m_min}",
            f"b_lower={b_lower}",
            f"gamma={gamma}",
            f"compatibility_lhs={lhs}",
            f"boundary_C1={c1}",
        )

    print("PASS no-zero-phase to uniform-enstrophy rational bridge")


if __name__ == "__main__":
    main()
