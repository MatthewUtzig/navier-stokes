#!/usr/bin/env python3
"""Exact-rational inverse cap bound from a vorticity-weighted strain tail."""
from fractions import Fraction as F


def required_strain_cap(mean_lower: F, threshold: F, tail_mass: F) -> F:
    """Return the lower bound for M given a=nu*A/B and p=P(lambda>1/4+tau)."""
    if mean_lower <= 0:
        raise ValueError("mean lower bound must be positive")
    if threshold < 0:
        raise ValueError("threshold must be nonnegative")
    if threshold >= mean_lower:
        raise ValueError("threshold must be strictly below mean lower bound")
    if tail_mass <= 0 or tail_mass > 1:
        raise ValueError("tail mass must lie in (0, 1]")
    return F(1, 4) + threshold + (mean_lower - threshold) / tail_mass


def main() -> None:
    a, tau, p = F(1, 2), F(1, 4), F(1, 3)
    assert required_strain_cap(a, tau, p) == F(5, 4)
    assert required_strain_cap(a, tau, F(1, 4)) > required_strain_cap(a, tau, p)
    assert required_strain_cap(a, tau, F(1, 2)) < required_strain_cap(a, tau, p)
    assert required_strain_cap(F(2, 5), F(0), F(1, 2)) == F(21, 20)
    assert required_strain_cap(F(3, 5), tau, p) > required_strain_cap(a, tau, p)
    for args in ((F(0), tau, p), (a, F(-1, 4), p),
                 (a, a, p), (a, tau, F(0)), (a, tau, F(5, 4))):
        try:
            required_strain_cap(*args)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid input accepted")
    print("PASS: exact-rational inverse vorticity-weighted strain-cap bound")


if __name__ == "__main__":
    main()
