#!/usr/bin/env python3
"""Exact-rational composition of finite-group source defects and pressure Floquet gaps."""
from fractions import Fraction as Q


def source_defect_bound(magnitudes, defects_by_group_element, order):
    """Equation (1), including every ordered pair a+b=order."""
    group_order = len(defects_by_group_element)
    assert group_order > 0
    assert len(magnitudes) >= order + 1
    assert all(len(row) >= order + 1 for row in defects_by_group_element)
    total = Q(0)
    for defects in defects_by_group_element:
        for a in range(order + 1):
            b = order - a
            ea, eb = defects[a], defects[b]
            total += ea * magnitudes[b] + magnitudes[a] * eb + ea * eb
    return total / group_order


def pressure_multiplier_sq(order, omega, group_order, phase_index, temporal_index):
    """Squared modulus of D_eta*(D_eta-(3+4q)) on one Floquet mode."""
    xi = omega * (Q(temporal_index) + Q(phase_index, group_order))
    drift = Q(3 + 4 * order)
    return xi * xi * (drift * drift + xi * xi)


def main():
    # Universal cyclic-group phase gap: every nontrivial Nth root has
    # distance at least 1/N from the integer lattice.
    omega = Q(2, 3)
    for group_order in (2, 3, 4, 5, 7, 11):
        delta = omega / group_order
        for order in range(13):
            drift = Q(3 + 4 * order)
            minimum = delta * delta * (drift * drift + delta * delta)
            for phase_index in range(1, group_order):
                for temporal_index in range(-group_order - 2, group_order + 3):
                    denominator = pressure_multiplier_sq(
                        order, omega, group_order, phase_index, temporal_index
                    )
                    assert denominator >= minimum

            # The invariant n=0 mode is exactly resonant and excluded.
            assert pressure_multiplier_sq(order, omega, group_order, 0, 0) == 0
            for temporal_index in range(-8, 9):
                if temporal_index:
                    denominator = pressure_multiplier_sq(
                        order, omega, group_order, 0, temporal_index
                    )
                    assert denominator >= omega * omega * (
                        drift * drift + omega * omega
                    )

    # Approximate same-time equivariance: all ordered pairs contribute.
    magnitudes = [Q(1), Q(3, 2), Q(2)]
    defects = [
        [Q(1, 10), Q(1, 20), Q(1, 30)],
        [Q(1, 12), Q(1, 18), Q(1, 24)],
        [Q(1, 15), Q(1, 25), Q(1, 30)],
    ]
    q, group_order = 2, 3
    defect = source_defect_bound(magnitudes, defects, q)
    assert defect > 0

    # Exact symmetry gives zero non-invariant source bound.
    exact_defects = [[Q(0), Q(0), Q(0)] for _ in range(group_order)]
    assert source_defect_bound(magnitudes, exact_defects, q) == 0

    # Halving every defect decreases the combined linear+quadratic bound
    # by at least a factor of two.
    half_defects = [[value / 2 for value in row] for row in defects]
    half_defect = source_defect_bound(magnitudes, half_defects, q)
    assert 0 < half_defect <= defect / 2

    # Exact rational pressure-response bound and tolerance gate.
    omega = Q(2, 3)
    delta = omega / group_order
    drift = Q(3 + 4 * q)
    resolvent_denominator = delta * delta * (drift * drift + delta * delta)
    response_bound_sq = defect * defect / resolvent_denominator
    assert response_bound_sq > 0
    target = Q(1)
    assert response_bound_sq <= target * target  # this fixture meets tolerance 1

    # A nontrivial representation may have a sharper gap than omega/N.
    # For N=4, if only phase 1/2 occurs, delta_ell=omega/2.
    sharper_delta = omega / 2
    coarse_delta = omega / 4
    assert sharper_delta > coarse_delta
    sharp_den = sharper_delta ** 2 * (drift ** 2 + sharper_delta ** 2)
    coarse_den = coarse_delta ** 2 * (drift ** 2 + coarse_delta ** 2)
    assert sharp_den > coarse_den
    assert defect * defect / sharp_den < defect * defect / coarse_den

    print(f"FIXTURE: q={q}, N={group_order}, omega={omega}, D_q={defect}, squared response bound={response_bound_sq}.")
    print("PASS: cyclic finite-order Floquet gap for N=2,3,4,5,7,11 and q=0..12.")
    print("PASS: invariant zero-Floquet mode remains an exact compatibility gate.")
    print("PASS: symmetry-defect bound includes all ordered quadratic source pairs.")
    print("PASS: exact symmetry gives zero non-invariant source bound.")
    print("PASS: defect scaling and rational pressure-response tolerance are consistent.")
    print("PASS: actual representation phase gap improves the universal omega/N bound.")


if __name__ == "__main__":
    main()
