#!/usr/bin/env python3
"""Exact algebraic check for the q=2 shifted-cutoff optimizer.

Uses only Fraction arithmetic in Q(sqrt(22)). It does not validate a
Navier--Stokes profile or the general-q calculus proof.
"""
from fractions import Fraction as F


# Represent a + b*sqrt(22) by the exact rational pair (a, b).
def add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def neg(x):
    return (-x[0], -x[1])


def sub(x, y):
    return add(x, neg(y))


def mul(x, y):
    return (
        x[0] * y[0] + 22 * x[1] * y[1],
        x[0] * y[1] + x[1] * y[0],
    )


def inv(x):
    denominator = x[0] * x[0] - 22 * x[1] * x[1]
    if denominator == 0:
        raise ZeroDivisionError("zero algebraic denominator")
    return (x[0] / denominator, -x[1] / denominator)


def div(x, y):
    return mul(x, inv(y))


def scale(x, rational):
    return (x[0] * rational, x[1] * rational)


def const(value):
    return (F(value), F(0))


def main():
    one = const(1)
    v = (F(2, 3), F(1, 6))  # (4 + sqrt(22))/6

    # The positive root solves 6*v^2 - 8*v - 1 = 0 exactly.
    v2 = mul(v, v)
    assert sub(sub(scale(v2, F(6)), scale(v, F(8))), one) == const(0)

    # R^2 = (96*v^2 + 36*v + 3)/32
    #     = (385 + 82*sqrt(22))/96.
    r2 = div(
        add(add(scale(v2, F(96)), scale(v, F(36))), const(3)),
        const(32),
    )
    r2_expected = (F(385, 96), F(82, 96))
    assert r2 == r2_expected
    assert sub(r2, const(F(3, 32)))[0] > 0  # R^2 > (c/a)^2 = 3/32

    # For q=2, c=1/4, U_6/U_2=1:
    # v*(1 - 3/2*(v+1/4)^2/R^2) = 2/3 is the exact
    # stationary equation for F_2(R).
    v_plus = add(v, const(F(1, 4)))
    v_plus_sq = mul(v_plus, v_plus)
    correction = div(v_plus_sq, r2)
    stationary = mul(v, sub(one, scale(correction, F(3, 2))))
    assert stationary == const(F(2, 3))

    # F_2(R*)/U_2 = alpha_2(c/R*) + C_mat(2)/R*^2
    #              = (608 - 128*sqrt(22))/27.
    u_sq = div(v2, r2)
    alpha = scale(
        mul(u_sq, sub(one, scale(correction, F(3, 2)))),
        F(2),
    )
    f_value = add(alpha, div(const(F(1, 3)), r2))
    expected_f = (F(608, 27), F(-128, 27))
    assert f_value == expected_f

    # The strict gap from C_mat(2)=1/3 is
    # (128*sqrt(22)-599)/27 > 0, checked by integer arithmetic.
    assert 22 * 128**2 - 599**2 == 1647 > 0
    gap = sub(const(F(1, 3)), f_value)
    assert gap == (F(-599, 27), F(128, 27))

    # Exact rational enclosure 469041575982342/10^14
    # < sqrt(22) < 469041575982343/10^14.
    assert 469041575982342**2 < 22 * 10**28
    assert 22 * 10**28 < 469041575982343**2
    sqrt22_lo = F(469041575982342, 10**14)
    sqrt22_hi = F(469041575982343, 10**14)
    r2_lo = (F(385) + 82 * sqrt22_lo) / 96
    r2_hi = (F(385) + 82 * sqrt22_hi) / 96
    assert F(2831, 1000)**2 < r2_lo
    assert r2_hi < F(2832, 1000)**2

    print("PASS: exact Q(sqrt(22)) stationary point, cutoff identity,")
    print("      objective value, strict gap, and rational R* enclosure.")


if __name__ == "__main__":
    main()
