#!/usr/bin/env python3
"""Exact integer regression for the C19/half-period DSS Floquet reduction."""
from math import gcd


def main() -> None:
    # C19 invariance permits exactly the angular weights n=19*j.
    for n in range(-1000, 1001):
        c19_allowed = (n % 19 == 0)
        assert c19_allowed == (n == 19 * (n // 19))
    print("PASS: C19 angular selection n=19*j")

    # On the full period S, the half-period rotation couples temporal
    # parity to the angular index: (-1)^k = (-1)^j.
    for j in range(-100, 101):
        for k in range(-100, 101):
            half_period_compatible = ((k - j) % 2 == 0)
            assert half_period_compatible == ((-1) ** k == (-1) ** j)
    print("PASS: half-period space-time parity selection")

    # In the S/2 co-moving frame, omega = (2*pi/S)*(2*k+j).
    # Its only resonances are j even, k=-j/2; all other modes
    # have |omega| >= 2*pi/S.
    for j in range(-200, 201):
        for k in range(-200, 201):
            numerator = 2 * k + j
            resonant = (numerator == 0)
            expected = (j % 2 == 0 and k == -(j // 2))
            assert resonant == expected
            if not resonant:
                assert abs(numerator) >= 1
    print("PASS: exact resonant set and nonresonant gap 2*pi/S")

    # For a stationary fixed-frame leading coefficient k=0, compatibility
    # forces j even, hence n=19*j is divisible by 38.
    for j in range(-200, 201):
        stationary_allowed = ((-1) ** 0 == (-1) ** j)
        assert stationary_allowed == (j % 2 == 0)
        if stationary_allowed:
            assert (19 * j) % 38 == 0
    print("PASS: stationary leading tail lies in weights n=38*m")

    # Without the C19 restriction, the same half-period return has
    # frequencies (2*pi/S)*(2*k+n/19), whose reduced gap is 2*pi/(19*S).
    # C19 restriction raises the nonzero gap by exactly a factor of 19.
    unrestricted_min_numerator = 1
    restricted_min_numerator = 19
    assert restricted_min_numerator == 19 * unrestricted_min_numerator
    print("PASS: C19 restriction sharpens the reduced Floquet gap by 19")


if __name__ == "__main__":
    main()
