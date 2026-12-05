#!/usr/bin/env python3
"""Exact-rational check of the axisymmetric degree-five pressure projection.

The odd powers of c in G6 determine its P5 projection. This script
integrates those exact coefficients and checks the closed-form expression.
The degree-three condition is F3=0 for the actual hierarchy; the projection
formula is algebraically checked for generic rational parameters as well.
"""
from fractions import Fraction as F


def integral_even_power(k):
    return F(0) if k % 2 else F(2, k + 1)


def odd_g6_coefficients(b, g, alpha, h):
    # Coefficients of c^1,c^3,c^5,c^7 in G6.
    c1 = (-300*alpha**2*b*g**2 + 19*alpha**2*g**2*h
          -531*alpha*b**2*g**2 + 37*alpha*g**4 + 112*alpha*g**2
          -36*b**3 + 36*b**2*h + 100*b*g**2 - 20*g**2*h)
    c3 = 2*(14*alpha**3*g**4 + 1206*alpha**2*b*g**2
            -21*alpha**2*g**2*h + 1537*alpha*b**2*g**2
            -35*alpha*g**4 -72*alpha*g**2 +462*b**3
            +114*b**2*h -174*b*g**2 -42*g**2*h)
    c5 = -alpha*g**2*(52*alpha**2*g**2 +2568*alpha*b
                      +9*alpha*h +3327*b**2 -129*g**2)
    c7 = F(160, 3)*alpha**3*g**4
    return {1:F(c1), 3:F(c3), 5:F(c5), 7:F(c7)}


def projection_over_pi(b, g, alpha, h):
    coeff = odd_g6_coefficients(b, g, alpha, h)
    # P5=(63c^5-70c^3+15c)/8; sphere measure contributes 2*pi.
    p5 = {1:F(15,8), 3:F(-70,8), 5:F(63,8)}
    total = F(0)
    for j, gj in coeff.items():
        for k, pk in p5.items():
            total += gj * pk * integral_even_power(j+k)
    return 2*total


def closed_form_over_pi(b, g, alpha, h):
    return -F(32,3003)*alpha*g*g*(
        -148*alpha*alpha*g*g + 11128*alpha*b + 39*alpha*h
        +14417*b*b -559*g*g
    )


def main():
    cases = [
        (F(0),F(1),F(0),F(0)),
        (F(0),F(1),F(1),F(0)),
        (F(1),F(1),F(1,2),F(-7)),
        (F(2,3),F(5,4),F(-1,2),F(7,9)),
        (F(-1),F(2),F(1,4),F(-3,7)),
    ]
    for b,g,alpha,h in cases:
        observed = projection_over_pi(b,g,alpha,h)
        expected = closed_form_over_pi(b,g,alpha,h)
        assert observed == expected, (b,g,alpha,h,observed,expected)

    # The degree-three pressure gauge k is absent from the odd G6 coefficients.
    # For alpha!=0, the degree-five condition fixes h as stated.
    b,g,alpha=F(1),F(1),F(1,2)
    h=(148*alpha*alpha*g*g-11128*alpha*b-14417*b*b+559*g*g)/(39*alpha)
    assert closed_form_over_pi(b,g,alpha,h)==0
    print("PASS: exact degree-five projection matches the closed formula")
    print("PASS: nonzero-alpha degree-five condition fixes the degree-one pressure gauge")
    print("SCOPE: axisymmetric formal asymptotic hierarchy only; no DSS profile or blow-up theorem")


if __name__ == "__main__":
    main()
