#!/usr/bin/env python3
"""Exact-rational checks for mode-resolved DSS monodromy estimates."""
from fractions import Fraction as F


COS_2PI_OVER_M = {
    2: F(-1),
    3: F(-1, 2),
    4: F(0),
    6: F(1, 2),
}


def gap_squared(order: int, a: F) -> F:
    """Exact squared gap for rational-cosine orders m in {2,3,4,6}."""
    if order < 2 or a <= 0:
        raise ValueError
    c = COS_2PI_OVER_M[order]
    return F(1) + a * a - 2 * a * c


def critical_gap_squared(order: int) -> F:
    return gap_squared(order, F(1))


def main() -> None:
    # At a=1, finite-order gaps are 2 sin(pi/m).
    expected = {2: F(4), 3: F(3), 4: F(2), 6: F(1)}
    for order, value in expected.items():
        assert critical_gap_squared(order) == value

    # Removing the invariant root strictly improves the gap for every a>0.
    for order in COS_2PI_OVER_M:
        c = COS_2PI_OVER_M[order]
        for a in (F(1, 4), F(1), F(2), F(4)):
            gap2 = gap_squared(order, a)
            crude2 = (F(1) - a) ** 2
            assert gap2 - crude2 == 2 * a * (F(1) - c)
            assert gap2 > crude2

    # Critical alpha=1 non-invariant error budget, order-four closure.
    # S=3, G=1/10, D=1/20, gamma^2=2:
    numerator = F(3) * F(1, 10) + F(1, 20)
    squared_bound = numerator * numerator / critical_gap_squared(4)
    assert numerator == F(7, 20)
    assert squared_bound == F(49, 800)

    # Exact closure and zero residual leave only the invariant component.
    assert F(0) / critical_gap_squared(4) == 0

    # The invariant component is genuinely degenerate at alpha=1:
    # its crude monodromy denominator |1-a| vanishes.
    try:
        F(1) / abs(F(1) - F(1))
    except ZeroDivisionError:
        pass
    else:
        raise AssertionError("the invariant alpha=1 component must remain unbounded")

    print("PASS: finite-order critical spectral gaps")
    print("PASS: non-invariant resolvent improves the crude |1-a| gap")
    print("PASS: critical alpha=1 non-invariant residual/closure budget")
    print("PASS: invariant critical component remains separate")


if __name__ == "__main__":
    main()
