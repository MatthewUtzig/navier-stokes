#!/usr/bin/env python3
"""Independent exact-rational audit of the Q5 weighted axial-moment scalar.

This deliberately does not load the package INPUTS.sha256 or RESULT.json:
those provenance files are separately known to fail audit. This checks only
the formula and directed constants printed in the package's check.py.
"""
from fractions import Fraction as F
from math import factorial


def atan_alt(x: F, last_index: int) -> F:
    return sum(
        (((-1) ** k) * x ** (2 * k + 1) / (2 * k + 1) for k in range(last_index + 1)),
        F(0),
    )


def ceil_cuberoot(value: F) -> int:
    lo, hi = 0, 1
    while F(hi**3) < value:
        hi *= 2
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if F(mid**3) >= value:
            hi = mid
        else:
            lo = mid
    return hi


def audit() -> dict[str, F | int]:
    a, nu, T = F(1, 10000), F(1, 20), F(3, 50)
    U = F("90.21")
    sqrt_2pi_upper = F("2.506629")

    # Directed Machin bounds: alternating-series even/odd partial sums.
    pi_lower = 16 * atan_alt(F(1, 5), 11) - 4 * atan_alt(F(1, 239), 10)
    pi_upper = 16 * atan_alt(F(1, 5), 10) - 4 * atan_alt(F(1, 239), 11)
    assert pi_lower < pi_upper

    # Positive Taylor partial sums are strict lower bounds for exp(1), exp(4).
    e_lower = sum((F(1, factorial(k)) for k in range(21)), F(0))
    e4_lower = sum((F(4) ** k / factorial(k) for k in range(21)), F(0))

    # Check the two directed inequalities used by the source package.
    assert sqrt_2pi_upper**2 > 2 * pi_upper
    assert (2 * pi_lower) ** 5 > F("98.9577") ** 2

    I4_upper = F(1, 16) + F(3, 16) / e4_lower
    C_U = (
        2 * pi_upper * sqrt_2pi_upper / a
        * (1 + (U + nu) * T) ** 2
    )
    D_cube = (
        12 * (F(2) / a) ** 3
        * (2 * pi_upper / a) ** 2
        * I4_upper**2 * C_U / (3 * e_lower)
    )
    D = ceil_cuberoot(D_cube)
    assert (D - 1) ** 3 < D_cube <= D**3
    assert D == 1_094_108_326
    assert D - 1_094_108_220 == 106

    return {
        "pi_lower": pi_lower,
        "pi_upper": pi_upper,
        "e_lower": e_lower,
        "e4_lower": e4_lower,
        "I4_upper": I4_upper,
        "C_U": C_U,
        "D_cube": D_cube,
        "D_ax": D,
        "previous_claim": 1_094_108_220,
        "difference": D - 1_094_108_220,
    }


if __name__ == "__main__":
    result = audit()
    print("PASS: directed rational inputs and adjacent cube inequalities")
    for key, value in result.items():
        print(f"{key}={value}")
    print("SCOPE: scalar coefficient audit only; source manifest and PDE chain not validated")
