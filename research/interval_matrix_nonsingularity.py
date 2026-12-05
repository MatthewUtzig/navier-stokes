"""Exact-rational sufficient test for nonsingularity of an interval matrix.

Given a square interval matrix A, form its exact rational midpoint A0 and
R = A0^{-1}. If ||I - R A||_infinity < 1 for the full interval enclosure,
then every point matrix represented by A is nonsingular (Neumann series).
A failed test is inconclusive, never a proof of singularity.
"""
from fractions import Fraction
from typing import Sequence

Interval = tuple[Fraction, Fraction]
Matrix = tuple[tuple[Interval, ...], ...]


def _q(value: object) -> Fraction:
    if isinstance(value, bool) or isinstance(value, float):
        raise TypeError("use exact integers, Fractions, or rational strings; floats are forbidden")
    if isinstance(value, Fraction):
        return value
    if isinstance(value, int):
        return Fraction(value)
    if isinstance(value, str):
        return Fraction(value)
    raise TypeError(f"unsupported exact scalar: {type(value).__name__}")


def _entry(value: object) -> Interval:
    if isinstance(value, (tuple, list)):
        if len(value) != 2:
            raise ValueError("an interval entry must have exactly two endpoints")
        lo, hi = _q(value[0]), _q(value[1])
    else:
        lo = hi = _q(value)
    if lo > hi:
        raise ValueError("interval lower endpoint exceeds upper endpoint")
    return lo, hi


def normalize(matrix: Sequence[Sequence[object]]) -> Matrix:
    n = len(matrix)
    if n == 0 or any(len(row) != n for row in matrix):
        raise ValueError("matrix must be nonempty and square")
    return tuple(tuple(_entry(x) for x in row) for row in matrix)


def _inverse(a: tuple[tuple[Fraction, ...], ...]):
    n = len(a)
    aug = [list(a[i]) + [Fraction(i == j) for j in range(n)] for i in range(n)]
    for col in range(n):
        pivot = next((r for r in range(col, n) if aug[r][col] != 0), None)
        if pivot is None:
            return None
        aug[col], aug[pivot] = aug[pivot], aug[col]
        scale = aug[col][col]
        aug[col] = [x / scale for x in aug[col]]
        for r in range(n):
            if r == col:
                continue
            factor = aug[r][col]
            if factor:
                aug[r] = [x - factor * y for x, y in zip(aug[r], aug[col])]
    return tuple(tuple(row[n:]) for row in aug)


def _scale(c: Fraction, x: Interval) -> Interval:
    lo, hi = x
    return (c * lo, c * hi) if c >= 0 else (c * hi, c * lo)


def _add(x: Interval, y: Interval) -> Interval:
    return x[0] + y[0], x[1] + y[1]


def _one_minus(x: Interval, one: int) -> Interval:
    return Fraction(one) - x[1], Fraction(one) - x[0]


def _abs_bound(x: Interval) -> Fraction:
    return max(abs(x[0]), abs(x[1]))


def certify_nonsingular(matrix: Sequence[Sequence[object]]) -> dict:
    """Return a sound sufficient nonsingularity certificate for an interval box.

    certified is true only if an exact rational Neumann-series bound is < 1.
    inconclusive means the supplied enclosure/preconditioner did not certify
    nonsingularity; it does not mean that the represented matrix is singular.
    """
    a = normalize(matrix)
    n = len(a)
    midpoint = tuple(
        tuple((lo + hi) / 2 for lo, hi in row) for row in a
    )
    r = _inverse(midpoint)
    if r is None:
        return {
            "status": "inconclusive",
            "q": None,
            "preconditioner": None,
            "reason": "midpoint matrix is singular; interval box not certified",
        }

    residual = []
    for i in range(n):
        row = []
        for j in range(n):
            product = (Fraction(0), Fraction(0))
            for k in range(n):
                product = _add(product, _scale(r[i][k], a[k][j]))
            row.append(_one_minus(product, int(i == j)))
        residual.append(tuple(row))

    q = max(sum(_abs_bound(x) for x in row) for row in residual)
    return {
        "status": "certified" if q < 1 else "inconclusive",
        "q": q,
        "norm": "weighted_infinity",
        "weights": w,
        "preconditioner": r,
        "residual": tuple(residual),
        "reason": "Neumann-series bound is strictly below one" if q < 1
                  else "Neumann-series bound is not below one",
    }
