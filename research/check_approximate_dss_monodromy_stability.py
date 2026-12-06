#!/usr/bin/env python3
"""Exact-rational checks for approximate-DSS monodromy stability."""
from fractions import Fraction as F


def drift(alpha: F) -> F:
    return (F(1) - alpha) / 2


def residual_gain(alpha: F) -> F:
    lam = drift(alpha)
    if lam == 0:
        raise ValueError("alpha=1 is the critical, non-coercive case")
    return F(1) / abs(lam)


def closure_gain_upper(alpha: F, period: F) -> F:
    lam = drift(alpha)
    if lam == 0 or period <= 0:
        raise ValueError("requires alpha != 1 and period > 0")
    x = abs(lam) * period
    return F(1) + F(1) / x if lam > 0 else F(1) / x


def unitary_resolvent_denominator_sq(a: F, real_part: F) -> F:
    return F(1) + a * a - 2 * a * real_part


def dot3(a: tuple[int, int, int], b: tuple[int, int, int]) -> int:
    return sum(x * y for x, y in zip(a, b))


def cross3(a: tuple[int, int, int], b: tuple[int, int, int]) -> tuple[int, int, int]:
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def curl_symbol_gap(xi: tuple[int, int, int], v: tuple[int, int, int]) -> int:
    """Exact Plancherel-symbol identity for |xi x v|^2."""
    return (
        dot3(xi, xi) * dot3(v, v)
        - dot3(cross3(xi, v), cross3(xi, v))
        - dot3(xi, v) ** 2
    )


def velocity_error_budget(
    alpha: F, period: F, residual_l2: F, closure_l2: F
) -> F:
    """H^-1 vorticity bound from L2 velocity-level residual/closure data."""
    if residual_l2 < 0 or closure_l2 < 0:
        raise ValueError("error norms must be nonnegative")
    return (
        residual_gain(alpha) * residual_l2
        + closure_gain_upper(alpha, period) * closure_l2
    )


def main() -> None:
    # Exact residual gain 1/|lambda| = 2/|1-alpha|.
    assert residual_gain(F(1, 2)) == 4
    assert residual_gain(F(3, 2)) == 4
    assert residual_gain(F(2)) == 2
    assert residual_gain(F(3)) == 1
    assert residual_gain(F(101, 100)) == 200

    # Elementary exponential bounds for the closure-defect amplification.
    assert closure_gain_upper(F(1, 2), F(1)) == 5
    assert closure_gain_upper(F(3, 2), F(1)) == 4
    assert closure_gain_upper(F(3), F(1)) == 1
    assert closure_gain_upper(F(99, 100), F(1)) == 201
    assert closure_gain_upper(F(101, 100), F(1)) == 200
    assert closure_gain_upper(F(3, 2), F(2)) == 2

    # The unitary resolvent lower bound |z-a| >= |1-a| for |z|=1.
    for a in (F(1, 4), F(1, 2), F(2), F(4)):
        for real_part in (F(-1), F(0), F(3, 5), F(1)):
            assert unitary_resolvent_denominator_sq(a, real_part) >= (F(1) - a) ** 2

    # Exact Fourier-symbol identity |xi x v|^2 + |xi . v|^2
    # = |xi|^2 |v|^2, which gives ||curl e||_{H^-1} <= ||e||_2.
    vectors = [
        (x, y, z)
        for x in range(-2, 3)
        for y in range(-2, 3)
        for z in range(-2, 3)
    ]
    for xi in vectors:
        for v in vectors:
            assert curl_symbol_gap(xi, v) == 0

    # Example velocity-level tolerance budget:
    # alpha=3/2, S=1, residual L2=0.01, closure-mismatch L2=0.001.
    upper_budget = velocity_error_budget(
        F(3, 2), F(1), F(1, 100), F(1, 1000)
    )
    assert upper_budget == F(44, 1000)

    try:
        residual_gain(F(1))
    except ValueError:
        pass
    else:
        raise AssertionError("alpha=1 must remain a separate critical branch")

    try:
        closure_gain_upper(F(1), F(1))
    except ValueError:
        pass
    else:
        raise AssertionError("alpha=1 must not receive a false closure bound")

    print("PASS: exact residual gain and critical alpha=1 exception")
    print("PASS: rational upper bounds for both signs of the DSS closure gap")
    print("PASS: unitary monodromy resolvent bound")
    print("PASS: L2 velocity errors control H^-1 curl with unit constant")
    print("PASS: combined residual/closure tolerance budget")


if __name__ == "__main__":
    main()
