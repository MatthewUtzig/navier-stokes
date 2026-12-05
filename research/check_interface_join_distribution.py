#!/usr/bin/env python3
"""Exact-rational tests for reflected polynomial joins across z=0."""
from fractions import Fraction as F
from math import factorial


def derivative_at_zero(coeffs: list[F], order: int) -> F:
    if order < 0:
        raise ValueError("derivative order must be nonnegative")
    if order >= len(coeffs):
        return F(0)
    return F(factorial(order)) * coeffs[order]


def plane_join(upper: list[F], lower_reflected: list[F], order: int) -> bool:
    """Physical join: upper^(o)(0) == (-1)^o lower_reflected^(o)(0)."""
    return derivative_at_zero(upper, order) == (
        (-1) ** order * derivative_at_zero(lower_reflected, order)
    )


def physical_first_derivative_jump(
    upper: list[F], lower_reflected: list[F]
) -> F:
    # The physical lower derivative is -P_-'(0) because z=-zeta below.
    return derivative_at_zero(upper, 1) + derivative_at_zero(lower_reflected, 1)


def distributional_delta_coefficient(
    upper: list[F], lower_reflected: list[F]
) -> F:
    return physical_first_derivative_jump(upper, lower_reflected)


def main() -> None:
    r = F(1)
    # D(z)=1/2+|z|/(4r): both reflected chart polynomials have +zeta slope.
    cusp_upper = [F(1, 2), F(1, 4) / r]
    cusp_lower = [F(1, 2), F(1, 4) / r]
    assert plane_join(cusp_upper, cusp_lower, 0)
    assert not plane_join(cusp_upper, cusp_lower, 1)
    assert distributional_delta_coefficient(cusp_upper, cusp_lower) == F(1, 2) / r

    # Smooth even D(z)=1/2+z^2/(4r^2) joins through order two.
    even_upper = [F(1, 2), F(0), F(1, 4) / r**2]
    even_lower = [F(1, 2), F(0), F(1, 4) / r**2]
    for order in range(3):
        assert plane_join(even_upper, even_lower, order)
    assert distributional_delta_coefficient(even_upper, even_lower) == 0

    # Smooth odd D(z)=z uses the reflected lower chart -zeta.
    odd_upper = [F(0), F(1)]
    odd_lower = [F(0), F(-1)]
    assert plane_join(odd_upper, odd_lower, 0)
    assert plane_join(odd_upper, odd_lower, 1)
    assert plane_join(odd_upper, odd_lower, 2)

    # The cusp jump scales exactly like 1/(2r).
    for radius in (F(1, 2), F(1), F(2), F(7, 3)):
        up = [F(1, 2), F(1, 4) / radius]
        low = [F(1, 2), F(1, 4) / radius]
        assert distributional_delta_coefficient(up, low) == F(1, 2) / radius
        assert not plane_join(up, low, 1)

    print("PASS: reflected plane joins, cusp derivative jump, and delta coefficient")


if __name__ == "__main__":
    main()
