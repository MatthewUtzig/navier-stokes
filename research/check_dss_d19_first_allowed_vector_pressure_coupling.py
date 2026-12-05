#!/usr/bin/env python3
"""Exact Gaussian-rational check of the first D19-allowed pressure coupling.

The model pair is divergence-free and symmetry-compatible.  This verifies
that the vector pressure-source contraction is not killed by angular
selection or incompressibility alone; it does not assert that the exact
DSS profile has nonzero amplitudes in these modes.
"""
from fractions import Fraction
from math import factorial


ZERO = (Fraction(0), Fraction(0))
ONE = (Fraction(1), Fraction(0))
IMAG = (Fraction(0), Fraction(1))


def g(value):
    if isinstance(value, tuple):
        return value
    return (Fraction(value), Fraction(0))


def g_add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def g_neg(a):
    return (-a[0], -a[1])


def g_mul(a, b):
    return (a[0] * b[0] - a[1] * b[1],
            a[0] * b[1] + a[1] * b[0])


def g_scale(a, scalar):
    if isinstance(scalar, tuple):
        return g_mul(a, scalar)
    scalar = Fraction(scalar)
    return (a[0] * scalar, a[1] * scalar)


def g_is_zero(a):
    return a[0] == 0 and a[1] == 0


def p_clean(poly):
    return {power: coeff for power, coeff in poly.items() if not g_is_zero(coeff)}


def p_add(a, b):
    out = dict(a)
    for power, coeff in b.items():
        out[power] = g_add(out.get(power, ZERO), coeff)
    return p_clean(out)


def p_scale(poly, scalar):
    return p_clean({power: g_scale(coeff, scalar) for power, coeff in poly.items()})


def p_mul(a, b):
    out = {}
    for pa, ca in a.items():
        for pb, cb in b.items():
            power = pa + pb
            out[power] = g_add(out.get(power, ZERO), g_mul(ca, cb))
    return p_clean(out)


def p_mul_x(poly):
    return {power + 1: coeff for power, coeff in poly.items()}


def p_derivative(poly):
    out = {}
    for power, coeff in poly.items():
        if power:
            out[power - 1] = g_scale(coeff, power)
    return p_clean(out)


def p_one_minus_x2_power(power):
    base = {0: ONE, 2: g(-1)}
    out = {0: ONE}
    for _ in range(power):
        out = p_mul(out, base)
    return out


def e_clean(expr):
    return {q: p_clean(poly) for q, poly in expr.items() if p_clean(poly)}


def e_add(a, b):
    out = {q: dict(poly) for q, poly in a.items()}
    for q, poly in b.items():
        out[q] = p_add(out.get(q, {}), poly)
    return e_clean(out)


def e_scale(expr, scalar):
    return e_clean({q: p_scale(poly, scalar) for q, poly in expr.items()})


def e_mul(a, b):
    out = {}
    for qa, pa in a.items():
        for qb, pb in b.items():
            q = qa + qb
            out[q] = p_add(out.get(q, {}), p_mul(pa, pb))
    return e_clean(out)


def e_dtheta(expr):
    """Apply d/dtheta = -sin(theta) d/dc to P(c) sin(theta)^q."""
    out = {}
    for q, poly in expr.items():
        derivative = p_derivative(poly)
        # -P'(c) sin(theta)^(q+1)
        out[q + 1] = p_add(out.get(q + 1, {}), p_scale(derivative, -1))
        # q*c*P(c) sin(theta)^(q-1)
        out[q - 1] = p_add(
            out.get(q - 1, {}),
            p_scale(p_mul_x(poly), q),
        )
    return e_clean(out)


def e_div_s(expr):
    return e_clean({q - 1: dict(poly) for q, poly in expr.items()})


def e_c_over_s(expr):
    return e_clean({q - 1: p_mul_x(poly) for q, poly in expr.items()})


def e_canonical(expr):
    """Write sum_q P_q(c) sin(theta)^q as P(c) sin(theta)^q_min."""
    expr = e_clean(expr)
    q_min = min(expr)
    poly = {}
    for q, part in expr.items():
        difference = q - q_min
        assert difference >= 0 and difference % 2 == 0
        factor = p_one_minus_x2_power(difference // 2)
        poly = p_add(poly, p_mul(part, factor))
    return q_min, p_clean(poly)


def poloidal_gradient_matrix(ell, m, radial_power, scalar_harmonic_shape):
    """Return grad(U) after factoring out r^(-radial_power-1)e^(im phi).

    U = r^(-lambda) [Y e_r + (2-lambda)/(ell(ell+1)) grad_S(Y)].
    The choice of tangential coefficient makes div(U)=0 exactly.
    """
    lam = radial_power
    tangential = Fraction(2 - lam, ell * (ell + 1))
    ur = scalar_harmonic_shape
    ut = e_scale(e_dtheta(ur), tangential)
    up = e_scale(e_div_s(e_scale(ur, g_scale(IMAG, m))), tangential)

    # Rows are vector components (r,theta,phi); columns are orthonormal
    # derivative directions (r,theta,phi).
    return [
        [
            e_scale(ur, -lam),
            e_add(e_dtheta(ur), e_scale(ut, -1)),
            e_add(e_div_s(e_scale(ur, g_scale(IMAG, m))), e_scale(up, -1)),
        ],
        [
            e_scale(ut, -lam),
            e_add(e_dtheta(ut), ur),
            e_add(
                e_div_s(e_scale(ut, g_scale(IMAG, m))),
                e_scale(e_c_over_s(up), -1),
            ),
        ],
        [
            e_scale(up, -lam),
            e_dtheta(up),
            e_add(
                e_add(e_div_s(e_scale(up, g_scale(IMAG, m))), ur),
                e_c_over_s(ut),
            ),
        ],
    ]


def matrix_trace(a):
    total = {}
    for i in range(3):
        total = e_add(total, a[i][i])
    return total


def trace_product(a, b):
    total = {}
    for i in range(3):
        for j in range(3):
            total = e_add(total, e_mul(a[i][j], b[j][i]))
    return total


def beta_even_moment(p, power):
    """Integral[-1,1] c^(2p) (1-c^2)^power dc, as an exact Fraction."""
    n = power
    return Fraction(
        factorial(2 * p) * factorial(n) * 4 ** (n + 1) * factorial(p + n + 1),
        factorial(p) * factorial(2 * (p + n + 1)),
    )


def main():
    # Radial orders a=9 and b=10 give lambda_a=1+2a=19,
    # lambda_b=21, and pressure-source radial power r^(-42).
    # Both modes have azimuthal m=19.  Their eta frequencies +1 and -1
    # obey n == j (mod 2) and add to the resonant mean n=0.
    ell1, m1, a1, n1 = 19, 19, 9, 1
    ell2, m2, a2, n2 = 20, 19, 10, -1
    lam1, lam2 = 1 + 2 * a1, 1 + 2 * a2
    assert (ell1, m1, lam1, n1) == (19, 19, 19, 1)
    assert (ell2, m2, lam2, n2) == (20, 19, 21, -1)
    assert (m1 + m2, n1 + n2, a1 + a2) == (38, 0, 19)
    assert ell1 + ell2 == 39
    pressure_power = -2 - 2 * (a1 + a2)
    source_power = -(lam1 + lam2 + 2)
    assert pressure_power == -40
    assert source_power == -42 == pressure_power - 2
    assert pressure_power * (pressure_power + 1) - 39 * 40 == 0

    # Each mode is exactly divergence-free:
    # (2-lambda)Y - tangential*ell(ell+1)Y = 0.
    tangential1 = Fraction(2 - lam1, ell1 * (ell1 + 1))
    tangential2 = Fraction(2 - lam2, ell2 * (ell2 + 1))
    assert Fraction(2 - lam1) - tangential1 * ell1 * (ell1 + 1) == 0
    assert Fraction(2 - lam2) - tangential2 * ell2 * (ell2 + 1) == 0

    # Under H=R_x(pi), scalar/poloidal harmonics transform by
    # (-1)^(ell+m) and swap m <-> -m.  These are the D19-fixed pairs:
    # ell=19: plus; ell=20: minus; ell=39,m=38: minus.
    phase1 = (-1) ** (ell1 + m1)
    phase2 = (-1) ** (ell2 + m2)
    phase_out = (-1) ** (39 + 38)
    assert (phase1, phase2, phase_out) == (1, -1, -1)

    # Unnormalized scalar angular factors:
    # Y_19,19 ~ sin(theta)^19 exp(i 19 phi)
    # Y_20,19 ~ cos(theta) sin(theta)^19 exp(i 19 phi)
    # Y_39,38 ~ cos(theta) sin(theta)^38 exp(i 38 phi).
    y1 = {19: {0: ONE}}
    y2 = {19: {1: ONE}}
    g1 = poloidal_gradient_matrix(ell1, m1, lam1, y1)
    g2 = poloidal_gradient_matrix(ell2, m2, lam2, y2)
    assert not e_canonical(matrix_trace(g1))[1]
    assert not e_canonical(matrix_trace(g2))[1]

    # Cross source is tr(G1 G2 + G2 G1)=2 tr(G1 G2).
    cross = e_scale(trace_product(g1, g2), 2)
    q_power, polynomial = e_canonical(cross)
    coefficient = Fraction(6403, 210)
    expected = {
        1: g(coefficient),
        3: g(-2 * coefficient),
        5: g(coefficient),
    }
    assert q_power == 34
    assert polynomial == expected

    # The canonical polynomial is coefficient*c*(1-c^2)^2.  Therefore
    # the complete angular source is coefficient*c*sin(theta)^38, exactly
    # the unnormalized L=39,m=38 harmonic (up to its scalar normalization).
    projected_poly = p_mul_x(polynomial)
    assert projected_poly == {
        2: g(coefficient),
        4: g(-2 * coefficient),
        6: g(coefficient),
    }
    # q_power+38 = 72 = 2*36; the polynomial contributes another
    # (1-c^2)^2, so the integral reduces to coefficient*B(3/2,39).
    J = (
        projected_poly[2][0] * beta_even_moment(1, 36)
        + projected_poly[4][0] * beta_even_moment(2, 36)
        + projected_poly[6][0] * beta_even_moment(3, 36)
    )
    assert J == coefficient * beta_even_moment(1, 38)
    assert J == Fraction(
        60474625179628676606590976,
        550302524703764553262917375,
    )
    assert J > 0

    # The invariant real input combinations are
    # U_19,19 + U_19,-19 and U_20,19 - U_20,-19.
    # Their m=+38 and m=-38 source coefficients have the relative sign
    # of the invariant output Y_39,38 - Y_39,-38.  Thus the nonzero
    # single-mode projection survives D19 symmetrization.
    assert phase1 * phase2 == phase_out
    assert (n1 - 1) % 2 == 0 and (n2 - 1) % 2 == 0
    assert (n1 + n2 - ((m1 + m2) // 19)) % 2 == 0

    print("PASS: exact divergence-free D19 poloidal pair")
    print("PASS: exact vector pressure source is (6403/210) cos(theta) sin(theta)^38")
    print("PASS: first allowed L=39, m=38, n=0 projection is nonzero")
    print(f"PASS: exact unnormalized polar projection J={J}")


if __name__ == "__main__":
    main()
