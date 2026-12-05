"""Exact rational interval reference arithmetic for certificate audits.

This module is deliberately small. It provides a dependency-free,
outward-rounded reference for rational endpoints and square roots.
It is not a replacement for Arb transcendental arithmetic.
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from math import isqrt
from typing import TypeAlias

Scalar: TypeAlias = int | str | Fraction


def _fraction(value: Scalar) -> Fraction:
    if isinstance(value, Fraction):
        return value
    if isinstance(value, int):
        return Fraction(value)
    if isinstance(value, str):
        return Fraction(value.strip())
    raise TypeError(f"unsupported rational endpoint: {type(value).__name__}")


def _sqrt_bounds(value: Fraction, bits: int) -> tuple[Fraction, Fraction]:
    """Return exact rational lower/upper bounds for sqrt(value)."""
    if value < 0:
        raise ValueError("square root requires a nonnegative rational")
    scale = 1 << bits
    scaled_numerator = value.numerator << (2 * bits)
    quotient = scaled_numerator // value.denominator
    floor_root = isqrt(quotient)
    lower = Fraction(floor_root, scale)
    if floor_root * floor_root * value.denominator == scaled_numerator:
        return lower, lower
    return lower, Fraction(floor_root + 1, scale)


@dataclass(frozen=True)
class RationalInterval:
    """Closed interval with exact rational endpoints."""

    lo: Fraction
    hi: Fraction

    def __post_init__(self) -> None:
        lo = _fraction(self.lo)
        hi = _fraction(self.hi)
        if lo > hi:
            raise ValueError(f"invalid interval: lower endpoint {lo} > upper endpoint {hi}")
        object.__setattr__(self, "lo", lo)
        object.__setattr__(self, "hi", hi)

    @classmethod
    def point(cls, value: Scalar) -> "RationalInterval":
        q = _fraction(value)
        return cls(q, q)

    @classmethod
    def parse(cls, value: Scalar | tuple[Scalar, Scalar] | list[Scalar]) -> "RationalInterval":
        if isinstance(value, cls):
            return value
        if isinstance(value, (tuple, list)):
            if len(value) != 2:
                raise ValueError("an interval tuple/list must have exactly two endpoints")
            return cls(_fraction(value[0]), _fraction(value[1]))
        if not isinstance(value, str):
            return cls.point(value)
        text = value.strip()
        if text.startswith("[") and text.endswith("]"):
            endpoints = text[1:-1].split(",")
            if len(endpoints) != 2:
                raise ValueError(f"invalid interval literal: {value!r}")
            return cls(_fraction(endpoints[0]), _fraction(endpoints[1]))
        return cls.point(_fraction(text))

    @property
    def midpoint(self) -> Fraction:
        return (self.lo + self.hi) / 2

    def contains_zero(self) -> bool:
        return self.lo <= 0 <= self.hi

    def excludes_zero(self) -> bool:
        """True only when the entire interval is strictly one-sided."""
        return self.hi < 0 or self.lo > 0

    def is_positive(self) -> bool:
        return self.lo > 0

    def is_nonnegative(self) -> bool:
        return self.lo >= 0

    def certainly_le(self, other: Scalar | "RationalInterval") -> bool:
        """True only when every value in self is <= every value in other."""
        rhs = self.parse(other)
        return self.hi <= rhs.lo

    def certainly_lt(self, other: Scalar | "RationalInterval") -> bool:
        rhs = self.parse(other)
        return self.hi < rhs.lo

    def same_exact_value(self, other: Scalar | "RationalInterval") -> bool:
        """Prove equality of exact point values; overlapping balls are insufficient."""
        rhs = self.parse(other)
        return self.lo == self.hi == rhs.lo == rhs.hi

    def sqrt(self, bits: int = 128) -> "RationalInterval":
        """Outward rational enclosure of sqrt(x) for every x in this interval."""
        if bits < 1:
            raise ValueError("bits must be positive")
        if self.lo < 0:
            raise ValueError("square root interval must be nonnegative")
        lower, _ = _sqrt_bounds(self.lo, bits)
        _, upper = _sqrt_bounds(self.hi, bits)
        return RationalInterval(lower, upper)

    def reciprocal(self) -> "RationalInterval":
        if self.contains_zero():
            raise ZeroDivisionError("cannot invert an interval containing zero")
        return RationalInterval(1 / self.hi, 1 / self.lo)

    def __add__(self, other: Scalar | "RationalInterval") -> "RationalInterval":
        rhs = self.parse(other)
        return RationalInterval(self.lo + rhs.lo, self.hi + rhs.hi)

    def __radd__(self, other: Scalar | "RationalInterval") -> "RationalInterval":
        return self + other

    def __neg__(self) -> "RationalInterval":
        return RationalInterval(-self.hi, -self.lo)

    def __sub__(self, other: Scalar | "RationalInterval") -> "RationalInterval":
        return self + (-self.parse(other))

    def __rsub__(self, other: Scalar | "RationalInterval") -> "RationalInterval":
        return self.parse(other) - self

    def __mul__(self, other: Scalar | "RationalInterval") -> "RationalInterval":
        rhs = self.parse(other)
        products = (
            self.lo * rhs.lo,
            self.lo * rhs.hi,
            self.hi * rhs.lo,
            self.hi * rhs.hi,
        )
        return RationalInterval(min(products), max(products))

    def __rmul__(self, other: Scalar | "RationalInterval") -> "RationalInterval":
        return self * other

    def __truediv__(self, other: Scalar | "RationalInterval") -> "RationalInterval":
        return self * self.parse(other).reciprocal()

    def __repr__(self) -> str:
        return f"[{self.lo}, {self.hi}]"
