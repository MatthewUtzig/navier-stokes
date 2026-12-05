#!/usr/bin/env python3
"""Exact Gaussian-rational checks for all P/T sectors of the first D19 resonance.

The calculation is algebraic and model-based. It does not evaluate the
Alpoge-Buckmaster profile coefficients or prove profile-level non-cancellation.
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


def g_mul(a, b):
    return (a[0] * b[0] - a[1] * b[1],
            a[0] * b[1] + a[1] * b[0])


def g_scale(a, scalar):
    if isinstance(scalar, tuple):
        return g_mul(a, scalar)
    scalar = Fraction(scalar)
    return (a[0] * scalar, a[1] * scalar)


def g_conj(a):
    return (a[0], -a[1])


def p_clean(poly):
    return {power: coeff for power, coeff in poly.items() if coeff != ZERO}


def p_add(a, b):
    out = dict(a)
    for power, coeff in b.items():
        out[power] = g_add(out.get(power, ZERO), coeff)
    return p_clean(out)


def p_scale(poly, scalar):
    return p_clean({power: g_scale(coeff, scalar)
                    for power, coeff in poly.items()})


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
    return p_clean({power - 1: g_scale(coeff, power)
                    for power, coeff in poly.items() if power})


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
        out[q + 1] = p_add(
            out.get(q + 1, {}), p_scale(p_derivative(poly), -1))
        out[q - 1] = p_add(
            out.get(q - 1, {}), p_scale(p_mul_x(poly), q))
    return e_clean(out)


def e_div_s(expr):
    return e_clean({q - 1: dict(poly) for q, poly in expr.items()})


def e_c_over_s(expr):
    return e_clean({q - 1: p_mul_x(poly) for q, poly in expr.items()})


def e_canonical(expr):
    """Combine P_q(c) sin(theta)^q into P(c) sin(theta)^q_min."""
    expr = e_clean(expr)
    if not expr:
        return 0, {}
    q_min = min(expr)
    poly = {}
    for q, part in expr.items():
        difference = q - q_min
        assert difference >= 0 and difference % 2 == 0
        poly = p_add(
            poly, p_mul(part, p_one_minus_x2_power(difference // 2)))
    return q_min, p_clean(poly)

def p_divide_one_minus_x2(poly):
    """Return Q when poly=(1-c^2)Q, or None if division is not exact."""
    if not poly:
        return None
    degree = max(poly)
    if degree < 2:
        return None
    quotient = {}
    for power in range(degree - 1):
        quotient[power] = g_add(
            poly.get(power, ZERO), quotient.get(power - 2, ZERO))
    quotient = p_clean(quotient)
    if p_mul(quotient, {0: ONE, 2: g(-1)}) == p_clean(poly):
        return quotient
    return None


def e_canonical_max_sin(expr):
    """Canonicalize, then absorb every common (1-c^2) into sin(theta)^2."""
    q, poly = e_canonical(expr)
    while poly:
        quotient = p_divide_one_minus_x2(poly)
        if quotient is None:
            break
        q += 2
        poly = quotient
    return q, poly


def legendre_polynomials(max_degree):
    values = [{0: ONE}]
    if max_degree == 0:
        return values
    values.append({1: ONE})
    for ell in range(1, max_degree):
        numerator = p_add(
            p_scale(p_mul_x(values[ell]), 2 * ell + 1),
            p_scale(values[ell - 1], -ell),
        )
        values.append(p_scale(numerator, Fraction(1, ell + 1)))
    return values


def associated_harmonic(ell, m, legendre):
    """Return an unnormalized Y_lm angular shape P(c) sin(theta)^m."""
    assert 0 <= m <= ell
    poly = dict(legendre[ell])
    for _ in range(m):
        poly = p_derivative(poly)
    assert poly
    # Normalize by the constant term when present, otherwise the leading
    # coefficient. This fixes a convenient real phase without changing
    # any nonvanishing or selection statement.
    scale_coeff = poly.get(0, ZERO)[0]
    if scale_coeff == 0:
        scale_coeff = poly[max(poly)][0]
    assert scale_coeff != 0
    return {m: p_scale(poly, Fraction(1, scale_coeff))}


def gradient_matrix(lam, m, ur, ut, up):
    """grad(u), factored by r^(-lam-1) exp(i*m*phi), spherical frame."""
    im = g_scale(IMAG, m)
    return [
        [
            e_scale(ur, -lam),
            e_add(e_dtheta(ur), e_scale(ut, -1)),
            e_add(e_div_s(e_scale(ur, im)), e_scale(up, -1)),
        ],
        [
            e_scale(ut, -lam),
            e_add(e_dtheta(ut), ur),
            e_add(e_div_s(e_scale(ut, im)), e_scale(e_c_over_s(up), -1)),
        ],
        [
            e_scale(up, -lam),
            e_dtheta(up),
            e_add(e_add(e_div_s(e_scale(up, im)), ur), e_c_over_s(ut)),
        ],
    ]


def poloidal_gradient_matrix(ell, m, lam, harmonic):
    """P_lm = r^-lam [Y e_r + (2-lam)/(l(l+1)) grad_S Y]."""
    assert ell > 0
    tangential = Fraction(2 - lam, ell * (ell + 1))
    ur = harmonic
    ut = e_scale(e_dtheta(ur), tangential)
    up = e_scale(e_div_s(e_scale(ur, g_scale(IMAG, m))), tangential)
    return gradient_matrix(lam, m, ur, ut, up)


def toroidal_gradient_matrix(ell, m, lam, harmonic):
    """T_lm = r^-lam e_r x grad_S Y; its spherical divergence is zero."""
    assert ell > 0
    ur = {}
    ut = e_scale(e_div_s(e_scale(harmonic, g_scale(IMAG, m))), -1)
    up = e_dtheta(harmonic)
    return gradient_matrix(lam, m, ur, ut, up)


def matrix_trace(matrix):
    out = {}
    for i in range(3):
        out = e_add(out, matrix[i][i])
    return e_canonical(out)[1]


def trace_product(a, b):
    out = {}
    for i in range(3):
        for j in range(3):
            out = e_add(out, e_mul(a[i][j], b[j][i]))
    return out


def cross_pressure_source(a, b):
    # tr(G_a G_b + G_b G_a) = 2 tr(G_a G_b).
    return e_scale(trace_product(a, b), 2)


def beta_even_moment(power, sin_power):
    """Integral[-1,1] c^(2*power) (1-c^2)^sin_power dc."""
    n = sin_power
    return Fraction(
        factorial(2 * power) * factorial(n) * 4 ** (n + 1)
        * factorial(power + n + 1),
        factorial(power) * factorial(2 * (power + n + 1)),
    )


def project_first_resonance(source):
    """Project the m=38 source onto Y_39,38 = c sin(theta)^38 exp(i38phi).

    The returned polar integral omits the common azimuthal factor 2*pi.
    """
    q, poly = e_canonical_max_sin(source)
    assert (q + 38) % 2 == 0
    sin_power = (q + 38) // 2
    total = ZERO
    for power, coeff in poly.items():
        target_power = power + 1  # multiply by the target's factor c
        if target_power % 2 == 0:
            total = g_add(
                total,
                g_scale(coeff, beta_even_moment(target_power // 2, sin_power)),
            )
    return q, poly, total


def mode_allowed(ell, m, n):
    return abs(m) <= ell and m % 19 == 0 and (n - m // 19) % 2 == 0


def triangle_allowed(ell1, ell2, target_ell):
    return abs(ell1 - ell2) <= target_ell <= ell1 + ell2


def pressure_parity_allowed(kind1, ell1, kind2, ell2, target_ell):
    # P has inversion parity (-1)^(ell+1); T has parity (-1)^ell.
    p1 = ell1 + (1 if kind1 == "P" else 0)
    p2 = ell2 + (1 if kind2 == "P" else 0)
    return (p1 + p2 + target_ell) % 2 == 0


def half_turn_phase(ell, m):
    # Convention: Y_l,-m = conjugate(Y_lm), with H=R_x(pi).
    return -1 if (ell + m) % 2 else 1


def build_gradient(kind, ell, m, radial_order, legendre):
    lam = 1 + 2 * radial_order
    harmonic = associated_harmonic(ell, m, legendre)
    if kind == "P":
        return poloidal_gradient_matrix(ell, m, lam, harmonic)
    if kind == "T":
        return toroidal_gradient_matrix(ell, m, lam, harmonic)
    raise ValueError("kind must be P or T")


def check_example(label, kind1, ell1, m1, n1, a1,
                  kind2, ell2, m2, n2, a2, expected_source):
    assert a1 + a2 == 19
    assert m1 + m2 == 38 and n1 + n2 == 0
    assert mode_allowed(ell1, m1, n1)
    assert mode_allowed(ell2, m2, n2)
    assert triangle_allowed(ell1, ell2, 39)
    assert pressure_parity_allowed(kind1, ell1, kind2, ell2, 39)

    legendre = legendre_polynomials(max(ell1, ell2))
    g1 = build_gradient(kind1, ell1, m1, a1, legendre)
    g2 = build_gradient(kind2, ell2, m2, a2, legendre)
    assert not matrix_trace(g1), label + ": first mode is not divergence-free"
    assert not matrix_trace(g2), label + ": second mode is not divergence-free"

    source = cross_pressure_source(g1, g2)
    q, poly, projection = project_first_resonance(source)
    assert q == 38, (label, q)
    assert poly == {1: expected_source}, (label, poly)
    expected_projection = g_scale(
        expected_source, beta_even_moment(1, 38))
    assert projection == expected_projection, (label, projection)

    h1 = half_turn_phase(ell1, m1)
    h2 = half_turn_phase(ell2, m2)
    hout = half_turn_phase(39, 38)
    # For invariant real input pairs, the negative-m source coefficient is
    # h1*h2 times the conjugate of the positive-m coefficient. It must
    # transform with the target's H character.
    assert g_scale(g_conj(projection), h1 * h2) == g_scale(projection, hout)
    return projection


def check_forbidden(label, kind1, ell1, m1, n1, a1,
                    kind2, ell2, m2, n2, a2):
    assert a1 + a2 == 19
    assert m1 + m2 == 38 and n1 + n2 == 0
    assert mode_allowed(ell1, m1, n1)
    assert mode_allowed(ell2, m2, n2)
    assert triangle_allowed(ell1, ell2, 39)
    assert not pressure_parity_allowed(kind1, ell1, kind2, ell2, 39)

    legendre = legendre_polynomials(max(ell1, ell2))
    g1 = build_gradient(kind1, ell1, m1, a1, legendre)
    g2 = build_gradient(kind2, ell2, m2, a2, legendre)
    assert not matrix_trace(g1)
    assert not matrix_trace(g2)
    _, _, projection = project_first_resonance(cross_pressure_source(g1, g2))
    assert projection == ZERO, (label, projection)


def main():
    legendre = legendre_polynomials(39)
    # These normalized associated-Legendre shapes are exact:
    # Y_19,19 ~ sin^19; Y_20,19 ~ cos*sin^19;
    # Y_21,19 ~ (1-41*cos^2)*sin^19; Y_39,38 ~ cos*sin^38.
    assert associated_harmonic(19, 19, legendre) == {19: {0: ONE}}
    assert associated_harmonic(20, 19, legendre) == {19: {1: ONE}}
    assert associated_harmonic(21, 19, legendre) == {
        19: {0: ONE, 2: g(-41)}}
    assert associated_harmonic(39, 38, legendre) == {38: {1: ONE}}

    # The target output has M=38=19*2 and N=0, so its screw parity is valid.
    assert mode_allowed(39, 38, 0)
    assert half_turn_phase(39, 38) == -1

    # All three vector sectors survive their correct inversion-parity filter.
    pp = check_example(
        "P-P", "P", 19, 19, 1, 9, "P", 20, 19, -1, 10,
        g(Fraction(6403, 210)))
    tt = check_example(
        "T-T", "T", 19, 19, 1, 9, "T", 20, 19, -1, 10,
        g(-60040))
    pt = check_example(
        "P-T", "P", 19, 19, 1, 9, "T", 21, 19, -1, 10,
        g_scale(IMAG, -20828))

    # Opposite-type and same-type examples in the wrong parity class project
    # to zero, even though their individual source polynomials need not vanish.
    check_forbidden(
        "forbidden P-P", "P", 19, 19, 1, 9, "P", 21, 19, -1, 10)
    check_forbidden(
        "forbidden P-T", "P", 19, 19, 1, 9, "T", 20, 19, -1, 10)

    # All model pairs have lambda_1+lambda_2+2=42; the target pressure
    # exponent -40 is harmonic for L=39 and its Laplacian has degree -42.
    assert (1 + 2 * 9) + (1 + 2 * 10) + 2 == 42
    assert (-40) * (-39) - 39 * 40 == 0

    print("PASS: exact divergence-free P-P, T-T, and P-T mode pairs")
    print("PASS: all three sectors have nonzero projection onto (L,M,N)=(39,38,0)")
    print("PASS: parity-forbidden P-P and P-T examples have zero projection")
    print("PASS: D19 half-turn phase, screw indices, and resonant radial exponents")
    print("P-P polar projection =", pp)
    print("T-T polar projection =", tt)
    print("P-T polar projection =", pt)


if __name__ == "__main__":
    main()
