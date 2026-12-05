#!/usr/bin/env python3
"""Exact-rational checks for the weak-profile tensor Riesz operator receipt.

This checks interpolation exponents and the algebraic-to-rational upper
bound. It does not verify the analytic Riesz-transform theorem or the
real-interpolation theorem used in the accompanying note.
"""

from fractions import Fraction


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def multiply_sqrt2_pair(
    left: tuple[int, int], right: tuple[int, int]
) -> tuple[int, int]:
    """Multiply a+b*sqrt(2) and c+d*sqrt(2), exactly."""
    a, b = left
    c, d = right
    return a * c + 2 * b * d, a * d + b * c


def main() -> None:
    p0 = Fraction(4, 3)
    p1 = Fraction(2, 1)
    p = Fraction(3, 2)
    theta = Fraction(1, 3)

    reciprocal_p = Fraction(1, 1) / p
    interpolated_reciprocal = (
        (1 - theta) / p0 + theta / p1
    )
    require(
        reciprocal_p == interpolated_reciprocal == Fraction(2, 3),
        "the real-interpolation exponent must give p=3/2",
    )
    require(theta == Fraction(1, 3), "wrong interpolation parameter")

    # (1 + sqrt(2))^4 = 17 + 12*sqrt(2).
    value = (1, 0)
    base = (1, 1)
    for _ in range(4):
        value = multiply_sqrt2_pair(value, base)
    require(value == (17, 12), "algebraic fourth-power identity failed")

    # 17 + 12*sqrt(2) < 2197/64 = (13/4)^3.
    # After subtracting 17 and squaring positive sides:
    # 288 < 1109^2 / 4096.
    require(
        288 * 4096 < 1109**2,
        "integer comparison for the rational cube-root bound failed",
    )

    tensor_factor = 9
    composition_upper = Fraction(13, 4)
    operator_upper = tensor_factor * composition_upper
    require(
        operator_upper == Fraction(117, 4),
        "tensor operator upper bound is not 117/4",
    )
    pressure_product_coefficient = 4 * operator_upper
    require(
        pressure_product_coefficient == 117,
        "parent pressure coefficient should be bounded by 117",
    )

    print("PASS: interpolation exponent is theta=1/3, p=3/2")
    print("PASS: (1+sqrt(2))^4 = 17 + 12*sqrt(2)")
    print("PASS: (1+sqrt(2))^(4/3) < 13/4")
    print("PASS: C_T <= 117/4 and 4*C_T <= 117")


if __name__ == "__main__":
    main()
