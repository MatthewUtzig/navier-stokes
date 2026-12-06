"""Exact-rational exponent and scaling checks for the fixed-radius local-energy estimate.

This checker validates algebraic exponents and cutoff-radius decay only.
It does not numerically prove Sobolev, Calderon-Zygmund, or PDE estimates.
"""
from fractions import Fraction as Q


def main() -> None:
    # L^2--L^6 interpolation gives 1/3 = (1/2)(1/2) + (1/2)(1/6).
    assert Q(1, 2) * Q(1, 2) + Q(1, 2) * Q(1, 6) == Q(1, 3)

    # Time Holder: A^(3/4) is paired with 1 in L^4.
    assert Q(3, 4) + Q(1, 4) == 1

    # Pressure L^(3/2) pairs with velocity L^3.
    assert Q(2, 3) + Q(1, 3) == 1

    # Energy exponents: E0^(3/4) from interpolation and E0^(3/4)
    # from the integrated dissipation bound.
    assert Q(3, 4) + Q(3, 4) == Q(3, 2)

    # Radius powers from one and two spatial cutoff derivatives.
    for radius in (Q(1), Q(2), Q(4), Q(8)):
        flux = 1 / radius
        viscous = 1 / (radius * radius)
        assert 1 / (2 * radius) == flux / 2
        assert 1 / ((2 * radius) ** 2) == viscous / 4

    # The cutoff-flux coefficient is c1*(1+2*Cp); the factor 2
    # is from the pressure term in the |u|^2 local-energy identity.
    cp = Q(5, 4)
    assert 1 + 2 * cp == Q(7, 2)

    print("PASS: interpolation, time-Holder, pressure-pairing, and radius exponents")
    print("PASS: fixed-radius flux O(R^-1) and viscous cutoff O(R^-2)")


if __name__ == "__main__":
    main()
