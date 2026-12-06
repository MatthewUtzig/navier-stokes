"""Exact rational moments for the pressure-free dot-H^-1 residual identity.

For a real/imaginary polynomial Gaussian Fourier sum, produce an exact
finite expression: sum c_(lambda,m) * pi^(3/2) * lambda^(-(m-1/2)).
The expression coefficients are Fractions. The convenience evaluator
returns a float; it is not an outward-rounded interval verifier.
"""
from fractions import Fraction
from math import factorial, pi


def half_gamma_factor(n: int) -> Fraction:
    """g(n) such that Gamma(n + 1/2) = g(n) * sqrt(pi)."""
    if n < 0:
        raise ValueError("n must be nonnegative")
    return Fraction(factorial(2 * n), 4**n * factorial(n))


def monomial_r4_gaussian(exponents, lam=Fraction(1)):
    """Return (rational coefficient, power) for one monomial integral.

    Integral over R^3 of x^i y^j z^k exp(-lam*r^2)/r^4.
    For even exponents and m=(i+j+k)/2 >= 1, the result is
      coeff * pi^(3/2) * lam^(-power), power=m-1/2.
    Odd exponents integrate to zero. The constant monomial diverges.
    """
    i, j, k = exponents
    if min(i, j, k) < 0:
        raise ValueError("polynomial exponents must be nonnegative")
    if lam <= 0:
        raise ValueError("lambda must be positive")
    if any(e % 2 for e in exponents):
        return Fraction(0), None
    a, b, c = i // 2, j // 2, k // 2
    m = a + b + c
    if m == 0:
        raise ValueError("constant monomial is not integrable against r^-4")
    coeff = (
        half_gamma_factor(m - 1)
        * half_gamma_factor(a)
        * half_gamma_factor(b)
        * half_gamma_factor(c)
        / half_gamma_factor(m + 1)
    )
    return coeff, Fraction(2 * m - 1, 2)


def evaluate_monomial_r4_gaussian(exponents, lam=Fraction(1)):
    """Evaluate one exact monomial moment as a float convenience wrapper.

    The exact rational coefficient/power pair remains available from
    monomial_r4_gaussian; this wrapper is deliberately not interval-certified.
    """
    coefficient, power = monomial_r4_gaussian(exponents, lam)
    if power is None:
        return 0.0
    return float(coefficient) * pi ** 1.5 * float(lam) ** (-float(power))


def poly_add(a, b):
    out = dict(a)
    for e, c in b.items():
        out[e] = out.get(e, Fraction(0)) + c
        if out[e] == 0:
            del out[e]
    return out


def poly_scale(a, c):
    return {e: v * c for e, v in a.items() if v * c != 0}


def poly_mul(a, b):
    out = {}
    for ea, ca in a.items():
        for eb, cb in b.items():
            e = tuple(x + y for x, y in zip(ea, eb))
            out[e] = out.get(e, Fraction(0)) + ca * cb
    return {e: c for e, c in out.items() if c != 0}


def poly_var(axis):
    e = [0, 0, 0]
    e[axis] = 1
    return {tuple(e): Fraction(1)}


def poly_integral_r4_gaussian_exact(poly, lam=Fraction(1)):
    """Return {m: c_m} for pi^(3/2) * sum_m c_m*lam^(-(m-1/2))."""
    out = {}
    for exponents, coefficient in poly.items():
        moment_coeff, power = monomial_r4_gaussian(exponents, lam)
        if power is None:
            continue
        m = int(power + Fraction(1, 2))
        out[m] = out.get(m, Fraction(0)) + coefficient * moment_coeff
    return {m: c for m, c in out.items() if c != 0}


def evaluate_poly_integral_exact(exact, lam=Fraction(1)):
    return sum(
        float(coefficient) * pi ** 1.5 * float(lam) ** (-(m - 0.5))
        for m, coefficient in exact.items()
    )


def poly_integral_r4_gaussian(poly, lam=Fraction(1)):
    return evaluate_poly_integral_exact(
        poly_integral_r4_gaussian_exact(poly, lam), lam
    )


def curl_fourier_polynomial(vector_poly):
    """Return xi cross P(xi), where vector_poly is a 3-tuple of polynomials."""
    x, y, z = (poly_var(i) for i in range(3))
    p0, p1, p2 = vector_poly
    return (
        poly_add(poly_mul(y, p2), poly_scale(poly_mul(z, p1), -1)),
        poly_add(poly_mul(z, p0), poly_scale(poly_mul(x, p2), -1)),
        poly_add(poly_mul(x, p1), poly_scale(poly_mul(y, p0), -1)),
    )


def dot_hminus2_gaussian_sum_exact(terms):
    """Return exact coefficients for a real/imaginary Gaussian Fourier sum.

    A term is either (P_real, decay) or (P_real, P_imag, decay), and
    represents Fhat(xi)=(P_real+i*P_imag)*exp(-decay*|xi|^2).
    The result maps (combined_decay, m) to a Fraction coefficient in
      pi^(3/2) * coefficient * combined_decay^(-(m-1/2)).
    Complex Fourier phases are represented by separate real and imaginary
    polynomials. This is exact rational algebra, not interval evaluation.
    """
    prepared = []
    for term in terms:
        if len(term) == 2:
            real_poly, decay = term
            imag_poly = ({}, {}, {})
        elif len(term) == 3:
            real_poly, imag_poly, decay = term
        else:
            raise ValueError("each term must have 2 or 3 entries")
        if decay <= 0:
            raise ValueError("Gaussian decay must be positive")
        prepared.append((
            curl_fourier_polynomial(real_poly),
            curl_fourier_polynomial(imag_poly),
            Fraction(decay),
        ))

    result = {}
    for qr_i, qi_i, ai in prepared:
        for qr_j, qi_j, aj in prepared:
            dot_poly = {}
            for ci, cj in zip(qr_i, qr_j):
                dot_poly = poly_add(dot_poly, poly_mul(ci, cj))
            for ci, cj in zip(qi_i, qi_j):
                dot_poly = poly_add(dot_poly, poly_mul(ci, cj))
            combined_decay = ai + aj
            exact = poly_integral_r4_gaussian_exact(dot_poly, combined_decay)
            for m, coefficient in exact.items():
                key = (combined_decay, m)
                result[key] = result.get(key, Fraction(0)) + coefficient
    return {key: c for key, c in result.items() if c != 0}


def evaluate_gaussian_expression(exact):
    """Evaluate an exact Gaussian expression as float (not outward rounded)."""
    return sum(
        float(coefficient) * pi ** 1.5 * float(lam) ** (-(m - 0.5))
        for (lam, m), coefficient in exact.items()
    )


def dot_hminus2_gaussian_sum(terms):
    return evaluate_gaussian_expression(dot_hminus2_gaussian_sum_exact(terms))


def dot_hminus2_fourier_polynomial(vector_poly, lam=Fraction(1)):
    """Compute integral |xi x P(xi)|^2 exp(-lam*r^2)/r^4 dxi."""
    return dot_hminus2_gaussian_sum([(vector_poly, Fraction(lam) / 2)])


def poly_integral_ball_gaussian_exact(poly, lam=Fraction(1)):
    """Return {m:c_m} for pi*sum c_m*lam^(-(m+3/2))*gamma(m+3/2,lam*R^2).

    The radius R is supplied to the evaluator, not this coefficient routine.
    """
    if lam <= 0:
        raise ValueError("lambda must be positive")
    out = {}
    for exponents, coefficient in poly.items():
        i, j, k = exponents
        if any(e % 2 for e in exponents):
            continue
        a, b, c = i // 2, j // 2, k // 2
        m = a + b + c
        angular_coeff = (
            half_gamma_factor(a)
            * half_gamma_factor(b)
            * half_gamma_factor(c)
            / half_gamma_factor(m + 1)
        )
        out[m] = out.get(m, Fraction(0)) + coefficient * angular_coeff
    return {m: c for m, c in out.items() if c != 0}


def lower_incomplete_gamma_half_integer(m, z):
    """Compute lower gamma(m+3/2,z) for integer m>=0 using recurrence."""
    if m < 0 or z < 0:
        raise ValueError("m and z must be nonnegative")
    from math import erf, exp, sqrt
    value = sqrt(pi) * erf(sqrt(z))  # gamma(1/2,z)
    s = 0.5
    for _ in range(m + 1):
        value = s * value - (z ** s) * exp(-z)
        s += 1.0
    return value


def evaluate_ball_gaussian_expression(exact, lam, radius):
    """Evaluate pi*sum c_m*lam^(-(m+3/2))*gamma(m+3/2,lam*R^2)."""
    if lam <= 0 or radius < 0:
        raise ValueError("lambda must be positive and radius nonnegative")
    z = float(lam) * float(radius) ** 2
    return sum(
        float(coefficient)
        * pi
        * float(lam) ** (-(m + 1.5))
        * lower_incomplete_gamma_half_integer(m, z)
        for m, coefficient in exact.items()
    )


def _split_complex_vector_component(component):
    """Normalize a component to (real polynomial, imaginary polynomial)."""
    if (isinstance(component, tuple) and len(component) == 2
            and all(isinstance(part, dict) for part in component)):
        return component
    if isinstance(component, dict):
        return component, {}
    raise TypeError("vector components must be polynomial dicts or (real, imag) pairs")


def _vector_real_imag(vector_poly):
    if len(vector_poly) != 3:
        raise ValueError("a vector polynomial must have three components")
    parts = tuple(_split_complex_vector_component(component) for component in vector_poly)
    return tuple(part[0] for part in parts), tuple(part[1] for part in parts)


def l2_gaussian_sum_ball_exact(terms):
    """Exact rational coefficients for a vector polynomial-Gaussian L2 norm.

    Terms are (P_real, decay) or (P_real, P_imag, decay), representing
    G(y)=sum_i (P_real+i*P_imag) exp(-decay*|y|^2).
    Returns {(combined_decay,m): Fraction coefficient}; evaluate on B_R
    with evaluate_l2_gaussian_sum_ball. Coefficients are exact, evaluation
    currently uses floating-point erf/exp and is not interval-certified.
    """
    prepared = []
    for term in terms:
        if len(term) == 2:
            real_poly, decay = term
            imag_poly = ({}, {}, {})
        elif len(term) == 3:
            real_poly, imag_poly, decay = term
        else:
            raise ValueError("each term must have 2 or 3 entries")
        if decay <= 0:
            raise ValueError("Gaussian decay must be positive")
        real_parts = _vector_real_imag(real_poly)
        imag_parts = _vector_real_imag(imag_poly)
        # (P_real + i P_imag), where each P may itself be complex because
        # angular/time Fourier modes are stored as native complex pairs.
        # Therefore Re = Re(P_real)-Im(P_imag), Im = Im(P_real)+Re(P_imag).
        combined_real = tuple(
            poly_add(a, poly_scale(b, -1))
            for a, b in zip(real_parts[0], imag_parts[1])
        )
        combined_imag = tuple(
            poly_add(a, b)
            for a, b in zip(real_parts[1], imag_parts[0])
        )
        prepared.append((combined_real, combined_imag, Fraction(decay)))

    result = {}
    for real_i, imag_i, ai in prepared:
        for real_j, imag_j, aj in prepared:
            dot_poly = {}
            for ci, cj in zip(real_i, real_j):
                dot_poly = poly_add(dot_poly, poly_mul(ci, cj))
            for ci, cj in zip(imag_i, imag_j):
                dot_poly = poly_add(dot_poly, poly_mul(ci, cj))
            combined_decay = ai + aj
            exact = poly_integral_ball_gaussian_exact(dot_poly, combined_decay)
            for m, coefficient in exact.items():
                key = (combined_decay, m)
                result[key] = result.get(key, Fraction(0)) + coefficient
    return {key: c for key, c in result.items() if c != 0}


def evaluate_l2_gaussian_sum_ball(exact, radius):
    """Evaluate the exact coefficient expression for a vector L2 ball norm."""
    if radius < 0:
        raise ValueError("radius must be nonnegative")
    return sum(
        float(coefficient)
        * pi
        * float(lam) ** (-(m + 1.5))
        * lower_incomplete_gamma_half_integer(m, float(lam) * radius ** 2)
        for (lam, m), coefficient in exact.items()
    )
