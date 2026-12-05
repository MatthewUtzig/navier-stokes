#!/usr/bin/env python3
"""Exact-rational checks for the sharp spherical coarea constant application."""
from fractions import Fraction as F

def alpha_star(c2: F) -> F:
    if c2 < 0:
        raise ValueError("squared tail ratio must be nonnegative")
    return F(2) / (F(2) + c2)

def sharp_floor(c2: F) -> F:
    return F(1, 4) + F(1) / (F(4) + F(2) * c2)

def conservative_floor(c2: F) -> F:
    return F(1, 4) + F(1) / (F(4) + F(4) * c2)

def inverse_tail_floor(g: F) -> F:
    if not F(1, 4) < g < F(1, 2):
        raise ValueError("strain cap must lie strictly between 1/4 and 1/2")
    return F(2) * (F(1, 2) - g) / (g - F(1, 4))

def main() -> None:
    # C_S2 = 1/(2 sqrt(pi)); K^2 = (4 sqrt(pi) C_S2)^2 = 4.
    pi_times_C_squared = F(1, 4)
    K_squared = F(16) * pi_times_C_squared
    assert K_squared == F(4)

    samples = (F(0), F(1, 16), F(1, 4), F(1), F(4), F(16), F(100))
    previous = None
    for c2 in samples:
        alpha = alpha_star(c2)
        assert F(0) < alpha <= F(1)
        assert c2 == F(2) * (F(1) - alpha) / alpha
        floor = sharp_floor(c2)
        assert floor == (F(1) + alpha) / F(4)
        assert floor >= conservative_floor(c2)
        if c2 > 0:
            assert floor > conservative_floor(c2)
            assert inverse_tail_floor(floor) == c2
        if previous is not None:
            assert floor < previous
        previous = floor

    assert sharp_floor(F(0)) == conservative_floor(F(0)) == F(1, 2)
    assert F(1, 4) + F(1, 1) / F(204) > F(1, 4) + F(1, 1) / F(404)
    print("PASS: sharp spherical coarea constant gives K_S2^2 = 4")
    print("PASS: optimized alpha and quadratic-form threshold")
    print("PASS: explicit strain-tail bound and inverse form")
    print("PASS: strict improvement over conservative median constant")
    print("SCOPE: exact coefficient algebra only; no profile is certified")

if __name__ == "__main__":
    main()