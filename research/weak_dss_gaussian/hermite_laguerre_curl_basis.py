"""Exact rational Hermite-Laguerre curl basis for twisted DSS profiles.

Each scalar/vector mode is a polynomial times exp(-|y|^2/2). Complex
coefficients are represented by a pair of rational real/imaginary
polynomials. Curl and divergence are computed exactly at polynomial level.
"""
from fractions import Fraction
from math import comb, factorial


# A real polynomial is { (i,j,k): Fraction coefficient }.
# A complex polynomial is (real_polynomial, imaginary_polynomial).


def p_add(a, b):
    out = dict(a)
    for e, c in b.items():
        out[e] = out.get(e, Fraction(0)) + c
        if out[e] == 0:
            del out[e]
    return out


def p_scale(a, c):
    c = Fraction(c)
    return {e: v * c for e, v in a.items() if v * c != 0}


def p_mul(a, b):
    out = {}
    for ea, ca in a.items():
        for eb, cb in b.items():
            e = tuple(x + y for x, y in zip(ea, eb))
            out[e] = out.get(e, Fraction(0)) + ca * cb
    return {e: c for e, c in out.items() if c != 0}


def p_pow(a, n):
    if n < 0:
        raise ValueError("polynomial power must be nonnegative")
    result = {(0, 0, 0): Fraction(1)}
    base = dict(a)
    while n:
        if n & 1:
            result = p_mul(result, base)
        n >>= 1
        if n:
            base = p_mul(base, base)
    return result


def p_var(axis):
    if axis not in (0, 1, 2):
        raise ValueError("axis must be 0, 1, or 2")
    e = [0, 0, 0]
    e[axis] = 1
    return {tuple(e): Fraction(1)}


def p_deriv(a, axis):
    out = {}
    for e, c in a.items():
        if e[axis]:
            ne = list(e)
            ne[axis] -= 1
            ne = tuple(ne)
            out[ne] = out.get(ne, Fraction(0)) + c * e[axis]
    return {e: c for e, c in out.items() if c != 0}


def c_add(a, b):
    return p_add(a[0], b[0]), p_add(a[1], b[1])


def c_sub(a, b):
    return p_add(a[0], p_scale(b[0], -1)), p_add(a[1], p_scale(b[1], -1))


def c_mul(a, b):
    real = p_add(p_mul(a[0], b[0]), p_scale(p_mul(a[1], b[1]), -1))
    imag = p_add(p_mul(a[0], b[1]), p_mul(a[1], b[0]))
    return real, imag


def c_scale(a, real=Fraction(1), imag=Fraction(0)):
    real, imag = Fraction(real), Fraction(imag)
    out_real = p_add(p_scale(a[0], real), p_scale(a[1], -imag))
    out_imag = p_add(p_scale(a[0], imag), p_scale(a[1], real))
    return out_real, out_imag


def c_times_real_poly(a, p):
    return p_mul(a[0], p), p_mul(a[1], p)


def c_pow(a, n):
    if n < 0:
        raise ValueError("complex polynomial power must be nonnegative")
    result = ({(0, 0, 0): Fraction(1)}, {})
    base = a
    while n:
        if n & 1:
            result = c_mul(result, base)
        n >>= 1
        if n:
            base = c_mul(base, base)
    return result


def c_conjugate(a):
    return a[0], p_scale(a[1], -1)


def c_deriv_gaussian(a, axis, lam=Fraction(1, 2)):
    """Polynomial for partial_axis(P exp(-lam |y|^2))."""
    derivative = (p_deriv(a[0], axis), p_deriv(a[1], axis))
    return c_sub(
        derivative,
        c_scale(c_times_real_poly(a, p_var(axis)), real=2 * Fraction(lam)),
    )


def laguerre_radial(n, alpha):
    """Return L_n^alpha(t) as a rational polynomial in t."""
    if n < 0 or alpha < 0:
        raise ValueError("n and alpha must be nonnegative")
    out = {}
    for q in range(n + 1):
        coefficient = Fraction(
            (-1) ** q * comb(n + alpha, n - q), factorial(q)
        )
        out[q] = coefficient
    return out


def hermite_physicists(k):
    """Return H_k(z) as a rational polynomial in z."""
    if k < 0:
        raise ValueError("k must be nonnegative")
    out = {}
    for q in range(k // 2 + 1):
        power = k - 2 * q
        coefficient = Fraction(
            factorial(k) * (-1) ** q * 2**power
            // (factorial(q) * factorial(power))
        )
        out[power] = coefficient
    return out


def scalar_mode_polynomial(m, n, k):
    """Polynomial for r^|m| exp(i*m*theta) L_n^|m|(r^2) H_k(z)."""
    x, y, z = (p_var(i) for i in range(3))
    sign = 1 if m >= 0 else -1
    linear = c_add((x, {}), c_scale((y, {}), real=0, imag=sign))
    angular = c_pow(linear, abs(m))

    rho2 = p_add(p_pow(x, 2), p_pow(y, 2))
    lag = {}
    for q, coefficient in laguerre_radial(n, abs(m)).items():
        lag = p_add(lag, p_scale(p_pow(rho2, q), coefficient))

    herm = {}
    for power, coefficient in hermite_physicists(k).items():
        herm = p_add(herm, p_scale(p_pow(z, power), coefficient))

    return c_times_real_poly(c_times_real_poly(angular, lag), herm)


def spin_vector(sigma):
    """Complex vector-spin eigenvector for sigma in {-1,0,1}."""
    zero = ({}, {})
    one = ({(0, 0, 0): Fraction(1)}, {})
    plus_i = ({}, {(0, 0, 0): Fraction(1)})
    minus_i = ({}, {(0, 0, 0): Fraction(-1)})
    if sigma == 0:
        return zero, zero, one
    if sigma == 1:
        return one, plus_i, zero
    if sigma == -1:
        return one, minus_i, zero
    raise ValueError("sigma must be -1, 0, or 1")


def potential_mode_polynomial(m, n, k, sigma):
    scalar = scalar_mode_polynomial(m, n, k)
    return tuple(c_mul(scalar, component) for component in spin_vector(sigma))


def curl_gaussian_vector(vector_poly, lam=Fraction(1, 2)):
    """Curl of A=P exp(-lam |y|^2), returned as polynomial components."""
    ax, ay, az = vector_poly
    dx = lambda a: c_deriv_gaussian(a, 0, lam)
    dy = lambda a: c_deriv_gaussian(a, 1, lam)
    dz = lambda a: c_deriv_gaussian(a, 2, lam)
    return (
        c_sub(dy(az), dz(ay)),
        c_sub(dz(ax), dx(az)),
        c_sub(dx(ay), dy(ax)),
    )


def divergence_gaussian_vector(vector_poly, lam=Fraction(1, 2)):
    """Divergence polynomial for V=P exp(-lam |y|^2)."""
    return c_add(
        c_add(
            c_deriv_gaussian(vector_poly[0], 0, lam),
            c_deriv_gaussian(vector_poly[1], 1, lam),
        ),
        c_deriv_gaussian(vector_poly[2], 2, lam),
    )


def mode_weight(m, sigma):
    if sigma not in (-1, 0, 1):
        raise ValueError("sigma must be -1, 0, or 1")
    return m + sigma


def conjugate_label(m, n, k, sigma, j):
    """Conjugate real-field label; its twisted frequency is -omega."""
    return -m, n, k, -sigma, -j


def twisted_frequency_expression(m, sigma, j, period_symbol="P", angle_symbol="alpha"):
    ell = mode_weight(m, sigma)
    return f"(2*pi*({j}) - ({ell})*{angle_symbol})/{period_symbol}"


def is_zero_cpoly(a):
    return not a[0] and not a[1]


def is_zero_vector_poly(vector_poly):
    return all(is_zero_cpoly(component) for component in vector_poly)


def mode_degree(m, n, k):
    """Three-dimensional oscillator level |m| + 2n + k."""
    if n < 0 or k < 0:
        raise ValueError("n and k must be nonnegative")
    return abs(m) + 2 * n + k


def enumerate_mode_labels(max_degree):
    """Enumerate rotation-invariant potential labels up to oscillator level."""
    if max_degree < 0:
        raise ValueError("max_degree must be nonnegative")
    labels = []
    for m in range(-max_degree, max_degree + 1):
        for n in range(max_degree // 2 + 1):
            for k in range(max_degree + 1):
                if mode_degree(m, n, k) <= max_degree:
                    for sigma in (-1, 0, 1):
                        labels.append((m, n, k, sigma))
    return labels
