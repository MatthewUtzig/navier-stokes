#!/usr/bin/env python3
"""Integer-only necessary selection rules for the DSS L=3 pressure resonance.

These tests encode SO(3) triangle/parity rules and C_N azimuthal invariance.
They do not compute differential coupling coefficients; allowed != nonzero.
"""


def negative_laplacian_power_coefficient(k, ell):
    """Coefficient of -Delta(r^k Y_ell) in front of r^(k-2) Y_ell."""
    return ell * (ell + 1) - k * (k + 1)


def c_n_allowed(m, n):
    return n is None or (n >= 1 and m % n == 0)


def pair_allowed(l1, m1, l2, m2, L, M, n=None):
    if min(l1, l2, L) < 0:
        return False
    if abs(m1) > l1 or abs(m2) > l2 or abs(M) > L:
        return False
    if m1 + m2 != M:
        return False
    if abs(l1 - l2) > L or L > l1 + l2:
        return False
    if (l1 + l2 + L) % 2:
        return False
    return all(c_n_allowed(m, n) for m in (m1, m2, M))


def triple_allowed(l1, m1, l2, m2, l3, m3, L, M, n=None):
    if min(l1, l2, l3, L) < 0:
        return False
    if any(abs(m) > ell for ell, m in ((l1, m1), (l2, m2), (l3, m3))):
        return False
    if abs(M) > L or m1 + m2 + m3 != M:
        return False
    if (l1 + l2 + l3 + L) % 2:
        return False
    if not all(c_n_allowed(m, n) for m in (m1, m2, m3, M)):
        return False
    for J in range(abs(l1 - l2), l1 + l2 + 1):
        if abs(J - l3) <= L <= J + l3:
            return True
    return False


def pressure_harmonic_pair_allowed(l_velocity, m_velocity, l_pressure, m_pressure,
                                   L=3, M=0, n=None):
    return pair_allowed(
        l_velocity, m_velocity, l_pressure, m_pressure, L, M, n
    )


def main():
    N = 38

    # At radial exponent k=-4, -Delta has coefficient L(L+1)-12.
    # The degree-three channel is resonant; neighboring degrees are not.
    assert negative_laplacian_power_coefficient(-4, 2) == -6
    assert negative_laplacian_power_coefficient(-4, 3) == 0
    assert negative_laplacian_power_coefficient(-4, 4) == 8

    # For L=3 and N>=4, the only C_N-invariant output azimuth is M=0.
    allowed_outputs = [M for M in range(-3, 4) if c_n_allowed(M, N)]
    assert allowed_outputs == [0]

    # High-degree non-axisymmetric velocity modes can feed an axisymmetric L=3 mode.
    assert pair_allowed(38, 38, 39, -38, 3, 0, N)
    assert not pair_allowed(38, 38, 38, -38, 3, 0, N)

    # Cubic high-mode triad: allowed for l3=3, forbidden for l3=2 by parity.
    assert triple_allowed(38, 38, 38, -38, 3, 0, 3, 0, N)
    assert not triple_allowed(38, 38, 38, -38, 2, 0, 3, 0, N)

    # A pressure dipole can couple to velocity degrees l=2 and l=4, not l=3.
    assert pressure_harmonic_pair_allowed(2, 0, 1, 0, n=N)
    assert not pressure_harmonic_pair_allowed(3, 0, 1, 0, n=N)
    assert pressure_harmonic_pair_allowed(4, 0, 1, 0, n=N)

    # Exhaustively check the basic parity implication for a small degree range.
    for l1 in range(1, 9):
        for l2 in range(1, 9):
            for L in range(0, 7):
                for m1 in range(-l1, l1 + 1):
                    for m2 in range(-l2, l2 + 1):
                        M = m1 + m2
                        allowed = pair_allowed(l1, m1, l2, m2, L, M)
                        if allowed:
                            assert (l1 + l2 + L) % 2 == 0
                            assert abs(l1 - l2) <= L <= l1 + l2

    print("PASS: L=3 parity, triangle, azimuthal, and C_38 selection-rule checks")
    print("Note: allowed couplings are necessary conditions, not nonzero coefficients.")


if __name__ == "__main__":
    main()
