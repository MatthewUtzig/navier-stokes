"""Exact rational intervals with fail-closed comparison semantics.

This is a reference checker for rational portions of certificate verification.
It intentionally does not implement transcendental functions or float rounding.
"""

from dataclasses import dataclass
from fractions import Fraction


@dataclass(frozen=True, eq=False)
class RationalInterval:
    lo: Fraction
    hi: Fraction

    def __post_init__(self):
        lo = self._fraction(self.lo)
        hi = self._fraction(self.hi)
        if lo > hi:
            raise ValueError("interval lower endpoint exceeds upper endpoint")
        object.__setattr__(self, "lo", lo)
        object.__setattr__(self, "hi", hi)

    @staticmethod
    def _fraction(value):
        if isinstance(value, bool) or isinstance(value, float):
            raise TypeError("float/bool endpoints are forbidden; use exact integers or Fractions")
        if isinstance(value, (int, Fraction, str)):
            return Fraction(value)
        raise TypeError(f"unsupported endpoint type: {type(value).__name__}")

    @classmethod
    def point(cls, value):
        x = cls._fraction(value)
        return cls(x, x)

    @staticmethod
    def _coerce(value):
        if isinstance(value, RationalInterval):
            return value
        return RationalInterval.point(value)

    def __eq__(self, other):
        raise TypeError("interval equality is ambiguous; use same_enclosure or exact_point_equal")

    __hash__ = None

    def __bool__(self):
        raise TypeError("interval has no truth value; use explicit sign/order predicates")

    def __repr__(self):
        return f"RationalInterval({self.lo!r}, {self.hi!r})"

    def same_enclosure(self, other):
        other = self._coerce(other)
        return self.lo == other.lo and self.hi == other.hi

    def exact_point_equal(self, other):
        other = self._coerce(other)
        return self.lo == self.hi == other.lo == other.hi

    def definitely_lt(self, other):
        other = self._coerce(other)
        return self.hi < other.lo

    def definitely_le(self, other):
        other = self._coerce(other)
        return self.hi <= other.lo

    def definitely_gt(self, other):
        other = self._coerce(other)
        return self.lo > other.hi

    def definitely_ge(self, other):
        other = self._coerce(other)
        return self.lo >= other.hi

    @property
    def contains_zero(self):
        return self.lo <= 0 <= self.hi

    @property
    def is_positive(self):
        return self.lo > 0

    @property
    def is_nonnegative(self):
        return self.lo >= 0

    @property
    def is_negative(self):
        return self.hi < 0

    @property
    def is_nonpositive(self):
        return self.hi <= 0

    @property
    def is_singleton(self):
        return self.lo == self.hi

    @property
    def width(self):
        return self.hi - self.lo

    @property
    def midpoint(self):
        return (self.lo + self.hi) / 2

    def relation(self, other):
        other = self._coerce(other)
        if self.same_enclosure(other):
            return "same_enclosure"
        if self.hi < other.lo:
            return "strictly_before"
        if self.hi == other.lo:
            return "touching_before"
        if other.hi < self.lo:
            return "strictly_after"
        if other.hi == self.lo:
            return "touching_after"
        return "overlap"

    def __add__(self, other):
        other = self._coerce(other)
        return RationalInterval(self.lo + other.lo, self.hi + other.hi)

    __radd__ = __add__

    def __neg__(self):
        return RationalInterval(-self.hi, -self.lo)

    def __sub__(self, other):
        other = self._coerce(other)
        return RationalInterval(self.lo - other.hi, self.hi - other.lo)

    def __rsub__(self, other):
        return self._coerce(other).__sub__(self)

    def __mul__(self, other):
        other = self._coerce(other)
        products = (
            self.lo * other.lo,
            self.lo * other.hi,
            self.hi * other.lo,
            self.hi * other.hi,
        )
        return RationalInterval(min(products), max(products))

    __rmul__ = __mul__

    def reciprocal(self):
        if self.contains_zero:
            raise ZeroDivisionError("cannot invert an interval containing zero")
        return RationalInterval(1 / self.hi, 1 / self.lo)

    def __truediv__(self, other):
        return self * self._coerce(other).reciprocal()

    def __rtruediv__(self, other):
        return self._coerce(other) * self.reciprocal()

    def __pow__(self, exponent):
        if isinstance(exponent, bool) or not isinstance(exponent, int):
            raise TypeError("only integer interval powers are supported")
        if exponent == 0:
            if self.contains_zero:
                raise ValueError("zero exponent on an interval containing zero is ambiguous")
            return RationalInterval.point(1)
        if exponent < 0:
            return self.reciprocal() ** (-exponent)
        if exponent % 2 == 1:
            return RationalInterval(self.lo**exponent, self.hi**exponent)
        upper = max(self.lo**exponent, self.hi**exponent)
        lower = Fraction(0) if self.contains_zero else min(self.lo**exponent, self.hi**exponent)
        return RationalInterval(lower, upper)
