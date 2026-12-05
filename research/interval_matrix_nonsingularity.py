"""Exact-rational sufficient test for nonsingularity of an interval matrix."""
from fractions import Fraction
from typing import Sequence

Interval = tuple[Fraction, Fraction]
Matrix = tuple[tuple[Interval, ...], ...]


def _q(value: object) -> Fraction:
    if isinstance(value, bool) or isinstance(value, float):
        raise TypeError("exact integers, Fractions, or rational strings required")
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
            raise ValueError("interval entry needs two endpoints")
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
            if r != col:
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


def certify_nonsingular(matrix: Sequence[Sequence[object]],
                        weights: Sequence[object] | None = None) -> dict:
    """Exact weighted-Neumann certificate; q is the induced weighted norm bound."""
    a = normalize(matrix)
    n = len(a)
    w = tuple(Fraction(1) for _ in range(n)) if weights is None else tuple(_q(x) for x in weights)
    if len(w) != n:
        raise ValueError("weights must have exactly one entry per matrix dimension")
    if any(x <= 0 for x in w):
        raise ValueError("weights must be strictly positive")
    midpoint = tuple(tuple((lo + hi) / 2 for lo, hi in row) for row in a)
    r = _inverse(midpoint)
    if r is None:
        return {"status": "inconclusive", "q": None, "norm": "weighted_infinity",
                "weights": w, "preconditioner": None,
                "reason": "midpoint matrix is singular; interval box not certified"}
    residual = []
    for i in range(n):
        row = []
        for j in range(n):
            product = (Fraction(0), Fraction(0))
            for k in range(n):
                product = _add(product, _scale(r[i][k], a[k][j]))
            row.append(_one_minus(product, int(i == j)))
        residual.append(tuple(row))
    q_w = max(sum(w[j] * _abs_bound(residual[i][j]) for j in range(n)) / w[i]
              for i in range(n))
    return {"status": "certified" if q_w < 1 else "inconclusive",
            "q": q_w, "norm": "weighted_infinity", "weights": w,
            "preconditioner": r, "residual": tuple(residual),
            "reason": "weighted Neumann bound is strictly below one" if q_w < 1
                      else "weighted Neumann bound is not below one"}
