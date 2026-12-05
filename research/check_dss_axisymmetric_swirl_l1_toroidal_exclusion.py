#!/usr/bin/env python3
"""Exact-rational scaling/spectral checks; full sign inheritance is analytic."""
from fractions import Fraction as F


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def poloidal(l: int, k2: F) -> F:
    a = F(l * (l + 1))
    return ((a + k2) ** 2 + k2) / (a + 1 + k2)


def toroidal(l: int, k2: F) -> F:
    return F(l * (l + 1)) + k2


def physical_transfer_exponent(m: int, kappa: F) -> F:
    """Exponent in ||u-u_prof||_Lm <= C exp((1/2-3/(2m)-kappa)s)."""
    return F(1, 2) - F(3, 2 * m) - kappa


def main() -> None:
    # The l=1 toroidal angular projection is normalized by int_S2 sin^2=8*pi/3.
    require(F(2) * F(4, 3) == F(8, 3), "sphere angular integral mismatch")
    require(F(3, 8) * F(8, 3) == 1, "l=1 projection normalization mismatch")

    # For m=6, physical local L6 convergence needs the strict rate kappa>1/4.
    require(physical_transfer_exponent(6, F(1, 4)) == 0,
            "the endpoint kappa=1/4 must be neutral, not decaying")
    require(physical_transfer_exponent(6, F(5, 16)) == -F(1, 16),
            "strict L6 tracking exponent mismatch")
    for m in (3, 4, 6, 12):
        threshold = F(1, 2) - F(3, 2 * m)
        require(physical_transfer_exponent(m, threshold) == 0,
                f"m={m}: critical transfer threshold mismatch")
        require(physical_transfer_exponent(m, threshold + F(1, 32)) < 0,
                f"m={m}: strict transfer improvement did not decay")

    # Exact modal lower bounds after excluding the odd-axisymmetric l=1 toroidal mode.
    xs = tuple(F(j, 32) for j in range(0, 257))
    for l in range(2, 66, 2):
        a = F(l * (l + 1))
        for x in xs:
            gap = poloidal(l, x) - a * a / (a + 1)
            expected = (
                (a * a + 3 * a + 1) * x + (a + 1) * x * x
            ) / ((a + 1) * (a + 1 + x))
            require(gap == expected and gap >= 0,
                    f"poloidal monotonicity identity failed at l={l}, x={x}")
            require(poloidal(l, x) >= F(36, 7),
                    f"remaining poloidal mode below 36/7 at l={l}, x={x}")

    for l in range(3, 66, 2):
        for x in xs:
            require(toroidal(l, x) >= 12,
                    f"remaining toroidal mode below 12 at l={l}, x={x}")

    require(toroidal(1, F(0)) == 2, "excluded l=1 toroidal gap mismatch")
    require(poloidal(2, F(0)) == F(36, 7),
            "sharp remaining poloidal equality mismatch")
    require(toroidal(3, F(0)) == 12,
            "sharp remaining toroidal equality mismatch")

    # rho^2 d rho = exp(3 xi) d xi; one log-period shift rescales by exp(3L).
    require(2 + 1 == 3, "radial logarithmic weight exponent mismatch")
    for n in range(1, 128):
        require(3 * (n - 1) - 3 * n == -3,
                "last-period angular-momentum growth ratio is not n-independent")

    print("DSS one-sign-swirl l=1 exclusion: exact-rational scaling/spectral checks passed")


if __name__ == "__main__":
    main()
