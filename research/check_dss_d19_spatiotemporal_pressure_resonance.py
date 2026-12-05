#!/usr/bin/env python3
"""Exact integer/rational checks for the D19 DSS pressure selection rule.

This verifies representation and Fourier bookkeeping only.  It does not
evaluate a Navier-Stokes profile or the authors' numerical certificate.
"""
from fractions import Fraction


N = 19


def c19_modes(ell):
    return tuple(m for m in range(-ell, ell + 1) if m % N == 0)


def d19_dimension_formula(ell):
    return (1 if ell % 2 == 0 else 0) + ell // N


def d19_zero_frequency_dimension_formula(ell):
    return (1 if ell % 2 == 0 else 0) + ell // (2 * N)


def enumerate_d19_dimension(ell):
    # m=0 is fixed by the half-turn iff ell is even.
    dimension = 1 if ell % 2 == 0 else 0
    # Each nonzero pair {+19j,-19j} contributes exactly one D19-fixed line.
    dimension += sum(1 for j in range(1, ell // N + 1))
    return dimension


def enumerate_zero_frequency_dimension(ell):
    # n=0 requires j even; each nonzero pair contributes one fixed line.
    dimension = 1 if ell % 2 == 0 else 0
    dimension += sum(1 for j in range(2, ell // N + 1, 2))
    return dimension


def allowed_screw_mode(ell, m, n):
    """Whether (ell,m,n) lies in the support of a D19/screw-allowed mode."""
    if abs(m) > ell or m % N:
        return False
    j = m // N
    if (n - j) % 2:
        return False
    if m == 0 and ell % 2:
        return False
    # For m != 0, the D19-fixed object is a paired +/-m combination.
    return True


def odd_resonance_dimensions(k):
    ell = 2 * k + 1
    return (
        ell,
        d19_dimension_formula(ell),
        d19_zero_frequency_dimension_formula(ell),
    )


def poly_add(a, b):
    out = [Fraction(0)] * max(len(a), len(b))
    for i, value in enumerate(a):
        out[i] += value
    for i, value in enumerate(b):
        out[i] += value
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def poly_scale(a, c):
    out = [Fraction(c) * x for x in a]
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def poly_mul_x(a):
    return [Fraction(0)] + list(a)


def poly_derivative(a):
    if len(a) <= 1:
        return [Fraction(0)]
    return [Fraction(i) * a[i] for i in range(1, len(a))]


def poly_one_minus_x2_times(a):
    return poly_add(a, poly_scale(poly_mul_x(poly_mul_x(a)), -1))


def legendre_polynomials(max_degree):
    values = [[Fraction(1)]]
    if max_degree == 0:
        return values
    values.append([Fraction(0), Fraction(1)])
    for ell in range(1, max_degree):
        xp = poly_mul_x(values[ell])
        first = poly_scale(xp, 2 * ell + 1)
        second = poly_scale(values[ell - 1], -ell)
        numerator = poly_add(first, second)
        values.append(poly_scale(numerator, Fraction(1, ell + 1)))
    return values


def polynomial_parity(poly):
    """Return +1 for even, -1 for odd, 0 for the zero polynomial."""
    nonzero = [i for i, value in enumerate(poly) if value]
    if not nonzero:
        return 0
    parities = {i % 2 for i in nonzero}
    assert len(parities) == 1
    return 1 if 0 in parities else -1


def inverse_multiplier_squared(a, omega, n):
    xi = omega * n
    return Fraction(1, 1) / (xi * xi * (a * a + xi * xi))


def main():
    checks = 0

    # The spatial D19 and joint zero-log-frequency dimensions agree with
    # explicit mode enumeration over a broad exact finite band.
    for ell in range(0, 501):
        assert d19_dimension_formula(ell) == enumerate_d19_dimension(ell)
        assert (
            d19_zero_frequency_dimension_formula(ell)
            == enumerate_zero_frequency_dimension(ell)
        )
        checks += 2

    # The screw rule is n == j (mod 2), with m=19j.
    for j in range(-8, 9):
        for n in range(-9, 10):
            for ell in (abs(19 * j), max(abs(19 * j), 39)):
                expected = ((n - j) % 2 == 0)
                if j == 0 and ell % 2:
                    expected = False
                assert allowed_screw_mode(ell, 19 * j, n) == expected
                checks += 1

    # Products of two and three allowed modes preserve the same parity.
    modes = [(j, n) for j in range(-3, 4) for n in range(-4, 5)
             if (n - j) % 2 == 0]
    for j1, n1 in modes:
        for j2, n2 in modes:
            assert ((n1 + n2) - (j1 + j2)) % 2 == 0
            checks += 1
    for j1, n1 in modes:
        for j2, n2 in modes:
            for j3, n3 in modes:
                assert ((n1 + n2 + n3) - (j1 + j2 + j3)) % 2 == 0
                checks += 1

    # The odd resonant hierarchy has no zero mode through ell=37.
    for k in range(19):
        ell, spatial_dim, zero_dim = odd_resonance_dimensions(k)
        assert ell == 2 * k + 1
        assert zero_dim == 0
        if k <= 8:
            assert spatial_dim == 0
        else:
            assert spatial_dim == 1
            assert allowed_screw_mode(ell, 19, 1)
            assert allowed_screw_mode(ell, -19, -1)
            assert not allowed_screw_mode(ell, 19, 0)
            assert not allowed_screw_mode(ell, -19, 0)
        checks += 5

    # At ell=39, the spatial invariant pairs are +/-19 and +/-38.
    ell, spatial_dim, zero_dim = odd_resonance_dimensions(19)
    assert (ell, spatial_dim, zero_dim) == (39, 2, 1)
    assert allowed_screw_mode(39, 38, 0)
    assert allowed_screw_mode(39, -38, 0)
    assert not allowed_screw_mode(39, 19, 0)
    assert not allowed_screw_mode(39, -19, 0)
    assert allowed_screw_mode(39, 19, 1)
    assert allowed_screw_mode(39, -19, -1)
    checks += 6

    # Verify the exact parity of axisymmetric vector spherical harmonics.
    # For poloidal modes, a_rho/sin(theta) has parity (-1)^ell and a_z
    # has parity (-1)^(ell+1).  The toroidal a_phi/sin(theta) has parity
    # (-1)^(ell+1).  The half-turn requires rho even and phi,z odd.
    legendre = legendre_polynomials(20)
    for ell in range(1, 21):
        p = legendre[ell]
        dp = poly_derivative(p)
        L = ell * (ell + 1)
        rho_factor = poly_add(p, poly_scale(poly_mul_x(dp), Fraction(-1, L)))
        z_factor = poly_add(
            poly_mul_x(p),
            poly_scale(poly_one_minus_x2_times(dp), Fraction(1, L)),
        )
        phi_factor = poly_scale(dp, -1)
        assert polynomial_parity(rho_factor) == (1 if ell % 2 == 0 else -1)
        assert polynomial_parity(z_factor) == (-1 if ell % 2 == 0 else 1)
        assert polynomial_parity(phi_factor) == (-1 if ell % 2 == 0 else 1)
        if ell % 2 == 0:
            assert polynomial_parity(rho_factor) == 1
            assert polynomial_parity(z_factor) == -1
            assert polynomial_parity(phi_factor) == -1
        else:
            assert polynomial_parity(rho_factor) != 1
            assert polynomial_parity(z_factor) != -1
            assert polynomial_parity(phi_factor) != -1
        checks += 6

    # The earlier l=1 poloidal example is not half-turn equivariant:
    # rho is odd, z is even, and the toroidal component is even.
    p1 = legendre[1]
    dp1 = poly_derivative(p1)
    rho_l1 = poly_add(p1, poly_scale(poly_mul_x(dp1), Fraction(-1, 2)))
    z_l1 = poly_add(poly_mul_x(p1), poly_scale(poly_one_minus_x2_times(dp1), Fraction(1, 2)))
    phi_l1 = poly_scale(dp1, -1)
    assert polynomial_parity(rho_l1) == -1
    assert polynomial_parity(z_l1) == 1
    assert polynomial_parity(phi_l1) == 1
    assert polynomial_parity(p1) == -1  # pressure dipole is odd in z
    checks += 4

    # For the nonzero Floquet modes in k=9,...,18, |n| >= 1.
    # The inverse multiplier decreases with |n|; exact rational checks
    # verify the sharp n=+/-1 envelope for arbitrary positive omega samples.
    for k in range(9, 19):
        a = 3 + 4 * k
        for omega in (Fraction(1, 3), Fraction(1), Fraction(4), Fraction(17, 5)):
            base = inverse_multiplier_squared(a, omega, 1)
            for n in (1, 3, 5, 7, 9, 11):
                assert inverse_multiplier_squared(a, omega, n) <= base
                assert inverse_multiplier_squared(a, omega, -n) == inverse_multiplier_squared(a, omega, n)
                checks += 2

    print(f"PASS: {checks} exact integer/rational D19 space-time selection checks")


if __name__ == "__main__":
    main()
