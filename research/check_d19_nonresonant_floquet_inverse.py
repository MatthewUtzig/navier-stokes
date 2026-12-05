#!/usr/bin/env python3
"""Exact polynomial inverse for nonresonant spherical radial exponents."""
from fractions import Fraction


def trim(poly):
    out = list(poly)
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out or [Fraction(0)]


def add(left, right):
    n = max(len(left), len(right))
    return trim([(left[i] if i < len(left) else 0) +
                 (right[i] if i < len(right) else 0) for i in range(n)])


def scale(poly, factor):
    return trim([factor * x for x in poly])


def derivative(poly):
    return trim([j * poly[j] for j in range(1, len(poly))] or [Fraction(0)])


def q_operator(poly, beta):
    return add(derivative(derivative(poly)),
               scale(derivative(poly), 2 * beta + 1))


def radial_operator(poly, ell, beta):
    p0 = (beta - ell) * (beta + ell + 1)
    return add(q_operator(poly, beta), scale(poly, p0))


def nonresonant_inverse(source, ell, beta):
    p0 = (beta - ell) * (beta + ell + 1)
    if p0 == 0:
        raise ValueError("resonant exponent: use the logarithmic recursion")
    q = len(source) - 1
    term = trim(source)
    result = [Fraction(0)]
    for k in range(q + 1):
        result = add(result, scale(term, Fraction((-1) ** k, 1) / p0 ** (k + 1)))
        term = q_operator(term, beta)
    return trim(result)


def verify():
    cases = 0
    betas = [Fraction(2, 7), Fraction(-3, 5),
             Fraction(5, 4), Fraction(7, 3)]
    for ell in range(6):
        for beta in betas:
            p0 = (beta - ell) * (beta + ell + 1)
            assert p0 != 0
            for q in range(9):
                source = [Fraction((j + 1) * (q + 2) * (-1 if j % 2 else 1),
                                   j + q + 1) for j in range(q + 1)]
                g = nonresonant_inverse(source, ell, beta)
                assert radial_operator(g, ell, beta) == trim(source), (
                    ell, beta, q, radial_operator(g, ell, beta), trim(source))
                cases += 1
    print(f"PASS: {cases} exact rational nonresonant radial inversions")


if __name__ == "__main__":
    verify()
