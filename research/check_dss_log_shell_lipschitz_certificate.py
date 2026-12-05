#!/usr/bin/env python3
"""Exact-rational checks for the quantitative DSS log-shell L3 certificate.

The analytic proof uses 1-cos(sigma) >= sigma^2/2-sigma^4/24
>= 11 sigma^2/24 > sigma^2/3 for 0 < sigma <= 1.
This checker verifies the rational certificate inequalities and the
closed-form per-shell constant; it does not verify PDE profile inputs.
"""
from fractions import Fraction as F


def validate(a0: F, M: F, lam: F, delta: F, sigma: F) -> F:
    assert a0 > 0 and M >= 0 and lam > 0
    assert delta > 0 and 2 * delta < lam
    assert 0 < sigma <= 1
    if M:
        assert delta * delta + sigma * sigma <= a0 * a0 / (4 * M * M)
    # Taylor lower bound for spherical-cap area:
    # 2*pi*(1-cos sigma) >= 2*pi*sigma^2/3.
    cap_area_factor = F(2, 3) * sigma * sigma
    assert cap_area_factor > 0
    per_shell_without_pi = (a0 / 4) ** 3 * (2 * delta) * cap_area_factor
    assert per_shell_without_pi == a0**3 * delta * sigma**2 / 48
    return per_shell_without_pi


def main() -> None:
    cases = [
        (F(2), F(3), F(2), F(1, 8), F(1, 10)),
        (F(1), F(0), F(1), F(1, 5), F(1, 4)),
        (F(7, 3), F(5, 2), F(3), F(1, 6), F(1, 7)),
    ]
    for case in cases:
        value = validate(*case)
        assert value > 0
    # The certificate must fail closed on a patch too wide for the Lipschitz
    # bound, an overlapping shell, or an angular radius outside the cap lemma.
    for bad in [
        (F(1), F(10), F(1), F(1, 4), F(1, 4)),
        (F(1), F(0), F(1), F(3, 5), F(1, 2)),
        (F(1), F(0), F(2), F(1, 4), F(2)),
    ]:
        try:
            validate(*bad)
        except AssertionError:
            pass
        else:
            raise AssertionError(f"invalid certificate accepted: {bad}")
    print("PASS: rational Lipschitz-patch and shell-separation gates")
    print("PASS: exact per-shell lower bound pi*a0^3*delta*sigma^2/48")
    print("PASS: invalid certificates fail closed")


if __name__ == "__main__":
    main()
