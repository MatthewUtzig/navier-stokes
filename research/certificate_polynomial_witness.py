"""Exact sparse bivariate polynomial predicates for certificate audits.

This module is a small reference kernel. It does not assume the upstream
certificate's undisclosed field encoding. Coefficients and witness coordinates
are exact rationals; complex coefficients are represented by rational pairs.
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from typing import Iterable


def _q(value: int | str | Fraction) -> Fraction:
    if isinstance(value, bool) or isinstance(value, float):
        raise TypeError("booleans and binary floats are not exact rationals")
    if isinstance(value, Fraction):
        return value
    if isinstance(value, int):
        return Fraction(value)
    if isinstance(value, str):
        return Fraction(value)
    raise TypeError(f"unsupported rational type: {type(value).__name__}")


@dataclass(frozen=True)
class ComplexRational:
    re: Fraction
    im: Fraction = Fraction(0)

    def __post_init__(self) -> None:
        object.__setattr__(self, "re", _q(self.re))
        object.__setattr__(self, "im", _q(self.im))

    def __add__(self, other: "ComplexRational") -> "ComplexRational":
        return ComplexRational(self.re + other.re, self.im + other.im)

    def __mul__(self, other: "ComplexRational") -> "ComplexRational":
        return ComplexRational(
            self.re * other.re - self.im * other.im,
            self.re * other.im + self.im * other.re,
        )

    @property
    def is_zero(self) -> bool:
        return self.re == 0 and self.im == 0


@dataclass(frozen=True)
class RationalBox2:
    """Open rectangle (x_lo,x_hi) x (y_lo,y_hi)."""
    x_lo: Fraction
    x_hi: Fraction
    y_lo: Fraction
    y_hi: Fraction

    def __post_init__(self) -> None:
        for name in ("x_lo", "x_hi", "y_lo", "y_hi"):
            object.__setattr__(self, name, _q(getattr(self, name)))
        if self.x_lo >= self.x_hi or self.y_lo >= self.y_hi:
            raise ValueError("box must have strictly positive width and height")

    def contains_interior(self, x: int | str | Fraction,
                          y: int | str | Fraction) -> bool:
        xq, yq = _q(x), _q(y)
        return self.x_lo < xq < self.x_hi and self.y_lo < yq < self.y_hi


@dataclass(frozen=True)
class SparsePolynomial2:
    """Canonical finite sum c[i,j] * x**i * y**j."""
    coefficients: tuple[tuple[int, int, ComplexRational], ...]

    def __post_init__(self) -> None:
        seen: set[tuple[int, int]] = set()
        canonical = []
        for i, j, c in self.coefficients:
            if (isinstance(i, bool) or isinstance(j, bool)
                    or not isinstance(i, int) or not isinstance(j, int)
                    or i < 0 or j < 0):
                raise ValueError("exponents must be nonnegative integers")
            if (i, j) in seen:
                raise ValueError("duplicate monomial; canonicalize before construction")
            seen.add((i, j))
            if not isinstance(c, ComplexRational):
                raise TypeError("coefficient must be ComplexRational")
            if not c.is_zero:
                canonical.append((i, j, c))
        canonical.sort(key=lambda term: (term[0], term[1]))
        object.__setattr__(self, "coefficients", tuple(canonical))

    @classmethod
    def from_terms(cls, terms: Iterable[
        tuple[int, int, int | str | Fraction, int | str | Fraction]
    ]) -> "SparsePolynomial2":
        return cls(tuple((i, j, ComplexRational(re, im))
                         for i, j, re, im in terms))

    @property
    def is_identically_zero(self) -> bool:
        """Exact coefficient identity, not a sampled or tolerance test."""
        return not self.coefficients

    def evaluate(self, x: int | str | Fraction,
                 y: int | str | Fraction) -> ComplexRational:
        xq, yq = _q(x), _q(y)
        total = ComplexRational(Fraction(0), Fraction(0))
        for i, j, coefficient in self.coefficients:
            total = total + ComplexRational(
                coefficient.re * (xq ** i) * (yq ** j),
                coefficient.im * (xq ** i) * (yq ** j),
            )
        return total

    def nonzero_witness(self, box: RationalBox2,
                        x: int | str | Fraction,
                        y: int | str | Fraction) -> ComplexRational | None:
        """Return exact nonzero value iff (x,y) is strictly inside box."""
        if not box.contains_interior(x, y):
            return None
        value = self.evaluate(x, y)
        return None if value.is_zero else value
