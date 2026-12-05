#!/usr/bin/env python3
"""Integer-only parity/triangle filter for poloidal and toroidal L=3 modes.

This checks necessary selection rules only. It does not evaluate a PDE coupling
coefficient, and an allowed combination can still vanish.
"""


def mode_parity(family, ell):
    if ell < 1:
        raise ValueError("vector spherical harmonics require ell >= 1")
    if family == "P":
        return -1 if ell % 2 == 0 else 1
    if family == "T":
        return -1 if ell % 2 == 1 else 1
    raise ValueError("family must be 'P' or 'T'")


def symmetry_allows(m, n):
    return n is None or (n >= 1 and m % n == 0)


def pair_allowed(mode1, mode2, L=3, M=0, n=None):
    f1, l1, m1 = mode1
    f2, l2, m2 = mode2
    if abs(m1) > l1 or abs(m2) > l2 or abs(M) > L:
        return False
    if m1 + m2 != M:
        return False
    if abs(l1 - l2) > L or L > l1 + l2:
        return False
    if mode_parity(f1, l1) * mode_parity(f2, l2) != (-1) ** L:
        return False
    return all(symmetry_allows(m, n) for m in (m1, m2, M))


def triple_allowed(mode1, mode2, mode3, L=3, M=0, n=None):
    f1, l1, m1 = mode1
    f2, l2, m2 = mode2
    f3, l3, m3 = mode3
    if any(abs(m) > ell for ell, m in ((l1, m1), (l2, m2), (l3, m3))):
        return False
    if abs(M) > L or m1 + m2 + m3 != M:
        return False
    parity_product = (
        mode_parity(f1, l1)
        * mode_parity(f2, l2)
        * mode_parity(f3, l3)
    )
    if parity_product != 1:
        return False
    if not all(symmetry_allows(m, n) for m in (m1, m2, m3, M)):
        return False
    for J in range(abs(l1 - l2), l1 + l2 + 1):
        if abs(J - l3) <= L <= J + l3:
            return True
    return False


def pressure_harmonic_pair_allowed(mode, Lh, Mh=0, L=3, M=0, n=None):
    family, ell, m = mode
    if abs(m) > ell or abs(M) > L or abs(Mh) > Lh:
        return False
    if m + Mh != M:
        return False
    if abs(ell - Lh) > L or L > ell + Lh:
        return False
    source_parity = -mode_parity(family, ell) * ((-1) ** Lh)
    if source_parity != (-1) ** L:
        return False
    return all(symmetry_allows(value, n) for value in (m, Mh, M))


def main():
    # Viscous pair: P2/T2 allowed; P2/P2 is parity-forbidden.
    assert pair_allowed(("P", 2, 0), ("T", 2, 0))
    assert not pair_allowed(("P", 2, 0), ("P", 2, 0))

    # Other pair-family combinations obey the mode-parity signs.
    assert pair_allowed(("P", 2, 0), ("P", 3, 0))
    assert pair_allowed(("T", 2, 0), ("T", 3, 0))
    assert not pair_allowed(("T", 1, 0), ("T", 1, 0))

    # Cubic triad: P2/T2/T1 is permitted; P2/P2/P2 is forbidden.
    assert triple_allowed(("P", 2, 0), ("T", 2, 0), ("T", 1, 0))
    assert not triple_allowed(("P", 2, 0), ("P", 2, 0), ("P", 2, 0))

    # A pressure dipole can couple to P2, P4, and T3, but not T2 or P3.
    assert pressure_harmonic_pair_allowed(("P", 2, 0), Lh=1)
    assert pressure_harmonic_pair_allowed(("P", 4, 0), Lh=1)
    assert pressure_harmonic_pair_allowed(("T", 3, 0), Lh=1)
    assert not pressure_harmonic_pair_allowed(("T", 2, 0), Lh=1)
    assert not pressure_harmonic_pair_allowed(("P", 3, 0), Lh=1)

    # For C_38, an L=3 output has M=0; cancelling m=+38/-38 is permitted.
    assert pair_allowed(("P", 38, 38), ("P", 39, -38), L=3, M=0, n=38)
    assert not pair_allowed(("P", 38, 38), ("P", 38, -38), L=3, M=0, n=38)
    assert not pair_allowed(("P", 38, 38), ("P", 39, -38), L=3, M=1, n=38)

    # Poloidal-only specialization recovers the degree parity in the previous note.
    for l1 in range(1, 8):
        for l2 in range(1, 8):
            allowed = pair_allowed(("P", l1, 0), ("P", l2, 0))
            assert allowed == (
                abs(l1 - l2) <= 3 <= l1 + l2 and (l1 + l2 + 3) % 2 == 0
            )

    print("PASS: poloidal/toroidal L=3 parity, triangle, and C_38 tests")
    print("Note: permitted mode combinations are necessary, not sufficient.")


if __name__ == "__main__":
    main()
