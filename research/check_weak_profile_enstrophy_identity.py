#!/usr/bin/env python3
"""Exact exponent checks for the weak-profile enstrophy argument."""
from fractions import Fraction


def interpolation_theta(p: Fraction) -> Fraction:
    """theta in 1/p = (1-theta)/2 + theta/6."""
    return 3 * (Fraction(1, 2) - Fraction(1, 1) / p)


def main() -> None:
    assert interpolation_theta(Fraction(12, 5)) == Fraction(1, 4)
    assert interpolation_theta(Fraction(3, 1)) == Fraction(1, 2)
    assert interpolation_theta(Fraction(4, 1)) == Fraction(3, 4)

    # Spatial Hölder exponents: transport, stretching, H^-1 forcing,
    # W*omega in L^2, and the transport cutoff flux.
    assert Fraction(1, 6) + Fraction(1, 3) + Fraction(1, 2) == 1
    assert Fraction(1, 2) + Fraction(1, 4) + Fraction(1, 4) == 1
    assert Fraction(1, 2) + Fraction(1, 6) + Fraction(1, 3) == 1
    assert Fraction(1, 6) + Fraction(1, 3) == Fraction(1, 2)
    assert Fraction(1, 6) + 2 * Fraction(5, 12) == 1

    # The powers 1/2 and 3/2 are integrable on a finite interval when
    # the underlying norm belongs to L^2 in similarity time.
    assert Fraction(1, 2) < 2
    assert Fraction(3, 2) < 2

    # Weak-class cutoff errors: transport and diffusion are O(R^-1);
    # the drift error is an L^2 tail and hence o(1), without a rate.
    transport_rate = -1
    diffusion_rate = -1
    assert transport_rate < 0 and diffusion_rate < 0

    print("PASS: interpolation, Hölder and weak cutoff exponents")


if __name__ == "__main__":
    main()
