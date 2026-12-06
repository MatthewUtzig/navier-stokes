#!/usr/bin/env python3
"""Exact-rational exponent checks for the anisotropic Hölder trace lemma.

This checks algebraic powers and endpoint exponents only. The spherical-cap
measure estimate and the interpolation proof are analytic, not numerical.
"""
from fractions import Fraction as F
import json


CASES = [
    (F(1), F(1)),
    (F(1, 2), F(1)),
    (F(1, 5), F(1)),
    (F(1, 3), F(1, 2)),
    (F(1, 8), F(1, 4)),
    (F(1, 10), F(1, 3)),
    (F(2, 3), F(1, 7)),
]


def check_case(alpha: F, beta: F) -> dict[str, str]:
    assert 0 < alpha <= 1
    assert 0 < beta <= 1

    m0 = min(alpha, beta)
    dimension = F(2) + 1 / alpha + 2 / beta

    # From c0 = 4^(-1/m0), the two modulus losses satisfy
    # c0^alpha <= 1/4 and c0^beta <= 1/4 because alpha/m0,beta/m0 >= 1.
    assert alpha / m0 >= 1
    assert beta / m0 >= 1

    h_exponent = 1 / (alpha * dimension)
    l_exponent = 2 / (beta * dimension)
    q_exponent = 2 / dimension

    # Exact homogeneity of the rearranged interpolation inequality.
    assert h_exponent + l_exponent + q_exponent == 1
    assert alpha * h_exponent == 1 / dimension
    assert beta * l_exponent == 2 / dimension
    assert q_exponent == 2 / dimension

    # The profile trace gain delta = 2/D makes the radial L^3
    # integrand r^2 * r^(-3-3 delta) = r^(-1-3 delta) integrable.
    delta = q_exponent
    tail_gain = 3 * delta
    assert delta > 0
    assert tail_gain > 0
    assert -1 - tail_gain < -1

    return {
        "alpha": str(alpha),
        "beta": str(beta),
        "D": str(dimension),
        "delta": str(delta),
        "H_exponent": str(h_exponent),
        "L_exponent": str(l_exponent),
        "Q_exponent": str(q_exponent),
        "tail_integral_gain": str(tail_gain),
        "homogeneity": "PASS",
        "cap_constant_exponents": "PASS",
        "L3_tail_integrability": "PASS",
    }


def main() -> None:
    rows = [check_case(alpha, beta) for alpha, beta in CASES]
    print(json.dumps({
        "status": "PASS",
        "cases": len(rows),
        "explicit_constant": "pi/8 * 4^(-3/min(alpha,beta))",
        "checks": [
            "exact rational interpolation homogeneity",
            "exact rational Hölder constant exponent ordering",
            "positive radial L3 tail-integrability gain",
        ],
        "scope": (
            "algebraic exponent regression only; analytic cap estimate, "
            "profile hypotheses, and Navier-Stokes blow-up are not certified"
        ),
        "rows": rows,
    }, indent=2))


if __name__ == "__main__":
    main()
