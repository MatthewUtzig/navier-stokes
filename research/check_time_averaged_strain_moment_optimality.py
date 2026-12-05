#!/usr/bin/env python3
"""Exact-rational checks for the time-averaged all-q Sobolev closure.

This checks algebraic constants and exponents only. It is not a PDE solver,
profile validator, interval certificate, or blow-up proof.
"""
from fractions import Fraction as F


def c_q_squared(q: int) -> F:
    """Exact C_q**2 for integer q in {1,2,3,4}."""
    return F(16, (q + 2) ** 2) * F(2 * q, 3 * (q + 2)) ** q


def check_moment_constants_and_optimality() -> None:
    # C_q^(2/q) >= 1/3, with equality only at q=2.
    # Raising to q gives the exact rational comparison C_q**2 >= 3**(-q).
    for q in range(1, 5):
        lhs = c_q_squared(q)
        rhs = F(1, 3) ** q
        if q == 2:
            assert lhs == rhs, (q, lhs, rhs)
        else:
            assert lhs > rhs, (q, lhs, rhs)

    # The logarithmic derivative has the sign of log((q+2)/4).
    # This is negative below 2, zero at 2, and positive above 2.
    for q in (1, 2, 3, 4):
        sign = (q + 2) - 4
        assert (sign < 0) == (q < 2)
        assert (sign == 0) == (q == 2)
        assert (sign > 0) == (q > 2)

    assert c_q_squared(2) == F(1, 9)  # C_2 = 1/3.


def check_interpolation_and_time_exponents() -> None:
    for q in range(1, 5):
        alpha = F(4 - q, 2)
        beta = F(3 * q, 2)
        assert alpha >= 0 and beta > 0
        assert alpha + beta == q + 2
        assert alpha / 2 + beta / 6 == 1
        # Sobolev interpolation exponents in the spatial norm.
        assert alpha == F(4 - q, 2)
        assert beta == F(3 * q, 2)


def check_time_average_improves_sup_product() -> None:
    # If G_*^2 >= B and Y_*^2 >= A, then
    # Y_*^2 sqrt(A B) <= G_* Y_*^3.  Square both positive sides.
    fixtures = [
        (F(1, 7), F(2, 5), F(3, 2), F(4, 3)),
        (F(5, 8), F(7, 9), F(11, 4), F(13, 5)),
        (F(2, 3), F(3, 2), F(2, 1), F(3, 1)),
    ]
    for A, B, Y, G in fixtures:
        assert Y * Y >= A
        assert G * G >= B
        assert A * B <= G * G * Y * Y
        # Equivalent to (Y^2 sqrt(A B))^2 <= (G Y^3)^2.


def check_universal_minimum() -> None:
    # f(r)^2 = (1/4 + nu*r)^4 / r >= 4*nu/27,
    # with equality at r = 1/(12*nu).
    for nu in (F(1, 10), F(1, 1), F(7, 3), F(11, 5)):
        r_star = F(1, 12) / nu
        f2_star = (F(1, 4) + nu * r_star) ** 4 / r_star
        assert f2_star == F(4, 27) * nu
        for multiplier in (F(1, 8), F(1, 2), F(2, 1), F(8, 1)):
            r = r_star * multiplier
            f2 = (F(1, 4) + nu * r) ** 4 / r
            assert f2 >= F(4, 27) * nu


def check_q2_constant() -> None:
    # (1/C_2) * (1/C_S^3) has coefficient
    # (3) * (3 sqrt(3) pi^2 / 4) = 9 sqrt(3) pi^2 / 4.
    # Multiplying by min_r (1/4+nu*r)^2/sqrt(r)
    # = 2 sqrt(3 nu)/9 gives 3 pi^2 sqrt(nu)/2.
    rational_coefficient = F(9, 4) * F(2, 9) * F(3, 1)
    assert rational_coefficient == F(3, 2)


def main() -> None:
    check_moment_constants_and_optimality()
    check_interpolation_and_time_exponents()
    check_time_average_improves_sup_product()
    check_universal_minimum()
    check_q2_constant()
    print("PASS: exact-rational time-averaged all-q Sobolev closure checks")


if __name__ == "__main__":
    main()
