#!/usr/bin/env python3
"""Exact-rational constant checks for the trace-to-Lorentz shell theorem."""
from fractions import Fraction as F


def ceil_cube_root_bound(x: F) -> int:
    n = 1
    while F(n**3) < x:
        n += 1
    return n


def check(L: F, P: F, Cw: F) -> None:
    assert L > 0 and P > 0 and Cw > 0
    # pi < 22/7, so this rational choice guarantees lambda^3 >=
    # 32*pi*P*Cw^2/L and therefore V_k/V_{k-1} >= 2.
    threshold = F(704, 7) * P * Cw**2 / L
    lam = ceil_cube_root_bound(threshold)
    assert lam > 1
    assert F(lam**3) >= threshold

    # Conservative rational a^2 <= L/(16*pi*P), again using pi < 22/7.
    a2 = F(7, 352) * L / P
    assert 4 * F(22, 7) * P * a2 <= L / 4

    # Lower shell volume / upper preceding-shell volume.
    ratio_lower = L * F(lam**3) / (16 * F(22, 7) * P * Cw**2)
    assert ratio_lower >= 2

    # A_k^3 V_k >= a^3 L(1-lambda^-3)/(12 Cw^2).
    c_over_a3 = L * (1 - F(1, lam**3)) / (12 * Cw**2)
    assert c_over_a3 > 0

    # The resulting scale-neutral shell bound is positive for all q.
    for q in (3, 6, 9, 12):
        assert c_over_a3**q > 0


def main() -> None:
    cases = [
        (F(1, 2), F(1), F(2)),
        (F(3, 7), F(5, 2), F(4, 3)),
        (F(11, 5), F(2, 3), F(7, 4)),
        (F(7, 11), F(7, 3), F(5, 2)),
        (F(13, 9), F(11, 4), F(3, 5)),
    ]
    for case in cases:
        check(*case)
    print(f"PASS: {len(cases)} exact-rational trace-to-Lorentz shell certificates")
    print("PASS: shell-volume ratio >= 2 and positive scale-neutral amplitude-volume bound")


if __name__ == "__main__":
    main()
