#!/usr/bin/env python3
"""Exact-rational inversion of the sharp first-order gradient-cap envelope."""
from fractions import Fraction as F

from check_rational_interval_gradient_cap_root import (
    certified_root_bracket,
    sqrt_fraction_bounds,
)


def envelope_interval(x: F, bits: int = 256) -> tuple[F, F]:
    """Enclose G(x)=16(a+3x)/(a+9x)^3, a=4*sqrt(3)."""
    sqrt3_lo, sqrt3_hi = sqrt_fraction_bounds(F(3), bits)
    a_lo, a_hi = 4 * sqrt3_lo, 4 * sqrt3_hi

    def value(a: F) -> F:
        return 16 * (a + 3 * x) / (a + 9 * x) ** 3

    # G is decreasing in a>0.
    return value(a_hi), value(a_lo)


def envelope_root_bracket(
    rho: F,
    tolerance: F = F(1, 10**24),
    bits: int = 256,
) -> tuple[F, F]:
    """Bracket the unique x>0 with G(x)=rho using rational intervals."""
    if not (0 < rho < F(1, 3)) or tolerance <= 0 or bits < 1:
        raise ValueError("require 0<rho<1/3, positive tolerance and precision")

    lo, hi = F(0), F(1)
    while envelope_interval(hi, bits)[1] >= rho:
        hi *= 2

    for _ in range(512):
        if hi - lo <= tolerance:
            return lo, hi
        mid = (lo + hi) / 2
        separated = False
        current_bits = bits
        for _ in range(5):
            lower, upper = envelope_interval(mid, current_bits)
            if lower > rho:
                lo = mid
                separated = True
                break
            if upper < rho:
                hi = mid
                separated = True
                break
            current_bits *= 2
        if not separated:
            raise ArithmeticError("envelope midpoint unresolved; increase bits")

    raise ArithmeticError("envelope bisection limit reached")


def main() -> None:
    c = F(1, 4)
    epsilons = (F(1, 100), F(1, 1000), F(1, 10000), F(1, 100000))
    previous_ratio_lower = None

    for epsilon in epsilons:
        rho = F(1, 3) - epsilon
        x_lo, x_hi = envelope_root_bracket(rho)
        assert 0 < x_lo < x_hi

        # Since the true alpha(x) is bounded above by G(x), its root x
        # cannot exceed x_G. Therefore c^2/x_G^2 is a lower bound for Q_min.
        q_envelope_lower = c * c / (x_hi * x_hi)
        q_exact = certified_root_bracket(
            c, rho, tolerance=F(1, 10**18), bits=256
        )
        assert q_exact is not None
        q_exact_lo, q_exact_hi = q_exact
        assert q_envelope_lower <= q_exact_lo

        # Lower bound on the ratio Q_envelope/Q_min.
        ratio_lower = q_envelope_lower / q_exact_hi
        if previous_ratio_lower is not None:
            assert previous_ratio_lower < ratio_lower
        previous_ratio_lower = ratio_lower

    assert previous_ratio_lower is not None
    assert previous_ratio_lower > F(999, 1000)

    print("PASS: monotone rational brackets for the envelope root")
    print("PASS: envelope-derived Q_min lower bounds lie below exact brackets")
    print("PASS: envelope lower bound is asymptotically sharp to better than 0.1%")


if __name__ == "__main__":
    main()
