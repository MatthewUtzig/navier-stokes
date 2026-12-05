#!/usr/bin/env python3
"""Exact-rational checks for the iterated-log critical enstrophy endpoint."""
from fractions import Fraction as F


def critical_power(dimension: int) -> F:
    if dimension < 2:
        raise ValueError("dimension must be at least two")
    return F(dimension - 2, 2)


def enstrophy_power(dimension: int, alpha: F) -> F:
    return F(dimension - 1) - 2 * alpha - 2


def leading_cutoff_power(dimension: int, alpha: F) -> F:
    return F(dimension) - 2 * alpha - 2


def nonlinear_cutoff_power(dimension: int, alpha: F) -> F:
    return F(dimension) - 3 * alpha - 3


def iterated_log_integrable(beta: F, gamma: F) -> bool:
    """Convergence of ∫dr/[r(log r)^(2β)(loglog r)^(2γ)]."""
    return beta > F(1, 2) or (beta == F(1, 2) and gamma > F(1, 2))


def main() -> None:
    for d in range(2, 10):
        alpha = critical_power(d)
        assert enstrophy_power(d, alpha) == -1
        assert leading_cutoff_power(d, alpha) == 0
        assert nonlinear_cutoff_power(d, alpha) == -F(d, 2)

    assert iterated_log_integrable(F(3, 4), F(0))
    assert iterated_log_integrable(F(1, 2), F(3, 4))
    assert iterated_log_integrable(F(1, 2), F(1))
    assert not iterated_log_integrable(F(1, 2), F(1, 2))
    assert not iterated_log_integrable(F(1, 2), F(0))
    assert not iterated_log_integrable(F(1, 4), F(100))
    assert not iterated_log_integrable(F(0), F(100))
    assert not iterated_log_integrable(F(0), F(0))

    # For beta=1/2 and gamma>1/2, the tail is
    # (log(log R))^(1-2 gamma)/(2 gamma - 1).
    for gamma in (F(3, 4), F(1), F(5, 4)):
        assert 1 - 2 * gamma < 0
    assert 1 - 2 * F(1, 2) == 0

    print("PASS: iterated-log endpoint threshold and cutoff exponents")


if __name__ == "__main__":
    main()
