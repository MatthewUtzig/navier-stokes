#!/usr/bin/env python3
"""Exact rational inversion of g'' - (2 ell + 1) g' = S(log r)."""
from fractions import Fraction
from math import factorial


def resonant_log_inverse(ell, source):
    """Return g coefficients c[k] for z**k, with c[0]=0."""
    if not isinstance(ell, int) or ell < 0:
        raise ValueError("ell must be a nonnegative integer")
    if not source:
        return [Fraction(0)]
    a = 2 * ell + 1
    q = len(source) - 1
    b = [Fraction(0) for _ in range(q + 1)]
    for j in range(q, -1, -1):
        next_term = (j + 1) * b[j + 1] if j < q else Fraction(0)
        b[j] = (next_term - Fraction(source[j])) / a
    return [Fraction(0)] + [b[j] / (j + 1) for j in range(q + 1)]


def derivative(coeffs):
    return [Fraction(k) * coeffs[k] for k in range(1, len(coeffs))] or [Fraction(0)]


def subtract_poly(left, right):
    n = max(len(left), len(right))
    return [(left[i] if i < len(left) else 0) -
            (right[i] if i < len(right) else 0) for i in range(n)]


def apply_resonant_operator(ell, g):
    a = 2 * ell + 1
    gp = derivative(g)
    gpp = derivative(gp)
    return subtract_poly(gpp, [a * x for x in gp])


def verify():
    cases = 0
    for ell in range(13):
        for q in range(13):
            source = [Fraction(((-1) ** j) * (j + 2) * (q + 3))
                      for j in range(q + 1)]
            g = resonant_log_inverse(ell, source)
            got = apply_resonant_operator(ell, g)
            n = max(len(got), len(source))
            padded_got = got + [Fraction(0)] * (n - len(got))
            padded_src = source + [Fraction(0)] * (n - len(source))
            assert padded_got == padded_src, (ell, q, padded_got, padded_src)
            cases += 1

    for ell in range(13):
        a = 2 * ell + 1
        for q in range(13):
            source = [Fraction(0)] * q + [Fraction(7, 3)]
            g = resonant_log_inverse(ell, source)
            expected = [Fraction(0)]
            for j in range(q + 1):
                expected.append(-Fraction(7, 3) * Fraction(
                    factorial(q), factorial(j) * (j + 1) * a ** (q - j + 1)))
            assert g == expected, (ell, q, g, expected)
            cases += 1
    print(f"PASS: {cases} exact rational resonant-log cases")


if __name__ == "__main__":
    verify()
