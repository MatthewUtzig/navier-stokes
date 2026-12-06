"""Exact-rational reference semantics for outward-rounded interval arithmetic.

This is an independent, sound endpoint-interval model. It is not a bit-for-bit
implementation of Arb's midpoint-radius rounding algorithm. It is intended to
audit enclosure claims and to serve as a reference oracle for certificate
verifiers. All arithmetic before rounding is exact over fractions.
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from math import isqrt
from typing import Sequence


def _floor_fraction(x: Fraction) -> int:
    return x.numerator // x.denominator


def _ceil_fraction(x: Fraction) -> int:
    return -((-x.numerator) // x.denominator)


def _nearest_even_integer(x: Fraction) -> int:
    sign = -1 if x < 0 else 1
    n = abs(x.numerator)
    d = x.denominator
    q, r = divmod(n, d)
    twice = 2 * r
    if twice > d or (twice == d and (q & 1)):
        q += 1
    return sign * q


def _pow2(exponent: int) -> Fraction:
    if exponent >= 0:
        return Fraction(1 << exponent, 1)
    return Fraction(1, 1 << (-exponent))


def _floor_log2_positive(x: Fraction) -> int:
    if x <= 0:
        raise ValueError("log2 requires a positive rational")
    n, d = x.numerator, x.denominator
    e = n.bit_length() - d.bit_length()
    if e >= 0:
        if n < (d << e):
            e -= 1
    elif (n << (-e)) < d:
        e -= 1
    return e


def _is_power_of_two(n: int) -> bool:
    return n > 0 and (n & (n - 1)) == 0


def is_dyadic(x: Fraction) -> bool:
    return _is_power_of_two(Fraction(x).denominator)


def _dyadic_mantissa_bits(x: Fraction) -> int:
    x = Fraction(x)
    if x == 0:
        return 0
    if not is_dyadic(x):
        raise ValueError("not dyadic")
    n = abs(x.numerator)
    while (n & 1) == 0:
        n >>= 1
    return n.bit_length()


@dataclass(frozen=True)
class DyadicContext:
    """Unbounded-exponent, p-significant-bit, outward dyadic rounding context."""

    precision: int

    def __post_init__(self) -> None:
        if self.precision < 2:
            raise ValueError("precision must be at least two bits")

    def quantum(self, x: Fraction) -> Fraction:
        x = abs(Fraction(x))
        if x == 0:
            return _pow2(1 - self.precision)
        exponent = _floor_log2_positive(x)
        return _pow2(exponent - self.precision + 1)

    def round_down(self, x: Fraction) -> Fraction:
        x = Fraction(x)
        if x == 0:
            return Fraction(0)
        q = self.quantum(x)
        return Fraction(_floor_fraction(x / q)) * q

    def round_up(self, x: Fraction) -> Fraction:
        x = Fraction(x)
        if x == 0:
            return Fraction(0)
        q = self.quantum(x)
        return Fraction(_ceil_fraction(x / q)) * q

    def round_nearest(self, x: Fraction) -> Fraction:
        x = Fraction(x)
        if x == 0:
            return Fraction(0)
        q = self.quantum(x)
        return Fraction(_nearest_even_integer(x / q)) * q

    def sqrt_down(self, x: Fraction) -> Fraction:
        x = Fraction(x)
        if x < 0:
            raise ValueError("sqrt of negative rational")
        if x == 0:
            return Fraction(0)
        root_exponent = _floor_log2_positive(x) // 2
        q = _pow2(root_exponent - self.precision + 1)
        scaled_square = x / (q * q)
        n = isqrt(_floor_fraction(scaled_square))
        return Fraction(n) * q

    def sqrt_up(self, x: Fraction) -> Fraction:
        x = Fraction(x)
        lower = self.sqrt_down(x)
        if lower * lower == x:
            return lower
        root_exponent = _floor_log2_positive(x) // 2
        q = _pow2(root_exponent - self.precision + 1)
        return lower + q

    def enclose(self, lo: Fraction, hi: Fraction) -> Interval:
        lo, hi = Fraction(lo), Fraction(hi)
        if lo > hi:
            raise ValueError("reversed exact interval")
        return Interval(self.round_down(lo), self.round_up(hi))


@dataclass(frozen=True)
class Interval:
    """Closed rational interval [lo, hi]. Endpoints are exact Fractions."""

    lo: Fraction
    hi: Fraction

    def __post_init__(self) -> None:
        lo, hi = Fraction(self.lo), Fraction(self.hi)
        if lo > hi:
            raise ValueError("interval lower endpoint exceeds upper endpoint")
        object.__setattr__(self, "lo", lo)
        object.__setattr__(self, "hi", hi)

    @classmethod
    def point(cls, value: Fraction | int) -> Interval:
        value = Fraction(value)
        return cls(value, value)

    @property
    def width(self) -> Fraction:
        return self.hi - self.lo

    @property
    def midpoint(self) -> Fraction:
        return (self.lo + self.hi) / 2

    @property
    def contains_zero(self) -> bool:
        return self.lo <= 0 <= self.hi

    def contains(self, value: Fraction | int) -> bool:
        value = Fraction(value)
        return self.lo <= value <= self.hi

    def contains_interval(self, other: Interval) -> bool:
        return self.lo <= other.lo and other.hi <= self.hi

    def subset_of(self, other: Interval) -> bool:
        return other.contains_interval(self)

    def intersect(self, other: Interval) -> Interval | None:
        lo, hi = max(self.lo, other.lo), min(self.hi, other.hi)
        return None if lo > hi else Interval(lo, hi)

    def hull(self, other: Interval) -> Interval:
        return Interval(min(self.lo, other.lo), max(self.hi, other.hi))

    @property
    def max_abs(self) -> Fraction:
        return max(abs(self.lo), abs(self.hi))

    def rounded(self, ctx: DyadicContext) -> Interval:
        return ctx.enclose(self.lo, self.hi)

    def neg(self, ctx: DyadicContext) -> Interval:
        return ctx.enclose(-self.hi, -self.lo)

    def add(self, other: Interval, ctx: DyadicContext) -> Interval:
        return ctx.enclose(self.lo + other.lo, self.hi + other.hi)

    def sub(self, other: Interval, ctx: DyadicContext) -> Interval:
        return ctx.enclose(self.lo - other.hi, self.hi - other.lo)

    def mul(self, other: Interval, ctx: DyadicContext) -> Interval:
        products = (
            self.lo * other.lo,
            self.lo * other.hi,
            self.hi * other.lo,
            self.hi * other.hi,
        )
        return ctx.enclose(min(products), max(products))

    def div(self, other: Interval, ctx: DyadicContext) -> Interval:
        if other.contains_zero:
            raise ZeroDivisionError("interval divisor contains zero")
        quotients = (
            self.lo / other.lo,
            self.lo / other.hi,
            self.hi / other.lo,
            self.hi / other.hi,
        )
        return ctx.enclose(min(quotients), max(quotients))

    def square(self, ctx: DyadicContext) -> Interval:
        upper = max(self.lo * self.lo, self.hi * self.hi)
        lower = Fraction(0) if self.contains_zero else min(
            self.lo * self.lo, self.hi * self.hi
        )
        return ctx.enclose(lower, upper)

    def abs(self, ctx: DyadicContext) -> Interval:
        upper = self.max_abs
        lower = Fraction(0) if self.contains_zero else min(abs(self.lo), abs(self.hi))
        return ctx.enclose(lower, upper)

    def sqrt(self, ctx: DyadicContext) -> Interval:
        if self.lo < 0:
            raise ValueError("interval sqrt requires nonnegative lower endpoint")
        return Interval(ctx.sqrt_down(self.lo), ctx.sqrt_up(self.hi))

    def to_dict(self) -> dict[str, dict[str, str]]:
        return {
            "lo": {"numerator": str(self.lo.numerator), "denominator": str(self.lo.denominator)},
            "hi": {"numerator": str(self.hi.numerator), "denominator": str(self.hi.denominator)},
        }

    @classmethod
    def from_dict(cls, data: dict[str, dict[str, str]]) -> Interval:
        lo = Fraction(int(data["lo"]["numerator"]), int(data["lo"]["denominator"]))
        hi = Fraction(int(data["hi"]["numerator"]), int(data["hi"]["denominator"]))
        return cls(lo, hi)


@dataclass(frozen=True)
class RationalBall:
    """Midpoint-radius enclosure with exact rational midpoint and nonnegative radius."""

    midpoint: Fraction
    radius: Fraction

    def __post_init__(self) -> None:
        midpoint, radius = Fraction(self.midpoint), Fraction(self.radius)
        if radius < 0:
            raise ValueError("ball radius must be nonnegative")
        object.__setattr__(self, "midpoint", midpoint)
        object.__setattr__(self, "radius", radius)

    @classmethod
    def from_interval(cls, interval: Interval, ctx: DyadicContext) -> RationalBall:
        midpoint = ctx.round_nearest(interval.midpoint)
        radius_exact = max(midpoint - interval.lo, interval.hi - midpoint)
        radius = ctx.round_up(radius_exact)
        return cls(midpoint, radius)

    @classmethod
    def point(cls, value: Fraction | int, ctx: DyadicContext) -> RationalBall:
        return cls.from_interval(Interval.point(value), ctx)

    def as_interval(self) -> Interval:
        return Interval(self.midpoint - self.radius, self.midpoint + self.radius)

    def contains_interval(self, interval: Interval) -> bool:
        return self.as_interval().contains_interval(interval)

    def add(self, other: RationalBall, ctx: DyadicContext) -> RationalBall:
        return RationalBall.from_interval(self.as_interval().add(other.as_interval(), ctx), ctx)

    def mul(self, other: RationalBall, ctx: DyadicContext) -> RationalBall:
        return RationalBall.from_interval(self.as_interval().mul(other.as_interval(), ctx), ctx)

    def to_dict(self) -> dict[str, dict[str, str]]:
        return {
            "midpoint": {
                "numerator": str(self.midpoint.numerator),
                "denominator": str(self.midpoint.denominator),
            },
            "radius": {
                "numerator": str(self.radius.numerator),
                "denominator": str(self.radius.denominator),
            },
        }

    @classmethod
    def from_dict(cls, data: dict[str, dict[str, str]]) -> RationalBall:
        midpoint = Fraction(
            int(data["midpoint"]["numerator"]),
            int(data["midpoint"]["denominator"]),
        )
        radius = Fraction(
            int(data["radius"]["numerator"]),
            int(data["radius"]["denominator"]),
        )
        return cls(midpoint, radius)


def interval_matrix_multiply(
    left: Sequence[Sequence[Interval]],
    right: Sequence[Sequence[Interval]],
    ctx: DyadicContext,
) -> list[list[Interval]]:
    if not left or not right or len(left[0]) != len(right):
        raise ValueError("incompatible or empty matrix dimensions")
    inner = len(right)
    cols = len(right[0])
    if any(len(row) != inner for row in left):
        raise ValueError("ragged left matrix")
    if any(len(row) != cols for row in right):
        raise ValueError("ragged right matrix")
    out: list[list[Interval]] = []
    for row in left:
        out_row = []
        for j in range(cols):
            total = Interval.point(0)
            for k in range(inner):
                total = total.add(row[k].mul(right[k][j], ctx), ctx)
            out_row.append(total)
        out.append(out_row)
    return out


@dataclass(frozen=True)
class SymmetricIntervalMatrix:
    """Symmetric interval matrix with shared off-diagonal variables.

    Only the upper triangle is stored. Each off-diagonal interval is a
    single variable used in both mirrored positions, so every represented
    matrix is symmetric.
    """

    upper_triangle: tuple[tuple[Interval, ...], ...]

    def __post_init__(self) -> None:
        rows = tuple(tuple(row) for row in self.upper_triangle)
        n = len(rows)
        if n == 0 or any(len(row) != n - i for i, row in enumerate(rows)):
            raise ValueError("upper triangle must have n-i entries in row i")
        if any(not isinstance(entry, Interval) for row in rows for entry in row):
            raise TypeError("all entries must be Interval instances")
        object.__setattr__(self, "upper_triangle", rows)

    @property
    def size(self) -> int:
        return len(self.upper_triangle)

    def entry(self, i: int, j: int) -> Interval:
        n = self.size
        if not (0 <= i < n and 0 <= j < n):
            raise IndexError("matrix index out of range")
        if i <= j:
            return self.upper_triangle[i][j - i]
        return self.upper_triangle[j][i - j]

    @classmethod
    def from_full_matrix(
        cls, matrix: Sequence[Sequence[Interval]]
    ) -> SymmetricIntervalMatrix:
        """Interpret equal mirrored bounds as shared symmetric variables.

        This explicitly constructs the symmetric subfamily; equal bounds in
        an ordinary interval matrix do not constrain independent selections.
        """
        n = len(matrix)
        if n == 0 or any(len(row) != n for row in matrix):
            raise ValueError("matrix must be nonempty and square")
        for i in range(n):
            for j in range(i + 1, n):
                if matrix[i][j] != matrix[j][i]:
                    raise ValueError("mirrored intervals must be identical")
        upper = tuple(tuple(matrix[i][j] for j in range(i, n)) for i in range(n))
        return cls(upper)


def gershgorin_lower_bound_symmetric(
    matrix: SymmetricIntervalMatrix,
) -> Fraction:
    """Lower eigenvalue bound for every matrix in a shared-variable family.

    The upper-triangle representation makes each off-diagonal interval a
    single shared variable in both mirrored positions. The result is
    min_i(lo(A_ii) - sum_{j!=i} max_abs(A_ij)).
    """
    if not isinstance(matrix, SymmetricIntervalMatrix):
        raise TypeError(
            "matrix must be SymmetricIntervalMatrix with shared off-diagonal variables"
        )
    n = matrix.size
    bounds = []
    for i in range(n):
        row_radius = sum(
            (matrix.entry(i, j).max_abs for j in range(n) if j != i),
            Fraction(0),
        )
        bounds.append(matrix.entry(i, i).lo - row_radius)
    return min(bounds)


def certify_symmetric_positive_definite(
    matrix: SymmetricIntervalMatrix,
) -> bool:
    return gershgorin_lower_bound_symmetric(matrix) > 0
