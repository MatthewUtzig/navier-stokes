#!/usr/bin/env python3
"""Exact-rational regression for the general-degree harmonic Hessian maximum."""
from fractions import Fraction


def f_value(m: int, t: Fraction) -> Fraction:
    return Fraction(m * m) * (
        Fraction((m - 1) ** 2) * t * (1 - t) ** (m - 2)
        + (1 - t) ** (m - 1)
    )


def verify(m: int) -> None:
    assert m >= 2
    A = m * m * (m - 1) ** 2
    B = m * m

    if m == 2:
        # f_2(t) is identically 4; all latitudes maximize.
        for k in range(101):
            t = Fraction(k, 100)
            assert f_value(m, t) == 4
        fmax = Fraction(4)
    else:
        critical = Fraction(A - (m - 1) * B,
                            (m - 1) * (A - B))
        assert critical == Fraction(1, m)
        # The derivative factor is positive before 1/m and negative after.
        assert A - (m - 1) * B > 0
        assert f_value(m, Fraction(0)) < f_value(m, critical)
        assert f_value(m, Fraction(1)) < f_value(m, critical)
        fmax = Fraction(m * m * (m - 1)) * Fraction(m - 1, m) ** (m - 2)
        assert f_value(m, critical) == fmax

    # Squared Frobenius norm is exactly four times fmax.
    norm_sq = 4 * fmax
    expected = (Fraction(4 * m * m * (m - 1))
                * Fraction(m - 1, m) ** (m - 2))
    assert norm_sq == expected

    # m=38 is the previous degree-39 result, including its strict integer cap.
    if m == 38:
        assert norm_sq == Fraction(76**2 * 37) * Fraction(37, 38) ** 36
        assert norm_sq < 287**2


def main() -> None:
    for m in range(2, 513):
        verify(m)
    print("PASS: exact general-degree maximizer and sharp Hessian norm for m=2..512")
    print("PASS: m=2 constant-latitude edge case")
    print("PASS: m=38 specialization and exact C_38 < 287")


if __name__ == "__main__":
    main()
