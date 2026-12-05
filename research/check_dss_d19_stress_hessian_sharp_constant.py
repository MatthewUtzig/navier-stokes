"""Exact-rational audit of the D19 resonant pressure Hessian envelope.

For H(x,y,z) = z (x + i y)^38, this checks the exact maximization of
its Cartesian Hessian Frobenius norm on S^2 and the resulting improved
constant used in the D19 stress-multipole truncation bounds.
"""
from fractions import Fraction


A = 1406**2
B = 38**2
T_STAR = Fraction(1, 38)


def _rational(value, name="value"):
    if isinstance(value, bool) or not isinstance(value, (int, Fraction)):
        raise ValueError(f"{name} must be an exact integer or Fraction")
    return Fraction(value)


def frobenius_factor(t):
    """Return one quarter of ||D^2 H||_F^2 as an exact function of t=z^2."""
    t = _rational(t, "t")
    if not 0 <= t <= 1:
        raise ValueError("t must lie in [0, 1]")
    return (1 - t) ** 36 * (B + (A - B) * t)


def derivative_direct(t):
    """Exact derivative of frobenius_factor, before factorization."""
    t = _rational(t, "t")
    if not 0 <= t <= 1:
        raise ValueError("t must lie in [0, 1]")
    return (1 - t) ** 35 * (
        (A - B) * (1 - t) - 36 * (B + (A - B) * t)
    )


def derivative_factored(t):
    """Exact derivative using the unique critical point t=1/38."""
    t = _rational(t, "t")
    if not 0 <= t <= 1:
        raise ValueError("t must lie in [0, 1]")
    return (1 - t) ** 35 * 37 * (A - B) * (T_STAR - t)


def maximum_factor():
    """Exact maximum of ||D^2 H||_F^2 / 4 on S^2."""
    return Fraction(37 * 38**2) * Fraction(37, 38) ** 36


def maximum_hessian_norm_squared():
    return 4 * maximum_factor()


def previous_bound_squared():
    """Square of the previous safe bound 76*sqrt(1370)."""
    return Fraction(76**2 * 1370)


def verify():
    assert A == 37**2 * B
    assert A - 37 * B == Fraction(37 * (A - B), 38)
    assert maximum_factor() == Fraction(37**37, 38**34)

    # Exact algebraic derivative identity and monotonicity checks.
    grid = [Fraction(k, 1000) for k in range(1001)]
    grid.extend((T_STAR, Fraction(0), Fraction(1)))
    for t in grid:
        assert derivative_direct(t) == derivative_factored(t)
        value = frobenius_factor(t)
        assert value <= maximum_factor()
        derivative = derivative_factored(t)
        if t < T_STAR:
            assert derivative > 0
        elif t == T_STAR or t == 1:
            assert derivative == 0
        else:
            assert derivative < 0

    sharp_sq = maximum_hessian_norm_squared()
    old_sq = previous_bound_squared()
    assert sharp_sq == Fraction(4 * 37**37, 38**34)
    assert sharp_sq < 287**2
    # The old/new constant ratio is strictly greater than 9.8.
    assert old_sq > Fraction(9604, 100) * sharp_sq

    return {
        "critical_point": str(T_STAR),
        "sharp_constant_squared": str(sharp_sq),
        "sharp_constant_upper_integer": 287,
        "previous_constant_squared": str(old_sq),
        "improvement_factor_lower_bound": "49/5",
        "exact_grid_points_checked": len(grid),
    }


if __name__ == "__main__":
    print(verify())
