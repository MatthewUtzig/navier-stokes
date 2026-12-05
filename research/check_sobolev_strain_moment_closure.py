#!/usr/bin/env python3
"""Exact-rational checks for DSS principal-strain/Sobolev inequalities."""
from fractions import Fraction as F
from itertools import product


def average(values: list[F]) -> F:
    return sum(values, F(0)) / len(values)


def tracefree_lambda_square_bound(eigenvalues: tuple[F, F, F]) -> bool:
    if sum(eigenvalues, F(0)) != 0:
        raise ValueError("eigenvalues must be trace-free")
    lam = max(eigenvalues)
    norm_sq = sum((x * x for x in eigenvalues), F(0))
    return max(lam, F(0)) ** 2 <= F(2, 3) * norm_sq


def symmetric_skew_product_bound(s: F, k: F) -> bool:
    if s < 0 or k < 0:
        raise ValueError("squared norms must be nonnegative")
    return F(4, 3) * s * k <= F(1, 3) * (s + k) ** 2


def check_tracefree_spectra() -> int:
    count = 0
    for a, b, c in product(range(-12, 13), repeat=3):
        if a + b + c == 0:
            assert tracefree_lambda_square_bound((F(a), F(b), F(c)))
            count += 1
    assert count > 100
    for lam in (F(1, 7), F(1, 2), F(1), F(5, 3), F(7, 4)):
        assert tracefree_lambda_square_bound((lam, -lam / 2, -lam / 2))
    return count


def check_symmetric_skew_grid() -> None:
    values = [F(i, 7) for i in range(0, 29)]
    for s, k in product(values, repeat=2):
        assert symmetric_skew_product_bound(s, k)
    assert F(4, 3) == F(1, 3) * 4


def check_l4_interpolation() -> None:
    a, b = F(1, 4), F(3, 4)
    assert a + b == 1
    assert a / 2 + b / 6 == F(1, 4)


def check_period_cauchy() -> None:
    samples = [
        ([F(1), F(2), F(3), F(5)], [F(2), F(1), F(4), F(3)]),
        ([F(1, 2), F(3, 2), F(5, 2)], [F(4), F(2), F(1)]),
        ([F(3), F(3), F(1), F(2)], [F(1), F(5), F(2), F(4)]),
    ]
    for xs, ys in samples:
        x2 = average([x * x for x in xs])
        y2 = average([y * y for y in ys])
        y6 = average([y ** 6 for y in ys])
        ystar = max(ys)
        xy3 = average([x * y ** 3 for x, y in zip(xs, ys)])
        assert xy3 ** 2 <= x2 * y6
        assert y6 <= ystar ** 4 * y2
        assert xy3 ** 2 <= x2 * ystar ** 4 * y2


def check_cutoff_optimization() -> None:
    for nu, a, b in product(
        (F(1, 3), F(1), F(5, 2)),
        (F(1, 2), F(3, 2), F(7, 3)),
        (F(2, 3), F(4), F(9, 2)),
    ):
        delta_star = nu * a / b
        target = nu ** 2 * a ** 2 / b
        assert 2 * nu * a * delta_star - b * delta_star ** 2 == target
        for delta in (F(0), delta_star / 2, delta_star, 2 * delta_star):
            gap = target - (2 * nu * a * delta - b * delta ** 2)
            assert gap == b * (delta - delta_star) ** 2
            assert gap >= 0


def check_scalar_minimization() -> None:
    xs = (F(1, 10), F(1, 2), F(1), F(2), F(10), F(17, 3))
    for x in xs:
        assert (x + 3) ** 4 >= 256 * x
    assert (F(1) + 3) ** 4 == 256 * F(1)


def check_constant_simplification() -> None:
    # C_S^3 = 4/(3 sqrt(3) pi^2); hence C_S^3/3 has
    # squared rational coefficient 16/243 after removing pi^2.
    assert F(4, 9) ** 2 / 3 == F(16, 243)
    # (3/C_S^3) * (2 sqrt(3)/9) = (3/2) pi^2.
    assert F(9, 4) * F(2, 9) * 3 == F(3, 2)


def main() -> None:
    count = check_tracefree_spectra()
    check_symmetric_skew_grid()
    check_l4_interpolation()
    check_period_cauchy()
    check_cutoff_optimization()
    check_scalar_minimization()
    check_constant_simplification()
    print(f"PASS: {count} exact trace-free spectra, rational matrix/time bounds,")
    print("      cutoff optimization, Sobolev constants, and scalar minimum.")


if __name__ == "__main__":
    main()
