#!/usr/bin/env python3
"""Exact-rational exponent and cap-mass audit for DSS zero-trace exclusion."""

from fractions import Fraction as F


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def main() -> None:
    alpha = F(1, 5)
    angular_dimension = F(2)
    mass_power = F(2) + angular_dimension + 1 / alpha
    require(mass_power == 9, "time/angular cap mass power must be nine")

    shell_mass_decay = F(2)
    peak_decay = shell_mass_decay / mass_power
    require(peak_decay == F(2, 9), "peak decay exponent mismatch")

    profile_decay = F(1) + peak_decay
    require(profile_decay == F(11, 9), "profile tail exponent mismatch")

    # L^p radial tails converge when p*profile_decay > 3.
    l3_margin = 3 * profile_decay - 3
    l4_margin = 4 * profile_decay - 3
    require(l3_margin == F(2, 3) and l3_margin > 0,
            "L3 radial tail is not integrable")
    require(l4_margin == F(17, 9) and l4_margin > 0,
            "L4 radial tail is not integrable")

    # Exact cap/time lower bound:
    # area >= (3/2) a^2, time measure >= b,
    # |f| >= M/2, a=M/(4 Lambda), b=(M/(4 H))^5.
    M, lam, H, period = F(1, 10), F(2), F(3), F(1)
    a = M / (4 * lam)
    b = (M / (4 * H)) ** 5
    require(a <= 1 and 2 * b <= period,
            "synthetic cap/time window must fit the local geometry")
    mass_lower = F(3, 8) * M**2 * a**2 * b
    expected = F(3, 131072) * M**9 / (lam**2 * H**5)
    require(mass_lower == expected, "cap/time rational constant mismatch")

    # If A(R) <= C R^-2, then M_Z^9 <=
    # (131072/3) Lambda^2 H^5 A(R), so Z=O(R^-2/9)
    # and W=R^-1 Z=O(R^-11/9).
    for radius in (F(10), F(100), F(1000)):
        A = 7 / radius**2
        peak_bound_ninth_power = F(131072, 3) * lam**2 * H**5 * A
        require(peak_bound_ninth_power > 0,
                "ninth-power peak bound must be positive")
        velocity_exponent = profile_decay
        require(velocity_exponent > 1, "L3 tail requires decay > 1")

    print("PASS: zero-trace cap exponent, L3/L4 tails, exact cap constant")


if __name__ == "__main__":
    main()
