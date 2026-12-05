#!/usr/bin/env python3
"""Exact-rational checks for the axisymmetric poloidal-swirl l=3 gate."""
from fractions import Fraction as F


def trim(a):
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def add(a, b):
    out = [F(0)] * max(len(a), len(b))
    for i, x in enumerate(a):
        out[i] += x
    for i, x in enumerate(b):
        out[i] += x
    return trim(out)


def scale(a, k):
    return trim([F(k) * x for x in a])


def derivative(a):
    return trim([F(i) * a[i] for i in range(1, len(a))] or [F(0)])


def int_monomial(k):
    return F(0) if k % 2 else F(2, k + 1)


def multiply(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return trim(out)


def laplace_s2_axisymmetric(q):
    # ((1-c^2) q')' = q'' - c^2 q'' - 2c q'
    qp = derivative(q)
    qpp = derivative(qp)
    c2qpp = [F(0), F(0)] + qpp
    cqp = [F(0)] + qp
    return add(add(qpp, scale(c2qpp, -1)), scale(cqp, -2))


def source2(b, g, alpha):
    return [
        -2*b*b + 2*g*g,
        6*alpha*g*g,
        4*alpha*alpha*g*g + 8*b*b - 4*g*g,
        -10*alpha*g*g,
        -6*alpha*alpha*g*g,
    ]


def pressure(b, g, alpha, h):
    return [
        -b*b,
        h,
        2*b*b - g*g,
        -alpha*g*g,
        -alpha*alpha*g*g/F(3),
    ]


def correction_radial(b, g, alpha, h):
    return [
        3*b*b - g*g,
        -4*b - 2*h - 2*alpha*g*g,
        -alpha*alpha*g*g - 9*b*b + 3*g*g,
        4*alpha*g*g,
        F(5, 3)*alpha*alpha*g*g,
    ]


def correction_theta_over_sin(b, g, alpha, h):
    return [
        -2*b - h,
        -3*b*b + g*g,
        alpha*g*g,
        alpha*alpha*g*g/F(3),
    ]


def correction_phi_over_sin(b, g, alpha):
    return [
        g*(2-alpha*b),
        g*(6*alpha+2*b),
        3*alpha*b*g,
    ]


def g4_coefficients(b, g, alpha, h):
    # Ascending powers c^0,...,c^5, obtained from 2*tr(M_A M_C).
    return [
        16*g*g - 12*alpha*b*g*g,
        -14*alpha*alpha*b*g*g + 80*alpha*g*g - 78*b**3 + 46*b*g*g,
        72*alpha*alpha*g*g + 132*alpha*b*g*g + 72*b*b + 36*b*h - 24*g*g,
        90*alpha*alpha*b*g*g - 112*alpha*g*g + 186*b**3 - 90*b*g*g,
        -96*alpha*alpha*g*g - 172*alpha*b*g*g,
        -96*alpha*alpha*b*g*g,
    ]


def l3_projection_over_pi(b, g, alpha, h):
    # P3(c) = (5c^3 - 3c)/2; sphere integral contributes 2*pi.
    product = multiply(g4_coefficients(b, g, alpha, h),
                       [F(0), F(-3, 2), F(0), F(5, 2)])
    return 2 * sum(v * int_monomial(k) for k, v in enumerate(product))


def main():
    cases = [
        (F(0), F(1), F(1, 3), F(0)),
        (F(1), F(1), F(0), F(2, 5)),
        (F(2, 3), F(5, 4), F(-1, 2), F(7, 9)),
        (F(-1), F(2), F(1, 4), F(-3, 7)),
        (F(0), F(0), F(0), F(0)),
    ]
    for b, g, alpha, h in cases:
        q = pressure(b, g, alpha, h)
        assert add(laplace_s2_axisymmetric(q), scale(q, 2)) == scale(source2(b, g, alpha), -1)

        # div(r^-3 C)=0 iff -C_r - d_c((1-c^2) C_theta/sin(theta))=0.
        cr = correction_radial(b, g, alpha, h)
        ct = correction_theta_over_sin(b, g, alpha, h)
        div_num = add(scale(cr, -1),
                      scale(derivative(multiply([F(1), F(0), F(-1)], ct)), -1))
        assert div_num == [F(0)]

        observed = l3_projection_over_pi(b, g, alpha, h)
        expected = F(16, 105) * (
            279*b**3 - 135*b*g*g - 168*alpha*g*g - 25*alpha*alpha*b*g*g
        )
        assert observed == expected, (b, g, alpha, h, observed, expected)

    # Pure swirl recovers -128*pi*alpha/5 after dividing by pi.
    assert l3_projection_over_pi(F(0), F(1), F(1), F(0)) == -F(128, 5)
    # Gauge independence: varying h leaves the l=3 projection unchanged.
    assert l3_projection_over_pi(F(1), F(1), F(1, 2), F(-7)) == l3_projection_over_pi(F(1), F(1), F(1, 2), F(9))
    # For g=1 and b != 0, the quadratic in alpha has positive discriminant:
    # D(t)=27900*t^2-13500*t+28224 for t=b^2 >= 0.
    assert 13500**2 - 4*27900*28224 < 0
    print("PASS: leading angular pressure polynomial solves the degree -2 equation")
    print("PASS: forced degree -3 correction is divergence-free")
    print("PASS: exact l=3 projection equals the stated algebraic parameter condition")
    print("PASS: projection is independent of degree-one pressure gauge")
    print("SCOPE: finite-dimensional axisymmetric ansatz only; no DSS profile or blow-up theorem")


if __name__ == "__main__":
    main()
