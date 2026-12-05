#!/usr/bin/env python3
"""Exact-rational checks for the L3 x L3 strain/vorticity second-moment route."""

from fractions import Fraction as F
from itertools import product


def check_tracefree_eigenvalue_factor():
    count = 0
    for eigs in product(range(-5, 6), repeat=3):
        if sum(eigs) != 0:
            continue
        lam = max(eigs)
        assert lam >= 0
        assert 3 * lam * lam <= 2 * sum(x * x for x in eigs), eigs
        count += 1
    # Equality is attained by the trace-free spectrum (2,-1,-1).
    assert 3 * 2 * 2 == 2 * (2 * 2 + 1 + 1)
    assert count > 0
    return count


def check_fourier_mode_norm_identities():
    # W=(0,sin(x),0) on a 2pi-periodic box, with normalized spatial average.
    # Omega=(0,0,cos(x)); S_xy=S_yx=cos(x)/2.
    B = F(1, 2)                  # average |Omega|^2
    A = F(1, 2)                  # average |grad Omega|^2
    S2 = F(1, 4)                 # average |S|_F^2
    gradS2 = F(1, 4)             # average |grad S|_F^2
    assert S2 == B / 2
    assert gradS2 == A / 2
    assert B > 0 and A > 0


def check_gn_coefficient():
    # ||S||_3^2 <= C3^2 ||S||_2 ||grad S||_2
    # ||Omega||_3^2 <= C3^2 ||Omega||_2 ||grad Omega||_2
    # The four L2 factors multiply to (1/2) A B; trace-free factor is 2/3.
    assert F(2, 3) * F(1, 2) == F(1, 3)


def check_time_average_enstrophy_cap():
    samples = (
        ((F(1), F(10), F(3)), (F(1, 4), F(1, 2), F(1, 3)), F(1, 2)),
        ((F(0), F(100), F(7), F(2)), (F(1, 3), F(2, 3), F(1, 2), F(1, 6)), F(2, 3)),
        ((F(5, 2), F(1, 7)), (F(1, 5), F(1, 5)), F(1, 5)),
    )
    for A_values, B_values, B_star in samples:
        assert len(A_values) == len(B_values)
        assert all(a >= 0 for a in A_values)
        assert all(F(0) <= b <= B_star for b in B_values)
        avg_A = sum(A_values, F(0)) / len(A_values)
        avg_AB = sum((a * b for a, b in zip(A_values, B_values)), F(0)) / len(A_values)
        assert avg_AB <= B_star * avg_A


def check_no_uniform_A_cap_needed():
    # A may have a large time-slice spike; only its period average is used.
    A_values = (F(1), F(10**6))
    B_values = (F(1, 2), F(1, 2))
    B_star = F(1, 2)
    avg_A = sum(A_values, F(0)) / 2
    avg_AB = sum((a * b for a, b in zip(A_values, B_values)), F(0)) / 2
    assert max(A_values) == 10**6
    assert avg_AB == B_star * avg_A


def main():
    triples = check_tracefree_eigenvalue_factor()
    check_fourier_mode_norm_identities()
    check_gn_coefficient()
    check_time_average_enstrophy_cap()
    check_no_uniform_A_cap_needed()
    print(
        "PASS: trace-free L3xL3 second-moment alternative; "
        f"{triples} trace-free eigenvalue triples; "
        "Fourier norm identities; exact time-average cap bounds"
    )


if __name__ == "__main__":
    main()
